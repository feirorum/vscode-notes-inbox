# Background, Main Ideas, and Conceptual Thinking

## 🎯 Purpose and Vision

This project is an exploration of agentic coding, LLM-assisted workflows, and personal knowledge automation inside a VS Code + Obsidian vault environment, using GitHub Copilot's Agent Mode as the execution engine.

The core idea is:

> Build a personal information ingestion system where all deterministic parts are handled by code, and all semantic interpretation is handled by LLM prompts — stitched together through "skills."

The system should be:
- **Local**
- **Transparent**
- **Extensible**
- **Agent-friendly**
- **Easy to experiment with** (new handlers, new formats, new prompts)

It is deliberately built as a laboratory for:
- Separation of hard-coded logic vs LLM reasoning
- Progressive loading of skills (inspired by Claude's Agent Skills model)
- Observing how far VS Code's Copilot Agent Mode can go without external APIs
- Iterating toward personal AI workflows

---

## 🧠 Core Principles

### 1. Deterministic first, LLM second

Everything that can be done deterministically **must** be done deterministically:
- Routing of URLs
- Regex detection of file types
- Fetching of transcripts/pages/audio
- Normalization of content
- File movement and state tracking

Then hand off to LLM only for:
- Topic extraction
- Summaries, insights, learnings
- Flashcard generation
- Semantic classification

This mirrors the Claude Skills design philosophy:

> Use code for extraction. Use LLM for interpretation.

---

### 2. Handlers are the atomic unit of ingest

A handler is a module that describes how to ingest one type of input.

Handlers consist of:
- `handler.py` → deterministic ingest (no LLM)
- `PROMPT.*.md` → prompts for LLM post-processing

A handler may include:
- URL patterns (in `handlers.yml`)
- Test harness
- Sample outputs

This makes handlers:
- Replaceable
- Testable
- Easy to add via Agent Mode ("teach me a new handler")

---

### 3. A router orchestrates ingestion

The router:
- Scans `inbox/`
- Runs regex patterns against each line/file
- Calls the right handler
- Writes normalized raw output (e.g. transcripts)
- Logs unknown formats for the agent to fix

Unknown formats become opportunities for:
- User guidance
- Agent to build a new handler
- System evolution

---

### 4. Skills guide the agent

This system adopts the Claude Code Skills model:

Each "skill" is a Markdown file that explains to Copilot (or other agents):
- What the skill does
- How to behave
- What files to open
- What commands to run
- How to save results
- What steps to follow

Skills live under:
```
skills/
  inbox-processing/
  transcript-extraction/
  flashcards/
```

Copilot Agent Mode can:
- Read `SKILL.md`
- Perform multi-file edits
- Run commands
- Iterate until successful

This simulates progressive loading:
- High-level behaviour is in `.copilot/instructions.md`
- Detailed behaviour is inside specific skill folders
- Skills are only "activated" when user triggers them (e.g. "import from inbox")

---

### 5. Everything is observable and transparent

Every step generates artifacts:
- Raw transcripts
- Summaries
- Learnings
- Flashcards
- Logs of unknown formats
- Handler test outputs
- Skill reasoning traces (via chat)

This makes the system easy to iterate on.

---

### 6. Designed as a playground

The system is intentionally:
- Modular
- Easy to refactor
- Easy to extend
- Built for exploration

Primary goal:

> Learn how to combine deterministic pipelines with agentic LLM orchestration inside VS Code.

Secondary benefit:

> You get a real personal knowledge ingestion engine for podcasts, articles, notes, and more.
