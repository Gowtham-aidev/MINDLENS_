# MindLens - AI-Powered Digital Diary

MindLens is your private, AI-powered digital diary that automatically detects emotions, tags context, stores embeddings for powerful search, and lets you query your life with RAG (Retrieval-Augmented Generation).

## Features

- **🧠 Emotion Detection**: Automatically detects emotions in your diary entries using a fine-tuned BERT model
- **🏷️ Context Tagging**: Identifies topics and contexts in your writing using SpaCy
- **🔍 Semantic Search**: Find entries using natural language queries with FAISS vector search
- **🤖 AI Summaries**: Get insights about patterns in your thoughts and feelings using Google Gemini
- **🔒 Privacy-First**: All processing happens locally on your device (except for AI summaries)

## Quick Start

### 1. Setup (One-time)

Run the setup script to install all dependencies:

```bash
# Windows
run_setup.bat

# Or manually
python setup.py
```

### 2. Run the Application

#### Web Interface (Recommended)
```bash
# Windows
run_app.bat

# Or manually
streamlit run app.py
```

#### Command Line Interface
```bash
python main.py
```

## Model Paths

The application uses the following pre-trained models:

- **Emotion Model**: `BERT_FINE_TURNED_EMOTION_DECTION_USING_TEXT/`
- **Context Model**: `spacy_model_context/model/`
- **Embedding Model**: `bert_model_offilne/`

## Configuration

Edit `config.py` to customize:

- Model paths
- Vector store backend (FAISS or ChromaDB)
- LLM backend (Gemini, OpenAI, Ollama, or none)
- API keys

## Usage Examples

### Adding Entries
```python
from main import MindLensApp

app = MindLensApp()

# Add a diary entry
result = app.process_entry(
    text="I had a great day at work today! My presentation went well and I got positive feedback.",
    date="2024-01-15"  # Optional, defaults to today
)

print(f"Detected emotions: {result['emotions']}")
print(f"Context tags: {result['tags']}")
print(f"Sentiment: {result['sentiment']}")
```

### Searching Entries
```python
# Search for entries
results = app.search_entries(
    query="happy moments at work",
    top_k=5,
    filter_emotions=["joy", "excitement"],
    filter_tags=["work"]
)

for result in results:
    print(f"[{result['date']}] {result['text']}")
    print(f"Emotions: {result['emotions']}")
    print(f"Tags: {result['tags']}")
```

### AI Summaries
```python
# Get AI-powered summary
summary = app.get_ai_summary(
    query="How have I been feeling about work lately?",
    top_k=10
)
print(summary)
```

## Web Interface

The Streamlit web interface provides:

1. **Add Entry**: Write and process new diary entries
2. **Search Entries**: Find entries using natural language
3. **AI Summary**: Get AI-powered insights about your entries
4. **Statistics**: View system information and model status

## Technical Details

### Architecture
- **Emotion Detection**: Fine-tuned BERT model for multi-label emotion classification
- **Context Tagging**: SpaCy-based text categorization for topic detection
- **Embeddings**: Sentence-BERT for semantic similarity
- **Vector Store**: FAISS for efficient similarity search
- **LLM**: Google Gemini for AI-powered summaries

### Dependencies
- PyTorch >= 2.0.0
- Transformers >= 4.30.0
- Sentence-Transformers >= 2.2.0
- SpaCy >= 3.7.0
- FAISS-CPU >= 1.7.4
- Google Generative AI >= 0.3.0
- Streamlit >= 1.25.0

## Data Storage

- **FAISS Index**: `data/faiss_index.faiss`
- **Metadata**: `data/faiss_meta.jsonl`
- **Entries**: `data/entries.jsonl`

## Troubleshooting

### Common Issues

1. **Model Loading Errors**: Ensure all model paths in `config.py` are correct
2. **Import Errors**: Run `python setup.py` to install dependencies
3. **Memory Issues**: The models require significant RAM (4GB+ recommended)

### Version Compatibility

- Python 3.8+ required
- Some warnings about model versions are normal and don't affect functionality

## Privacy & Security

- All diary entries are stored locally
- Only AI summaries use external API (Google Gemini)
- No data is sent to external servers except for summary generation
- You can disable AI summaries by setting `LLM_BACKEND = "none"` in `config.py`

## License

This project is for personal use. Please respect the licenses of the underlying models and libraries.

## Support

For issues or questions:
1. Check the troubleshooting section
2. Verify all model paths are correct
3. Ensure all dependencies are installed
4. Check that you have sufficient system resources (RAM, disk space)
