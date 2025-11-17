# Test Suite for VSCode Notes Inbox

This directory contains comprehensive tests for all handlers and workflows in the VSCode Notes Inbox system.

## Overview

The test suite includes:
- **Test fixtures** - Example inbox files with realistic content
- **Test runner** - Automated testing across all scenarios
- **Handler tests** - Verification of each content type handler
- **Integration tests** - End-to-end workflow testing

## Quick Start

```bash
# Verify system configuration
python tests/run_tests.py --verify

# Run all tests (dry-run mode)
python tests/run_tests.py --all --dry-run

# Run all tests (actual execution)
python tests/run_tests.py --all

# Test specific handler
python tests/run_tests.py --handler podcast --dry-run

# Test specific fixture
python tests/run_tests.py --fixture test_podcasts_videos.md
```

## Test Fixtures

Located in `tests/fixtures/`, these files represent typical inbox items:

### 1. test_podcasts_videos.md
**Content:** YouTube videos, Spotify podcasts, Apple Podcasts URLs
**Tests:** podcast_generic handler
**Patterns:** Video and podcast URL handling

**Example URLs:**
- YouTube: `https://www.youtube.com/watch?v=...`
- Spotify: `https://open.spotify.com/episode/...`
- Apple Podcasts: `https://podcasts.apple.com/...`

### 2. test_articles.md
**Content:** Blog posts, Medium articles, Substack, news, academic papers
**Tests:** article_web handler
**Patterns:** Web article URL extraction and routing

**Example URLs:**
- Medium: `https://medium.com/@author/article-title`
- Substack: `https://example.substack.com/p/post-slug`
- ArXiv: `https://arxiv.org/abs/2401.12345`
- GitHub docs: `https://github.com/user/repo/blob/main/docs/guide.md`

### 3. test_meeting_notes.md
**Content:** Structured meeting notes with agenda, decisions, action items
**Tests:** meeting_notes handler
**Patterns:** Meeting metadata extraction, action item parsing

**Key elements:**
- Date, time, attendees
- Agenda items
- Discussion points
- Decisions made
- Action items with owners
- Open questions

### 4. test_people_notes.md
**Content:** Professional contact information and relationship notes
**Tests:** person_notes handler
**Patterns:** Person profile extraction, contact info parsing

**Key elements:**
- Contact information (email, LinkedIn, etc.)
- Professional background
- Interaction history
- Follow-up actions
- Topics of interest

### 5. test_transcription.md
**Content:** Interview or conversation transcript
**Tests:** transcription handler
**Patterns:** Speaker identification, dialogue parsing

**Key elements:**
- Speaker labels
- Conversational flow
- Questions and answers
- Key takeaways

## Test Runner

### Basic Usage

```bash
# Show help
python tests/run_tests.py --help

# Verify configuration (default if no args)
python tests/run_tests.py

# Or explicitly
python tests/run_tests.py --verify
```

### Running Tests

```bash
# All fixtures, dry-run (safe, no files created)
python tests/run_tests.py --all --dry-run

# All fixtures, actual execution
python tests/run_tests.py --all

# Specific handler
python tests/run_tests.py --handler podcast --dry-run
python tests/run_tests.py --handler article --dry-run
python tests/run_tests.py --handler meeting --dry-run
python tests/run_tests.py --handler person --dry-run
python tests/run_tests.py --handler transcription --dry-run

# Specific fixture
python tests/run_tests.py --fixture test_podcasts_videos.md --dry-run

# Verbose output
python tests/run_tests.py --all --verbose
```

### Cleaning Up

```bash
# Clean test output before running
python tests/run_tests.py --all --clean

# Just clean (no tests)
python tests/run_tests.py --clean --verify
```

## Test Scenarios

### Scenario 1: URL-Based Content (Podcasts/Articles)

**Goal:** Verify URL matching and handler routing

**Test:**
```bash
python tests/run_tests.py --handler podcast --dry-run
```

**Expected:**
- URLs are extracted from fixture
- Correct handler is matched (podcast_generic or article_web)
- Raw output file is created with proper metadata
- Handler reports success

### Scenario 2: Content-Based Routing (Meetings/People)

**Goal:** Verify content pattern matching

**Test:**
```bash
python tests/run_tests.py --handler meeting --dry-run
```

**Expected:**
- Content patterns are detected (keywords, structure)
- Appropriate handler is invoked
- Metadata is extracted from content
- Structured output is created

### Scenario 3: Mixed Content Files

**Goal:** Handle files with multiple content types

**Create custom fixture:**
```markdown
# Mixed Content

## URLs to Process
- https://youtube.com/watch?v=abc123
- https://medium.com/@author/article

## Meeting Notes
Date: 2024-01-15
Attendees: Alice, Bob...

## People
### Alice Chen - VP Engineering
Email: alice@example.com...
```

**Test:**
```bash
python tests/run_tests.py --fixture custom_mixed.md --dry-run
```

