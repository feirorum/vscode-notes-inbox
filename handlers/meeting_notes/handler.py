"""
Meeting Notes Handler
Handles structured meeting notes and extracts key decisions, action items, and insights.

This is a deterministic handler - NO LLM code here.
"""

import re
from datetime import datetime
from pathlib import Path


def ingest(input_text: str, inbox_path: str) -> dict:
    """
    Deterministic ingest function for meeting notes.

    Args:
        input_text: The meeting notes content
        inbox_path: Path to the inbox file being processed

    Returns:
        dict with keys:
            - status: "ok" | "error"
            - raw_output_path: path to saved raw content
            - notes: optional notes about the processing
    """

    try:
        # Extract metadata from meeting notes
        metadata = extract_meeting_metadata(input_text)

        # Generate output filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        meeting_date = metadata.get('date', 'undated')
        safe_date = re.sub(r'[^\w\-]', '_', str(meeting_date))
        title = metadata.get('title', 'meeting')
        safe_title = re.sub(r'[^\w\-]', '_', title.lower())[:30]
        filename = f"{timestamp}_meeting_{safe_date}_{safe_title}.md"

        # Ensure learnings/raw directory exists
        raw_dir = Path("learnings/raw")
        raw_dir.mkdir(parents=True, exist_ok=True)

        output_path = raw_dir / filename

        # Create structured meeting note file
        content = generate_structured_meeting_notes(input_text, metadata, inbox_path)

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)

        return {
            "status": "ok",
            "raw_output_path": str(output_path),
            "notes": f"Processed meeting notes from {meeting_date}"
        }

    except Exception as e:
        return {
            "status": "error",
            "raw_output_path": None,
            "notes": f"Error processing meeting notes: {str(e)}"
        }


def extract_meeting_metadata(text: str) -> dict:
    """Extract metadata from meeting notes."""
    metadata = {
        'title': None,
        'date': None,
        'time': None,
        'attendees': [],
        'location': None,
        'duration': None
    }

    # Extract title (first heading)
    title_match = re.search(r'^#\s+(.+)$', text, re.MULTILINE)
    if title_match:
        metadata['title'] = title_match.group(1)

    # Extract date
    date_patterns = [
        r'\*\*Date:\*\*\s*(.+)',
        r'Date:\s*(.+)',
        r'(\d{4}-\d{2}-\d{2})',
        r'(\d{1,2}/\d{1,2}/\d{4})'
    ]
    for pattern in date_patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            metadata['date'] = match.group(1).strip()
            break

    # Extract time
    time_match = re.search(r'\*\*Time:\*\*\s*(.+)', text, re.IGNORECASE)
    if time_match:
        metadata['time'] = time_match.group(1).strip()

    # Extract attendees
    attendees_match = re.search(r'\*\*Attendees:\*\*\s*(.+)', text, re.IGNORECASE)
    if attendees_match:
        attendees_str = attendees_match.group(1).strip()
        metadata['attendees'] = [a.strip() for a in attendees_str.split(',')]

    # Extract location
    location_match = re.search(r'\*\*Location:\*\*\s*(.+)', text, re.IGNORECASE)
    if location_match:
        metadata['location'] = location_match.group(1).strip()

    # Extract duration
    duration_match = re.search(r'\*\*Duration:\*\*\s*(.+)', text, re.IGNORECASE)
    if duration_match:
        metadata['duration'] = duration_match.group(1).strip()

    return metadata


def generate_structured_meeting_notes(original_text: str, metadata: dict, inbox_path: str) -> str:
    """Generate structured meeting notes with metadata."""

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    meeting_title = metadata.get('title', 'Meeting Notes')

    content = f"""---
source_file: {inbox_path}
meeting_title: {meeting_title}
meeting_date: {metadata.get('date', 'Unknown')}
meeting_time: {metadata.get('time', 'Unknown')}
attendees: {', '.join(metadata.get('attendees', []))}
location: {metadata.get('location', 'Unknown')}
processed_at: {timestamp}
handler: meeting_notes
status: raw
content_type: meeting
---

# {meeting_title}

## Meeting Metadata
- **Date:** {metadata.get('date', 'Unknown')}
- **Time:** {metadata.get('time', 'Unknown')}
- **Duration:** {metadata.get('duration', 'Unknown')}
- **Location:** {metadata.get('location', 'Unknown')}
- **Attendees:** {', '.join(metadata.get('attendees', ['Unknown']))}

---

## Original Meeting Notes

{original_text}

---

## Processing Instructions

This meeting note is ready for LLM extraction. The handler for meeting notes should extract:

1. **Key Decisions** - What was decided and by whom
2. **Action Items** - Tasks assigned with owners and deadlines
3. **Discussion Points** - Main topics covered
4. **Open Questions** - Unresolved issues
5. **Insights** - Notable ideas or realizations
6. **Follow-ups** - Next steps and future meetings

To process this file:
1. Run: extract learnings from transcripts
2. The LLM will apply the meeting notes prompt
3. Review generated learnings in learnings/inbox/
"""

    return content
