# VSCode Notes Inbox - Personal Knowledge Ingestion System

A modular, agent-friendly system for ingesting, processing, and learning from digital content (podcasts, videos, articles) inside VS Code + Obsidian vault workflows.

## 🎯 What This Is

This is a **laboratory for agentic coding** that demonstrates:
- Separation between deterministic code and LLM reasoning
- Progressive skill loading (inspired by Claude Code Skills)
- Personal knowledge automation
- VS Code + Copilot Agent Mode integration

**Core Philosophy:**
> Build a system where all deterministic parts are handled by code, and all semantic interpretation is handled by LLM prompts — stitched together through "skills."

## 🏗️ Architecture

```
inbox/              → Raw input (URLs, notes, links)
    ↓ [router + handlers]
learnings/raw/      → Fetched content (transcripts, articles)
    ↓ [LLM extraction via skills]
learnings/inbox/    → Structured learnings (insights, summaries)
    ↓ [user review + organization]
learnings/processed/ → Organized knowledge base
    ↓ [flashcard skill]
[Interactive learning] → Quiz sessions, spaced repetition
```

### Key Components

1. **Handlers** - Deterministic content ingestion (no LLM)
   - `handlers/[name]/handler.py` - Fetch and normalize content
   - `handlers/[name]/PROMPT.*.md` - LLM extraction templates

2. **Router** - Orchestrates inbox processing
   - `scripts/inbox_router.py` - Matches URLs to handlers
   - `config/handlers.yml` - URL patterns and routing rules

3. **Skills** - Agent operating instructions
   - `skills/inbox-processing/` - How to process inbox
   - `skills/transcript-extraction/` - How to extract learnings
   - `skills/flashcards/` - How to run quiz sessions

4. **Scripts** - Helper utilities
   - `scripts/extract_learnings.py` - Learning extraction helper
   - `scripts/flashcards_helper.py` - Flashcard analysis helper

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- VS Code with Copilot Agent Mode (or Claude Code)
- PyYAML (`pip install pyyaml`)

### Basic Workflow

1. **Add content to inbox**
   ```bash
   # Create a note in inbox/ with URLs
   echo "https://youtube.com/watch?v=example" > inbox/my-note.md
   ```

2. **Process inbox**
   ```bash
   # Preview what will happen
   python scripts/inbox_router.py --dry-run

   # Process the content
   python scripts/inbox_router.py --apply
   ```

3. **Extract learnings** (via Agent Mode)
   ```
   In VS Code Copilot chat:
   > extract learnings
   ```

4. **Study with flashcards** (via Agent Mode)
   ```
   In VS Code Copilot chat:
   > quiz me
   ```

## 📋 Detailed Workflows

### Workflow 1: Import from Inbox

```bash
# 1. Add URLs to inbox
cat > inbox/podcasts.md <<EOF
# Podcasts to Process
- https://youtube.com/watch?v=example1
- https://open.spotify.com/episode/example2
EOF

# 2. Run router
python scripts/inbox_router.py --dry-run  # Preview
python scripts/inbox_router.py --apply    # Execute

# 3. Check results
ls learnings/raw/
```

### Workflow 2: Extract Learnings

```bash
# 1. Check what's available
python scripts/extract_learnings.py --list

# 2. In VS Code Copilot:
> extract learnings

# Or for specific file:
> extract learnings from [filename]

# 3. Review output
ls learnings/inbox/
```

### Workflow 3: Flashcard Session

```bash
# 1. Check learning documents
python scripts/flashcards_helper.py --stats

# 2. In VS Code Copilot:
> flashcards

# Or:
> quiz me on [topic]
```

## 🔧 Adding New Handlers

When you encounter a URL type that isn't supported:

1. **Create handler directory**
   ```bash
   mkdir -p handlers/my_handler
   ```

2. **Create handler.py**
   ```python
   def ingest(input_text: str, inbox_path: str) -> dict:
       # Deterministic content fetching
       # Return: {"status": "ok", "raw_output_path": "...", "notes": "..."}
   ```

3. **Create prompt template**
   ```bash
   touch handlers/my_handler/PROMPT.content_to_learnings.md
   ```

4. **Update handlers.yml**
   ```yaml
   handlers:
     - name: my_handler
       pattern: "https?://example\\.com/.*"
       handler_path: "handlers/my_handler/handler.py"
       prompt_path: "handlers/my_handler/PROMPT.content_to_learnings.md"
   ```

5. **Test**
   ```bash
   python scripts/inbox_router.py --dry-run --single inbox/test.md
   ```

## 📖 Skills System

