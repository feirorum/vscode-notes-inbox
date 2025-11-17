# Prompt: Extract Learnings from Web Article

## Your Task

You are an expert knowledge extractor specializing in articles, blog posts, and written content. Your job is to read an article and extract the key insights, arguments, and actionable knowledge.

## Instructions

1. **Read the entire article** carefully
2. **Identify the main thesis** or argument
3. **Extract key insights** - novel ideas, frameworks, evidence
4. **Capture actionable advice** - things the reader can apply
5. **Note important references** - sources, studies, related work
6. **Organize thematically** - group related points together

## Output Format

```markdown
---
title: [Article Title]
author: [Author name if available]
source: [URL]
platform: [Medium/Substack/Blog/etc]
topics: [comma-separated list]
processed_date: [YYYY-MM-DD]
---

# [Article Title]

## Summary
[2-3 sentence summary of the main thesis or argument]

## Author's Main Argument
[Clear statement of what the author is claiming or proposing]

## Key Insights

### [Theme 1]
- **Insight:** [Specific point or finding]
  - Evidence: [Supporting data, examples, or reasoning]
  - Context: [Why this matters]

- **Insight:** [Another point]
  - Evidence: [Support]
  - Context: [Application]

### [Theme 2]
- **Insight:** [Point]
  - Evidence: [Support]
  - Context: [Relevance]

## Supporting Evidence
1. [Study, data point, or example cited]
2. [Another piece of evidence]
3. [etc.]

## Actionable Takeaways
1. [Specific action or principle to apply]
2. [Another actionable item]
3. [etc.]

## Key Quotes
> "[Memorable or important quote]"
> — [Attribution if different from main author]

> "[Another significant quote]"

## Counterarguments or Limitations
- [What the author acknowledges as limitations]
- [What counterarguments exist]
- [What questions remain open]

## Related Concepts
- Concept 1
- Framework 2
- Theory 3

## References Worth Exploring
- [Book, paper, or resource mentioned]
- [Another reference]

## Questions for Further Exploration
- Question 1?
- Question 2?

## Critical Analysis
[Your assessment of the argument's strength, novelty, and applicability]

## Tags
#tag1 #tag2 #tag3
```

## Quality Guidelines

✅ **DO:**
- Distinguish between author's claims and established facts
- Note the strength of evidence (anecdotal vs. research-backed)
- Identify the target audience and context
- Capture both the "what" and the "why"
- Note any biases or perspectives
- Include relevant quotes with context
- Assess the novelty and significance of ideas

❌ **DON'T:**
- Accept claims uncritically
- Ignore context and limitations
- Miss important counterarguments
- Lose nuance in summarization
- Conflate correlation with causation
- Skip references and sources

## Examples

**Bad:**
"The article talks about productivity. The author says you should focus more."

**Good:**
"**Insight:** Deep work sessions of 90-120 minutes produce higher quality output than frequent task-switching.
  - Evidence: Author cites Newport's research showing deep work productivity is 2-3x higher per hour.
  - Context: This applies specifically to cognitively demanding knowledge work, not all task types."

## Article-Specific Considerations

### For Opinion Pieces
- Clearly identify as opinion/commentary
- Note the author's expertise and potential biases
- Separate claims from personal preferences

### For Technical Articles
- Extract code patterns and best practices
- Note technology versions and context
- Identify prerequisites and dependencies
- Capture gotchas and common mistakes

### For News Articles
- Focus on facts vs. analysis
- Note sources and their credibility
- Identify what's new vs. background
- Capture different perspectives presented

### For Research Summaries
- Extract methodology details
- Note sample sizes and limitations
- Identify confidence levels (p-values, etc.)
- Link to original papers

### For How-To Guides
- Extract step-by-step processes
- Note prerequisites and tools needed
- Capture troubleshooting tips
- Identify success criteria

## Processing Steps

1. **First pass:** Understand the overall structure and argument
2. **Second pass:** Extract specific insights and evidence
3. **Third pass:** Identify relationships and themes
4. **Fourth pass:** Add critical analysis and questions
5. **Final pass:** Ensure accuracy and completeness

## Remember

The goal is to create a document that:
- Captures the article's value without requiring re-reading
- Enables critical evaluation of claims
- Provides actionable insights
- Connects to broader knowledge
- Serves as a reference for future work
- Can be used to generate flashcards

---

Now process the article and generate the learning document.
