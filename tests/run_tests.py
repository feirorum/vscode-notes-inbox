#!/usr/bin/env python3
"""
Test Runner for VSCode Notes Inbox System

Tests all handlers with various fixtures and scenarios.
Provides comprehensive dry-run and verification capabilities.

Usage:
    python tests/run_tests.py --all              # Run all tests
    python tests/run_tests.py --handler podcast  # Test specific handler
    python tests/run_tests.py --fixture test_podcasts_videos.md  # Test specific fixture
    python tests/run_tests.py --dry-run          # Dry-run mode (no files created)
    python tests/run_tests.py --clean            # Clean test output before running
"""

import argparse
import sys
import subprocess
from pathlib import Path
from typing import List, Dict, Any
import shutil


class TestRunner:
    """Runs tests for the inbox system."""

    def __init__(self, dry_run: bool = False, verbose: bool = False):
        self.dry_run = dry_run
        self.verbose = verbose
        self.tests_dir = Path("tests")
        self.fixtures_dir = self.tests_dir / "fixtures"
        self.output_dir = self.tests_dir / "output"
        self.results = []

    def setup(self):
        """Set up test environment."""
        if not self.dry_run:
            self.output_dir.mkdir(parents=True, exist_ok=True)

        print("="*60)
        print("VSCode Notes Inbox Test Suite")
        print("="*60)
        print(f"Mode: {'DRY RUN' if self.dry_run else 'ACTUAL RUN'}")
        print(f"Fixtures: {self.fixtures_dir}")
        print(f"Output: {self.output_dir}")
        print("="*60)
        print()

    def clean_output(self):
        """Clean test output directory."""
        if self.output_dir.exists():
            shutil.rmtree(self.output_dir)
            print(f"✓ Cleaned {self.output_dir}")
        if Path("learnings/raw").exists():
            for file in Path("learnings/raw").glob("*test*"):
                file.unlink()
            print("✓ Cleaned test files from learnings/raw")

    def list_fixtures(self) -> List[Path]:
        """List all test fixtures."""
        if not self.fixtures_dir.exists():
            print(f"Error: Fixtures directory not found: {self.fixtures_dir}")
            return []

        fixtures = list(self.fixtures_dir.glob("test_*.md"))
        return sorted(fixtures)

    def test_router_with_fixture(self, fixture: Path) -> Dict[str, Any]:
        """Test the router with a specific fixture."""
        print(f"\n{'='*60}")
        print(f"Testing: {fixture.name}")
        print(f"{'='*60}")

        result = {
            "fixture": fixture.name,
            "status": "unknown",
            "output": "",
            "error": None
        }

        try:
            # Run the router
            cmd = [
                "python", "scripts/inbox_router.py",
                "--dry-run" if self.dry_run else "--apply",
                "--single", str(fixture)
            ]

            if self.verbose:
                cmd.append("--debug")

            print(f"Running: {' '.join(cmd)}")
            print()

            process = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=30
            )

            result["output"] = process.stdout
            result["error"] = process.stderr

            if process.returncode == 0:
                result["status"] = "pass"
                print("✅ TEST PASSED")
            else:
                result["status"] = "fail"
                print("❌ TEST FAILED")
                if result["error"]:
                    print(f"Error: {result['error']}")

            # Print output
            if result["output"]:
                print("\nOutput:")
                print(result["output"])

        except subprocess.TimeoutExpired:
            result["status"] = "timeout"
            result["error"] = "Test timed out after 30 seconds"
            print("⏱️  TEST TIMEOUT")
        except Exception as e:
            result["status"] = "error"
            result["error"] = str(e)
            print(f"💥 TEST ERROR: {e}")

        return result

    def test_all_fixtures(self):
        """Test all fixtures."""
        fixtures = self.list_fixtures()

        if not fixtures:
            print("No fixtures found to test.")
            return

        print(f"Found {len(fixtures)} test fixtures:\n")
        for i, fixture in enumerate(fixtures, 1):
            print(f"{i}. {fixture.name}")
        print()

        for fixture in fixtures:
            result = self.test_router_with_fixture(fixture)
            self.results.append(result)

    def test_specific_fixture(self, fixture_name: str):
        """Test a specific fixture."""
        fixture_path = self.fixtures_dir / fixture_name

        if not fixture_path.exists():
            print(f"Error: Fixture not found: {fixture_path}")
            return

        result = self.test_router_with_fixture(fixture_path)
        self.results.append(result)

    def test_handler(self, handler_name: str):
        """Test a specific handler by finding relevant fixtures."""
        fixtures = self.list_fixtures()

        # Map handler names to fixture patterns
        handler_fixtures = {
            "podcast": ["test_podcasts_videos.md"],
            "article": ["test_articles.md"],
            "meeting": ["test_meeting_notes.md"],
            "person": ["test_people_notes.md"],
            "transcription": ["test_transcription.md"]
        }

        relevant_fixtures = handler_fixtures.get(handler_name, [])

        if not relevant_fixtures:
            print(f"No fixtures found for handler: {handler_name}")
            print(f"Available handlers: {', '.join(handler_fixtures.keys())}")
            return

        for fixture_name in relevant_fixtures:
            fixture_path = self.fixtures_dir / fixture_name
            if fixture_path.exists():
                result = self.test_router_with_fixture(fixture_path)
                self.results.append(result)

    def print_summary(self):
        """Print test summary."""
        if not self.results:
            return

        print("\n" + "="*60)
        print("TEST SUMMARY")
        print("="*60 + "\n")

        passed = sum(1 for r in self.results if r["status"] == "pass")
        failed = sum(1 for r in self.results if r["status"] == "fail")
        errors = sum(1 for r in self.results if r["status"] == "error")
        timeouts = sum(1 for r in self.results if r["status"] == "timeout")
        total = len(self.results)

        print(f"Total Tests: {total}")
        print(f"✅ Passed: {passed}")
        print(f"❌ Failed: {failed}")
        print(f"💥 Errors: {errors}")
        print(f"⏱️  Timeouts: {timeouts}")
        print()

        if failed > 0 or errors > 0:
            print("Failed/Error Tests:")
            for result in self.results:
                if result["status"] in ["fail", "error"]:
                    print(f"  - {result['fixture']}: {result['status']}")
                    if result["error"]:
                        print(f"    Error: {result['error']}")
            print()

        # Overall status
        if passed == total:
            print("🎉 ALL TESTS PASSED!")
        elif failed > 0 or errors > 0:
            print("⚠️  SOME TESTS FAILED")
        else:
            print("ℹ️  Tests completed with mixed results")

    def verify_handlers(self):
        """Verify all handlers are properly configured."""
        print("\n" + "="*60)
        print("VERIFYING HANDLERS")
        print("="*60 + "\n")

        import yaml

        config_path = Path("config/handlers.yml")
        if not config_path.exists():
            print("❌ handlers.yml not found")
            return

        with open(config_path) as f:
            config = yaml.safe_load(f)

        handlers = config.get("handlers", [])
        print(f"Found {len(handlers)} handlers:\n")

        for i, handler in enumerate(handlers, 1):
            name = handler.get("name", "unknown")
            handler_path = Path(handler.get("handler_path", ""))
            prompt_path = Path(handler.get("prompt_path", ""))

            print(f"{i}. {name}")
            print(f"   Type: {handler.get('type', 'unknown')}")
            print(f"   Pattern: {handler.get('pattern', 'N/A')[:60]}...")

            # Check handler file
            if handler_path.exists():
                print(f"   ✅ Handler: {handler_path}")
            else:
                print(f"   ❌ Handler missing: {handler_path}")

            # Check prompt file
            if prompt_path.exists():
                print(f"   ✅ Prompt: {prompt_path}")
            else:
                print(f"   ❌ Prompt missing: {prompt_path}")

            print()

    def verify_fixtures(self):
        """Verify all test fixtures."""
        print("\n" + "="*60)
        print("VERIFYING FIXTURES")
        print("="*60 + "\n")

        fixtures = self.list_fixtures()

        if not fixtures:
            print("❌ No fixtures found")
            return

        print(f"Found {len(fixtures)} fixtures:\n")

        for i, fixture in enumerate(fixtures, 1):
            print(f"{i}. {fixture.name}")

            # Check file size
            size = fixture.stat().st_size
            print(f"   Size: {size} bytes")

            # Check for URLs
            with open(fixture) as f:
                content = f.read()
                url_count = content.count("http://") + content.count("https://")
                print(f"   URLs: {url_count}")

            # Check for typical patterns
            patterns_found = []
            if "meeting" in content.lower() or "attendees" in content.lower():
                patterns_found.append("meeting")
            if "linkedin.com" in content or "@" in content:
                patterns_found.append("person")
            if "transcript" in content.lower() or "**" in content and ":**" in content:
                patterns_found.append("transcription")
            if any(domain in content for domain in ["youtube.com", "spotify.com", "medium.com"]):
                patterns_found.append("url")

            if patterns_found:
                print(f"   Patterns: {', '.join(patterns_found)}")

            print()


