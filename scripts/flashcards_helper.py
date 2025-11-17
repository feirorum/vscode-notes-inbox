#!/usr/bin/env python3
"""
Flashcards Helper Script

A deterministic helper for flashcard workflow.
This script:
1. Lists learning documents available for study
2. Extracts structured content (learnings, quotes, concepts)
3. Provides a preview of potential flashcard material

The actual Q&A generation and interactive session should be done by
Copilot Agent Mode or Claude Code using the flashcards skill.

Usage:
    python scripts/flashcards_helper.py --list         # List learning documents
    python scripts/flashcards_helper.py --file FILE    # Analyze specific file
    python scripts/flashcards_helper.py --topics       # Show all topics
    python scripts/flashcards_helper.py --stats        # Show statistics
"""

import argparse
import sys
from pathlib import Path
from typing import List, Dict, Any
import re
from collections import defaultdict


class FlashcardsHelper:
    """Helper for flashcard workflow."""

    def __init__(self):
        self.inbox_dir = Path("learnings/inbox")
        self.processed_dir = Path("learnings/processed")

    def check_system(self) -> bool:
        """Check if learning directories exist."""
        if not self.inbox_dir.exists():
            print(f"❌ No learning documents found in {self.inbox_dir}/")
            print("\nRun 'extract learnings' to process raw content first.")
            return False

        return True

    def list_learning_files(self) -> List[Path]:
        """List all learning documents."""
        files = []

        if self.inbox_dir.exists():
            files.extend(self.inbox_dir.glob("*.md"))

        if self.processed_dir.exists():
            files.extend(self.processed_dir.rglob("*.md"))

        return sorted(files, key=lambda f: f.stat().st_mtime, reverse=True)

    def extract_metadata_from_learning(self, file_path: Path) -> Dict[str, Any]:
        """Extract metadata from learning document frontmatter."""
        metadata = {
            "title": None,
            "source": None,
            "topics": [],
            "processed_date": None,
            "tags": []
        }

        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()

            # Extract frontmatter
            if content.startswith('---'):
                parts = content.split('---', 2)
                if len(parts) >= 3:
                    frontmatter = parts[1]
                    for line in frontmatter.split('\n'):
                        if ':' in line:
                            key, value = line.split(':', 1)
                            key = key.strip()
                            value = value.strip()

                            if key == 'topics':
                                metadata['topics'] = [t.strip() for t in value.split(',')]
                            elif key in metadata:
                                metadata[key] = value

            # Extract tags from content
            tags = re.findall(r'#(\w+)', content)
            metadata['tags'] = list(set(tags))

        except Exception as e:
            print(f"Warning: Could not extract metadata from {file_path}: {e}")

        return metadata

    def count_learnings_in_file(self, file_path: Path) -> Dict[str, int]:
        """Count different types of content in learning file."""
        counts = {
            "learnings": 0,
            "quotes": 0,
            "actionable_insights": 0,
            "questions": 0,
            "concepts": 0
        }

        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()

            # Count learnings (lines starting with "- **Learning:**")
            counts["learnings"] = len(re.findall(r'^\s*-\s*\*\*Learning:\*\*', content, re.MULTILINE))

            # Count quotes (lines starting with ">")
            counts["quotes"] = len(re.findall(r'^>\s*["\']', content, re.MULTILINE))

            # Count actionable insights (numbered lists in "Actionable Insights" section)
            actionable_section = re.search(r'##\s*Actionable\s+Insights(.*?)(?=##|$)', content, re.DOTALL | re.IGNORECASE)
            if actionable_section:
                counts["actionable_insights"] = len(re.findall(r'^\d+\.', actionable_section.group(1), re.MULTILINE))

            # Count questions
            counts["questions"] = len(re.findall(r'^\s*[-*]\s*.*\?$', content, re.MULTILINE))

            # Count related concepts
            concepts_section = re.search(r'##\s*Related\s+Concepts(.*?)(?=##|$)', content, re.DOTALL | re.IGNORECASE)
            if concepts_section:
                counts["concepts"] = len(re.findall(r'^\s*[-*]', concepts_section.group(1), re.MULTILINE))

        except Exception as e:
            print(f"Warning: Could not count content in {file_path}: {e}")

        return counts

    def display_file_info(self, file_path: Path):
        """Display information about a learning file."""
        print(f"\n{'='*60}")
        print(f"File: {file_path.name}")
        print(f"{'='*60}")

        metadata = self.extract_metadata_from_learning(file_path)

        print(f"Title: {metadata.get('title', 'Unknown')}")
        print(f"Topics: {', '.join(metadata.get('topics', [])) or 'None'}")
        print(f"Tags: {', '.join(metadata.get('tags', [])) or 'None'}")
        print(f"Source: {metadata.get('source', 'Unknown')}")

        counts = self.count_learnings_in_file(file_path)

        print(f"\n📚 Flashcard Material:")
        print(f"  - {counts['learnings']} main learnings")
        print(f"  - {counts['quotes']} notable quotes")
        print(f"  - {counts['actionable_insights']} actionable insights")
        print(f"  - {counts['questions']} questions")
        print(f"  - {counts['concepts']} related concepts")

        total_potential = counts['learnings'] + counts['quotes'] + counts['actionable_insights']
        print(f"\n💡 Estimated flashcards: {total_potential}")

    def list_command(self):
        """List all learning documents."""
        files = self.list_learning_files()

        if not files:
            print("No learning documents found.")
            print("\nNext steps:")
            print("1. Run 'python scripts/inbox_router.py' to process inbox")
            print("2. Run 'extract learnings' to process raw content")
            return

        print(f"\n{'='*60}")
        print(f"Learning Documents ({len(files)} files)")
        print(f"{'='*60}\n")

        for i, file_path in enumerate(files, 1):
            metadata = self.extract_metadata_from_learning(file_path)
            counts = self.count_learnings_in_file(file_path)

            location = "inbox" if "inbox" in str(file_path) else "processed"
            title = metadata.get('title', 'No title')
            topics = ', '.join(metadata.get('topics', [])[:3])
            if len(metadata.get('topics', [])) > 3:
                topics += "..."

            total_content = counts['learnings'] + counts['quotes'] + counts['actionable_insights']

            print(f"{i}. {file_path.name}")
            print(f"   📖 {title}")
            print(f"   📂 {location} | 🏷️  {topics}")
            print(f"   💡 ~{total_content} potential flashcards")
            print()

    def file_command(self, filename: str):
        """Show details for specific file."""
        # Try to find the file
        file_path = None

        if Path(filename).exists():
            file_path = Path(filename)
        elif (self.inbox_dir / filename).exists():
            file_path = self.inbox_dir / filename
        else:
            # Search in processed dir
            for f in self.processed_dir.rglob(filename):
                file_path = f
                break

        if not file_path:
            print(f"❌ File not found: {filename}")
            return

        self.display_file_info(file_path)

        print(f"\n{'='*60}")
        print("Sample Content Preview:")
        print(f"{'='*60}")

        # Show first few learnings as examples
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()

            # Extract first 3 learnings
            learnings = re.findall(
                r'^\s*-\s*\*\*Learning:\*\*\s*(.+?)(?=^\s*-\s*\*\*Learning:\*\*|\n\n|$)',
                content,
                re.MULTILINE | re.DOTALL
            )

            if learnings:
                print("\nFirst few learnings:")
                for i, learning in enumerate(learnings[:3], 1):
                    preview = learning.strip().split('\n')[0][:100]
                    print(f"  {i}. {preview}...")

            # Extract first quote
            quotes = re.findall(r'^>\s*["\'](.+?)["\']', content, re.MULTILINE)
            if quotes:
                print(f"\nSample quote:")
                print(f'  > "{quotes[0][:100]}..."')

        except Exception as e:
            print(f"Could not preview content: {e}")

        print(f"\n{'='*60}")
        print("Next Steps:")
        print(f"{'='*60}")
        print("Use Copilot or Claude Code with:")
        print('  "flashcards" or "quiz me"')
        print("\nThe agent will:")
        print("1. Read this learning document")
        print("2. Generate Q&A pairs")
        print("3. Start an interactive quiz session")

    def topics_command(self):
        """Show all topics across learning documents."""
        files = self.list_learning_files()

        if not files:
            print("No learning documents found.")
            return

        topic_files = defaultdict(list)
        all_tags = defaultdict(int)

        for file_path in files:
            metadata = self.extract_metadata_from_learning(file_path)

            for topic in metadata.get('topics', []):
                topic_files[topic].append(file_path.name)

            for tag in metadata.get('tags', []):
                all_tags[tag] += 1

        print(f"\n{'='*60}")
        print(f"Topics Across {len(files)} Documents")
        print(f"{'='*60}\n")

        if topic_files:
            for topic in sorted(topic_files.keys()):
                files = topic_files[topic]
                print(f"📚 {topic} ({len(files)} documents)")
                for f in files[:3]:
                    print(f"   - {f}")
                if len(files) > 3:
                    print(f"   ... and {len(files)-3} more")
                print()
        else:
            print("No topics found in documents.")

        if all_tags:
            print(f"{'='*60}")
            print("Most Common Tags:")
            print(f"{'='*60}\n")
            for tag, count in sorted(all_tags.items(), key=lambda x: x[1], reverse=True)[:10]:
                print(f"  #{tag}: {count} documents")

    def stats_command(self):
        """Show statistics about learning documents."""
        files = self.list_learning_files()

        if not files:
            print("No learning documents found.")
            return

        total_learnings = 0
        total_quotes = 0
        total_actionable = 0
        total_questions = 0
        total_concepts = 0
        all_topics = set()
        all_tags = set()

        for file_path in files:
            metadata = self.extract_metadata_from_learning(file_path)
            counts = self.count_learnings_in_file(file_path)

            total_learnings += counts['learnings']
            total_quotes += counts['quotes']
            total_actionable += counts['actionable_insights']
            total_questions += counts['questions']
            total_concepts += counts['concepts']

            all_topics.update(metadata.get('topics', []))
            all_tags.update(metadata.get('tags', []))

        print(f"\n{'='*60}")
        print(f"Learning Knowledge Base Statistics")
        print(f"{'='*60}\n")

        print(f"📚 Documents: {len(files)}")
        print(f"🏷️  Topics: {len(all_topics)}")
        print(f"🔖 Tags: {len(all_tags)}")
        print()
        print(f"📝 Total Content:")
        print(f"  - {total_learnings} main learnings")
        print(f"  - {total_quotes} notable quotes")
        print(f"  - {total_actionable} actionable insights")
        print(f"  - {total_questions} questions for exploration")
        print(f"  - {total_concepts} related concepts")
        print()

        total_flashcard_potential = total_learnings + total_quotes + total_actionable
        print(f"💡 Estimated flashcard potential: {total_flashcard_potential}")
        print()

        # Location breakdown
        inbox_count = len([f for f in files if 'inbox' in str(f)])
        processed_count = len(files) - inbox_count

        print(f"📂 Document Locations:")
        print(f"  - Inbox (to review): {inbox_count}")
        print(f"  - Processed (organized): {processed_count}")


def main():
    parser = argparse.ArgumentParser(
        description="Flashcards helper (deterministic analysis)"
    )
    parser.add_argument(
        '--list',
        action='store_true',
        help='List all learning documents'
    )
    parser.add_argument(
        '--file',
        type=str,
        metavar='FILE',
        help='Show details for specific file'
    )
    parser.add_argument(
        '--topics',
        action='store_true',
        help='Show all topics'
    )
    parser.add_argument(
        '--stats',
        action='store_true',
        help='Show statistics'
    )

    args = parser.parse_args()

    helper = FlashcardsHelper()

    if not any([args.list, args.file, args.topics, args.stats]):
        # Default: show stats
        if not helper.check_system():
            sys.exit(1)
        helper.stats_command()
        print("\nUse --list to see all documents")
        return

    if not helper.check_system():
        sys.exit(1)

    if args.list:
        helper.list_command()
    elif args.file:
        helper.file_command(args.file)
    elif args.topics:
        helper.topics_command()
    elif args.stats:
        helper.stats_command()


if __name__ == "__main__":
    main()
