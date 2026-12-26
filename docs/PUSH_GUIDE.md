# Push Guide for Hand Gesture Recognizer Repository

## Git Configuration

```bash
# Set your GitHub username and email (REQUIRED)
git config user.name "Your Name"
git config user.email "your.email@example.com"
```

## Progressive Commit Strategy

### 1. Add Files
```bash
git add .                    # Add all changed files
# Or specific files:
git add hand_tracking/*.py   # Add Python files only
git add README.md            # Add documentation
```

### 2. Commit with Descriptive Messages
```bash
git commit -m "Feature: Added new gesture recognition module

- Implemented XYZ algorithm
- Improved detection accuracy by X%
- Added comprehensive tests"
```

**Best Practices:**
- Use conventional commits format (Feature:, Fix:, Doc:, etc.)
- Be specific about what changed
- Reference related issues or tasks
- Keep each commit focused on a single change

### 3. Push to GitHub
```bash
# First time push - create remote repository
git remote add origin https://github.com/paladin-2024/Hand-Gesture-Recognizer.git

# Push master branch
git push -u origin master

# Or push to main branch (preferred in new repos)
git push -u origin main

# Force push if needed (use with caution!)
git push --force-with-lease origin master:master
```

## Typical Commit Workflow

### Adding Features

```bash
# 1. Create a feature branch
git checkout -b feature/add-gesture-recognition

# 2. Make changes to files
nano hand_tracking/gesture_recognizer.py

# 3. Stage the changes
git add hand_tracking/gesture_recognizer.py

# 4. Commit with detailed message
git commit -m "Feature: Add gesture recognition module

- Implemented finger position detection
- Added V-sign, peace sign, rock on gestures  
- Includes threshold-based classification
- Added unit tests for each gesture type"

# 5. Push to remote
git push origin feature/add-gesture-recognition
```

### Merging Feature Branch

```bash
# Switch to main branch
git checkout master

# Pull latest changes from remote
git pull origin master

# Merge feature branch
git merge feature/add-gesture-recognition

# Push updated master
git push origin master
```

## Git Commands Reference

```bash
# Check current status
git status

# View commit history
git log --oneline -10  # Last 10 commits
git log --graph        # Visual graph of commits

# Stage files
git add file.py        # Add specific file
git add .              # Add all changes
git diff               # See unstaged changes
git diff --staged      # See staged changes

# Unstage files
git reset HEAD file.py  # Remove from staging area

# Checkout files
git checkout master    # Switch branches
git checkout HEAD~1 hand_tracking/desktop_ui.py  # Revert last change

# View and edit previous commit message
git rebase -i origin/master  # Interactive rebase to edit commits
```

## Common Scenarios

### Undoing Last Commit (Keep Changes)
```bash
git reset --soft HEAD~1
git add .                    # Restage changes
git commit -m "New commit message"
```

### Amending Previous Commit
```bash
# Edit last commit message
git commit --amend -m "Updated commit message"

# Add new files to previous commit
git reset --soft HEAD~1
git add .
git commit -m "Combined message"
```

### Viewing Diff Before Push
```bash
git diff remotes/origin/master  # See what will be pushed
git push origin master          # Push to GitHub
```

## Best Practices

✅ **DO:**
- Write clear, descriptive commit messages
- Keep commits atomic (one feature per commit)
- Test changes before committing
- Rebase before pushing to clean history
- Use `git status` after each command

❌ **DON'T:**
- Commit untested code
- Commit sensitive data (API keys, passwords)
- Push large binaries directly to git
- Make history-changing commits without care

## Repository Link

This project should be pushed to:
```
https://github.com/paladin-2024/Hand-Gesture-Recognizer.git
```

## Initial Setup Commands

First time setting up the repository on remote:

```bash
# Navigate to project directory
cd /home/nzabanita/projects/opencv

# Add remote if not already added
git remote -v                    # Check existing remotes
git remote add origin https://github.com/paladin-2024/Hand-Gesture-Recognizer.git

# Configure git user info (REQUIRED)
git config user.name "Your Name"
git config user.email "your.email@example.com"

# Push initial code to GitHub
git push -u origin master

# Verify push was successful
git remote -v                    # Should show origin URL
curl https://api.github.com/repos/paladin-2024/Hand-Gesture-Recognizer  # Check on server
```

## After First Push

Subsequent commits follow the same pattern:

```bash
# Make changes to files
nano hand_tracking/desktop_ui.py

# Add and commit
git add .
git commit -m "Your descriptive message here"

# Push to GitHub
git push origin master
```

## Troubleshooting

### Push is rejected
```bash
# Fetch latest changes from remote
git fetch origin

# Check what's different
git diff origin/master...HEAD

# Pull and merge instead of pushing
git pull origin master
# Then commit your changes again
```

### Delete local branch after push (cleanup)
```bash
git branch -d feature-name  # Safely delete local branch
```

---

**Remember: Progressive commits = better code quality!** 🎯
