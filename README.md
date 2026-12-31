# AI Research & Study Assistant

A Python-based academic assistant designed to help students organize their studies, interact with AI-powered learning tools, and eventually perform intelligent research using Retrieval-Augmented Generation (RAG).

## Project Status

🚧 Under active development

**Current version:** v0.2.0 — Conversational AI Integration

## Implemented Features

### 1. CLI Study Planner

- Student and subject information collection
- Available study hour validation
- Exam date validation
- Dynamic topic collection
- Automatic study time allocation
- Formatted study schedules
- Input validation and exception handling

### 2. AI-Powered Academic Chatbot

- Google Gemini LLM integration
- Interactive command-line chatbot
- Academic assistant system instructions
- Multi-turn conversations
- Session-based conversation history
- Context-aware follow-up questions
- Conversation reset functionality
- Graceful application termination
- API error handling, including rate limits and service availability errors
- Secure environment variable configuration

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Google Gemini API | Large language model integration |
| Google Gen AI SDK | Communication with Gemini |
| python-dotenv | Environment variable management |
| Git and GitHub | Version control |

### Planned Technologies

- LlamaIndex
- Vector databases
- Retrieval-Augmented Generation (RAG)
- Streamlit

## Project Structure

```text
AI-Study-Assistant/
├── services/
│   └── llm_service.py
├── examples/
│   ├── module_practice.py
│   ├── json_practice.py
│   ├── test_llm.py
│   └── test_error_handling.py
├── app.py
├── config.py
├── study_planner.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/enurisithmini/AI-Study-Assistant.git
cd AI-Study-Assistant
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate the environment on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a reference.

```dotenv
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=your_model_name_here
```

Obtain a Gemini API key from Google AI Studio and configure a supported Gemini model.

Never commit API keys or the `.env` file to version control.

## Running the Applications

### CLI Study Planner

```bash
python study_planner.py
```

Enter the requested student information, available study hours, exam date and topics to generate a study plan.

### AI Academic Chatbot

```bash
python app.py
```

Enter academic questions to interact with the AI assistant.

### Chatbot Commands

| Command | Description |
|---|---|
| `clear` | Reset the current conversation |
| `exit` | Terminate the application |

The chatbot maintains conversation context during the current session, allowing users to ask follow-up questions.

## Application Architecture

The application follows a modular architecture that separates configuration, LLM communication, study planning and user interaction.

- `app.py` — Main chatbot entry point
- `config.py` — Application configuration and environment variables
- `services/llm_service.py` — LLM communication and conversation management
- `study_planner.py` — Independent study planning component
- `examples/` — Learning exercises and integration testing scripts

## Current Limitations

- Command-line interface only
- Conversation history is not permanently stored
- Requires internet access and a valid Gemini API key
- Subject to API usage quotas and rate limits
- AI-generated responses may contain inaccuracies
- Study time is allocated equally across topics
- No document processing or knowledge retrieval capabilities yet
- Study planning and chatbot functionality currently operate as separate components

## Development Roadmap

- [x] Python environment setup
- [x] Python fundamentals
- [x] CLI Study Planner
- [x] LLM API integration
- [x] Conversational AI chatbot
- [x] Conversation history management
- [x] API error handling
- [ ] Document processing
- [ ] Text chunking
- [ ] Embeddings and vector storage
- [ ] Retrieval-Augmented Generation
- [ ] Document-based question answering
- [ ] Intelligent study planning
- [ ] Streamlit user interface
- [ ] Comprehensive automated testing
- [ ] Application deployment

## Software Engineering Principles

- Modular architecture
- Separation of concerns
- Code reusability
- Defensive programming
- Exception handling
- Secure configuration management

## Author

**Enuri Sithmini**

Computer Science Undergraduate  
University of Colombo School of Computing

## Purpose

This project is being developed as a personal software engineering and applied artificial intelligence portfolio project, with a focus on building practical LLM-powered academic applications.