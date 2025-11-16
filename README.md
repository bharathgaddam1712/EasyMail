# Legal Email Assistant

A professional Legal Email Assistant that analyzes incoming legal emails and drafts appropriate legal replies using AI-powered natural language processing.

## Overview

This project is divided into two main components:

1. **Email Analysis**: Analyzes raw legal emails and extracts structured information (intent, parties, questions, urgency, etc.)
2. **Reply Drafting**: Drafts professional legal replies based on the email analysis and contract terms

## Architecture

The project follows a clean, modular architecture:

- **Agent-based workflow**: Uses LangGraph for orchestration
- **LLM Integration**: Google Gemini Flash 2.0 Lite Flash for all AI operations
- **Modular Design**: Separate modules for analysis and drafting
- **Type Safety**: Pydantic models for data validation
- **Testable**: Comprehensive test suite included

## Project Structure

```
Email_Assistant/
├── email_assistant.py          # Main module with public API
├── analysis_module.py          # Email analysis functionality
├── drafting_module.py          # Reply drafting with LangGraph workflow
├── schemas.py                  # Pydantic data models
├── config.py                   # Configuration management
├── api_server.py               # Flask API server for frontend
├── test_email_assistant.py     # Test suite
├── requirements.txt            # Python dependencies
├── .env.example                # Environment variables template
├── frontend/                   # React frontend application
│   ├── src/                    # React source code
│   ├── public/                 # Public assets
│   └── package.json            # Node.js dependencies
└── README.md                   # This file
```

## Installation

### Prerequisites

- Python 3.8 or higher
- Google Gemini API key

### Setup

1. **Clone or navigate to the project directory:**
   ```bash
   cd Email_Assistant
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   ```bash
   cp .env.example .env
   ```
   
   Edit `.env` and add your Google API key:
   ```
   GOOGLE_API_KEY=your_google_api_key_here
   GEMINI_MODEL=gemini-2.0-flash-exp:lite
   ```

## Usage

### Option 1: Web Interface (Recommended)

1. **Start the backend API server:**
   ```bash
   python api_server.py
   ```
   The API will run on `http://localhost:5000`

2. **Start the React frontend:**
   ```bash
   cd frontend
   pnpm install
   pnpm start
   ```
   
   **Note:** This project uses `pnpm` instead of `npm`. Install pnpm with: `npm install -g pnpm`
   The frontend will open at `http://localhost:3000`

3. **Use the web interface:**
   - Paste your email text
   - Add contract text (optional for analysis, required for drafting)
   - Click "Analyze Email" or "Analyze & Draft Reply"
   - View results in the Analysis and Reply tabs

### Option 2: Python API

```python
from email_assistant import analyze_email_function, draft_reply_function

# Sample email
email_text = """Subject: Termination of Services under MSA
..."""

# Part 1: Analyze the email
analysis = analyze_email_function(email_text)
print(analysis)

# Part 2: Draft the reply
contract_text = """Clause 9 – Termination for Cause..."""
reply = draft_reply_function(email_text, analysis, contract_text)
print(reply)
```

### Running the Demo

Run the main module to see a complete demonstration:

```bash
python email_assistant.py
```

### Running Tests

```bash
pytest test_email_assistant.py -v
```

## API Reference

### `analyze_email_function(email_text: str) -> dict`

Analyzes a raw email and returns structured JSON output.

**Parameters:**
- `email_text` (str): The raw email text to analyze

**Returns:**
- `dict`: Structured analysis containing:
  - `intent`: The intent of the email
  - `primary_topic`: Primary legal topic
  - `parties`: Dictionary with `client` and `counterparty`
  - `agreement_reference`: Dictionary with `type` and `date`
  - `questions`: List of legal questions asked
  - `requested_due_date`: Requested response due date (optional)
  - `urgency_level`: Urgency level ("low", "medium", or "high")

**Example Output:**
```json
{
  "intent": "legal_advice_request",
  "primary_topic": "termination_for_cause",
  "parties": {
    "client": "Acme Technologies Pvt. Ltd.",
    "counterparty": "Brightwave Solutions LLP"
  },
  "agreement_reference": {
    "type": "Master Services Agreement",
    "date": "10 March 2023"
  },
  "questions": [
    "Are we contractually entitled to terminate for cause due to repeated delays?",
    "What is the minimum notice period required?"
  ],
  "requested_due_date": "18 November 2025",
  "urgency_level": "medium"
}
```

