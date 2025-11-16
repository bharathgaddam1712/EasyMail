# Setup Guide - Legal Email Assistant

Complete setup instructions for running the Legal Email Assistant with React frontend.

## Prerequisites

1. **Python 3.8+** installed
2. **Node.js 14+** and **npm** installed
3. **Google Gemini API Key** (get one from [Google AI Studio](https://makersuite.google.com/app/apikey))

## Step 1: Backend Setup

1. **Navigate to project root:**
   ```bash
   cd Email_Assistant
   ```

2. **Create virtual environment (recommended):**
   ```bash
   python -m venv venv
   ```

3. **Activate virtual environment:**
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Set up environment variables:**
   - Create a `.env` file in the project root
   - Add your Google API key:
     ```
     GOOGLE_API_KEY=your_google_api_key_here
     GEMINI_MODEL=gemini-2.0-flash-exp:lite
     ```

6. **Test the backend:**
   ```bash
   python email_assistant.py
   ```
   This should run the demo successfully.

## Step 2: Frontend Setup

1. **Navigate to frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install Node.js dependencies:**
   ```bash
   pnpm install
   ```
   
   **Note:** This project uses `pnpm` instead of `npm`. If you don't have pnpm, install it first:
   ```bash
   npm install -g pnpm
   ```

3. **Verify installation:**
   ```bash
   pnpm list --depth=0
   ```

## Step 3: Running the Application

### Terminal 1: Start Backend API

```bash
# From project root
python api_server.py
```

You should see:
```
 * Running on http://0.0.0.0:5000
```

### Terminal 2: Start Frontend

```bash
# From frontend directory
pnpm start
```

The React app will automatically open in your browser at `http://localhost:3000`

## Step 4: Using the Application

1. **Load Sample Data:**
   - Click "Load Sample" button to populate sample email and contract

2. **Analyze Email:**
   - Click "Analyze Email" to see structured analysis
   - View results in the "Analysis" tab

3. **Draft Reply:**
   - Click "Analyze & Draft Reply" to do both steps at once
   - Or click "Draft Reply" after analysis
   - View the drafted reply in the "Reply" tab

4. **Copy Reply:**
   - Click "Copy Reply" button to copy the drafted email to clipboard

## Troubleshooting

### Backend Issues

**Issue: Module not found errors**
- Solution: Make sure virtual environment is activated and dependencies are installed

**Issue: API key error**
- Solution: Verify `.env` file exists and contains valid `GOOGLE_API_KEY`

**Issue: Port 5000 already in use**
- Solution: Change port in `api_server.py` or kill the process using port 5000

### Frontend Issues

**Issue: npm install fails**
- Solution: Try `npm install --legacy-peer-deps` or update Node.js

**Issue: Cannot connect to API**
- Solution: Verify backend is running on port 5000
- Check `API_BASE_URL` in `frontend/src/App.js`

**Issue: CORS errors**
- Solution: Ensure `flask-cors` is installed and backend is running

### General Issues

**Issue: React app doesn't open automatically**
- Solution: Manually navigate to `http://localhost:3000`

**Issue: API returns 500 error**
- Solution: Check backend terminal for error messages
- Verify API key is valid and has proper permissions

## Development Tips

1. **Backend Development:**
   - Backend runs in debug mode by default
   - Changes to Python files require server restart

2. **Frontend Development:**
   - React hot-reloads automatically on file changes
   - Check browser console for errors

3. **Testing:**
   - Run backend tests: `pytest test_email_assistant.py -v`
   - Frontend tests: `cd frontend && pnpm test`

## Production Build

To build the frontend for production:

```bash
cd frontend
pnpm run build
```

The built files will be in `frontend/build/` directory.

## Next Steps

- Customize the UI in `frontend/src/`
- Add more features to the backend API
- Deploy to a cloud platform
- Add authentication if needed

