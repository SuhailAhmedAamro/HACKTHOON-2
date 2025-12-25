# Phase I Submission Guide

## Overview
Submit your console todo application by December 7, 2025.

## What to Submit
1. GitHub repository URL
2. Demo video (90 seconds max)
3. Submission form (link provided by organizers)

## Repository Requirements

### Required Files
- [ ] Complete source code in `implementations/phase1-console/src/`
- [ ] All tests in `implementations/phase1-console/tests/`
- [ ] README.md with installation and usage instructions
- [ ] requirements.txt with all dependencies
- [ ] CLAUDE.md with implementation notes

### Code Quality
- [ ] All tests passing (`pytest`)
- [ ] Code coverage >= 80% (`pytest --cov`)
- [ ] No linting errors (`flake8`)
- [ ] Follows PEP 8 style guide
- [ ] All functions have docstrings

### Functionality
- [ ] Create todo works
- [ ] List todos works (with filters)
- [ ] View todo details works
- [ ] Update todo works
- [ ] Complete todo works
- [ ] Delete todo works
- [ ] Error handling is robust
- [ ] Rich formatting is beautiful

## Demo Video Requirements

### Length
- Maximum 90 seconds
- Show all major features
- Keep it concise and focused

### Content to Include
1. **Introduction** (5 seconds)
   - "This is my Phase I console todo app"

2. **Create Todo** (15 seconds)
   - Show creating 2-3 todos
   - Include one with description

3. **List Todos** (15 seconds)
   - Show table formatting
   - Demonstrate filtering (all, pending, completed)

4. **Complete Todo** (10 seconds)
   - Mark one todo as complete
   - Show it updates in the list

5. **View Details** (10 seconds)
   - View full details of one todo

6. **Update Todo** (15 seconds)
   - Update a todo's title or description

7. **Delete Todo** (10 seconds)
   - Delete a todo
   - Confirm it's gone

8. **Error Handling** (10 seconds)
   - Show graceful error (invalid ID, missing title, etc.)

### Recording Tips
- Use screen recording software (OBS, Loom, QuickTime)
- Clear terminal window before starting
- Use large font size (18-20pt)
- Speak clearly if adding narration
- Edit out pauses and mistakes

### Video Format
- Format: MP4, MOV, or WebM
- Resolution: 1080p recommended
- Upload to YouTube (unlisted) or Loom
- Include link in submission form

## Pre-Submission Checklist

### Testing
```bash
# Clean environment
rm -rf venv .pytest_cache htmlcov

# Fresh install
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Run tests
pytest --cov=src --cov-report=html

# Verify coverage
# Should show 80%+ in htmlcov/index.html
```

### Functionality Test
```bash
# Test all commands
python -m src.main add "Test todo" --description "Test description"
python -m src.main list
python -m src.main list --completed
python -m src.main list --pending
python -m src.main view <id>
python -m src.main update <id> --title "Updated title"
python -m src.main complete <id>
python -m src.main delete <id>
python -m src.main --help
```

### Code Quality
```bash
# Check linting
flake8 src/ tests/

# Check formatting
black --check src/ tests/

# Type checking
mypy src/
```

## Submission Process

### 1. Prepare Repository
```bash
# Ensure everything is committed
git status
git add .
git commit -m "Phase I: Final submission"
git push origin main

# Create release tag
git tag -a phase1-v1.0 -m "Phase I Submission"
git push origin phase1-v1.0
```

### 2. Record Demo Video
- Follow script in `../../implementations/phase1-console/docs/demo-script.md`
- Keep under 90 seconds
- Upload to YouTube or Loom

### 3. Fill Submission Form
- Repository URL: `https://github.com/yourusername/hackathon-todo`
- Demo Video URL: `https://youtube.com/...` or `https://loom.com/...`
- Phase: Phase I - Console App
- Implementation Path: `implementations/phase1-console/`
- Notes: Any additional comments

### 4. Verify Submission
- Check repository is public
- Verify video is accessible (not private)
- Test repository clone and installation on fresh machine

## Judging Criteria

### Functionality (40 points)
- All CRUD operations work correctly (20 pts)
- Error handling is robust (10 pts)
- Rich formatting looks professional (10 pts)

### Code Quality (30 points)
- Clean, readable code (10 pts)
- Proper structure and organization (10 pts)
- Type hints and docstrings (10 pts)

### Testing (20 points)
- All tests passing (10 pts)
- Code coverage >= 80% (10 pts)

### Documentation (10 points)
- Clear README (5 pts)
- Code comments where needed (5 pts)

## Common Mistakes to Avoid
- [ ] Forgetting to include requirements.txt
- [ ] Tests failing on fresh install
- [ ] Missing error handling
- [ ] Poor table formatting
- [ ] Video longer than 90 seconds
- [ ] Private repository
- [ ] Broken video link

## Need Help?
- Check Phase I specifications in `specs/phases/phase1-console/`
- Review CLAUDE.md in implementation folder
- Read submission checklist in implementation docs/

## Deadline
**December 7, 2025, 11:59 PM**

Late submissions may not be accepted. Submit early!

## Good Luck!
You've worked hard on this phase. Make sure to double-check everything before submitting.
