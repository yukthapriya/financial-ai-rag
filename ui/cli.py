import typer
from typing import Optional, List
import json
from agents.financial_agent import FinancialAgent
from rag.pipeline import RAGPipeline
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = typer.Typer(help="Financial AI RAG System - Analyze stocks with AI")

# Initialize agent
agent = FinancialAgent()
rag = RAGPipeline()

@app.command()
def analyze(
    symbol: str = typer.Argument(..., help="Stock symbol (e.g., AAPL)"),
    period: str = typer.Option("1y", help="Data period (1mo, 3mo, 1y, etc.)")
):
    """Analyze a stock"""
    typer.echo(f"Analyzing {symbol}...")
    result = agent.process_query(f"Analyze {symbol}")
    typer.echo(json.dumps(result, indent=2, default=str))

@app.command()
def compare(
    symbols: List[str] = typer.Argument(..., help="Stock symbols to compare")
):
    """Compare multiple stocks"""
    typer.echo(f"Comparing {', '.join(symbols)}...")
    result = agent.process_query(f"Compare {' vs '.join(symbols)}")
    typer.echo(json.dumps(result, indent=2, default=str))

@app.command()
def sector(
    sector_name: str = typer.Argument(..., help="Sector name (technology, finance, etc.)")
):
    """Analyze a sector"""
    typer.echo(f"Analyzing {sector_name} sector...")
    result = agent.process_query(f"Analyze {sector_name} sector")
    typer.echo(json.dumps(result, indent=2, default=str))

@app.command()
def info(
    symbol: str = typer.Argument(..., help="Stock symbol")
):
    """Get stock information"""
    typer.echo(f"Getting info for {symbol}...")
    result = agent.process_query(f"Get info about {symbol}")
    typer.echo(json.dumps(result, indent=2, default=str))

@app.command()
def query(
    q: str = typer.Argument(..., help="Natural language query")
):
    """Ask a natural language question"""
    typer.echo(f"Processing: {q}")
    result = agent.process_query(q)
    typer.echo(json.dumps(result, indent=2, default=str))

@app.command()
def interactive():
    """Start interactive mode"""
    typer.echo("Financial AI RAG System - Interactive Mode")
    typer.echo("Type 'exit' to quit, 'help' for commands")
    
    while True:
        try:
            user_input = typer.prompt("You")
            
            if user_input.lower() == "exit":
                typer.echo("Goodbye!")
                break
            
            if user_input.lower() == "help":
                typer.echo("""
Available commands:
- analyze SYMBOL: Analyze a stock
- compare SYMBOL1 SYMBOL2 ...: Compare stocks
- sector SECTOR_NAME: Analyze a sector
- info SYMBOL: Get stock information
- query TEXT: Ask a natural language question
- history: Show conversation history
- clear: Clear history
                """)
                continue
            
            if user_input.lower() == "history":
                history = agent.get_conversation_history()
                typer.echo("\n=== Conversation History ===")
                for msg in history:
                    typer.echo(f"{msg['role'].upper()}: {msg['content'][:100]}...")
                continue
            
            if user_input.lower() == "clear":
                agent.reset_history()
                typer.echo("History cleared")
                continue
            
            result = agent.process_query(user_input)
            typer.echo(f"\nAssistant: {json.dumps(result, indent=2, default=str)}\n")
            
        except KeyboardInterrupt:
            typer.echo("\nGoodbye!")
            break
        except Exception as e:
            typer.echo(f"Error: {str(e)}")

@app.command()
def test():
    """Run system test"""
    typer.echo("Running system tests...")
    
    try:
        typer.echo("✓ Agent initialized")
        
        # Test basic query
        result = agent.process_query("Analyze AAPL")
        typer.echo("✓ Query processing works")
        
        # Test RAG
        rag.add_financial_context("TEST", ["Test document"])
        typer.echo("✓ RAG pipeline works")
        
        typer.echo("\n✓ All tests passed!")
    except Exception as e:
        typer.echo(f"✗ Test failed: {str(e)}")

if __name__ == "__main__":
    app()