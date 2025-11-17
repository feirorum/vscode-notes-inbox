"""
Generic Podcast/Video Handler
Handles URLs from YouTube, Spotify, Apple Podcasts, etc.

This is a deterministic handler - NO LLM code here.
It extracts URLs, fetches content, and saves raw output.
"""

import re
import os
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse, parse_qs


def ingest(input_text: str, inbox_path: str) -> dict:
    """
    Deterministic ingest function for podcast/video URLs.

    Args:
        input_text: The text containing URL(s) to process
        inbox_path: Path to the inbox file being processed

    Returns:
        dict with keys:
            - status: "ok" | "error"
            - raw_output_path: path to saved raw content
            - notes: optional notes about the processing
    """

    # Extract URLs from input text
    url_pattern = r'https?://[^\s<>"{}|\\^`\[\]]+'
    urls = re.findall(url_pattern, input_text)

    if not urls:
        return {
            "status": "error",
            "raw_output_path": None,
            "notes": "No URLs found in input text"
        }

    # Process the first URL (can be extended to handle multiple)
    url = urls[0]

    try:
        # Parse URL to extract metadata
        parsed = urlparse(url)
        domain = parsed.netloc.replace('www.', '')

        # Extract video/episode ID based on platform
        video_id = extract_id_from_url(url, domain)

        # Generate output filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_id = re.sub(r'[^\w\-]', '_', video_id)
        filename = f"{timestamp}_{domain}_{safe_id}.md"

        # Ensure learnings/raw directory exists
        raw_dir = Path("learnings/raw")
        raw_dir.mkdir(parents=True, exist_ok=True)

        output_path = raw_dir / filename

        # Create raw content file with metadata
        # In a real implementation, this would fetch actual transcripts
        # For now, we create a structured placeholder
        content = generate_raw_content(url, domain, video_id, inbox_path)

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)

        return {
            "status": "ok",
            "raw_output_path": str(output_path),
            "notes": f"Processed {domain} URL, saved to {filename}"
        }

    except Exception as e:
        return {
            "status": "error",
            "raw_output_path": None,
            "notes": f"Error processing URL: {str(e)}"
        }


def extract_id_from_url(url: str, domain: str) -> str:
    """Extract video/episode ID from URL based on platform."""

    if 'youtube.com' in domain or 'youtu.be' in domain:
        # YouTube URLs
        if 'youtu.be/' in url:
            return url.split('youtu.be/')[-1].split('?')[0]
        elif 'watch?v=' in url:
            parsed = urlparse(url)
            params = parse_qs(parsed.query)
            return params.get('v', ['unknown'])[0]

    elif 'spotify.com' in domain:
        # Spotify URLs: /episode/ID or /show/ID
        parts = url.split('/')
        if 'episode' in parts or 'show' in parts:
            idx = parts.index('episode') if 'episode' in parts else parts.index('show')
            if idx + 1 < len(parts):
                return parts[idx + 1].split('?')[0]

    elif 'apple.com' in domain:
        # Apple Podcasts URLs
        parts = url.split('/')
        if 'id' in url:
            match = re.search(r'id(\d+)', url)
            if match:
                return match.group(1)

    # Fallback: use last part of path
    path = urlparse(url).path
    return path.split('/')[-1] or 'unknown'


def generate_raw_content(url: str, domain: str, video_id: str, inbox_path: str) -> str:
    """Generate raw content file with metadata and placeholder for transcript."""

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    content = f"""---
source_url: {url}
source_domain: {domain}
video_id: {video_id}
inbox_file: {inbox_path}
processed_at: {timestamp}
handler: podcast_generic
status: raw
---

# Raw Content from {domain}

**Source:** {url}

## Metadata
- Domain: {domain}
- ID: {video_id}
- Ingested: {timestamp}

## Transcript

[TRANSCRIPT PLACEHOLDER]

This is a raw content file. To get the actual transcript:
1. Use a transcript extraction service (e.g., YouTube API, yt-dlp, Whisper)
2. Replace this placeholder with the actual transcript
3. Run the learning extraction skill to process this into insights

## Notes

- This file was created by the deterministic handler
- LLM processing should happen in the next phase (transcript → learnings)
- Check the handler prompt file for LLM extraction instructions

---

To process this file:
1. Obtain transcript (manual or automated)
2. Run: extract learnings from transcripts
3. Review generated learnings in learnings/inbox/
"""

    return content