Skills are markdown files that teach agents how to perform complex tasks.

### Available Skills

1. **inbox-processing** (`skills/inbox-processing/SKILL.md`)
   - Scans inbox for URLs
   - Routes to handlers
   - Logs unknown formats
   - Helps create new handlers

2. **transcript-extraction** (`skills/transcript-extraction/SKILL.md`)
   - Reads raw content
   - Applies extraction prompts
   - Generates structured learnings
   - Saves to learnings/inbox/

3. **flashcards** (`skills/flashcards/SKILL.md`)
   - Reads learning documents
   - Generates Q&A pairs
   - Runs interactive quiz session
   - Tracks score and progress

### Using Skills with Copilot

In VS Code Copilot Agent Mode, say:
- "import from inbox" → Activates inbox-processing skill
- "extract learnings" → Activates transcript-extraction skill
- "flashcards" → Activates flashcards skill

The agent will read the skill file and follow its instructions.

## 📂 Directory Structure

```
vscode-notes-inbox/
├── inbox/                  # Raw input (your URLs and notes)
├── learnings/
│   ├── raw/               # Fetched content (transcripts, articles)
│   ├── inbox/             # Extracted learnings (to review)
│   └── processed/         # Organized knowledge base
├── handlers/              # Content type handlers
│   └── podcast_generic/
│       ├── handler.py     # Deterministic ingestion
│       └── PROMPT.*.md    # LLM extraction template
├── config/
│   └── handlers.yml       # URL routing configuration
├── scripts/
│   ├── inbox_router.py    # Main router
│   ├── extract_learnings.py
│   └── flashcards_helper.py
├── skills/                # Agent instructions
│   ├── inbox-processing/
│   ├── transcript-extraction/
│   └── flashcards/
├── .copilot/
│   └── instructions.md    # Copilot Agent Mode config
├── docs/                  # Documentation
├── planning/              # Design docs and specs
└── README.md
```

## 🎓 Learning Documents Format

Learning documents follow this structure:

```markdown
---
title: Document Title
source: https://...
topics: topic1, topic2, topic3
processed_date: 2024-01-15
---

# Title

## Summary
Brief 2-3 sentence summary

## Key Topics
- Topic 1
- Topic 2

## Main Learnings

### Theme 1
- **Learning:** Specific insight
  - Context: Why it matters

### Theme 2
- **Learning:** Another insight
  - Context: Application details

## Actionable Insights
1. Concrete action
2. Another action

## Notable Quotes
> "Memorable quote"

## Related Concepts
- Concept 1
- Concept 2

## Questions for Further Exploration
- Question 1?
- Question 2?

## Tags
#tag1 #tag2 #tag3
```

## 🔬 Design Principles

### 1. Deterministic First, LLM Second
Everything that can be automated IS automated. LLMs only handle semantic tasks.

### 2. Handlers are Atomic
Each handler is self-contained, testable, and replaceable.

### 3. Router Orchestrates
Central routing logic keeps the system extensible.

### 4. Skills Guide Agents
Skills enable progressive loading of complex behaviors.

### 5. Observable and Transparent
Every step generates artifacts for inspection and iteration.

### 6. Built as a Playground
Designed for experimentation, learning, and iteration.

## 🛠️ Troubleshooting

### No URLs found in inbox
- Check that files are `.md` format
- Ensure URLs start with `http://` or `https://`

### Handler not found
- Check `handler_path` in `config/handlers.yml`
- Ensure `handler.py` exists at that path

### Unknown format logged
- URL doesn't match any pattern
- Create new handler or update existing pattern

### Agent doesn't follow skill
- Ensure skill file exists and is readable
- Check `.copilot/instructions.md` is configured
- Try restarting agent or being more explicit

## 📚 Further Reading

- `planning/01_background.md` - Philosophy and design
- `planning/02_spec_plan.md` - Implementation phases
- `.copilot/instructions.md` - Agent configuration
- Individual skill files in `skills/*/SKILL.md`

## 🎯 Project Goals

**Primary:** Learn how to combine deterministic pipelines with agentic LLM orchestration inside VS Code.

**Secondary:** Build a real personal knowledge ingestion engine for podcasts, articles, notes, and more.

## 🤝 Contributing

This is a personal laboratory project, but feel free to:
- Fork and adapt for your needs
- Share your handler implementations
- Suggest improvements to the architecture
- Document your experiments

## 📝 License

MIT License - Use freely, adapt as needed.

---

**Remember:** This system is deliberately modular and transparent. Every component is designed to be understood, modified, and improved. Treat it as a learning tool, not a finished product.
