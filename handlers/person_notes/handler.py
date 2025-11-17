"""
Person Notes Handler
Handles notes about people, contacts, professional relationships.

This is a deterministic handler - NO LLM code here.
"""

import re
from datetime import datetime
from pathlib import Path


def ingest(input_text: str, inbox_path: str) -> dict:
    """
    Deterministic ingest function for person notes.

    Args:
        input_text: The person notes content
        inbox_path: Path to the inbox file being processed

    Returns:
        dict with keys:
            - status: "ok" | "error"
            - raw_output_path: path to saved raw content
            - notes: optional notes about the processing
    """

    try:
        # Extract person metadata
        people = extract_people_from_notes(input_text)

        if not people:
            return {
                "status": "error",
                "raw_output_path": None,
                "notes": "No person information found in notes"
            }

        # Process each person (or create one file for all)
        # For simplicity, we'll create one file with all people
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{timestamp}_people_notes.md"

        # Ensure learnings/raw directory exists
        raw_dir = Path("learnings/raw")
        raw_dir.mkdir(parents=True, exist_ok=True)

        output_path = raw_dir / filename

        # Create structured person notes file
        content = generate_structured_person_notes(input_text, people, inbox_path)

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)

        return {
            "status": "ok",
            "raw_output_path": str(output_path),
            "notes": f"Processed notes for {len(people)} person/people"
        }

    except Exception as e:
        return {
            "status": "error",
            "raw_output_path": None,
            "notes": f"Error processing person notes: {str(e)}"
        }


def extract_people_from_notes(text: str) -> list:
    """Extract person information from notes."""
    people = []

    # Look for person entries (typically marked with ## or ### headings with names)
    # Patterns: "## John Smith", "### Alice Chen - VP of Engineering"
    person_pattern = r'^##\s+([A-Z][a-z]+\s+[A-Z][a-z]+.*?)$'
    matches = re.finditer(person_pattern, text, re.MULTILINE)

    for match in matches:
        person_name = match.group(1).strip()

        # Extract role/title if present (after dash or hyphen)
        role = None
        if ' - ' in person_name or ' – ' in person_name:
            parts = re.split(r'\s+[-–]\s+', person_name, 1)
            person_name = parts[0].strip()
            role = parts[1].strip() if len(parts) > 1 else None

        people.append({
            'name': person_name,
            'role': role,
            'position': match.start()
        })

    return people


def generate_structured_person_notes(original_text: str, people: list, inbox_path: str) -> str:
    """Generate structured person notes with metadata."""

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    person_count = len(people)
    person_names = [p['name'] for p in people]

    content = f"""---
source_file: {inbox_path}
processed_at: {timestamp}
handler: person_notes
status: raw
content_type: people
person_count: {person_count}
people: {', '.join(person_names)}
---

# People Notes

## Overview
This file contains notes about {person_count} person/people:
{chr(10).join(f'- {name}' for name in person_names)}

Processed: {timestamp}

---

## Original Notes

{original_text}

---

## Processing Instructions

This person notes file is ready for LLM extraction. The handler should extract:

1. **Contact Information** - Emails, LinkedIn, social profiles
2. **Professional Background** - Current role, company, expertise
3. **Relationship Context** - How you know them, interactions
4. **Key Insights** - Important things to remember
5. **Follow-up Actions** - TODOs or next steps
6. **Topics of Interest** - What they care about
7. **Collaboration Opportunities** - Potential ways to work together

The goal is to transform raw notes into a structured contact profile that helps you:
- Remember important details about people
- Track relationship history
- Identify opportunities for collaboration
- Maintain meaningful professional relationships

To process this file:
1. Run: extract learnings from transcripts
2. The LLM will apply the person notes prompt
3. Review generated learnings in learnings/inbox/
"""

    return content
