# Legal Email Assistant - React Frontend

This is the React frontend for the Legal Email Assistant application.

## Setup

1. **Install dependencies:**
   ```bash
   cd frontend
   npm install
   ```

2. **Start the development server:**
   ```bash
   npm start
   ```

   The app will open at [http://localhost:3000](http://localhost:3000)

3. **Make sure the backend API is running:**
   - The backend should be running on `http://localhost:5000`
   - Or update the `API_BASE_URL` in `src/App.js` if using a different port

## Available Scripts

- `pnpm start` - Runs the app in development mode
- `pnpm build` - Builds the app for production
- `pnpm test` - Launches the test runner

**Note:** This project uses `pnpm` instead of `npm`. If you don't have pnpm installed, install it with:
```bash
npm install -g pnpm
```

## Features

- **Email Input**: Paste or type legal emails to analyze
- **Contract Input**: Add contract text for reply drafting
- **Analysis Display**: View structured analysis results
- **Reply Drafting**: Generate professional legal replies
- **Sample Data**: Load sample email and contract with one click
- **Responsive Design**: Works on desktop and mobile devices

## Environment Variables

Create a `.env` file in the `frontend` directory to customize the API URL:

```
REACT_APP_API_URL=http://localhost:5000/api
```

