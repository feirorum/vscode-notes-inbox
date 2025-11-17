# vscode-notes-inbox

Below are your two Markdown documents.

File 1: High-level background and philosophy behind the system

File 2: A concrete implementation specification with phases, written for an “agent coder” (Copilot Agent Mode, Claude Code, Cursor, etc.)


You can copy them into your repo as:

docs/
  01_background.md
  02_spec_plan.md


---

📄 File 1 — 01_background.md

Background, Main Ideas, and Conceptual Thinking

🎯 Purpose and Vision

This project is an exploration of agentic coding, LLM-assisted workflows, and personal knowledge automation inside a VS Code + Obsidian vault environment, using GitHub Copilot’s Agent Mode as the execution engine.

The core idea is:

> Build a personal information ingestion system where all deterministic parts are handled by code, and all semantic interpretation is handled by LLM prompts — stitched together through “skills.”



The system should be:

Local

Transparent

Extensible

Agent-friendly

Easy to experiment with (new handlers, new formats, new prompts)


It is deliberately built as a laboratory for:

Separation of hard-coded logic vs LLM reasoning

Progressive loading of skills (inspired by Claude’s Agent Skills model)

Observing how far VS Code’s Copilot Agent Mode can go without external APIs

Iterating toward personal AI workflows



---

🧠 Core Principles

1. Deterministic first, LLM second

Everything that can be done deterministically must be done deterministically:

Routing of URLs

Regex detection of file types

Fetching of transcripts/pages/audio

Normalization of content

File movement and state tracking


Then hand off to LLM only for:

Topic extraction

Summaries, insights, learnings

Flashcard generation

Semantic classification


This mirrors the Claude Skills design philosophy:

> Use code for extraction. Use LLM for interpretation.




---

2. Handlers are the atomic unit of ingest

A handler is a module that describes how to ingest one type of input.

Handlers consist of:

handler.py → deterministic ingest (no LLM)

PROMPT.*.md → prompts for LLM post-processing


A handler may include:

URL patterns (in handlers.yml)

Test harness

Sample outputs


This makes handlers:

Replaceable

Testable

Easy to add via Agent Mode (“teach me a new handler”)



---

3. A router orchestrates ingestion

The router:

Scans inbox/

Runs regex patterns against each line/file

Calls the right handler

Writes normalized raw output (e.g. transcripts)

Logs unknown formats for the agent to fix


Unknown formats become opportunities for:

User guidance

Agent to build a new handler

System evolution



---

4. Skills guide the agent

This system adopts the Claude Code Skills model:

Each “skill” is a Markdown file that explains to Copilot (or other agents):

What the skill does

How to behave

What files to open

What commands to run

How to save results

What steps to follow


Skills live under:

skills/
  inbox-processing/
  transcript-extraction/
  flashcards/

Copilot Agent Mode can:

Read SKILL.md

Perform multi-file edits

Run commands

Iterate until successful


This simulates progressive loading:

High-level behaviour is in .copilot/instructions.md

Detailed behaviour is inside specific skill folders

Skills are only “activated” when user triggers them (e.g. “import from inbox”)



---

5. Everything is observable and transparent

Every step generates artifacts:

Raw transcripts

Summaries

Learnings

Flashcards

Logs of unknown formats

Handler test outputs

Skill reasoning traces (via chat)


This makes the system easy to iterate on.


---

6. Designed as a playground

The system is intentionally:

Modular

Easy to refactor

Easy to extend

Built for exploration


Primary goal:

> Learn how to combine deterministic pipelines with agentic LLM orchestration inside VS Code.



Secondary benefit:

> You get a real personal knowledge ingestion engine for podcasts, articles, notes, and more.




---

📄 File 2 — 02_spec_plan.md

System Specification and Implementation Plan (Phased)

This spec is “agent coder ready.” Give it to Copilot Agent Mode to implement.


---

System Specification: Inbox → Handlers → Learnings → Flashcards

This specification describes how to implement the system in phases.
Each phase builds on a clean deterministic foundation, and later phases add LLM behavior and agentic orchestration.

The repo structure:

vault-root/
  inbox/
  learnings/
    inbox/
    processed/
  handlers/
  config/
  skills/
  scripts/
  .copilot/
  README.md


---

🔵 Phase 1 — Minimal Deterministic Skeleton

Goal:

Create the full folder layout, the router, handler interface, and a minimal working “generic podcast handler.”

Steps:

1. Create folder structure

inbox/
learnings/inbox/
learnings/processed/
handlers/podcast_generic/
config/
scripts/
skills/
.copilot/
docs/


---

