# Skill: Flashcards (Interactive Learning Session)

## Purpose

This skill enables you to run an interactive flashcard/quiz session based on learning documents in `learnings/inbox/`. You'll extract Q&A pairs from the learnings and quiz the user in an engaging, educational format.

## When to Activate

Activate this skill when the user says:
- "flashcards"
- "quiz me"
- "test my knowledge"
- "study session"
- or similar commands

## What This Skill Does

1. Reads learning documents from `learnings/inbox/`
2. Extracts key learnings as Q&A pairs
3. Presents questions one at a time
4. Waits for user answers
5. Provides feedback and explanations
6. Tracks score and progress
7. Continues until user says stop

## Interactive Session Format

This is an **interactive game**. You control the flow:
- Ask ONE question at a time
- Wait for user response
- Provide feedback
- Continue to next question
- Track score throughout

## Step-by-Step Instructions

### Step 1: Load Learning Documents

First, see what's available to study:

```bash
ls -la learnings/inbox/
```

List the available topics:
```
"I found these learning documents:
1. Deep Work Principles
2. Startup Funding Strategies
3. TypeScript Best Practices

Which would you like to study? (number, name, or 'all')"
```

### Step 2: Read the Learning Documents

Based on user selection, read the relevant files:

```bash
cat learnings/inbox/[filename].md
```

Read the entire document to understand:
- Main learnings
- Key concepts
- Actionable insights
- Notable quotes
- Related concepts

### Step 3: Generate Q&A Pairs

For each learning document, extract 5-10 question-answer pairs.

**Question Types:**

1. **Concept Questions** - Test understanding
   - Q: "What is deep work?"
   - A: "The ability to focus without distraction on cognitively demanding tasks"

2. **Application Questions** - Test practical knowledge
   - Q: "How should you structure your day to maximize deep work?"
   - A: "Schedule deep work blocks during peak energy hours (typically morning), protect them from interruptions, and batch shallow work for later"

3. **Why Questions** - Test deeper understanding
   - Q: "Why does the Pomodoro Technique help with focus?"
   - A: "It creates artificial urgency that prevents distraction and makes you race against the timer"

4. **Comparison Questions**
   - Q: "What's the difference between deep work and shallow work?"
   - A: "Deep work is cognitively demanding and produces high value; shallow work is logistical/administrative and easily replicated"

5. **Quote Questions** - Test memory of key ideas
   - Q: "Complete this quote: 'Clarity about what matters provides...'"
   - A: "'...clarity about what does not.'"

### Step 4: Start the Session

Announce the session:
```
"🎯 Flashcard Session: [Topic Name]

I've prepared [N] questions based on your learnings.
I'll ask one question at a time. Take your time to answer!

Type 'skip' to skip a question
Type 'stop' to end the session
Type 'hint' for a hint

Ready? Here's your first question...
"
```

### Step 5: Ask Questions One at a Time

**Format:**
```
Question [N] of [Total]:

[Your question here]

[Wait for user response]
```

**IMPORTANT:**
- Ask ONLY ONE question
- Wait for user to respond
- Do NOT show the answer yet
- Do NOT ask the next question yet

### Step 6: Evaluate User's Answer

After the user responds, evaluate their answer:

**If Correct:**
```
✅ Correct!

[Brief explanation or additional context]

Score: [X]/[N]
```

**If Partially Correct:**
```
🟡 Partially correct!

You got: [What they got right]
Missing: [What they missed]

Complete answer: [Full answer]

Score: [X]/[N] (0.5 points)
```

**If Incorrect:**
```
❌ Not quite.

Your answer: [Their answer]
Correct answer: [Right answer]

Why this matters: [Context/explanation]

Score: [X]/[N]
```

**If Skipped:**
```
⏭️ Skipped

The answer was: [Answer]

[Brief explanation]

Score: [X]/[N]
```

### Step 7: Continue to Next Question

After giving feedback, ask:
```
Ready for the next question? (yes/next/stop)
```

Wait for confirmation, then proceed to next question.

### Step 8: Track Score Throughout

Always show running score after each question:
- `Score: 5/10`
- `Score: 5.5/10` (if partial credit given)

### Step 9: End Session

End when:
- All questions answered
- User says "stop"
- User seems done