### Scenario 4: Error Handling

**Goal:** Verify graceful handling of malformed input

**Test:** Modify a fixture to have invalid content and run tests

**Expected:**
- Errors are caught and reported
- System doesn't crash
- Helpful error messages

## Dry-Run Mode

**Always use `--dry-run` for initial testing!**

### What Dry-Run Does:
- ✅ Parses fixtures
- ✅ Matches handlers
- ✅ Validates patterns
- ✅ Shows what would happen
- ❌ Doesn't create files
- ❌ Doesn't modify inbox

### What Actual Run Does:
- ✅ Everything dry-run does, plus:
- ✅ Creates files in `learnings/raw/`
- ✅ Writes processing logs
- ✅ Updates file metadata

## Expected Output

### Successful Test Output:

```
============================================================
Testing: test_podcasts_videos.md
============================================================
Running: python scripts/inbox_router.py --dry-run --single tests/fixtures/test_podcasts_videos.md

[DRY RUN] Processing: tests/fixtures/test_podcasts_videos.md
  Found 6 URL(s)
  ✓ Matched handler: podcast_generic
  [Would process with handlers/podcast_generic/handler.py]
  ✅ TEST PASSED
```

### Failed Test Output:

```
============================================================
Testing: test_articles.md
============================================================
Running: python scripts/inbox_router.py --dry-run --single tests/fixtures/test_articles.md

Error: Handler file not found: handlers/article_web/handler.py
❌ TEST FAILED
```

## Verification Commands

### Check Handler Configuration

```bash
python tests/run_tests.py --verify
```

**Verifies:**
- All handlers in `config/handlers.yml` exist
- Handler Python files are present
- Prompt template files are present
- Patterns are valid regex

### Check Fixtures

**Verifies:**
- Fixture files exist and are readable
- File sizes are reasonable
- URLs are present (where expected)
- Content patterns match handler types

## Creating Custom Tests

### 1. Create a New Fixture

```bash
cat > tests/fixtures/test_custom.md <<EOF
# Custom Test Scenario

## Your Content Here
...
EOF
```

### 2. Run the Test

```bash
python tests/run_tests.py --fixture test_custom.md --dry-run
```

### 3. Verify Output

- Check that correct handler matched
- Verify metadata extraction
- Confirm output structure

## Troubleshooting

### "No fixtures found"

**Cause:** Fixtures directory is empty or misnamed

**Fix:**
```bash
ls tests/fixtures/
# Should see test_*.md files
```

### "Handler file not found"

**Cause:** Handler path in `config/handlers.yml` is incorrect

**Fix:** Verify handler paths:
```bash
ls handlers/*/handler.py
```

### "No URLs found"

**Cause:** Fixture doesn't contain valid URLs (for URL-based handlers)

**Fix:** Add URLs to fixture:
```bash
echo "- https://example.com/article" >> tests/fixtures/test_articles.md
```

### Tests timeout

**Cause:** Handler is hanging or infinite loop

**Fix:** Check handler code for blocking operations

### Pattern doesn't match

**Cause:** Regex pattern in `handlers.yml` doesn't match content

**Fix:** Test regex patterns:
```python
import re
pattern = r"your_pattern_here"
text = "your_test_text"
print(re.search(pattern, text))
```

## Continuous Testing

### Pre-Commit Testing

Add to `.git/hooks/pre-commit`:
```bash
#!/bin/bash
python tests/run_tests.py --all --dry-run
if [ $? -ne 0 ]; then
    echo "Tests failed! Fix before committing."
    exit 1
fi
```

### CI/CD Integration

Example GitHub Actions:
```yaml
- name: Run Tests
  run: |
    pip install -r requirements.txt
    python tests/run_tests.py --all --dry-run
```

## Test Development Workflow

1. **Create fixture** for new content type
2. **Run dry-run** to see current behavior
3. **Create/modify handler** for content type
4. **Update handlers.yml** with pattern
5. **Test specific handler** in dry-run
6. **Run all tests** to ensure no regressions
7. **Actual run** to verify file creation
8. **Commit** changes

## Best Practices

### DO:
- ✅ Always dry-run first
- ✅ Test each handler individually before running all
- ✅ Use realistic content in fixtures
- ✅ Clean output between test runs
- ✅ Verify handlers after config changes
- ✅ Keep fixtures up to date with patterns

### DON'T:
- ❌ Skip dry-run for initial tests
- ❌ Mix test and production data
- ❌ Commit test output files
- ❌ Use sensitive data in fixtures
- ❌ Ignore test failures

## Next Steps

After running tests:

1. **Review output files** in `learnings/raw/`
2. **Test learning extraction** with agent:
   ```
   > extract learnings
   ```
3. **Verify prompt templates** produce good results
4. **Iterate on handlers** based on real usage
5. **Add more fixtures** as you encounter new patterns

---

For questions or issues with the test suite, see the main project documentation or create an issue.
