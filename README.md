# Email Assistant

A professional email analysis and reply generation tool powered by OpenAI. Analyze any email and generate appropriate replies automatically.

## Features

- **Email Analysis**: Extract structured information from emails (intent, topics, parties, questions, urgency)
- **Reply Generation**: Automatically draft professional replies based on email analysis
- **Clean UI**: Modern, professional interface
- **OpenAI Integration**: Uses GPT-4o-mini for high-quality analysis and drafting

## Tech Stack

- **Backend**: Python, Flask, LangChain, LangGraph
- **Frontend**: React
- **AI**: OpenAI GPT-4o-mini
- **Architecture**: Modular, agent-based workflow

## Quick Start

### Prerequisites

- Python 3.8+
- Node.js 14+
- OpenAI API key

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd Email_Assistant
   ```

2. **Backend Setup**
   ```bash
   # Install Python dependencies
   pip install -r requirements.txt
   
   # Create .env file
   # Add your OpenAI API key:
   OPENAI_API_KEY=sk-your_key_here
   OPENAI_MODEL=gpt-4o-mini
   ```

3. **Frontend Setup**
   ```bash
   cd frontend
   pnpm install
   ```

4. **Run the Application**
   ```bash
   # Terminal 1: Start backend
   python api_server.py
   
   # Terminal 2: Start frontend
   cd frontend
   pnpm start
   ```

5. **Access the app**
   - Open http://localhost:3000 in your browser

## Configuration

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=sk-your_actual_key_here
OPENAI_MODEL=gpt-4o-mini
```

Get your OpenAI API key from: https://platform.openai.com/api-keys

## Project Structure

```
Email_Assistant/
├── api_server.py          # Flask API server
├── email_assistant.py     # Main module
├── analysis_module.py     # Email analysis
├── drafting_module.py     # Reply drafting
├── schemas.py             # Data models
├── config.py              # Configuration
├── llm_providers.py       # LLM provider abstraction
├── requirements.txt       # Python dependencies
├── .env                   # Environment variables (not in git)
├── frontend/              # React frontend
│   ├── src/
│   └── package.json
└── README.md
```

## Usage

1. Enter or paste an email in the Email Text field
![EasyMail](images/1.jpg)
2. Click "Analyze Email" to see structured analysis
![EasyMail](images/2.jpg)
3. Click "Analyze & Draft Reply" to generate both analysis and reply
![EasyMail](images/3.jpg)


## API Endpoints

- `POST /api/analyze` - Analyze an email
- `POST /api/draft` - Draft a reply
- `POST /api/analyze-and-draft` - Analyze and draft in one request
- `GET /api/health` - Health check

## Development

### Backend
```bash
python api_server.py
```

### Frontend
```bash
cd frontend
pnpm start
```

## License

MIT

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