2. Create config/handlers.yml

Format:

# List of handlers in priority order
handlers:
  - name: podcast_generic
    pattern: "https?://(www\\.)?podcasts\\.example\\.com/.*"
    handler_path: "handlers/podcast_generic/handler.py"
    prompt_path: "handlers/podcast_generic/PROMPT.transcript_to_learnings.md"


---

3. Create handler interface

handlers/podcast_generic/handler.py:

Must contain a function:


def ingest(input_text: str, inbox_path: str) -> dict:
    """
    Deterministic ingest:
    - Identify URL(s)
    - Fetch transcript or page
    - Write output to `learnings/raw/...`
    - Return dict with:
        {
          "status": "ok" | "error",
          "raw_output_path": "learnings/raw/...",
          "notes": "optional"
        }
    """

No LLM code in this file.


---

4. Create router

scripts/inbox_router.py:

Parse each .md file in inbox/

For each line:

Match regex from handlers.yml

Import handler dynamically

Call ingest()


Unknown formats: log to terminal and write to inbox/unknown_formats.log


Router modes:

--dry-run

--apply

--single FILE

--debug



---

5. Add default placeholders

handlers/podcast_generic/PROMPT.transcript_to_learnings.md:

A template prompt for LLM extraction (filled later).


---

6. Add .copilot/instructions.md

This file instructs Copilot Agent Mode to:

Open skill files when user types specific commands

Follow step sequences

Use router

Add new handlers

Edit handlers.yml

Implement missing parts when needed



---

🟣 Phase 2 — Skills System (Agent-Oriented Architecture)

Create a skills system inspired by Claude Code Skills.

1. Skill: inbox-processing

skills/inbox-processing/SKILL.md contains:

What “import from inbox” means

Steps Copilot should follow:

1. Open router


2. Open handlers.yml


3. Validate patterns


4. Run router in terminal


5. Interpret unknown formats and ask user


6. Scaffold new handler directories if needed





---

2. Skill: transcript-extraction

skills/transcript-extraction/SKILL.md describes:

Inputs: files in learnings/raw/

Outputs: cleaned markdown files in learnings/inbox/

How to use the handler's prompt file

What structure learnings must follow



---

3. Skill: flashcards

skills/flashcards/SKILL.md contains the full interactive-game prompt:

Read all files in learnings/inbox/

Extract Q/A pairs

Present 1 question at a time

Wait for user input

Correct mistakes

Track score

Stop on user command



---

🟢 Phase 3 — LLM-Wrapped Workflows

1. Transcript processing

Add script: scripts/extract_learnings.py

This script is not strictly necessary (Copilot can do the job in chat), but acts as a deterministic wrapper:

Reads transcripts

Reads prompt file

Saves output

Basic safety checks


Copilot Agent Mode should know how to call it.


---

2. Flashcard generator (deterministic wrapper)

scripts/flashcards_helper.py extracts Q/A pairs from learnings so Copilot can run the session more consistently.


---

🟠 Phase 4 — Full Agent Flow

When user types in chat:

Command:

import from inbox

Agent Mode must:

1. Load skills/inbox-processing/SKILL.md


2. Inspect inbox


3. Match handlers


4. Run router


5. Detect unknown formats


6. Ask user for guidance


7. Generate new handler (folder, handler.py, prompt.md)


8. Update handlers.yml


9. Re-run router




---

Command:

extract learnings from transcripts

Agent Mode:

1. Load transcript-extraction skill


2. For each raw transcript:

Read transcript

Read associated prompt file

Summarize into learnings/inbox/*.md





---

Command:

flashcards from learnings inbox

Agent Mode:

1. Load flashcard Skill


2. Read learnings


3. Generate Q&A


4. Start interactive loop




---

🟤 Phase 5 — Optional Experimental Features

Add later as extra phases:

1. Embedded prompts inside handlers


2. Auto-generation of insights graphs (mermaid etc.)


3. File-based memory (“what have I learned this month?”)


4. Auto-categorization into PARA folders


5. Semantic linking (related learnings, backlinks)


6. Podcast audio ingestion + local Whisper transcription


7. Article summarization using local HTML parsing




---

📌 Deliverables for Agent Coders

An “agent coder” must deliver:

Deterministic ingest pipeline

Configurable handler registry

Full skill system

Router logic

Transcript extraction

Flashcards

Agent Mode integration

Example handlers

Documentation



---

If you'd like, I can now:

✅ generate all folders and files (with stub code)
✅ generate three initial skills
✅ generate one fully working handler
✅ produce a starter .copilot/instructions.md

Just say: “Generate the starter repo.”
