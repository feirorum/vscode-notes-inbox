"""
Transcription Handler
Handles raw transcription files (interviews, recordings, verbal notes).

This is a deterministic handler - NO LLM code here.
"""

import re
from datetime import datetime
from pathlib import Path


def ingest(input_text: str, inbox_path: str) -> dict:
    """
    Deterministic ingest function for transcription content.

    Args:
        input_text: The transcription content
        inbox_path: Path to the inbox file being processed

    Returns:
        dict with keys:
            - status: "ok" | "error"
            - raw_output_path: path to saved raw content
            - notes: optional notes about the processing
    """

    try:
        # Extract transcription metadata
        metadata = extract_transcription_metadata(input_text)

        # Generate output filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        trans_type = metadata.get('type', 'transcription')
        trans_date = metadata.get('date', 'undated')
        safe_date = re.sub(r'[^\w\-]', '_', str(trans_date))
        title = metadata.get('title', 'transcript')
        safe_title = re.sub(r'[^\w\-]', '_', title.lower())[:30]
        filename = f"{timestamp}_{trans_type}_{safe_date}_{safe_title}.md"

        # Ensure learnings/raw directory exists
        raw_dir = Path("learnings/raw")
        raw_dir.mkdir(parents=True, exist_ok=True)

        output_path = raw_dir / filename

        # Create structured transcription file
        content = generate_structured_transcription(input_text, metadata, inbox_path)

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)

        return {
            "status": "ok",
            "raw_output_path": str(output_path),
            "notes": f"Processed {trans_type} transcription from {trans_date}"
        }

    except Exception as e:
        return {
            "status": "error",
            "raw_output_path": None,
            "notes": f"Error processing transcription: {str(e)}"
        }


def extract_transcription_metadata(text: str) -> dict:
    """Extract metadata from transcription."""
    metadata = {
        'title': None,
        'date': None,
        'duration': None,
        'type': 'transcription',
        'participants': []
    }

    # Extract title (first heading)
    title_match = re.search(r'^#\s+(.+)$', text, re.MULTILINE)
    if title_match:
        metadata['title'] = title_match.group(1)

    # Detect transcription type from title or content
    text_lower = text.lower()
    if 'interview' in text_lower:
        metadata['type'] = 'interview'
    elif 'meeting' in text_lower:
        metadata['type'] = 'meeting'
    elif 'call' in text_lower:
        metadata['type'] = 'call'
    elif 'lecture' in text_lower or 'presentation' in text_lower:
        metadata['type'] = 'lecture'
    elif 'conversation' in text_lower:
        metadata['type'] = 'conversation'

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

    # Extract duration
    duration_match = re.search(r'\*\*Duration:\*\*\s*(.+)', text, re.IGNORECASE)
    if duration_match:
        metadata['duration'] = duration_match.group(1).strip()

    # Extract participants from speaker labels (e.g., "**Speaker:**" or "John:")
    speaker_pattern = r'^\*\*([A-Z][a-z]+(?:\s+[A-Z][a-z]+)?):\*\*'
    speakers = set(re.findall(speaker_pattern, text, re.MULTILINE))
    metadata['participants'] = list(speakers)

    return metadata


def generate_structured_transcription(original_text: str, metadata: dict, inbox_path: str) -> str:
    """Generate structured transcription with metadata."""

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    trans_title = metadata.get('title', 'Transcription')
    trans_type = metadata.get('type', 'transcription')
    participants = metadata.get('participants', [])

    content = f"""---
source_file: {inbox_path}
transcription_title: {trans_title}
transcription_type: {trans_type}
transcription_date: {metadata.get('date', 'Unknown')}
duration: {metadata.get('duration', 'Unknown')}
participants: {', '.join(participants) if participants else 'Unknown'}
processed_at: {timestamp}
handler: transcription
status: raw
content_type: transcription
---

# {trans_title}

## Transcription Metadata
- **Type:** {trans_type.capitalize()}
- **Date:** {metadata.get('date', 'Unknown')}
- **Duration:** {metadata.get('duration', 'Unknown')}
- **Participants:** {', '.join(participants) if participants else 'Unknown'}
- **Processed:** {timestamp}

---

## Full Transcription

{original_text}

---

## Processing Instructions

This transcription is ready for LLM extraction. The handler should extract:

### For Interviews
- Key questions asked
- Main responses and insights
- Themes that emerged
- Quotable moments
- Follow-up questions needed

### For Meetings/Calls
- Decisions made
- Action items
- Discussion points
- Consensus and disagreements
- Next steps

### For Lectures/Presentations
- Main thesis or argument
- Supporting points and evidence
- Examples and analogies
- Practical applications
- Q&A insights

### For General Conversations
- Main topics discussed
- Insights gained
- Ideas generated
- Follow-up opportunities

To process this file:
1. Run: extract learnings from transcripts
2. The LLM will apply the transcription prompt
3. Review generated learnings in learnings/inbox/
"""

    return content