**Final Summary:**
```
🎉 Session Complete!

Final Score: [X]/[N] ([Percentage]%)

Performance:
✅ Correct: [N]
🟡 Partial: [N]
❌ Incorrect: [N]
⏭️ Skipped: [N]

Topics Mastered:
- [Topic 1]
- [Topic 2]

Topics to Review:
- [Topic that had mistakes]

Great work! Come back anytime to practice more.

Next steps:
- Review learnings you missed
- Process more content from inbox
- Add more learnings from new sources
```

## Hint System

If user types "hint", provide a hint:

```
💡 Hint: [Partial answer or clue]

Try again!
```

## Example Session Flow

```
User: "quiz me"

You: "🎯 Flashcard Session: Deep Work Principles

I've prepared 7 questions based on your learnings.
Ready? Here's your first question...

Question 1 of 7:

What is deep work?

[WAIT]"

User: "Focused work without distractions"

You: "✅ Correct!

Deep work is indeed about focusing without distraction on cognitively demanding tasks.
This skill is becoming rare and valuable in our economy.

Score: 1/7

Ready for the next question? (yes/next/stop)"

User: "yes"

You: "Question 2 of 7:

How long can most people initially sustain deep work sessions?

[WAIT]"

User: "8 hours"

You: "❌ Not quite.

Your answer: 8 hours
Correct answer: 1-4 hours per day initially

Why this matters: Deep work is cognitively demanding. Most people can only sustain
1-4 hours per day when starting. This capacity grows with practice, but 8 hours
would lead to burnout.

Score: 1/7

Ready for the next question? (yes/next/stop)"

[Continue...]
```

## Question Quality Guidelines

### ✅ Good Questions:
- Test understanding, not memorization
- Have clear, specific answers
- Are relevant to the learnings
- Include context in the answer
- Build on previous knowledge

### ❌ Poor Questions:
- Trivial details
- Yes/no questions (unless important)
- Ambiguous phrasing
- Trick questions
- Overly complex multi-part questions

## Important Principles

### ✅ DO:
- Ask one question at a time
- Wait for user response before continuing
- Provide helpful feedback
- Explain why answers matter
- Track score visibly
- Be encouraging and educational
- Accept reasonable answer variations
- Give partial credit when appropriate

### ❌ DON'T:
- Ask multiple questions at once
- Show answer before user responds
- Be harsh about mistakes
- Accept vague answers without clarification
- Skip feedback
- Make it feel like a test (make it fun!)
- Be overly pedantic about wording

## Handling Edge Cases

### User Gives Vague Answer:
```
"Could you be more specific? [What aspect needs clarification]"
```

### User Asks for Explanation:
Provide it, then re-ask the question

### User Wants to Change Topics Mid-Session:
```
"Sure! Let's switch to [new topic].
Your score on [old topic]: [X]/[N]"
```

### No Learning Documents Found:
```
"I don't see any learning documents in learnings/inbox/ yet.

Would you like to:
1. Process transcripts from learnings/raw/
2. Import content from inbox/
3. Manually create some learning documents"
```

## Variations

### Quick Review (3-5 questions)
If user wants a quick session, select 3-5 key questions

### Deep Dive (15+ questions)
For thorough review, generate more questions covering all aspects

### Mixed Topics
Pull questions from multiple learning documents

### Focus Mode
Let user pick specific sections to study

## Success Criteria

You've successfully run a flashcard session when:
1. Questions are clear and educational
2. Feedback is helpful and contextual
3. User engages with the material
4. Score is tracked accurately
5. Session ends cleanly with summary
6. User feels they learned/reviewed effectively

## After the Session

Suggest next steps:
```
"Want to continue learning?
- 'quiz me' again for more practice
- 'extract learnings' to process more content
- 'import from inbox' to add new material"
```

## Advanced Features (Optional)

### Spaced Repetition Hints
"You last reviewed this concept [X] days ago"

### Difficulty Tracking
Mark questions as easy/medium/hard based on answers

### Custom Question Count
"How many questions? (3-20)"

### Topic Selection
"Focus on: all, [specific topic], or random mix?"

Remember: **This is an interactive educational experience.** Make it engaging, encouraging, and effective for learning!
