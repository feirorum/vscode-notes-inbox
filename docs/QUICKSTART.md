# Quick Start Guide

Get up and running with the VSCode Notes Inbox system in 5 minutes.

## Installation

1. **Clone or initialize the repository**
   ```bash
   git clone <your-repo> vscode-notes-inbox
   cd vscode-notes-inbox
   ```

2. **Install dependencies**
   ```bash
   pip install pyyaml
   ```

3. **Verify structure**
   ```bash
   ls -la
   # Should see: inbox/, learnings/, handlers/, config/, scripts/, skills/
   ```

## Your First Workflow

### Step 1: Add Content to Inbox

Create a note with some URLs to process:

```bash
cat > inbox/my-first-note.md <<'EOF'
# Content to Learn From

## Videos
- https://www.youtube.com/watch?v=dQw4w9WgXcQ

## Podcasts
- https://open.spotify.com/episode/abc123

## Notes
Some thoughts about this content...
EOF
```

### Step 2: Process the Inbox

Preview what will happen:
```bash
python scripts/inbox_router.py --dry-run
```

You should see:
- Which URLs were found
- Which handlers matched
- What output files would be created

Process for real:
```bash
python scripts/inbox_router.py --apply
```

Check the results:
```bash
ls -la learnings/raw/
```

### Step 3: Extract Learnings (Agent Mode)

**Note:** This step requires actual transcript content. The basic handler creates placeholders.

In VS Code with Copilot Agent Mode:
```
> extract learnings
```

Or with Claude Code:
```
extract learnings from transcripts
```

The agent will:
1. Read the skill file (`skills/transcript-extraction/SKILL.md`)
2. Read raw content from `learnings/raw/`
3. Apply the extraction prompt
4. Generate structured learnings
5. Save to `learnings/inbox/`

### Step 4: Study with Flashcards

Once you have learning documents:

```
> flashcards
```

or

```
> quiz me
```

The agent will:
1. Read learning documents
2. Generate Q&A pairs
3. Ask questions one at a time
4. Provide feedback
5. Track your score

## Common Commands

### Router Commands

```bash
# Preview changes
python scripts/inbox_router.py --dry-run

# Process all inbox files
python scripts/inbox_router.py --apply

# Process single file
python scripts/inbox_router.py --apply --single inbox/myfile.md

# Debug mode
python scripts/inbox_router.py --debug --dry-run
```

### Learning Extraction Helper

```bash
# List raw files
python scripts/extract_learnings.py --list

# Analyze specific file
python scripts/extract_learnings.py --file filename.md

# Show processing plan
python scripts/extract_learnings.py --all

# Check system status
python scripts/extract_learnings.py --check
```

### Flashcards Helper

```bash
# Show statistics
python scripts/flashcards_helper.py --stats

# List learning documents
python scripts/flashcards_helper.py --list

# Analyze specific file
python scripts/flashcards_helper.py --file filename.md

# Show all topics
python scripts/flashcards_helper.py --topics
```

## Agent Commands (in VS Code/Chat)

| Command | What It Does |
|---------|--------------|
| `import from inbox` | Process URLs in inbox folder |
| `extract learnings` | Convert raw content to structured learnings |
| `flashcards` or `quiz me` | Start interactive study session |
| `add handler for [URL]` | Create new handler for URL type |

## Typical Daily Workflow

1. **Morning: Add content**
   - Paste URLs into `inbox/daily.md`
   - Add quick notes about what you want to learn

2. **Process:**
   ```bash
   python scripts/inbox_router.py --apply
   ```

3. **Extract (via agent):**
   ```
   > extract learnings
   ```

4. **Review:**
   - Read generated learnings in `learnings/inbox/`
   - Edit/enhance as needed
   - Move to `learnings/processed/[topic]/` when satisfied

5. **Study:**
   ```
   > quiz me
   ```

## Understanding the Flow

```
┌─────────────────┐
│  1. ADD URLS    │
│  inbox/*.md     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  2. ROUTE       │
│  router.py      │
│  + handlers     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  3. RAW OUTPUT  │
│  learnings/raw/ │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  4. EXTRACT     │
│  (agent+skill)  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  5. LEARNINGS   │
│  learnings/     │
│  inbox/         │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  6. STUDY       │
│  (flashcards)   │
└─────────────────┘
```

## Example Output Formats

### Raw Content (learnings/raw/)
```markdown
---
source_url: https://youtube.com/watch?v=abc
handler: podcast_generic
processed_at: 2024-01-15 10:30:00
---

# Video Title

## Transcript

[Actual or placeholder transcript content]
```

### Learning Document (learnings/inbox/)
```markdown
---
title: Deep Work Principles
topics: productivity, focus
processed_date: 2024-01-15
---

# Deep Work Principles

## Summary
Deep work is the ability to focus without distraction...

## Main Learnings
...
```

## Next Steps

Once you're comfortable with the basics:

1. **Add more handlers** for different content types
   - Articles from Medium, Substack
   - PDFs
   - Audio files (with Whisper transcription)

2. **Customize extraction prompts**
   - Edit `handlers/*/PROMPT.*.md` to change how learnings are extracted

3. **Organize processed learnings**
   - Create folders in `learnings/processed/` by topic
   - Build your personal knowledge base

4. **Extend the skills**
   - Add new skills for additional workflows
   - Customize `.copilot/instructions.md`

5. **Automate further**
   - Add cron jobs for daily inbox processing
   - Build web scrapers for specific sites
   - Integrate with read-it-later services

## Troubleshooting

### "No URLs found"
- Ensure URLs start with `http://` or `https://`
- Check that file is saved as `.md`

### "Unknown format"
- URL doesn't match any handler pattern
- Check `config/handlers.yml` patterns
- Create new handler for this URL type

### "Handler file not found"
- Check paths in `config/handlers.yml`
- Ensure `handler.py` exists in specified location

### Agent doesn't activate skill
- Be explicit: "use the inbox-processing skill"
- Check `.copilot/instructions.md` is present
- Restart VS Code/agent if needed

## Getting Help

1. **Read the docs**
   - `docs/README.md` - Full documentation
   - `planning/` - Design philosophy and specs
   - Skill files - Detailed workflows

2. **Check examples**
   - Look at `handlers/podcast_generic/` as reference
   - Read through skill files for patterns

3. **Debug mode**
   ```bash
   python scripts/inbox_router.py --debug --dry-run
   ```

## Tips for Success

- **Start small:** Process one URL at a time initially
- **Use dry-run:** Always preview before applying changes
- **Read the skills:** They contain detailed instructions for agents
- **Iterate:** The system is designed to be improved over time
- **Observe:** Check outputs at each stage to understand the flow

---

Ready to dive deeper? Read the full documentation in `docs/README.md`
