# AI Research & Study Assistant

**v0.4.0 — Document-Based AI Study Assistant**

An AI-powered academic assistant designed to help university students understand concepts, summarize study materials, generate quizzes, organize study schedules and ask questions about academic documents.

The application combines traditional Python programming, Large Language Models (LLMs), structured AI responses and Retrieval-Augmented Generation (RAG) through a modular command-line interface.

## Features

### Academic Chatbot

- Interactive AI-powered academic conversations.
- Conversation history and contextual responses.
- Academic system instructions.
- Input validation and API error handling.

### Concept Explainer

- Clear explanations of academic concepts.
- Beginner, intermediate and advanced difficulty levels.
- Practical examples and structured explanations.

### Notes Summarizer

- Generates structured summaries from study materials.
- Extracts important concepts and definitions.
- Produces concise revision material.

### Quiz Generator

- Generates multiple-choice questions from academic content.
- Provides four answer options per question.
- Includes correct answers and explanations.
- Uses Pydantic models to validate structured AI responses.

### Study Planner

- Creates personalized study schedules.
- Allocates available study hours across academic topics.
- Validates study hours, exam dates and topics.
- Uses deterministic Python logic without requiring an LLM.

### Document-Based Question Answering (RAG)

- Loads text-based PDF documents using PyPDF.
- Extracts text and preserves filename and page-number metadata.
- Handles missing, encrypted, oversized and unreadable PDF files.
- Splits documents into smaller chunks using LlamaIndex SentenceSplitter.
- Generates document and query embeddings using Gemini Embedding 2.
- Integrates Gemini with LlamaIndex through a custom embedding adapter.
- Builds an in-memory vector index.
- Retrieves semantically relevant document chunks.
- Generates answers using retrieved academic context.
- Provides source identifiers, filenames, page numbers and similarity scores.
- Reuses the document index across multiple questions.
- Supports continuous document-based question answering through the CLI toolkit.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Google Gemini API | AI answer generation and embeddings |
| Google Gen AI SDK | Gemini API integration |
| LlamaIndex Core | Document chunking, vector indexing and retrieval |
| PyPDF | PDF text extraction |
| Pydantic | Structured response validation |
| python-dotenv | Environment variable management |
| Git and GitHub | Version control |

## RAG Architecture

```text
PDF Document
     |
     v
PDF Text Extraction
     |
     v
LlamaIndex Documents + Metadata
     |
     v
Sentence-Based Chunking
     |
     v
Custom Gemini Embedding Adapter
     |
     v
In-Memory Vector Index
     |
     v
Semantic Retrieval <--- Student Question
     |
     v
Retrieved Context + Source Metadata
     |
     v
Gemini LLM
     |
     v
Document-Grounded Answer + Sources
```

### Initial RAG Configuration

| Parameter | Value |
|---|---|
| Chunk size | 512 tokens |
| Chunk overlap | 50 tokens |
| Retrieved chunks | 3 |
| Embedding model | Gemini Embedding 2 |
| Vector storage | In-memory |
| Maximum PDF size | 20 MB |

These settings provide an initial configuration for experimentation and may be adjusted to improve retrieval quality and performance.

## Project Structure

```text
AI-Study-Assistant/
|
|-- app.py
|-- toolkit.py
|-- study_planner.py
|-- config.py
|
|-- services/
|   |-- llm_service.py
|
|-- prompts/
|   |-- study_prompts.py
|
|-- tools/
|   |-- concept_explainer.py
|   |-- summarizer.py
|   |-- quiz_generator.py
|   |-- study_planner.py
|   |-- document_qa.py
|
|-- rag/
|   |-- document_loader.py
|   |-- text_processor.py
|   |-- embedding_model.py
|   |-- vector_index.py
|   |-- query_engine.py
|
|-- examples/
|-- documents/
|
|-- .env.example
|-- .gitignore
|-- requirements.txt
|-- README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/enurisithmini/AI-Study-Assistant.git
cd AI-Study-Assistant
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a local environment configuration file:

```powershell
Copy-Item .env.example .env
```

Configure the following variables:

```env
GEMINI_API_KEY=your_api_key
GEMINI_MODEL=gemini-3.8-flash
GEMINI_EMBEDDING_MODEL=gemini-embedding-2
```

Obtain a Gemini API key from Google AI Studio.

Ensure that the configured models are available to your Gemini API account.

Never commit API keys or the `.env` file to version control.

## Running the Application

### AI Study Toolkit

```powershell
python toolkit.py
```

Available options:

```text
AI STUDY TOOLKIT v0.4