def main():
    parser = argparse.ArgumentParser(
        description="Test runner for VSCode Notes Inbox system"
    )
    parser.add_argument(
        '--all',
        action='store_true',
        help='Run all tests'
    )
    parser.add_argument(
        '--handler',
        type=str,
        help='Test specific handler (podcast, article, meeting, person, transcription)'
    )
    parser.add_argument(
        '--fixture',
        type=str,
        help='Test specific fixture file'
    )
    parser.add_argument(
        '--dry-run',
        action='store_true',
        help='Dry run mode (no actual file creation)'
    )
    parser.add_argument(
        '--clean',
        action='store_true',
        help='Clean test output before running'
    )
    parser.add_argument(
        '--verify',
        action='store_true',
        help='Verify handlers and fixtures configuration'
    )
    parser.add_argument(
        '--verbose',
        action='store_true',
        help='Verbose output'
    )

    args = parser.parse_args()

    # Default to dry-run if nothing specified
    if not any([args.all, args.handler, args.fixture, args.verify]):
        args.verify = True

    runner = TestRunner(dry_run=args.dry_run, verbose=args.verbose)

    # Clean if requested
    if args.clean:
        runner.clean_output()
        print()

    # Setup
    runner.setup()

    # Verify configuration
    if args.verify:
        runner.verify_handlers()
        runner.verify_fixtures()

    # Run tests
    if args.all:
        runner.test_all_fixtures()
    elif args.handler:
        runner.test_handler(args.handler)
    elif args.fixture:
        runner.test_specific_fixture(args.fixture)

    # Print summary
    runner.print_summary()


if __name__ == "__main__":
    main()
