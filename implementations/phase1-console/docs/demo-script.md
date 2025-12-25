# Phase I Demo Video Script (90 seconds)

## Preparation
- Clear terminal
- Set font size to 18-20pt
- Position terminal window for good visibility
- Test all commands before recording

## Script Timeline

### Introduction (5 seconds)
```bash
# [Speak] "This is my Phase I console todo app with beautiful Rich formatting"
clear
```

### Create Todos (15 seconds)
```bash
# [Speak] "First, let's create some todos"
python -m src.main add "Buy groceries" --description "Milk, eggs, bread"
# [Show output] ✓ Todo created successfully! (ID: abc12345)

python -m src.main add "Finish homework" -d "Math and Science"
# [Show output] ✓ Todo created successfully! (ID: def67890)

python -m src.main add "Call dentist"
# [Show output] ✓ Todo created successfully! (ID: ghi11121)
```

### List Todos (10 seconds)
```bash
# [Speak] "Here's the beautiful table view with color coding"
python -m src.main list
# [Show table with colored status - Yellow for Pending]
# [Point out] "Notice the green/yellow color coding and timestamp"
```

### Complete a Todo (10 seconds)
```bash
# [Speak] "Let's mark the first one as complete"
python -m src.main complete abc12345
# [Show output] ✓ Todo marked as completed!

python -m src.main list
# [Show table] "Now it shows as Completed in green"
```

### View Details (10 seconds)
```bash
# [Speak] "We can view full details of any todo"
python -m src.main view abc12345
# [Show detailed panel with all fields]
# [Point out] "Full UUID, timestamps, description"
```

### Update a Todo (12 seconds)
```bash
# [Speak] "Let's update a todo's title"
python -m src.main update def67890 --title "Finish homework and study"
# [Show output] ✓ Todo updated successfully!

python -m src.main list --pending
# [Show filtered list] "Here are only the pending todos"
```

### Filter Todos (8 seconds)
```bash
# [Speak] "We can filter by completion status"
python -m src.main list --completed
# [Show only completed todos in green]

python -m src.main list --pending
# [Show only pending todos in yellow]
```

### Delete a Todo (12 seconds)
```bash
# [Speak] "Finally, let's delete a todo with confirmation"
python -m src.main delete ghi11121
# [Show todo details]
# [Show prompt] "Are you sure? (y/N): "
y
# [Show output] ✓ Todo deleted successfully!

python -m src.main list
# [Show final list] "And it's gone"
```

### Error Handling (8 seconds)
```bash
# [Speak] "The app has robust error handling"
python -m src.main add ""
# [Show error] ✗ Error: Title is required

python -m src.main view invalid
# [Show error] ✗ Error: Todo not found (ID: invalid)
```

### Closing (5 seconds)
```bash
# [Speak] "That's Phase I - a beautiful, fully-functional console todo app"
python -m src.main --help
# [Show help text briefly]
```

---

## Alternative Shorter Script (60 seconds)

If you want to keep it under 60 seconds, use this condensed version:

### Quick Demo (60 seconds)

```bash
# [5s] "Phase I console todo app with Rich formatting"
clear

# [10s] Create and list
python -m src.main add "Buy groceries" -d "Milk, eggs, bread"
python -m src.main add "Finish homework"
python -m src.main list

# [8s] Complete and filter
python -m src.main complete [first-id]
python -m src.main list --pending

# [8s] View details
python -m src.main view [first-id]

# [8s] Update
python -m src.main update [second-id] -t "Finish homework and study"

# [8s] Delete with confirmation
python -m src.main delete [second-id]
y

# [8s] Show final state and error handling
python -m src.main list
python -m src.main add ""

# [5s] "Complete with tests, beautiful UI, and error handling"
```

---

## Recording Tips

1. **Practice First**: Run through the entire script 2-3 times before recording
2. **Speak Clearly**: Narrate what you're doing
3. **Pace Yourself**: Don't rush - 90 seconds is plenty of time
4. **Show Output**: Let each command's output display before moving to the next
5. **Highlight Colors**: Mention the green/yellow color coding
6. **Point Out Features**:
   - Beautiful table formatting
   - Color-coded status
   - Timestamps
   - Error handling
   - Partial ID matching

## What to Emphasize

1. **Visual Appeal**: The Rich library makes it beautiful
2. **User-Friendly**: Clear messages, helpful errors
3. **Feature Complete**: All CRUD operations work
4. **Professional**: Clean interface, proper validation
5. **Well-Tested**: Mention 80%+ test coverage

## Common Mistakes to Avoid

- Don't forget to activate virtual environment
- Don't use IDs that are too long (use first 8 chars)
- Don't go too fast - let viewers see the output
- Don't skip error handling demonstration
- Don't forget to mention key features

---

## Post-Recording Checklist

- [ ] Video is under 90 seconds
- [ ] All major features demonstrated
- [ ] Audio is clear
- [ ] Screen is visible and readable
- [ ] No errors or crashes shown (except intentional demo)
- [ ] Mentioned key technologies (Python, Rich)
- [ ] Showed color coding
- [ ] Demonstrated error handling
- [ ] Professional presentation

---

## Upload Instructions

1. Save as MP4 or MOV
2. Upload to YouTube (unlisted) or Loom
3. Add title: "Hackathon II - Phase I: Console Todo App"
4. Add description mentioning key features
5. Copy link for submission form