1. Explain a concept
2. Summarize notes
3. Generate a quiz
4. Create a study plan
5. Run the chatbot
6. Ask questions about a PDF
7. Exit
```

### Standalone Academic Chatbot

```powershell
python app.py
```

### Standalone Study Planner

```powershell
python study_planner.py
```

## Using Document Question Answering

1. Place a text-based academic PDF inside the local documents directory or provide its filesystem path.
2. Run the AI Study Toolkit.
3. Select option 6.
4. Enter the PDF file path.
5. Wait for document processing and vector indexing.
6. Ask questions related to the document.
7. Review generated answers and retrieved source references.
8. Type back or exit to return to the main menu.

The document index is created once per document QA session and reused for subsequent questions.

### Illustrative Output

```text
Enter the path to the PDF document:
documents/sample_lecture.pdf

Processing document...
Document indexed successfully!

Enter your question:
What is supervised learning?

AI Answer:
Supervised learning uses labelled training
data to learn relationships between inputs
and expected outputs. [Source 1]

Retrieved sources:
[Source 1] sample_lecture.pdf | Page: 3
```

The output above is illustrative. Actual answers and sources depend on the supplied document.

## Testing

Individual components can be tested using the example scripts.

```powershell
python -m examples.test_document_loader
python -m examples.test_chunking
python -m examples.test_embeddings
python -m examples.test_vector_index
python -m examples.test_retrieval
python -m examples.test_rag
```

Testing covers:

- PDF loading and text extraction.
- Document metadata preservation.
- Document chunking.
- Embedding generation.
- Vector index creation.
- Semantic retrieval.
- Document-grounded question answering.
- Source reference accuracy.
- Invalid input handling.
- CLI toolkit integration.

Embedding and answer-generation tests require a working internet connection, valid API configuration and sufficient API quota.

## Current Limitations

- Supports text-based PDFs only; OCR for scanned documents is not implemented.
- Complex PDF layouts, diagrams and tables may not be extracted accurately.
- Vector indexes are stored temporarily in memory.
- Documents must be indexed again when a new document QA session starts.
- Embedding generation and AI responses depend on hosted Gemini APIs.
- Document text and questions are transmitted to the configured API provider during processing.
- API rate limits, network connectivity and service availability may affect functionality.
- The custom embedding adapter currently generates individual embedding requests.
- Semantic retrieval may return irrelevant or incomplete context.
- AI-generated answers may contain inaccuracies despite document grounding instructions.
- Source citations are not automatically verified against the original document.
- Retrieved sources are not necessarily all cited by the generation model.
- The Study Planner currently uses equal time allocation.
- Tool selection is currently manual.
- Automatic internet research is not implemented.

## Development Roadmap

- [x] Python foundations and project setup
- [x] CLI Study Planner
- [x] Gemini API integration
- [x] Academic chatbot
- [x] Concept Explainer
- [x] Notes Summarizer
- [x] Structured Quiz Generator
- [x] Integrated AI Study Toolkit
- [x] PDF document loading
- [x] Document chunking
- [x] Custom Gemini embedding adapter
- [x] LlamaIndex vector indexing
- [x] Semantic retrieval
- [x] Document-based question answering
- [x] RAG toolkit integration
- [ ] Agentic AI and automatic tool selection
- [ ] Persistent vector storage
- [ ] Improved retrieval and citation validation
- [ ] Streamlit user interface
- [ ] Application deployment

## Version History

| Version | Description |
|---|---|
| v0.1.0 | CLI Study Planner |
| v0.2.0 | Gemini-powered Academic Chatbot |
| v0.3.0 | Academic Study Toolkit |
| v0.4.0 | Document-Based AI Study Assistant |

## Author

**Enuri Sithmini**

Computer Science Undergraduate  
University of Colombo School of Computing (UCSC)

Developed as a personal learning and software engineering portfolio project exploring Python, LLM applications, Retrieval-Augmented Generation and Agentic AI.