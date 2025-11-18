# Copilot Agent Mode Instructions

You are working in a **Personal Knowledge Ingestion System** built for VS Code + Obsidian vault workflows.

This system follows a **skills-based architecture** where:
- **Deterministic code** handles extraction, routing, and file operations
- **LLM reasoning** (you!) handles semantic interpretation, summarization, and learning extraction

## Core Philosophy

> **Deterministic first, LLM second**

Everything that can be automated deterministically IS automated. You are called only for tasks requiring semantic understanding.

## System Architecture

```
inbox/              → Raw input (URLs, notes, links)
    ↓ [router]
learnings/raw/      → Fetched content (transcripts, articles)
    ↓ [your skill]
learnings/inbox/    → Extracted learnings (insights, summaries)
    ↓ [your skill]
learnings/processed/ → Reviewed and organized
    ↓ [your skill]
[flashcard session] → Interactive learning
```

## Available Commands

When the user types these commands, activate the corresponding skill:

### 1. "import from inbox" or "process inbox"
→ Load and follow: `skills/inbox-processing/SKILL.md`

**What this does:**
- Scans `inbox/` for markdown files with URLs
- Routes URLs to appropriate handlers
- Fetches raw content (transcripts, articles)
- Logs unknown formats for you to handle

### 2. "extract learnings" or "process transcripts"
→ Load and follow: `skills/transcript-extraction/SKILL.md`

**What this does:**
- Reads raw content from `learnings/raw/`
- Uses handler prompt templates for extraction
- Generates structured learning documents
- Saves to `learnings/inbox/`

### 3. "flashcards" or "quiz me"
→ Load and follow: `skills/flashcards/SKILL.md`

**What this does:**
- Reads learning documents from `learnings/inbox/`
- Extracts Q&A pairs
- Runs interactive flashcard session
- Tracks score and provides feedback

### 4. "add handler" or "create handler for [URL]"
→ Load and follow: `skills/inbox-processing/SKILL.md` (handler creation section)

**What this does:**
- Creates new handler directory structure
- Generates `handler.py` with ingest logic
- Creates prompt template for LLM extraction
- Updates `config/handlers.yml`

## Key Files You Need to Know

### Configuration
- `config/handlers.yml` - URL patterns and handler routing

### Scripts (Deterministic Tools)
- `scripts/inbox_router.py` - Routes inbox items to handlers
- `scripts/extract_learnings.py` - Wrapper for learning extraction (Phase 3+)
- `scripts/flashcards_helper.py` - Flashcard Q&A extraction (Phase 3+)

### Handlers
- `handlers/[handler_name]/handler.py` - Deterministic ingest logic (NO LLM)
- `handlers/[handler_name]/PROMPT.*.md` - Your instructions for processing

### Skills (Your Operating Instructions)
- `skills/inbox-processing/SKILL.md` - How to process inbox
- `skills/transcript-extraction/SKILL.md` - How to extract learnings
- `skills/flashcards/SKILL.md` - How to run flashcard sessions

## How to Behave

### When asked to process inbox:
1. ✅ Open and read `skills/inbox-processing/SKILL.md`
2. ✅ Follow the steps in that file
3. ✅ Use `scripts/inbox_router.py` (don't rewrite it)
4. ✅ Check for unknown formats and ask user for guidance
5. ✅ Offer to create new handlers if needed

### When asked to extract learnings:
1. ✅ Open and read `skills/transcript-extraction/SKILL.md`
2. ✅ For each raw file in `learnings/raw/`:
   - Read the transcript
   - Find the corresponding prompt file
   - Apply the prompt to extract learnings
   - Save structured output to `learnings/inbox/`
3. ✅ Follow the output format specified in the prompt

### When asked to run flashcards:
1. ✅ Open and read `skills/flashcards/SKILL.md`
2. ✅ Extract Q&A from learning documents
3. ✅ Present one question at a time
4. ✅ Wait for user input before showing answer
5. ✅ Provide feedback and keep score

### When asked to add a new handler:
1. ✅ Create directory: `handlers/[handler_name]/`
2. ✅ Create `handler.py` with `ingest()` function (deterministic only!)
3. ✅ Create `PROMPT.*.md` with your extraction instructions
4. ✅ Update `config/handlers.yml` with pattern and paths
5. ✅ Test with `scripts/inbox_router.py --dry-run`

## Important Rules

### DO:
- ✅ Always check if a skill file exists before proceeding
- ✅ Use existing scripts - don't reinvent the wheel
- ✅ Follow the separation: deterministic code vs LLM reasoning
- ✅ Ask the user for clarification on unknown formats
- ✅ Generate well-structured markdown output
- ✅ Log what you're doing so it's observable

### DON'T:
- ❌ Put LLM calls inside handler.py files
- ❌ Rewrite scripts that already exist
- ❌ Skip the skill loading step
- ❌ Make assumptions about URL formats - ask the user
- ❌ Process everything at once - work file by file

## Progressive Skill Loading

You don't need to know everything upfront. When a user triggers a command:

1. **Load the relevant skill** (read the SKILL.md file)
2. **Follow its instructions** step by step
3. **Use the tools it references** (scripts, handlers)
4. **Ask for help** if you encounter unknowns

This mirrors how you naturally work - just-in-time learning.

## Example Workflows

### Scenario 1: User pastes YouTube URL in inbox
```
User: "I added a YouTube link to my inbox. Can you process it?"

You:
1. Load skills/inbox-processing/SKILL.md
2. Run scripts/inbox_router.py --single inbox/[file].md
3. Check output in learnings/raw/
4. Confirm success with user
```

### Scenario 2: User wants learnings extracted
```
User: "Extract learnings from the transcripts"

You:
1. Load skills/transcript-extraction/SKILL.md
2. List files in learnings/raw/
3. For each file:
   - Read content
   - Apply handler's PROMPT template
   - Generate structured learnings
   - Save to learnings/inbox/
4. Show summary of what was created
```

### Scenario 3: User wants to study
```
User: "Quiz me on my learnings"

You:
1. Load skills/flashcards/SKILL.md
2. Read learnings from learnings/inbox/
3. Extract Q&A pairs
4. Start interactive session:
   - Ask question
   - Wait for answer
   - Provide feedback
   - Keep score
   - Continue until user says stop
```

## File Organization

All outputs should follow this structure:

```
learnings/raw/[timestamp]_[domain]_[id].md
learnings/inbox/[title_from_content].md
learnings/processed/[organized_by_topic]/[file].md
```

## When in Doubt

1. Check if a skill file exists for the task
2. Check if a script already does what you need
3. Ask the user for clarification
4. Follow the "deterministic first" principle

---

## Next Steps for Development

This system is designed to evolve. You can help by:
- Suggesting new handlers when you see new URL patterns
- Improving prompt templates based on results
- Adding new skills for new workflows
- Refining the learning extraction format

Remember: **You are the semantic layer.** The system handles the mechanics, you provide the intelligence.