### `draft_reply_function(email_text: str, analysis: dict, contract_text: str) -> str`

Drafts a professional legal reply email.

**Parameters:**
- `email_text` (str): The original email text
- `analysis` (dict): The JSON analysis from `analyze_email_function`
- `contract_text` (str): The contract snippet text

**Returns:**
- `str`: The drafted reply email text

**Example Output:**
```
Dear Ms. Sharma,

Thank you for your email regarding the Master Services Agreement dated 10 March 2023. 
Based on Clause 9.2, repeated delays constitute a material breach and therefore 
termination for cause is contractually supported. Under Clause 9.1 read with Clause 10.2, 
a minimum of 30 days' prior written notice is required.

Please let us know if you would like us to prepare a draft termination notice.

Regards,
Your Legal Team
```

## Frontend Setup

The React frontend provides a user-friendly web interface for testing the Legal Email Assistant.

### Prerequisites
- Node.js (v14 or higher) and npm

### Installation

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   pnpm install
   ```

3. Start the development server:
   ```bash
   pnpm start
   ```
   
   **Note:** This project uses `pnpm`. Install it with: `npm install -g pnpm`

4. The app will open in your browser at `http://localhost:3000`

### Frontend Features

- **Modern UI**: Clean, professional interface with gradient design
- **Tabbed Interface**: Easy navigation between Input, Analysis, and Reply views
- **Sample Data**: One-click loading of sample email and contract
- **Real-time Processing**: Live analysis and reply drafting
- **Responsive Design**: Works on desktop and mobile devices
- **Copy to Clipboard**: Easy copying of drafted replies

## Dependencies

### Backend Dependencies

### Core Framework
- `langgraph==0.2.34` - Workflow orchestration
- `langchain==0.3.7` - LLM framework
- `langchain-google-genai==2.0.5` - Google Gemini integration

### AI/LLM
- `google-generativeai==0.8.3` - Google Generative AI SDK

### Data Validation
- `pydantic==2.9.2` - Data validation and settings
- `pydantic-settings==2.6.1` - Settings management

### Utilities
- `python-dotenv==1.0.1` - Environment variable management
- `python-dateutil==2.9.0` - Date parsing utilities

### Testing
- `pytest==8.3.3` - Testing framework
- `pytest-mock==3.14.0` - Mocking utilities
- `pytest-asyncio==0.24.0` - Async testing support

### Code Quality
- `black==24.10.0` - Code formatting
- `ruff==0.7.4` - Linting
- `mypy==1.13.0` - Type checking

### Web Framework
- `flask==3.0.3` - Flask web framework
- `flask-cors==5.0.0` - CORS support for React frontend

### Frontend Dependencies
- `react: ^18.2.0` - React library
- `react-dom: ^18.2.0` - React DOM rendering
- `react-scripts: 5.0.1` - Create React App scripts

## Assumptions

1. **API Key**: A valid Google Gemini API key is required and must be set in the `.env` file.

2. **Model Availability**: The project uses `gemini-2.0-flash-exp:lite` model. If this model is not available, you may need to update the model name in `.env` or `config.py`.

3. **Email Format**: The email analysis assumes standard email format with subject and body. The system can handle various formats but works best with structured legal emails.

4. **Contract Text**: The contract text provided should be relevant to the email inquiry. The system will extract and reference clauses from the provided contract text.

5. **Language**: The system is designed for English-language legal emails.

6. **Legal Disclaimer**: This is a prototype assistant. All generated replies should be reviewed by qualified legal professionals before use.

## Workflow

The system uses a LangGraph-based workflow for reply drafting:

1. **Context Analysis**: Analyzes the email, analysis, and contract text
2. **Reply Drafting**: Generates a professional legal reply using the LLM
3. **Output**: Returns the drafted reply

## Error Handling

- The system includes error handling for API failures and parsing errors
- If JSON parsing fails, the system attempts to extract JSON from markdown-formatted responses
- All errors are raised with descriptive messages

## Code Quality

The project follows best practices:

- Type hints throughout
- Pydantic models for data validation
- Modular architecture
- Comprehensive test coverage
- Clean separation of concerns

## Future Enhancements

Potential improvements:

- Support for multiple contract documents
- Email thread analysis
- Template-based reply customization
- Integration with email systems
- Multi-language support
- Confidence scoring for analysis

## License

This project is created for educational/assignment purposes.

## Contact

For questions or issues, please refer to the project documentation or contact the development team.

