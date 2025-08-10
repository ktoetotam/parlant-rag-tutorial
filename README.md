# AI Research Agent

A sophisticated AI agent that searches through research papers and documents using RAG (Retrieval-Augmented Generation) to provide accurate, cited responses.

## Project Structure

```
ai_research_agent/
├── main.py              # Main agent application
├── run.py               # Simple run script
├── requirements.txt     # Python dependencies
├── README.md           # This file
├── src/                # Source code
│   ├── search_tool.py  # Parlant tool for searching papers
│   ├── my_rag.py       # RAG implementation with ChromaDB
│   └── chat_with_papers.py  # Interactive chat utility
├── config/             # Configuration files
│   ├── .env            # Environment variables
│   └── parlant.toml    # Parlant configuration
├── data/               # Data storage
│   └── chroma_db/      # ChromaDB vector database
└── tests/              # Test files
    └── test_comprehensive_folder.py
```

## Features

- **Intelligent Document Search**: Uses ChromaDB for vector-based similarity search
- **PDF Processing**: Automatically extracts and indexes text from PDF files
- **Parlant Integration**: Built as a Parlant tool for natural language interactions
- **Citation Support**: Provides source citations with search results
- **Conversation Guidelines**: Smart response patterns based on user queries

## Core Components

### 1. Search Tool (`src/search_tool.py`)
- Parlant tool that interfaces with the RAG system
- Handles user queries and returns formatted results with citations
- Configurable top-k results

### 2. RAG System (`src/my_rag.py`)
- ChromaDB integration for vector storage and retrieval
- PDF text extraction using PyPDF2
- Document chunking and metadata management
- Batch document loading from directories

### 3. Main Agent (`main.py`)
- Parlant server setup and agent configuration
- Guidelines for different types of user interactions
- Tool attachment and response patterns

## Installation

1. **Set up Python virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment**:
   - Copy `config/.env.example` to `config/.env`
   - Add your OpenAI API key to `config/.env`

## Usage

### Running the Agent

1. **Start the agent server**:
   ```bash
   python run.py
   ```
   
   Or directly:
   ```bash
   python main.py
   ```

2. **Access the UI**:
   - Open http://localhost:8800 in your browser
   - Use the Parlant Sandbox UI to interact with the agent

### Adding Documents

Use the RAG system to add documents to the knowledge base:

```python
from src.my_rag import add_paper, load_papers_from_directory

# Add a single document
add_paper("Your document text here", "source_file.pdf")

# Load entire directory of PDFs and text files
load_papers_from_directory("/path/to/documents", recursive=True)
```

### Interactive Chat

Use the chat utility for direct interaction:

```bash
python src/chat_with_papers.py
```

## Configuration

### Environment Variables (`config/.env`)
```env
OPENAI_API_KEY=your_openai_api_key_here
PARLANT_HOST=localhost
PARLANT_PORT=8000
PARLANT_DEBUG=true
```

### Parlant Configuration (`config/parlant.toml`)
```toml
[modules]
search_tool = "src.search_tool"
```

## Agent Guidelines

The agent is configured with several guidelines for different interaction patterns:

1. **Greeting Response**: Introduces capabilities when users greet
2. **Document Queries**: Uses search tool for paper/document questions
3. **Research Questions**: Automatically searches before responding to research queries
4. **Technical Topics**: Triggers search for ML/AI/technical discussions

## Dependencies

- **parlant**: AI agent framework
- **chromadb**: Vector database for document storage
- **PyPDF2**: PDF text extraction
- **python-dotenv**: Environment variable management
- **openai**: LLM integration (via Parlant)

## Development

### Running Tests
```bash
python tests/test_comprehensive_folder.py
```

### Adding New Tools
1. Create tool function in `src/`
2. Register tool in agent guidelines
3. Update module imports in main.py

### Database Management
- Database stored in `data/chroma_db/`
- Use `my_rag.clear_collection()` to reset database
- Use `my_rag.get_collection_info()` for database stats

## Troubleshooting

1. **Import Errors**: Ensure `src/` directory is in Python path
2. **Database Issues**: Check `data/chroma_db/` permissions
3. **API Errors**: Verify OpenAI API key in `config/.env`
4. **Port Conflicts**: Change port in main.py if 8800 is occupied

## License

This project is part of a research and development initiative.
