# AI Research & Study Assistant

A modular AI-powered academic assistant designed to help university students understand academic concepts, summarize lecture notes, generate quizzes and organize their study schedules.

The project combines traditional Python programming with Large Language Model (LLM) integration and provides a foundation for Retrieval-Augmented Generation (RAG) and agentic AI.

**Current version:** v0.3.0 — Academic Study Toolkit

## Features

### Academic AI Chatbot
- Gemini-powered academic conversations
- Academic system instructions
- Conversation history and contextual follow-up questions
- Conversation reset and exit commands
- Input validation and API error handling

### Concept Explainer
- Academic concept explanations
- Beginner, intermediate and advanced difficulty levels
- Practical examples and important revision points
- Reusable prompt templates

### Notes Summarizer
- Multiline lecture note input
- Structured academic summaries
- Key definitions and concepts
- Important revision points
- Prompts designed to ground summaries in supplied study material

### Quiz Generator
- Generates multiple-choice questions from study material
- Supports 1–10 questions
- Four answer options per question
- Correct answers and explanations
- Structured JSON responses
- Pydantic schema validation
- Input and question-count validation

### Study Planner
- Collects student and subject information
- Accepts available study hours, exam date and topics
- Automatically distributes study time equally across topics
- Validates study parameters
- Generates personalized study plans
- Operates independently of the LLM

### Integrated CLI Toolkit
- Centralized access to academic tools
- Menu-driven navigation
- Reusable tool handlers
- Multiline input collection
- Validation and error handling

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Google Gemini API | AI-powered academic assistance |
| Google Gen AI SDK | LLM integration |
| Pydantic | Structured output and schema validation |
| Python-dotenv | Environment variable management |
| Git and GitHub | Version control |

## Project Architecture

The application follows a modular architecture that separates user interaction, academic tools, prompt templates and LLM integration.

- `app.py` — Academic chatbot
- `study_planner.py` — Standalone Study Planner CLI
- `toolkit.py` — Integrated academic toolkit
- `config.py` — Application configuration
- `services/llm_service.py` — Reusable Gemini API service
- `prompts/study_prompts.py` — Academic prompt templates
- `tools/concept_explainer.py` — Concept explanation tool
- `tools/summarizer.py` — Notes summarization tool
- `tools/quiz_generator.py` — Structured quiz generation
- `tools/study_planner.py` — Reusable study planning logic
- `examples/` — Tool demonstrations and validation tests
- `requirements.txt` — Project dependencies
- `.env.example` — Environment configuration template

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/enurisithmini/AI-Study-Assistant.git
cd AI-Study-Assistant
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

### 3. Activate the virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file using the provided template.

```powershell
Copy-Item .env.example .env
```

Configure your Gemini API key and supported model:

```env
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=your_supported_model_name
```

Never commit API keys or the `.env` file to version control.

## Running the Application

### Academic Chatbot

```powershell
python app.py
```

### Standalone Study Planner

```powershell
python study_planner.py
```

### Integrated AI Study Toolkit

```powershell
python toolkit.py
```

The integrated toolkit provides the following menu:

```text
=============================================
AI STUDY TOOLKIT v0.3
=============================================
1. Explain a concept
2. Summarize notes
3. Generate a quiz
4. Create a study plan
5. Run the chatbot
6. Exit
```

## Testing and Validation

The project includes example scripts and validation tests covering:

- Academic concept explanations
- Difficulty-level validation
- Notes summarization
- Empty input handling
- Structured quiz generation
- Pydantic schema validation
- Question-count validation
- Study plan generation
- Study parameter validation

## Current Limitations

- AI-generated academic content may contain inaccuracies.
- AI-powered tools require internet access and a configured Gemini API key.
- API usage is subject to provider availability and rate limits.
- Study time is currently distributed equally across topics.
- Tool selection is currently performed manually through the CLI.
- Document retrieval and RAG are not yet implemented.

## Development Roadmap

- [x] Python fundamentals and CLI Study Planner
- [x] Gemini API integration
- [x] Academic chatbot and conversation management
- [x] Reusable academic prompt templates
- [x] Concept Explainer
- [x] Notes Summarizer
- [x] Structured Quiz Generator
- [x] Modular Study Planner
- [x] Integrated CLI Toolkit
- [ ] Document loading and text extraction
- [ ] Document chunking
- [ ] Text embeddings and semantic search
- [ ] Retrieval-Augmented Generation (RAG)
- [ ] Intelligent agent-based tool selection
- [ ] LlamaIndex integration
- [ ] Streamlit user interface
- [ ] Final testing and deployment

## Project Objective

This project is developed as a practical learning and portfolio project to explore Python software development, LLM integration, prompt engineering, structured AI outputs, retrieval systems and agentic AI applications.

## Author

Developed by [Enuri Sithmini](https://github.com/enurisithmini).