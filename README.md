# Financial AI RAG System

A local, agentic Retrieval-Augmented Generation (RAG) system for comprehensive financial stock analysis using AI.

## Features

- **Local Processing**: No cloud dependencies, run entirely on your machine
- **Agentic Architecture**: Autonomous decision-making and multi-step analysis
- **RAG Pipeline**: Retrieval-Augmented Generation for informed responses
- **Real-time Data**: Fetch current stock data from Yahoo Finance
- **Technical Analysis**: Calculate technical indicators (RSI, MACD, Bollinger Bands)
- **Financial Metrics**: Calculate P/E ratios, ROE, ROA, debt ratios, etc.
- **Natural Language Queries**: Ask questions in plain English
- **Interactive CLI**: Command-line interface for easy interaction

## System Architecture

```
┌─────────────────────────────────────────────────────────┐
│                   User Interface (CLI)                  │
└──────────────────┬──────────────────────────────────────┘
                   │
┌──────────────────┴──────────────────────────────────────┐
│            Financial Agent (Intent Processing)          │
├──────────────────────────────────────────────────────────┤
│  - Intent Recognition                                    │
│  - Tool Selection                                        │
│  - Response Orchestration                               │
└──────────────────┬──────────────────────────────────────┘
                   │
      ┌────────────┼────────────┐
      │            │            │
┌─────┴──────┐ ┌──┴───────┐ ┌──┴────────────┐
│   RAG      │ │  Tools   │ │  Data Fetcher │
│ Pipeline   │ │ (Analysis)│ │  & Processor  │
└─────┬──────┘ └──┬───────┘ └──┬────────────┘
      │           │            │
      └───┬───────┴────────────┘
          │
┌─────────┴─────────────────────────────────┐
│  Vector DB  │  Local Storage  │  External │
│  (Chroma)   │  (JSON/CSV)     │  APIs     │
└───────────────────────────────────────────┘
```

## Installation

### Prerequisites
- Python 3.10+
- pip or conda

### Step 1: Clone the Repository
```bash
git clone https://github.com/yourusername/financial-ai-rag.git
cd financial-ai-rag
```

### Step 2: Create Virtual Environment
```bash
# Using venv
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment
```bash
# Copy the example env file
cp .env.example .env

# Edit .env with your settings
# (Optional: Add API keys for enhanced functionality)
```

### Step 5: Create Necessary Directories
```bash
mkdir -p data/stocks data/vector_db logs
```

## Usage

### Interactive Mode
```bash
python main.py interactive
```

Then you can use commands like:
```
You: analyze AAPL
You: compare AAPL MSFT GOOGL
You: sector technology
You: info AAPL
You: help
You: history
You: exit
```

### Command Line Mode

#### Analyze a Stock
```bash
python -m ui.cli analyze AAPL
```

#### Compare Multiple Stocks
```bash
python -m ui.cli compare AAPL MSFT GOOGL AMZN
```

#### Analyze a Sector
```bash
python -m ui.cli sector technology
```

#### Get Stock Information
```bash
python -m ui.cli info AAPL
```

#### Natural Language Query
```bash
python -m ui.cli query "Which tech stocks have the best performance this quarter?"
```

### Python API

```python
from agents.financial_agent import FinancialAgent
from rag.pipeline import RAGPipeline

# Initialize
rag = RAGPipeline()
agent = FinancialAgent(rag)

# Process queries
result = agent.process_query("Analyze AAPL")
print(result)

# Access conversation history
history = agent.get_conversation_history()
```

## Configuration

Edit `.env` file to customize:

- **API Keys**: Alpha Vantage, Finnhub (optional for enhanced data)
- **LLM Settings**: Model type, temperature, max tokens
- **Vector DB**: Persistence directory
- **Data**: Cache expiry, storage location
- **Agent**: Max iterations, verbose mode
- **Logging**: Log level, log file location

## Project Structure

```
financial-ai-rag/
├── config/              # Configuration management
├── data/                # Data fetching and processing
├── embeddings/          # Text embeddings
├── rag/                 # RAG pipeline components
├── agents/              # Agent logic and tools
├── tools/               # Financial analysis tools
├── ui/                  # User interfaces (CLI, Web)
├── tests/               # Unit and integration tests
├── logs/                # Application logs
└── main.py              # Entry point
```

## Key Components

### 1. Data Fetcher (`data/fetcher.py`)
- Fetch real-time and historical stock data
- Company information and fundamentals
- Multi-stock queries

### 2. Data Processor (`data/processor.py`)
- Calculate technical indicators
- Process returns and volatility
- Generate summary statistics

### 3. RAG Pipeline (`rag/pipeline.py`)
- Vector database management
- Document retrieval
- Context-aware responses

### 4. Financial Agent (`agents/financial_agent.py`)
- Intent recognition
- Tool orchestration
- Multi-step analysis workflows

### 5. Analysis Tools (`tools/analysis.py`)
- Stock analysis
- Comparative analysis
- Sector performance tracking

### 6. CLI Interface (`ui/cli.py`)
- Interactive and command-line modes
- Natural language queries
- Result formatting

## Example Queries

```
"Analyze Apple's stock performance"
"Compare Tesla and NIO stocks"
"What's the best performing technology stock?"
"Show me tech sector trends"
"Get information about Microsoft"
"Which S&P 500 companies are undervalued?"
"Analyze sector rotation in the market"
```

## Testing

Run tests with pytest:
```bash
pytest tests/ -v
pytest tests/ -v --cov=.  # With coverage
```

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see LICENSE file for details.

## Roadmap

- [ ] Web UI (Streamlit)
- [ ] Machine learning-based price prediction
- [ ] Portfolio optimization
- [ ] Real-time alerts
- [ ] Multi-language support
- [ ] Mobile app
- [ ] Advanced NLP for news sentiment analysis
- [ ] Integration with more data sources

## Support

For issues and questions:
1. Check existing GitHub issues
2. Create a new issue with detailed description
3. Include error messages and system info

## Disclaimer

This system is for educational and research purposes. It should not be used as the sole basis for investment decisions. Always consult with financial advisors and conduct your own research.

## Authors

- Your Name (@yourusername)

## Acknowledgments

- Yahoo Finance for stock data
- Hugging Face for embeddings
- Chroma for vector database
- LangChain for RAG utilities