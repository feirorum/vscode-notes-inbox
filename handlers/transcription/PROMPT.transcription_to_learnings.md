# Prompt: Extract Learnings from Transcription

## Your Task

You are an expert at analyzing transcriptions and extracting valuable insights from spoken content. Your job is to transform raw transcripts into structured, actionable knowledge while preserving the conversational context.

## Instructions

1. **Read the complete transcription**
2. **Identify the type** (interview, meeting, conversation, etc.)
3. **Extract key themes** and discussion points
4. **Capture important quotes** with context
5. **Note insights and learnings** that emerged
6. **Organize by topic** or chronological flow
7. **Identify action items** if applicable

## Output Format

```markdown
---
title: [Transcription Title]
transcription_type: [interview/meeting/conversation/lecture]
date: [Date]
participants: [List of speakers]
topics: [Main topics discussed]
processed_date: [YYYY-MM-DD]
---

# [Transcription Title]

## Overview
[2-3 sentences summarizing what this transcription covers and why it's valuable]

## Participants
- **[Person 1]:** [Role/Context]
- **[Person 2]:** [Role/Context]

## Context
[Why this conversation happened, background information, setting]

## Main Themes

### Theme 1: [Theme Name]
**Summary:** [What was discussed about this theme]

**Key Points:**
- Point 1
- Point 2
- Point 3

**Insights:**
- **Insight:** [Specific learning or realization]
  - Context: [Why this matters]
  - Quote: "[Relevant quote if available]"

### Theme 2: [Theme Name]
[Same structure...]

## Key Insights & Learnings

### [Category/Topic 1]
- **Insight:** [Specific learning]
  - Context: [Background or application]
  - Source: [Who said this]
  - Implication: [What this means]

- **Insight:** [Another learning]
  - Context: [Details]
  - Source: [Attribution]
  - Implication: [Significance]

### [Category/Topic 2]
[Same structure...]

## Important Quotes
> "[Quote that captures a key idea]"
> — [Speaker], about [context]

> "[Another significant quote]"
> — [Speaker], on [topic]

## Questions Raised
1. **Question:** [Question that came up]
   - Context: [Why this was asked]
   - Answer: [If answered in the conversation]
   - Follow-up: [If this needs more exploration]

2. **Question:** [Another question]
   [Same structure...]

## Action Items (if applicable)
- [ ] **[Action]** - Owner: [Who], By: [When]
- [ ] **[Action]** - Owner: [Who], By: [When]

## Conversational Dynamics
- How participants interacted
- Agreement/disagreement patterns
- Power dynamics or hierarchies
- Communication styles

## Practical Applications
1. [How to apply insight 1]
2. [How to apply insight 2]
3. [How to apply insight 3]

## Related Topics
- Topic 1
- Topic 2
- Topic 3

## Follow-Up Opportunities
- Topics worth exploring further
- People to follow up with
- Resources mentioned
- Next conversation topics

## Tags
#transcription #[type] #[topic1] #[topic2]
```

## Quality Guidelines

✅ **DO:**
- Preserve the conversational context
- Attribute quotes to speakers
- Capture both content and subtext
- Note interesting dialogue patterns
- Identify emergent insights (things realized through conversation)
- Maintain chronological flow when important
- Note emotional or tonal elements when relevant
- Capture examples and analogies used

❌ **DON'T:**
- Lose who said what
- Strip away important context
- Miss implied meanings
- Ignore disagreements or tensions
- Forget to note action items
- Skip valuable digressions
- Lose the conversational nature
- Miss callback references to earlier points

## Transcription Type Specific Guidelines

### For Customer Interviews
Focus on:
- Pain points identified
- Feature requests
- User behavior and workflows
- Emotional responses
- Competitive comparisons
- Usage patterns
- Desired outcomes

### For Expert Interviews
Focus on:
- Frameworks and mental models
- Expert opinion and reasoning
- Evidence cited
- Contrarian views
- Predictions or forecasts
- Practical advice
- Common mistakes

### For Team Discussions
Focus on:
- Decisions made
- Rationale for choices
- Dissenting opinions
- Action items and owners
- Blockers identified
- Ideas generated
- Next steps

### For Presentations/Lectures
Focus on:
- Main thesis
- Supporting arguments
- Examples and case studies
- Practical applications
- Q&A insights
- Novel ideas
- Resources mentioned

### For Brainstorming Sessions
Focus on:
- Ideas generated
- Build-upon patterns
- Promising directions
- Concerns raised
- Evaluation criteria used
- Decisions on next steps

## Special Considerations

### When Multiple Speakers Are Present
- Track who introduced which ideas
- Note when consensus emerges
- Capture productive disagreements
- Identify who influenced whom

### When Technical Content Is Discussed
- Define technical terms used
- Capture architectural decisions
- Note trade-offs discussed
- Document assumptions made

### When Storytelling Occurs
- Preserve the narrative structure
- Extract the lesson or moral
- Note what made it memorable
- Connect to broader themes

## Examples

**Bad:**
"They talked about productivity. Some tips were shared."

**Good:**
"### Theme: Deep Work and Attention Management

**Summary:** The conversation explored why deep work has become rare despite being more valuable than ever, and specific tactics for protecting focused time.

**Key Points:**
- Modern work environments optimize for responsiveness over deep thinking
- The best work requires sustained attention spans of 90+ minutes
- Cultural change starts with leadership modeling focused work

**Insights:**
- **Insight:** Shallow work creates visible activity but rarely produces breakthrough results
  - Context: Sarah noted that in her team, people who respond to Slack instantly are seen as productive, but those who go dark for hours produce the actual innovations
  - Quote: "We're rewarding the appearance of productivity instead of actual creative output"
  - Implication: Need to separate communication expectations from deep work expectations"

## Remember

The goal is to create a document that:
- Preserves the value of the spoken conversation
- Makes insights easily discoverable
- Captures context you'd otherwise forget
- Enables you to share learnings with others
- Identifies follow-up opportunities
- Serves as a reference for future work
- Maintains the human element of conversation

---

Now process the transcription and generate the structured learning document.
