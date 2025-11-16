# GitHub Setup Guide

This guide will help you push your Legal Email Assistant project to GitHub.

## Prerequisites

1. **Git installed** on your system
2. **GitHub account** created
3. **GitHub repository** created (empty repository)

## Step 1: Initialize Git Repository

```bash
# Navigate to project root
cd "C:\Users\UTKARSH RAJ\Desktop\Email_Assistant"

# Initialize git repository
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: Legal Email Assistant with React frontend"
```

## Step 2: Create GitHub Repository

1. Go to [GitHub.com](https://github.com) and sign in
2. Click the **"+"** icon in the top right → **"New repository"**
3. Fill in the details:
   - **Repository name**: `legal-email-assistant` (or your preferred name)
   - **Description**: "Legal Email Assistant - AI-powered email analysis and reply drafting using Gemini Flash"
   - **Visibility**: Choose Public or Private
   - **DO NOT** initialize with README, .gitignore, or license (we already have these)
4. Click **"Create repository"**

## Step 3: Connect Local Repository to GitHub

After creating the repository, GitHub will show you commands. Use these:

```bash
# Add remote repository (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/legal-email-assistant.git

# Rename default branch to main (if needed)
git branch -M main

# Push code to GitHub
git push -u origin main
```

## Step 4: Verify Push

1. Go to your GitHub repository page
2. You should see all your files there
3. Verify that `.env` file is **NOT** visible (it should be ignored)

## Important Files to Check

### ✅ Should be committed:
- All Python source files (`.py`)
- React source files (`frontend/src/`)
- Configuration files (`package.json`, `requirements.txt`)
- Documentation (`README.md`, `SETUP.md`, etc.)
- `.gitignore` files

### ❌ Should NOT be committed (already in .gitignore):
- `.env` file (contains API keys)
- `venv/` directory
- `node_modules/` directory
- `__pycache__/` directories
- `frontend/build/` directory
- IDE files (`.vscode/`, `.idea/`)

## Complete Command Sequence

```bash
# 1. Navigate to project
cd "C:\Users\UTKARSH RAJ\Desktop\Email_Assistant"

# 2. Initialize git
git init

# 3. Check what will be committed
git status

# 4. Add all files
git add .

# 5. Create initial commit
git commit -m "Initial commit: Legal Email Assistant

- Backend API with Flask
- React frontend with pnpm
- Email analysis using Gemini Flash 2.0
- LangGraph workflow for reply drafting
- Complete documentation"

# 6. Add remote (replace YOUR_USERNAME and REPO_NAME)
git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git

# 7. Push to GitHub
git branch -M main
git push -u origin main
```

## If You Need to Update Later

```bash
# After making changes
git add .
git commit -m "Description of changes"
git push
```

## Security Checklist

Before pushing, verify:

- [ ] `.env` file is NOT in the repository
- [ ] No API keys are hardcoded in source files
- [ ] `.gitignore` includes `.env`
- [ ] `.env.example` exists (template file, safe to commit)

## Adding .env.example

Make sure you have a `.env.example` file (template) that others can use:

```bash
# Create .env.example if it doesn't exist
# This file is safe to commit - it has no real API keys
```

The `.env.example` should contain:
```
GOOGLE_API_KEY=your_google_api_key_here
GEMINI_MODEL=gemini-2.0-flash-exp:lite
```

## Troubleshooting

### If you accidentally committed .env:
```bash
# Remove from git (but keep local file)
git rm --cached .env
git commit -m "Remove .env from repository"
git push
```

### If push is rejected:
```bash
# Pull first, then push
git pull origin main --rebase
git push
```

### If you need to change remote URL:
```bash
git remote set-url origin https://github.com/YOUR_USERNAME/REPO_NAME.git
```

## Repository Description Template

When creating the GitHub repository, you can use this description:

```
Legal Email Assistant - AI-powered tool for analyzing legal emails and drafting professional replies using Google Gemini Flash 2.0. Built with Python (Flask), React, LangChain, and LangGraph.
```

## Topics/Tags for GitHub

Add these topics to your repository for better discoverability:
- `legal-tech`
- `ai-assistant`
- `email-analysis`
- `langchain`
- `react`
- `flask`
- `gemini-ai`
- `legal-ai`
- `python`
- `javascript`

