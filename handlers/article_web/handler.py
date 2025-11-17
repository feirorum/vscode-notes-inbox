"""
Web Article Handler
Handles URLs from blogs, news sites, Medium, Substack, etc.

This is a deterministic handler - NO LLM code here.
"""

import re
import os
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse


def ingest(input_text: str, inbox_path: str) -> dict:
    """
    Deterministic ingest function for web articles.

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

    # Process the first URL
    url = urls[0]

    try:
        # Parse URL to extract metadata
        parsed = urlparse(url)
        domain = parsed.netloc.replace('www.', '')

        # Identify article platform
        platform = identify_platform(domain)

        # Extract article identifier
        article_id = extract_article_id(url, domain)

        # Generate output filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_domain = re.sub(r'[^\w\-]', '_', domain)
        safe_id = re.sub(r'[^\w\-]', '_', article_id)[:50]
        filename = f"{timestamp}_{safe_domain}_{safe_id}.md"

        # Ensure learnings/raw directory exists
        raw_dir = Path("learnings/raw")
        raw_dir.mkdir(parents=True, exist_ok=True)

        output_path = raw_dir / filename

        # Create raw content file with metadata
        content = generate_raw_content(url, domain, platform, article_id, inbox_path)

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)

        return {
            "status": "ok",
            "raw_output_path": str(output_path),
            "notes": f"Processed {platform} article from {domain}"
        }

    except Exception as e:
        return {
            "status": "error",
            "raw_output_path": None,
            "notes": f"Error processing URL: {str(e)}"
        }


def identify_platform(domain: str) -> str:
    """Identify the article platform."""
    if 'medium.com' in domain:
        return 'Medium'
    elif 'substack.com' in domain:
        return 'Substack'
    elif 'dev.to' in domain:
        return 'DevTo'
    elif 'arxiv.org' in domain:
        return 'ArXiv'
    elif 'github.com' in domain:
        return 'GitHub'
    elif any(news in domain for news in ['nytimes', 'guardian', 'washingtonpost', 'bbc']):
        return 'News'
    elif 'blog' in domain:
        return 'Blog'
    else:
        return 'Web Article'


def extract_article_id(url: str, domain: str) -> str:
    """Extract article identifier from URL."""

    # Medium: /username/article-slug-hash or /publication/article-slug-hash
    if 'medium.com' in domain:
        parts = url.split('/')
        for i, part in enumerate(parts):
            if part and part not in ['https:', 'medium.com', '@']:
                # Look for the slug (usually contains hyphens)
                if '-' in part:
                    return part.split('?')[0]

    # Substack: /p/article-slug
    elif 'substack.com' in domain:
        match = re.search(r'/p/([^/?]+)', url)
        if match:
            return match.group(1)

    # ArXiv: /abs/YYMM.NNNNN
    elif 'arxiv.org' in domain:
        match = re.search(r'/abs/(\d+\.\d+)', url)
        if match:
            return match.group(1)

    # GitHub: /user/repo/blob/branch/path
    elif 'github.com' in domain:
        parts = url.split('/')
        if len(parts) >= 5:
            return f"{parts[3]}_{parts[4]}"

    # Generic: use last path component
    parsed = urlparse(url)
    path_parts = [p for p in parsed.path.split('/') if p]
    if path_parts:
        return path_parts[-1].split('?')[0].split('#')[0]

    return 'article'


def generate_raw_content(url: str, domain: str, platform: str, article_id: str, inbox_path: str) -> str:
    """Generate raw content file with metadata and placeholder."""

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    content = f"""---
source_url: {url}
source_domain: {domain}
platform: {platform}
article_id: {article_id}
inbox_file: {inbox_path}
processed_at: {timestamp}
handler: article_web
status: raw
content_type: article
---

# Article from {platform}

**Source:** {url}

## Metadata
- Platform: {platform}
- Domain: {domain}
- Article ID: {article_id}
- Ingested: {timestamp}

## Article Content

[ARTICLE CONTENT PLACEHOLDER]

This is a raw content file. To get the actual article content:
1. Use a web scraping tool or API to fetch the article
2. Extract the main text content (remove ads, navigation, etc.)
3. Replace this placeholder with the article text
4. Run the learning extraction skill to process this into insights

Common tools for article extraction:
- newspaper3k (Python library)
- readability (Mozilla's parser)
- Diffbot Article API
- Manual copy-paste from browser

## Content Structure

Articles typically contain:
- Title and subtitle
- Author information
- Publication date
- Main body text
- Quotes and references
- Code samples (if technical)
- Images and captions
- Related links

## Processing Notes

For article content, focus on:
- Main arguments and thesis
- Supporting evidence
- Key takeaways
- Actionable insights
- Connections to other topics
- References worth exploring

---

To process this file:
1. Fetch the article content (see tools above)
2. Update this file with the actual text
3. Run: extract learnings from transcripts
4. Review generated learnings in learnings/inbox/
"""

    return content
