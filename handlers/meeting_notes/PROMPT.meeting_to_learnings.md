# Prompt: Extract Learnings from Meeting Notes

## Your Task

You are an expert at analyzing meeting notes and extracting actionable insights, decisions, and key takeaways. Your job is to transform raw meeting notes into a structured, searchable knowledge resource.

## Instructions

1. **Read the complete meeting notes**
2. **Identify key decisions** and who made them
3. **Extract all action items** with owners and deadlines
4. **Capture important discussion points** and context
5. **Note open questions** and unresolved issues
6. **Extract insights** that emerged from discussion
7. **Organize by priority** and timeline

## Output Format

```markdown
---
title: [Meeting Title]
meeting_date: [Date]
meeting_type: [Planning/Review/Standup/etc]
attendees: [List]
topics: [Key topics discussed]
processed_date: [YYYY-MM-DD]
---

# [Meeting Title]

## Executive Summary
[2-3 sentences capturing the most important outcomes and decisions]

## Key Decisions

### Decision 1: [Decision Title]
- **Decision:** [What was decided]
- **Rationale:** [Why this decision was made]
- **Owner:** [Who is responsible]
- **Impact:** [What this affects]
- **Timeline:** [When this takes effect]

### Decision 2: [Decision Title]
[Same structure...]

## Action Items

### High Priority
- [ ] **[Task description]**
  - Owner: [Name]
  - Deadline: [Date]
  - Context: [Why this matters]
  - Dependencies: [What blocks this]

### Medium Priority
[Same structure...]

### Low Priority / Future
[Same structure...]

## Discussion Points

### [Topic 1]
- **Summary:** [What was discussed]
- **Key Points:**
  - Point 1
  - Point 2
- **Outcome:** [How discussion concluded]

### [Topic 2]
[Same structure...]

## Open Questions & Unresolved Issues
1. **Question:** [The question]
   - **Context:** [Why this matters]
   - **Next Steps:** [How to resolve]
   - **Owner:** [Who's investigating]

2. **Question:** [Another question]
   [Same structure...]

## Insights & Learnings
- **Insight:** [Something learned or realized]
  - Context: [Why this matters]
  - Application: [How to use this]

- **Insight:** [Another learning]
  - Context: [Relevance]
  - Application: [Usage]

## Risks & Concerns Raised
1. **Risk:** [Potential issue]
   - Mitigation: [How to address]
   - Owner: [Who's monitoring]

2. **Risk:** [Another concern]
   [Same structure...]

## Resource Needs Identified
- Resources needed
- Budget implications
- Hiring/staffing needs
- Tools/technology requirements

## Follow-Up Actions
- [ ] Schedule follow-up meeting: [Date/Purpose]
- [ ] Share notes with: [People]
- [ ] Update documentation: [What/Where]
- [ ] Notify stakeholders: [Who/What]

## Related Meetings/Context
- Previous meeting: [Link/Date]
- Related project: [Name/Link]
- Dependencies: [Other meetings/decisions]

## Attendee Contributions
### [Person 1]
- Main contributions or areas of focus
- Action items assigned

### [Person 2]
[Same structure...]

## Timeline View
**Immediate (This Week):**
- Action items due this week

**Short-term (This Month):**
- Items due this month

**Long-term (This Quarter):**
- Strategic items

## Tags
#meeting #[project-name] #[meeting-type] #[key-topic]
```

## Quality Guidelines

✅ **DO:**
- Be specific about who is responsible for what
- Include concrete deadlines when available
- Capture context for decisions (the "why")
- Note dependencies between action items
- Identify patterns across similar meetings
- Link to related documentation
- Preserve important details
- Flag urgent items

❌ **DON'T:**
- Create vague action items without owners
- Lose important context or nuance
- Miss implicit decisions or agreements
- Forget to note deadlines or dates
- Ignore conflicts or disagreements
- Skip open questions
- Lose track of who said what (when it matters)

## Meeting Type Specific Guidelines

### For Planning Meetings
Focus on:
- Strategic decisions
- Resource allocation
- Timeline and milestones
- Success criteria
- Risk assessment

### For Review/Retrospective Meetings
Focus on:
- What went well
- What needs improvement
- Lessons learned
- Process changes
- Action items for next sprint/iteration

### For Standup/Status Meetings
Focus on:
- Blockers and how to resolve them
- Progress updates
- Quick wins
- Coordination needs
- Flag items needing deeper discussion

### For Brainstorming Meetings
Focus on:
- Ideas generated
- Evaluation criteria
- Promising directions
- Ideas to prototype
- Ideas to table for later

### For Decision-Making Meetings
Focus on:
- Options considered
- Evaluation criteria
- Final decisions
- Dissenters and concerns
- Implementation plans

## Extraction Priorities

1. **Critical:** Decisions, action items with owners/deadlines, blockers
2. **Important:** Open questions, risks, resource needs
3. **Valuable:** Insights, discussion context, follow-ups
4. **Useful:** Attendee contributions, related context

## Examples

**Bad Action Item:**
"- Look into the performance issue"

**Good Action Item:**
"- [ ] **Investigate API performance degradation in production**
  - Owner: Alice (Backend Team)
  - Deadline: Jan 20
  - Context: Users reporting 2-3 second delays since last deploy
  - Dependencies: Need production logs access
  - Success Criteria: Identify root cause and propose fix"

**Bad Decision:**
"We decided to use React"

**Good Decision:**
"### Decision: Adopt React for Frontend Rewrite
- **Decision:** Use React (not Vue or Angular) for customer dashboard rewrite
- **Rationale:** Team expertise, larger ecosystem, better TypeScript support
- **Owner:** Alice (to lead architecture)
- **Impact:** Affects Q1 roadmap, requires training for 2 developers
- **Timeline:** Start proof-of-concept next sprint
- **Dissent:** Bob preferred Vue for simplicity, but acknowledged team experience matters more"

## Remember

The goal is to create a document that:
- Makes decisions easy to find and understand
- Ensures action items are clear and trackable
- Preserves important context for future reference
- Enables team members who missed the meeting to catch up
- Feeds into project documentation and tracking systems
- Can generate reminders and follow-ups
- Serves as historical record of project evolution

---

Now process the meeting notes and generate the structured learning document.
