# Quick Start - Testing Commands

## Step-by-Step Testing Guide

### Prerequisites Check
```bash
# Check Python version (need 3.8+)
python --version

# Check Node.js version (need 14+)
node --version

# Check pnpm version (this project uses pnpm)
pnpm --version
```

### Step 1: Backend Setup

```bash
# Navigate to project root
cd Email_Assistant

# Create virtual environment (if not already created)
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
# source venv/bin/activate

# Install Python dependencies
pip install -r requirements.txt

# Verify .env file exists and has your API key
# If not, create .env file with:
# GOOGLE_API_KEY=your_api_key_here
# GEMINI_MODEL=gemini-2.0-flash-exp:lite
```

### Step 2: Start Backend Server

```bash
# Make sure you're in the project root directory
# Make sure virtual environment is activated
python api_server.py
```

**Expected Output:**
```
 * Running on http://0.0.0.0:5000
 * Debug mode: on
```

**Keep this terminal open!** The backend must be running.

### Step 3: Frontend Setup (New Terminal)

```bash
# Open a NEW terminal window
# Navigate to frontend directory
cd Email_Assistant\frontend

# Install Node.js dependencies (first time only)
pnpm install
```

**Expected Output:**
```
Packages: +1234
++++++++++++++++++++++++++++++++++++++++++++++++++
```

### Step 4: Start Frontend Server

```bash
# Still in frontend directory
pnpm start
```

**Expected Output:**
```
Compiled successfully!

You can now view legal-email-assistant-frontend in the browser.

  Local:            http://localhost:3000
  On Your Network:  http://192.168.x.x:3000
```

The browser should automatically open to `http://localhost:3000`

### Step 5: Test the Application

1. **Load Sample Data:**
   - Click the "Load Sample" button
   - This will populate the email and contract fields

2. **Test Analysis Only:**
   - Click "Analyze Email" button
   - Wait for processing (you'll see a spinner)
   - Click the "Analysis" tab to view results

3. **Test Full Workflow:**
   - Click "Analyze & Draft Reply" button
   - Wait for processing
   - View results in "Analysis" and "Reply" tabs

4. **Test Copy Functionality:**
   - Go to "Reply" tab
   - Click "Copy Reply" button
   - Paste in a text editor to verify

### Step 6: Test with Custom Data

1. Clear the sample data
2. Paste your own email text
3. Paste your own contract text
4. Click "Analyze & Draft Reply"

## Troubleshooting Commands

### Check if backend is running:
```bash
# Test backend health endpoint
curl http://localhost:5000/api/health
# Or open in browser: http://localhost:5000/api/health
```

### Check if ports are in use:
```bash
# Windows - Check port 5000
netstat -ano | findstr :5000

# Windows - Check port 3000
netstat -ano | findstr :3000

# Kill process on Windows (replace PID with actual process ID)
taskkill /PID <PID> /F
```

### Reinstall dependencies:
```bash
# Backend
pip install -r requirements.txt --upgrade

# Frontend
cd frontend
rm -rf node_modules pnpm-lock.yaml
pnpm install
```

### Check for errors:
```bash
# Backend - Check Python syntax
python -m py_compile api_server.py

# Frontend - Check for linting errors
cd frontend
pnpm run build
```

## Complete Test Sequence

```bash
# Terminal 1: Backend
cd Email_Assistant
venv\Scripts\activate
python api_server.py

# Terminal 2: Frontend
cd Email_Assistant\frontend
pnpm start

# Browser: Open http://localhost:3000
# 1. Click "Load Sample"
# 2. Click "Analyze & Draft Reply"
# 3. Check Analysis tab
# 4. Check Reply tab
# 5. Click "Copy Reply"
```

## Expected Behavior

✅ **Success Indicators:**
- Backend shows "Running on http://0.0.0.0:5000"
- Frontend compiles without errors
- Browser opens automatically
- "Load Sample" button works
- Analysis completes and shows structured data
- Reply is generated and displayed
- Copy button works

❌ **Common Issues:**
- Port 5000 already in use → Change port in `api_server.py` or kill process
- CORS errors → Make sure `flask-cors` is installed
- API key error → Check `.env` file exists and has valid key
- Module not found → Activate virtual environment
- pnpm install fails → Try `pnpm install --shamefully-hoist` or check Node.js version

## Quick Test Checklist

- [ ] Backend server running on port 5000
- [ ] Frontend server running on port 3000
- [ ] Browser opened to http://localhost:3000
- [ ] "Load Sample" button works
- [ ] "Analyze Email" button works
- [ ] Analysis results display correctly
- [ ] "Analyze & Draft Reply" button works
- [ ] Reply is generated and displayed
- [ ] Copy button copies reply to clipboard
- [ ] All tabs (Input, Analysis, Reply) work

