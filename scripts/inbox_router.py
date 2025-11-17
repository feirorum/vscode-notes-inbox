#!/usr/bin/env python3
"""
Inbox Router - Main orchestration script for content ingestion

Scans inbox/ folder for markdown files, matches URLs against handler patterns,
and routes content to appropriate handlers for processing.

Usage:
    python scripts/inbox_router.py --dry-run      # Preview without changes
    python scripts/inbox_router.py --apply        # Process and move files
    python scripts/inbox_router.py --single FILE  # Process single file
    python scripts/inbox_router.py --debug        # Verbose output
"""

import argparse
import re
import sys
import importlib.util
from pathlib import Path
from typing import List, Dict, Any
import yaml


class InboxRouter:
    """Routes inbox items to appropriate handlers based on URL patterns."""

    def __init__(self, config_path: str = "config/handlers.yml", debug: bool = False):
        self.config_path = Path(config_path)
        self.debug = debug
        self.handlers = []
        self.unknown_formats = []
        self.load_handlers()

    def load_handlers(self):
        """Load handler configurations from YAML."""
        if not self.config_path.exists():
            raise FileNotFoundError(f"Config file not found: {self.config_path}")

        with open(self.config_path, 'r') as f:
            config = yaml.safe_load(f)

        self.handlers = config.get('handlers', [])

        if self.debug:
            print(f"Loaded {len(self.handlers)} handlers:")
            for h in self.handlers:
                print(f"  - {h['name']}: {h['pattern']}")

    def scan_inbox(self, single_file: str = None) -> List[Path]:
        """Scan inbox directory for markdown files."""
        inbox_dir = Path("inbox")

        if single_file:
            file_path = Path(single_file)
            if file_path.exists():
                return [file_path]
            else:
                print(f"Error: File not found: {single_file}")
                return []

        if not inbox_dir.exists():
            inbox_dir.mkdir(parents=True)
            print(f"Created inbox directory: {inbox_dir}")
            return []

        files = list(inbox_dir.glob("*.md"))

        if self.debug:
            print(f"\nFound {len(files)} markdown files in inbox/")

        return files

    def extract_urls_from_file(self, file_path: Path) -> List[tuple]:
        """Extract URLs from markdown file, returning (line_num, line, url) tuples."""
        url_pattern = r'https?://[^\s<>"{}|\\^`\[\]]+'
        urls = []

        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                for line_num, line in enumerate(f, 1):
                    found_urls = re.findall(url_pattern, line)
                    for url in found_urls:
                        urls.append((line_num, line.strip(), url))
        except Exception as e:
            print(f"Error reading {file_path}: {e}")

        return urls

    def match_handler(self, url: str) -> Dict[str, Any]:
        """Match URL against handler patterns."""
        for handler in self.handlers:
            # Only match URL-type handlers here
            if handler.get('type') == 'url':
                pattern = handler['pattern']
                if re.search(pattern, url):
                    return handler
        return None

    def match_content_handler(self, content: str) -> Dict[str, Any]:
        """Match content against content-based handler patterns."""
        for handler in self.handlers:
            # Only match content-type handlers
            if handler.get('type') == 'content':
                pattern = handler['pattern']
                if re.search(pattern, content, re.IGNORECASE | re.MULTILINE):
                    return handler
        return None

    def load_handler_module(self, handler_path: str):
        """Dynamically load handler module."""
        path = Path(handler_path)

        if not path.exists():
            raise FileNotFoundError(f"Handler file not found: {handler_path}")

        spec = importlib.util.spec_from_file_location("handler", path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)

        return module

    def process_file(self, file_path: Path, dry_run: bool = False) -> Dict[str, Any]:
        """Process a single inbox file."""
        results = {
            "file": str(file_path),
            "processed": 0,
            "errors": 0,
            "unknown": 0,
            "details": []
        }

        print(f"\n{'[DRY RUN] ' if dry_run else ''}Processing: {file_path}")

        # Read full file content
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                file_content = f.read()
        except Exception as e:
            print(f"  ❌ Error reading file: {e}")
            results["errors"] += 1
            return results

        # First, try URL-based routing
        urls = self.extract_urls_from_file(file_path)

        if urls:
            print(f"  Found {len(urls)} URL(s)")

            for line_num, line, url in urls:
                if self.debug:
                    print(f"\n  Line {line_num}: {url}")

                handler_config = self.match_handler(url)

                if not handler_config:
                    print(f"  ⚠️  Unknown URL format: {url}")
                    self.unknown_formats.append({
                        "file": str(file_path),
                        "line": line_num,
                        "url": url,
                        "line_text": line
                    })
                    results["unknown"] += 1
                    continue

                print(f"  ✓ Matched handler: {handler_config['name']}")

                if dry_run:
                    print(f"    [Would process with {handler_config['handler_path']}]")
                    results["processed"] += 1
                    continue

                # Load and execute handler
                try:
                    handler_module = self.load_handler_module(handler_config['handler_path'])
                    result = handler_module.ingest(line, str(file_path))

                    if result["status"] == "ok":
                        print(f"  ✅ Success: {result.get('notes', '')}")
                        print(f"     Output: {result['raw_output_path']}")
                        results["processed"] += 1
                        results["details"].append({
                            "url": url,
                            "handler": handler_config['name'],
                            "output": result['raw_output_path']
                        })
                    else:
                        print(f"  ❌ Error: {result.get('notes', 'Unknown error')}")
                        results["errors"] += 1

                except Exception as e:
                    print(f"  ❌ Exception processing URL: {e}")
                    results["errors"] += 1

        # Second, try content-based routing (if no URLs or after URL processing)
        content_handler = self.match_content_handler(file_content)

        if content_handler and results["processed"] == 0:
            # Only process with content handler if no URLs were successfully processed
            print(f"  ✓ Matched content handler: {content_handler['name']}")

            if dry_run:
                print(f"    [Would process with {content_handler['handler_path']}]")
                results["processed"] += 1
            else:
                try:
                    handler_module = self.load_handler_module(content_handler['handler_path'])
                    result = handler_module.ingest(file_content, str(file_path))

                    if result["status"] == "ok":
                        print(f"  ✅ Success: {result.get('notes', '')}")
                        print(f"     Output: {result['raw_output_path']}")
                        results["processed"] += 1
                        results["details"].append({
                            "content_type": content_handler['name'],
                            "handler": content_handler['name'],
                            "output": result['raw_output_path']
                        })
                    else:
                        print(f"  ❌ Error: {result.get('notes', 'Unknown error')}")
                        results["errors"] += 1

                except Exception as e:
                    print(f"  ❌ Exception processing content: {e}")
                    results["errors"] += 1

        elif not urls and not content_handler:
            print(f"  ℹ️  No URLs or matching content patterns found")

        return results

    def process_inbox(self, dry_run: bool = False, single_file: str = None):
        """Process all files in inbox."""
        files = self.scan_inbox(single_file)

        if not files:
            print("No files to process.")
            return

        print(f"\n{'='*60}")
        print(f"{'DRY RUN MODE - No changes will be made' if dry_run else 'PROCESSING INBOX'}")
        print(f"{'='*60}")

        total_results = {
            "files": 0,
            "processed": 0,
            "errors": 0,
            "unknown": 0
        }

        for file_path in files:
            results = self.process_file(file_path, dry_run)
            total_results["files"] += 1
            total_results["processed"] += results["processed"]
            total_results["errors"] += results["errors"]
            total_results["unknown"] += results["unknown"]

        # Print summary
        print(f"\n{'='*60}")
        print("SUMMARY")
        print(f"{'='*60}")
        print(f"Files processed: {total_results['files']}")
        print(f"URLs processed: {total_results['processed']}")
        print(f"Errors: {total_results['errors']}")
        print(f"Unknown formats: {total_results['unknown']}")

        # Log unknown formats
        if self.unknown_formats:
            print(f"\n⚠️  {len(self.unknown_formats)} unknown format(s) detected")
            self.log_unknown_formats()

    def log_unknown_formats(self):
        """Write unknown formats to log file."""
        log_path = Path("inbox/unknown_formats.log")

        with open(log_path, 'w', encoding='utf-8') as f:
            f.write("# Unknown Formats Log\n\n")
            f.write("These URLs did not match any handler patterns.\n")
            f.write("Add a new handler or update existing patterns in config/handlers.yml\n\n")

            for item in self.unknown_formats:
                f.write(f"## {item['file']} (line {item['line']})\n")
                f.write(f"URL: {item['url']}\n")
                f.write(f"Context: {item['line_text']}\n\n")

        print(f"  Unknown formats logged to: {log_path}")


def main():
    parser = argparse.ArgumentParser(
        description="Route inbox content to appropriate handlers"
    )
    parser.add_argument(
        '--dry-run',
        action='store_true',
        help='Preview without making changes'
    )
    parser.add_argument(
        '--apply',
        action='store_true',
        help='Apply changes (process files)'
    )
    parser.add_argument(
        '--single',
        type=str,
        metavar='FILE',
        help='Process a single file'
    )
    parser.add_argument(
        '--debug',
        action='store_true',
        help='Enable debug output'
    )

    args = parser.parse_args()

    # Default to dry-run if neither specified
    dry_run = args.dry_run or not args.apply

    try:
        router = InboxRouter(debug=args.debug)
        router.process_inbox(dry_run=dry_run, single_file=args.single)
    except Exception as e:
        print(f"\nFatal error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
