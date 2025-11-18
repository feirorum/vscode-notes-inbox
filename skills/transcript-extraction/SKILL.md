# Skill: Transcript Extraction (Raw → Learnings)

## Purpose

This skill enables you to process raw content (transcripts, articles) from `learnings/raw/` and extract structured learnings, insights, and knowledge into `learnings/inbox/`.

## When to Activate

Activate this skill when the user says:
- "extract learnings"
- "process transcripts"
- "analyze the raw content"
- "generate learnings"
- or similar commands

## What This Skill Does

1. Reads raw content files from `learnings/raw/`
2. Identifies the handler that created each file
3. Loads the appropriate prompt template
4. Applies your LLM reasoning to extract learnings
5. Creates structured learning documents in `learnings/inbox/`

## Step-by-Step Instructions

### Step 1: Survey Raw Content

First, see what needs processing:

```bash
ls -la learnings/raw/
```

Identify:
- How many files need processing
- What types of content (check metadata in files)
- Which handlers created them

### Step 2: Read a Raw File

For each file in `learnings/raw/`, read it completely:

```bash
cat learnings/raw/[filename].md
```

Check the frontmatter for:
- `source_url` - Original URL
- `handler` - Which handler processed it
- `processed_at` - When it was ingested

### Step 3: Find the Prompt Template

Based on the handler name, find the prompt file:

```
handlers/[handler_name]/PROMPT.*.md
```

Example:
- Handler: `podcast_generic`
- Prompt: `handlers/podcast_generic/PROMPT.transcript_to_learnings.md`

### Step 4: Read the Prompt Template

Open and read the prompt file completely. It contains:
- Instructions on what to extract
- Output format specifications
- Quality guidelines
- Examples

This is **your operating manual** for this specific content type.

### Step 5: Apply the Prompt

Now use your LLM capabilities to:
1. Read the raw content (transcript/article)
2. Follow the prompt instructions
3. Extract the learnings, insights, quotes
4. Structure them according to the template
5. Generate a well-formatted markdown document

### Step 6: Create Learning Document

Save your output to `learnings/inbox/` with a descriptive filename:

**Naming convention:**
```
learnings/inbox/[descriptive-title].md
```

Examples:
- `learnings/inbox/deep-work-principles-cal-newport.md`
- `learnings/inbox/startup-funding-strategies-ycombinator.md`
- `learnings/inbox/typescript-best-practices-2024.md`

**Use kebab-case** (lowercase with hyphens)

### Step 7: Verify Output Quality

Check that your generated learning document includes:
- ✅ Proper frontmatter (title, source, topics, date)
- ✅ Clear summary (2-3 sentences)
- ✅ Organized main learnings (grouped by theme)
- ✅ Actionable insights
- ✅ Notable quotes (if applicable)
- ✅ Related concepts
- ✅ Questions for further exploration
- ✅ Relevant tags

### Step 8: Process All Files

Repeat steps 2-7 for each file in `learnings/raw/`

### Step 9: Report Results

Provide a summary:
```
✅ Processed X files from learnings/raw/
📝 Created X learning documents in learnings/inbox/

Learning topics covered:
- [Topic 1]
- [Topic 2]
- [Topic 3]

Next steps:
- Review learnings in learnings/inbox/
- Move reviewed learnings to learnings/processed/
- Run "flashcards" to study the material
```

## Output Format Example

Here's what a good learning document looks like:

```markdown
---
title: Deep Work - Building Focus in a Distracted World
source: https://youtube.com/watch?v=example
topics: productivity, focus, deep work, attention management
processed_date: 2024-01-15
---

# Deep Work - Building Focus in a Distracted World

## Summary
Deep work is the ability to focus without distraction on cognitively demanding tasks.
This skill is increasingly rare and valuable in the modern economy. Building this
capability requires deliberate practice and environmental design.

## Key Topics
- Deep work vs shallow work
- Attention training techniques
- Environmental optimization
- Scheduling strategies

## Main Learnings

### The Nature of Deep Work
- **Learning:** Deep work produces high-value output in less time than shallow work
  - Context: The ability to work deeply is like a superpower in our distracted economy

- **Learning:** Deep work is a skill that requires training, not just willpower
  - Context: Most people can only sustain 1-4 hours of deep work per day initially

### Building the Skill
- **Learning:** Start with time-boxed deep work sessions (30-60 minutes)
  - Context: Gradually increase duration as your focus capacity grows

- **Learning:** Eliminate distractions during deep work blocks (no phone, email, etc.)
  - Context: Every context switch depletes attention residue

### Environmental Design
- **Learning:** Create rituals around deep work sessions
  - Context: Consistency and routines reduce decision fatigue

## Actionable Insights
1. Block calendar time for deep work before shallow commitments fill the day
2. Turn off all notifications during focus sessions
3. Track deep work hours daily to build the habit
4. Design workspace to minimize distraction triggers

## Notable Quotes
> "The ability to perform deep work is becoming increasingly rare at exactly the same time it is becoming increasingly valuable."

> "Clarity about what matters provides clarity about what does not."

## Related Concepts
- Flow state (Csikszentmihalyi)
- Attention residue
- Deliberate practice
- Essentialism
- Time blocking

## Questions for Further Exploration
- How do different types of work require different levels of focus?
- What are effective recovery strategies between deep work sessions?
- How can teams build cultures that protect deep work time?

## Tags
#productivity #focus #deepwork #attention #knowledge-work #performance
```

