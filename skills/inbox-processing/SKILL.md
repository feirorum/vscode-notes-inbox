# Skill: Inbox Processing

## Purpose

This skill enables you to process items from the `inbox/` folder, routing them to appropriate handlers for content ingestion.

## When to Activate

Activate this skill when the user says:
- "import from inbox"
- "process inbox"
- "check my inbox"
- "ingest URLs"
- or similar commands

## What This Skill Does

1. Scans `inbox/` folder for markdown files containing URLs
2. Matches URLs against handler patterns in `config/handlers.yml`
3. Routes matched URLs to appropriate handlers for processing
4. Logs unknown formats for user review
5. Helps create new handlers when needed

## Step-by-Step Instructions

### Step 1: Understand the Current State

Before processing, examine:
- `config/handlers.yml` - Know what handlers are available
- `inbox/` - See what files need processing
- `learnings/raw/` - Check for existing processed content

```bash
# List inbox files
ls -la inbox/

# Check handlers config
cat config/handlers.yml
```

### Step 2: Run the Router in Dry-Run Mode

**Always start with dry-run to preview changes:**

```bash
python scripts/inbox_router.py --dry-run
```

This shows:
- Which URLs will be processed
- Which handlers will be used
- Which URLs are unknown formats
- No actual changes are made

### Step 3: Review Output

Check the dry-run output for:
- ✅ **Matched URLs** - These will be processed successfully
- ⚠️ **Unknown formats** - These need your attention

### Step 4: Handle Unknown Formats

If unknown formats are detected:

1. **Ask the user** about each unknown URL:
   ```
   "I found this URL: [URL]
   What type of content is this? (e.g., article, podcast, video, PDF)
   Should I create a new handler for it?"
   ```

2. **If creating a new handler**, jump to the "Creating New Handler" section below

3. **If modifying existing handler**, update the pattern in `config/handlers.yml`

### Step 5: Process the Inbox

Once you're ready to process:

```bash
python scripts/inbox_router.py --apply
```

Or process a single file:

```bash
python scripts/inbox_router.py --apply --single inbox/file.md
```

### Step 6: Verify Results

After processing:
- Check `learnings/raw/` for new files
- Review any error messages
- Check `inbox/unknown_formats.log` if created

### Step 7: Report to User

Provide a clear summary:
```
✅ Processed X URLs successfully
⚠️ Y unknown formats detected
❌ Z errors occurred

Next steps:
- Review raw content in learnings/raw/
- Run "extract learnings" to process transcripts
```

## Creating a New Handler

When you need to create a new handler for an unknown URL format:

### Step 1: Gather Information

Ask the user:
1. What type of content is this? (article, podcast, video, etc.)
2. What URL patterns should this match?
3. Is there an API or tool to fetch content? (or manual process?)

### Step 2: Create Handler Directory

```bash
mkdir -p handlers/[handler_name]/
```

Example: `handlers/article_medium/` or `handlers/podcast_spotify/`

### Step 3: Create handler.py

Create `handlers/[handler_name]/handler.py` with this template:

```python
"""
[Handler Name] - Description
Handles URLs from [platform/source]
"""

import re
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse


def ingest(input_text: str, inbox_path: str) -> dict:
    """
    Deterministic ingest for [content type].

    NO LLM code here - just extraction and fetching.
    """

    # Extract URL
    url_pattern = r'https?://[^\s<>"{}|\\^`\[\]]+'
    urls = re.findall(url_pattern, input_text)

    if not urls:
        return {
            "status": "error",
            "raw_output_path": None,
            "notes": "No URLs found"
        }

    url = urls[0]

    try:
        # TODO: Add platform-specific extraction logic
        # - Parse URL for identifiers
        # - Fetch content (transcript, article text, etc.)
        # - Save to learnings/raw/

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{timestamp}_[platform]_[id].md"
        output_path = Path("learnings/raw") / filename

        # Create content with metadata
        content = f"""---
source_url: {url}
processed_at: {timestamp}
handler: [handler_name]
---

# [Title]

[Content goes here]
"""

        output_path.parent.mkdir(parents=True, exist_ok=True)
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)

        return {
            "status": "ok",
            "raw_output_path": str(output_path),
            "notes": f"Processed [platform] content"
        }

    except Exception as e:
        return {
            "status": "error",
            "raw_output_path": None,
            "notes": f"Error: {str(e)}"
        }
```

### Step 4: Create Prompt Template

Create `handlers/[handler_name]/PROMPT.[purpose].md`:

Example: `PROMPT.article_to_learnings.md`

This file contains instructions for the LLM (you!) on how to process the raw content into learnings.

See `handlers/podcast_generic/PROMPT.transcript_to_learnings.md` for an example.

### Step 5: Update handlers.yml

Add the new handler to `config/handlers.yml`:

```yaml
handlers:
  # ... existing handlers ...

  - name: [handler_name]
    pattern: "[regex pattern for URLs]"
    handler_path: "handlers/[handler_name]/handler.py"
    prompt_path: "handlers/[handler_name]/PROMPT.[purpose].md"
    description: "[What this handler does]"
```

**Pattern examples:**
- YouTube: `"https?://(www\\.)?(youtube\\.com/watch|youtu\\.be)"`
- Medium: `"https?://(www\\.)?medium\\.com"`
- Spotify: `"https?://open\\.spotify\\.com/(episode|show)"`

### Step 6: Test the Handler

```bash
python scripts/inbox_router.py --dry-run --single inbox/test_file.md
```

Then:
```bash
python scripts/inbox_router.py --apply --single inbox/test_file.md
```

### Step 7: Verify Output

Check that:
- Raw file created in `learnings/raw/`
- Contains proper metadata
- Content is properly formatted
- No errors in processing

## Important Principles

### ✅ DO:
- Always dry-run first
- Ask user about unknown formats
- Keep handler.py deterministic (no LLM calls)
- Use descriptive handler names
- Test new handlers before applying to all files
- Report clear status to user

### ❌ DON'T:
- Process without user confirmation
- Put LLM calls in handler.py
- Guess URL patterns - ask the user
- Skip error handling
- Modify inbox files directly (read-only)

## Common Issues

### Issue: "Handler file not found"
- Check that handler_path in handlers.yml is correct
- Verify handler.py exists in the specified location

### Issue: "No URLs found"
- Check that inbox file contains valid URLs
- URLs should start with http:// or https://

### Issue: "Unknown format"
- URL doesn't match any handler pattern
- Need to create new handler or update existing pattern

### Issue: Import errors in handler
- Check Python syntax in handler.py
- Ensure all required imports are present

## File Locations Reference

- **Config**: `config/handlers.yml`
- **Router**: `scripts/inbox_router.py`
- **Inbox**: `inbox/*.md`
- **Raw output**: `learnings/raw/`
- **Unknown log**: `inbox/unknown_formats.log`
- **Handlers**: `handlers/*/handler.py`
- **Prompts**: `handlers/*/PROMPT.*.md`

## Success Criteria

You've successfully completed inbox processing when:
1. All known URL formats are processed
2. Raw content files are created in `learnings/raw/`
3. Unknown formats are logged and discussed with user
4. New handlers are created as needed
5. User receives clear summary of results

## Next Step

After inbox processing, suggest:
```
"Your content has been ingested into learnings/raw/.
Ready to extract learnings? Say 'extract learnings' to process transcripts."
```
