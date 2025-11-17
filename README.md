# VSCode Notes Inbox

> A personal knowledge ingestion system where deterministic code handles extraction, and LLM reasoning handles interpretation — stitched together through skills.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## 🎯 What Is This?

An **agentic coding laboratory** for personal knowledge automation inside VS Code. This system demonstrates:

- **Separation of concerns**: Deterministic pipelines vs LLM reasoning
- **Skills-based architecture**: Progressive loading inspired by Claude Code Skills
- **Agent-friendly design**: Built for Copilot Agent Mode and Claude Code
- **Observable workflows**: Every step generates inspectable artifacts

## 🚀 Quick Start

```bash
# 1. Install dependencies
pip install pyyaml

# 2. Add content to inbox
echo "https://youtube.com/watch?v=example" > inbox/my-note.md

# 3. Process inbox
python scripts/inbox_router.py --apply

# 4. Extract learnings (in VS Code with Copilot/Claude)
> extract learnings

# 5. Study with flashcards
> quiz me
```

**Full guide:** [docs/QUICKSTART.md](docs/QUICKSTART.md)

## 📋 How It Works

```
inbox/          → Add URLs and notes
    ↓ [router + handlers]
learnings/raw/  → Fetched transcripts/articles
    ↓ [LLM extraction via skills]
learnings/inbox/ → Structured insights
    ↓ [interactive learning]
🎓 Flashcard sessions
```

### Key Components

| Component | Purpose |
|-----------|---------|
| **Handlers** | Deterministic content fetching (no LLM) |
| **Router** | Orchestrates URL matching and routing |
| **Skills** | Agent operating instructions (markdown) |
| **Scripts** | Helper utilities for common tasks |

## 📚 Documentation

- **[Full Documentation](docs/README.md)** - Complete system overview
- **[Quick Start Guide](docs/QUICKSTART.md)** - Get up and running in 5 minutes
- **[Background & Philosophy](planning/01_background.md)** - Design principles
- **[Implementation Spec](planning/02_spec_plan.md)** - Phased development plan

## 🎓 Example Workflow

```bash
# Morning: Add content
cat > inbox/daily.md <<EOF
https://youtube.com/watch?v=abc123
https://open.spotify.com/episode/xyz789
EOF

# Process
python scripts/inbox_router.py --apply

# Extract (via agent in VS Code)
> extract learnings

# Study
> quiz me
```

## 🏗️ Architecture

**Deterministic Layer** (Python):
- `scripts/inbox_router.py` - Routes URLs to handlers
- `handlers/*/handler.py` - Fetches and normalizes content
- Helper scripts for file management

**Semantic Layer** (LLM via Skills):
- `skills/inbox-processing/` - How to process inbox
- `skills/transcript-extraction/` - How to extract learnings
- `skills/flashcards/` - How to run quiz sessions

**Configuration**:
- `config/handlers.yml` - URL patterns and routing
- `.copilot/instructions.md` - Agent instructions

## 🔧 Adding New Content Types

```bash
# 1. Create handler
mkdir handlers/my_handler

# 2. Implement handler.py (deterministic only)
cat > handlers/my_handler/handler.py <<EOF
def ingest(input_text: str, inbox_path: str) -> dict:
    # Fetch content, return path
    return {"status": "ok", "raw_output_path": "..."}
EOF

# 3. Create LLM extraction prompt
touch handlers/my_handler/PROMPT.content_to_learnings.md

# 4. Register in config
# Edit config/handlers.yml

# 5. Test
python scripts/inbox_router.py --dry-run
```

## 🎨 Design Principles

1. **Deterministic first, LLM second** - Automate everything that can be automated
2. **Handlers are atomic** - Self-contained, testable, replaceable
3. **Router orchestrates** - Central routing keeps system extensible
4. **Skills guide agents** - Progressive loading of complex behaviors
5. **Observable and transparent** - Every step generates artifacts
6. **Built as a playground** - Designed for experimentation

## 📂 Project Structure

```
vscode-notes-inbox/
├── inbox/                  # Raw input (your URLs)
├── learnings/
│   ├── raw/               # Fetched content
│   ├── inbox/             # Extracted learnings (to review)
│   └── processed/         # Organized knowledge base
├── handlers/              # Content type handlers
│   └── podcast_generic/   # Example handler
├── config/
│   └── handlers.yml       # URL routing config
├── scripts/               # CLI utilities
├── skills/                # Agent instructions
│   ├── inbox-processing/
│   ├── transcript-extraction/
│   └── flashcards/
├── .copilot/
│   └── instructions.md    # Copilot Agent Mode config
├── docs/                  # Documentation
└── planning/              # Design specs
```

## 🛠️ Requirements

- Python 3.8+
- PyYAML
- VS Code with Copilot Agent Mode or Claude Code (for LLM features)

## 🤝 Contributing

This is a personal laboratory project. Feel free to:
- Fork and adapt for your needs
- Share handler implementations
- Suggest architectural improvements
- Document your experiments

## 📝 License

MIT License - Use freely, adapt as needed.

## 🎯 Goals

**Primary:** Learn how to combine deterministic pipelines with agentic LLM orchestration.

**Secondary:** Build a real personal knowledge ingestion engine.

---

**Remember:** This is a laboratory for learning. Every component is designed to be understood, modified, and improved. Treat it as a learning tool, not a finished product.

For detailed documentation, see [docs/README.md](docs/README.md)
