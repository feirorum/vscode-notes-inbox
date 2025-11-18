# Prompt: Extract Learnings from Podcast/Video Transcript

## Your Task

You are an expert knowledge extractor. Your job is to read a podcast or video transcript and extract the key learnings, insights, and actionable knowledge from it.

## Instructions

1. **Read the entire transcript** carefully
2. **Identify the main topics** discussed
3. **Extract key learnings** - concrete facts, insights, frameworks, or mental models
4. **Capture actionable advice** - things the listener can apply
5. **Note interesting quotes** - memorable or insightful statements
6. **Organize by theme** - group related learnings together

## Output Format

Your output should be a well-structured markdown file with the following sections:

```markdown
---
title: [Title of the podcast/video]
source: [URL]
topics: [comma-separated list of main topics]
processed_date: [YYYY-MM-DD]
---

# [Title]

## Summary
[2-3 sentence summary of the main thesis or purpose]

## Key Topics
- Topic 1
- Topic 2
- Topic 3

## Main Learnings

### [Theme 1]
- **Learning:** [Specific insight or fact]
  - Context: [Why it matters or how to apply it]

- **Learning:** [Another insight]
  - Context: [Additional details]

### [Theme 2]
- **Learning:** [Specific insight]
  - Context: [Details]

## Actionable Insights
1. [Specific action or application]
2. [Another actionable item]
3. [etc.]

## Notable Quotes
> "[Memorable quote 1]"

> "[Memorable quote 2]"

## Related Concepts
- Concept/Framework 1
- Concept/Framework 2

## Questions for Further Exploration
- Question 1?
- Question 2?

## Tags
#tag1 #tag2 #tag3
```

## Quality Guidelines

✅ **DO:**
- Focus on insights, not just facts
- Make learnings specific and actionable
- Preserve important context
- Group related ideas logically
- Use clear, concise language
- Include relevant quotes verbatim

❌ **DON'T:**
- Just summarize what was said
- Include too much low-level detail
- Lose important nuance
- Create generic learnings
- Skip the "why this matters" context

## Examples of Good vs Bad Learnings

**Bad:** "The speaker talked about productivity"
**Good:** "Deep work requires deliberate practice of sustained attention. Build this skill by starting with 30-minute blocks and gradually increasing duration."

**Bad:** "Use the Pomodoro technique"
**Good:** "The Pomodoro technique (25min work, 5min break) works because it creates artificial urgency and prevents decision fatigue about when to rest."

## Processing Steps

1. First pass: Identify the structure and main themes
2. Second pass: Extract specific learnings and quotes
3. Third pass: Organize and connect related ideas
4. Final pass: Add actionable insights and questions

## Remember

The goal is to create a document that:
- Can be reviewed quickly to recall key insights
- Provides actionable knowledge
- Connects to broader concepts
- Inspires further exploration
- Serves as flashcard material later

---

Now process the transcript and generate the learning document.
