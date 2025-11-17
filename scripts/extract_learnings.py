#!/usr/bin/env python3
"""
Extract Learnings Script

A deterministic wrapper for learning extraction workflow.
This script:
1. Reads raw content from learnings/raw/
2. Identifies the handler that created it
3. Loads the prompt template
4. Provides structured output path

The actual LLM processing should be done by Copilot Agent Mode or Claude Code.
This script just handles the deterministic parts: file reading, path management, etc.

Usage:
    python scripts/extract_learnings.py --list          # List raw files
    python scripts/extract_learnings.py --file FILE     # Process specific file
    python scripts/extract_learnings.py --all           # Process all files
    python scripts/extract_learnings.py --check         # Check system status
"""

import argparse
import sys
from pathlib import Path
from typing import List, Dict, Any
import re


class LearningExtractor:
    """Helper for learning extraction workflow."""

    def __init__(self):
        self.raw_dir = Path("learnings/raw")
        self.inbox_dir = Path("learnings/inbox")
        self.handlers_dir = Path("handlers")

    def check_system(self) -> bool:
        """Check if system directories exist."""
        missing = []

        if not self.raw_dir.exists():
            missing.append(str(self.raw_dir))
        if not self.inbox_dir.exists():
            self.inbox_dir.mkdir(parents=True)
            print(f"Created: {self.inbox_dir}")
        if not self.handlers_dir.exists():
            missing.append(str(self.handlers_dir))

        if missing:
            print(f"❌ Missing directories: {', '.join(missing)}")
            return False

        print("✅ System directories OK")
        return True

    def list_raw_files(self) -> List[Path]:
        """List all raw files that need processing."""
        if not self.raw_dir.exists():
            return []

        files = list(self.raw_dir.glob("*.md"))
        return sorted(files, key=lambda f: f.stat().st_mtime, reverse=True)

    def extract_metadata_from_raw(self, file_path: Path) -> Dict[str, Any]:
        """Extract metadata from raw file frontmatter."""
        metadata = {
            "source_url": None,
            "handler": None,
            "processed_at": None,
            "title": None
        }

        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()

            # Extract frontmatter
            if content.startswith('---'):
                parts = content.split('---', 2)
                if len(parts) >= 2:
                    frontmatter = parts[1]
                    for line in frontmatter.split('\n'):
                        if ':' in line:
                            key, value = line.split(':', 1)
                            key = key.strip()
                            value = value.strip()
                            if key in metadata:
                                metadata[key] = value

            # Try to extract title from content
            if not metadata['title']:
                title_match = re.search(r'^#\s+(.+)$', content, re.MULTILINE)
                if title_match:
                    metadata['title'] = title_match.group(1)

        except Exception as e:
            print(f"Warning: Could not extract metadata from {file_path}: {e}")

        return metadata

    def find_prompt_for_handler(self, handler_name: str) -> Path:
        """Find the prompt template for a given handler."""
        if not handler_name:
            return None

        handler_dir = self.handlers_dir / handler_name
        if not handler_dir.exists():
            return None

        # Look for PROMPT.*.md files
        prompt_files = list(handler_dir.glob("PROMPT.*.md"))
        if prompt_files:
            return prompt_files[0]  # Return first one found

        return None

    def display_raw_file_info(self, file_path: Path):
        """Display information about a raw file."""
        print(f"\n{'='*60}")
        print(f"File: {file_path.name}")
        print(f"{'='*60}")

        metadata = self.extract_metadata_from_raw(file_path)

        print(f"Source URL: {metadata.get('source_url', 'Unknown')}")
        print(f"Handler: {metadata.get('handler', 'Unknown')}")
        print(f"Processed: {metadata.get('processed_at', 'Unknown')}")
        print(f"Title: {metadata.get('title', 'Unknown')}")

        # Find prompt template
        handler = metadata.get('handler')
        if handler:
            prompt_path = self.find_prompt_for_handler(handler)
            if prompt_path:
                print(f"Prompt: {prompt_path}")
            else:
                print(f"⚠️  Prompt template not found for handler '{handler}'")
        else:
            print("⚠️  No handler specified in metadata")

        # Check file size
        size = file_path.stat().st_size
        print(f"Size: {size} bytes")

        # Check if it's a placeholder
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
            if '[TRANSCRIPT PLACEHOLDER]' in content or '[CONTENT PLACEHOLDER]' in content:
                print("⚠️  WARNING: This file contains a placeholder, not actual content")

    def suggest_output_filename(self, metadata: Dict[str, Any]) -> str:
        """Suggest a filename for the output learning document."""
        title = metadata.get('title', 'untitled')

        # Convert to kebab-case
        # Remove special characters, convert spaces to hyphens, lowercase
        filename = re.sub(r'[^\w\s-]', '', title)
        filename = re.sub(r'[-\s]+', '-', filename)
        filename = filename.lower().strip('-')

        # Ensure it's not too long
        if len(filename) > 60:
            filename = filename[:60].rsplit('-', 1)[0]

        return f"{filename}.md"

    def list_command(self):
        """List all raw files."""
        files = self.list_raw_files()

        if not files:
            print("No raw files found in learnings/raw/")
            print("\nRun 'python scripts/inbox_router.py' to process inbox items.")
            return

        print(f"\n{'='*60}")
        print(f"Raw Files in {self.raw_dir}/ ({len(files)} files)")
        print(f"{'='*60}\n")

        for i, file_path in enumerate(files, 1):
            metadata = self.extract_metadata_from_raw(file_path)
            handler = metadata.get('handler', 'unknown')
            title = metadata.get('title', 'No title')

            # Check if placeholder
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                is_placeholder = '[PLACEHOLDER]' in content.upper()

            status = "⚠️  PLACEHOLDER" if is_placeholder else "✅ Ready"

            print(f"{i}. {file_path.name}")
            print(f"   Title: {title}")
            print(f"   Handler: {handler}")
            print(f"   Status: {status}")
            print()

    def file_command(self, filename: str):
        """Show details for a specific file."""
        file_path = self.raw_dir / filename

        if not file_path.exists():
            print(f"❌ File not found: {file_path}")
            return

        self.display_raw_file_info(file_path)

        metadata = self.extract_metadata_from_raw(file_path)
        suggested_output = self.suggest_output_filename(metadata)

        print(f"\n{'='*60}")
        print("Next Steps:")
        print(f"{'='*60}")
        print(f"1. Read the raw content: cat {file_path}")

        handler = metadata.get('handler')
        if handler:
            prompt_path = self.find_prompt_for_handler(handler)
            if prompt_path:
                print(f"2. Read the prompt template: cat {prompt_path}")
            else:
                print(f"2. ⚠️  Create prompt template for handler '{handler}'")

        print(f"3. Apply the prompt to extract learnings (use Copilot or Claude)")
        print(f"4. Save output to: learnings/inbox/{suggested_output}")
        print(f"5. Verify quality and completeness")

    def all_command(self):
        """Process all files."""
        files = self.list_raw_files()

        if not files:
            print("No raw files to process.")
            return

        print(f"\n{'='*60}")
        print(f"Processing Plan for {len(files)} files")
        print(f"{'='*60}\n")

        ready_count = 0
        placeholder_count = 0

        for i, file_path in enumerate(files, 1):
            metadata = self.extract_metadata_from_raw(file_path)

            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                is_placeholder = '[PLACEHOLDER]' in content.upper()

            if is_placeholder:
                placeholder_count += 1
                print(f"⏭️  Skip: {file_path.name} (placeholder)")
            else:
                ready_count += 1
                suggested_output = self.suggest_output_filename(metadata)
                print(f"✅ Process: {file_path.name}")
                print(f"   → learnings/inbox/{suggested_output}")

        print(f"\n{'='*60}")
        print("Summary:")
        print(f"{'='*60}")
        print(f"Ready to process: {ready_count}")
        print(f"Placeholders (skip): {placeholder_count}")
        print(f"\nNote: This script doesn't do LLM processing.")
        print("Use Copilot Agent Mode or Claude Code with the 'extract learnings' command.")


def main():
    parser = argparse.ArgumentParser(
        description="Extract learnings from raw content (deterministic helper)"
    )
    parser.add_argument(
        '--list',
        action='store_true',
        help='List all raw files'
    )
    parser.add_argument(
        '--file',
        type=str,
        metavar='FILE',
        help='Show details for specific file'
    )
    parser.add_argument(
        '--all',
        action='store_true',
        help='Show processing plan for all files'
    )
    parser.add_argument(
        '--check',
        action='store_true',
        help='Check system status'
    )

    args = parser.parse_args()

    extractor = LearningExtractor()

    if args.check or (not args.list and not args.file and not args.all):
        # Default: check system
        extractor.check_system()
        print("\nUse --list to see raw files")
        return

    if not extractor.check_system():
        sys.exit(1)

    if args.list:
        extractor.list_command()
    elif args.file:
        extractor.file_command(args.file)
    elif args.all:
        extractor.all_command()


if __name__ == "__main__":
    main()