## Using the Prompt Templates

### For Podcast/Video Transcripts

Use: `handlers/podcast_generic/PROMPT.transcript_to_learnings.md`

Focus on:
- Main ideas and frameworks discussed
- Actionable advice given
- Memorable examples or stories
- Key quotes from speakers

### For Articles (if handler exists)

Focus on:
- Core argument or thesis
- Supporting evidence
- Practical applications
- Connections to other ideas

### For Technical Content

Focus on:
- Key concepts and definitions
- Best practices
- Common pitfalls
- Implementation patterns

## Quality Guidelines

### ✅ Good Learning Extraction:
- Specific and actionable
- Includes context ("why this matters")
- Grouped logically by theme
- Quotes are verbatim
- Tags are relevant and searchable
- Questions inspire deeper thinking

### ❌ Poor Learning Extraction:
- Just summarizes without insight
- Loses important nuance
- Random organization
- Generic statements
- No actionable takeaways
- Missing context

## Example Comparisons

**Bad:**
```
- The speaker discussed productivity techniques
- Time management is important
- Focus helps you work better
```

**Good:**
```
- **Learning:** The Pomodoro Technique (25min work, 5min break) creates artificial urgency that prevents distraction
  - Context: The technique works by making you race against the timer, eliminating the temptation to check your phone

- **Learning:** Deep work blocks should be scheduled when your energy is highest, typically morning
  - Context: Cognitive capacity depletes throughout the day, so protect peak hours for demanding work
```

## Important Principles

### ✅ DO:
- Read the entire raw content carefully
- Follow the prompt template exactly
- Extract specific, actionable learnings
- Include relevant context
- Use direct quotes when powerful
- Organize logically by theme
- Add thoughtful tags
- Create descriptive filenames

### ❌ DON'T:
- Skim the content
- Ignore the prompt template
- Create generic summaries
- Lose important nuance
- Paraphrase quotes
- Create random structures
- Use vague tags
- Use cryptic filenames

## Handling Different Content Types

### If Raw Content is Complete:
Process it fully according to the prompt

### If Raw Content is a Placeholder:
1. Inform the user: "This file needs actual content"
2. Ask: "Would you like to manually add the transcript/content?"
3. Skip or wait for user to update

### If Content Quality is Poor:
- Extract what you can
- Note limitations in the summary
- Suggest getting better source material

## File Organization

```
learnings/
├── raw/                          # Input (from handlers)
│   ├── 20240115_youtube_xyz.md
│   └── 20240115_spotify_abc.md
│
├── inbox/                        # Output (your extractions)
│   ├── deep-work-principles.md
│   └── startup-funding-guide.md
│
└── processed/                    # Later (after user review)
    └── productivity/
        └── deep-work-principles.md
```

## Success Criteria

You've successfully completed learning extraction when:
1. All raw files are processed
2. Learning documents follow the prompt format
3. Content is specific and actionable
4. Output is well-organized and tagged
5. User receives clear summary

## Next Step

After learning extraction, suggest:
```
"Your learnings are ready in learnings/inbox/.
Ready to study? Say 'flashcards' to start a quiz session on this material."
```

## Advanced: Custom Extraction

If the user wants different extraction for specific content:
1. Ask what they want to focus on
2. Create a custom prompt on the fly
3. Apply it to the content
4. Save with a descriptive filename

Remember: **You are the semantic intelligence layer.** The raw content is just text until you extract the knowledge from it.
