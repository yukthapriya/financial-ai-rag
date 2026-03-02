import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import plotly.graph_objects as go
import plotly.express as px
from agents.financial_agent import FinancialAgent
from rag.pipeline import RAGPipeline
from data.fetcher import fetcher
from data.processor import DataProcessor
import logging

logger = logging.getLogger(__name__)

# Page configuration
st.set_page_config(
    page_title="Financial AI RAG - Stock Analysis Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        padding: 0rem 1rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .header-title {
        color: #1f77b4;
        font-size: 2.5rem;
        font-weight: bold;
        margin-bottom: 10px;
    }
    .positive {
        color: #09ab3b;
        font-weight: bold;
    }
    .negative {
        color: #d32f2f;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'agent' not in st.session_state:
    st.session_state.agent = FinancialAgent()

if 'rag' not in st.session_state:
    st.session_state.rag = RAGPipeline()

if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []

# Header
st.markdown('<div class="header-title">📈 Financial AI RAG Dashboard</div>', unsafe_allow_html=True)
st.markdown("*Intelligent Stock Analysis Powered by AI & RAG*")
st.markdown("---")

# Sidebar
with st.sidebar:
    st.header("🎯 Navigation")
    page = st.radio(
        "Select Page:",
        ["Dashboard", "Stock Analysis", "Sector Analysis", "Compare Stocks", "AI Chat", "Documentation"]
    )
    
    st.markdown("---")
    st.header("⚙️ Settings")
    
    period = st.selectbox(
        "Data Period",
        ["1mo", "3mo", "6mo", "1y", "2y", "5y"],
        index=2
    )
    
    show_technical = st.checkbox("Show Technical Indicators", value=True)
    show_fundamentals = st.checkbox("Show Fundamentals", value=True)

# ============================================================================
# PAGE: DASHBOARD
# ============================================================================
if page == "Dashboard":
    st.header("📊 Market Overview")
    
    col1, col2, col3 = st.columns(3)
    
    # Get popular stocks
    popular_stocks = ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'NVDA']
    
    try:
        stocks_data = fetcher.fetch_multiple_stocks(popular_stocks, period=period)
        
        # Calculate metrics
        metrics = []
        for symbol, df in stocks_data.items():
            if not df.empty:
                current_price = df['Close'].iloc[-1]
                prev_price = df['Close'].iloc[-2] if len(df) > 1 else current_price
                change_percent = ((current_price - prev_price) / prev_price) * 100
                metrics.append({
                    'symbol': symbol,
                    'price': current_price,
                    'change': change_percent
                })
        
        # Display top performers
        with col1:
            st.subheader("🚀 Top Performers")
            sorted_metrics = sorted(metrics, key=lambda x: x['change'], reverse=True)
            for item in sorted_metrics[:3]:
                color = "positive" if item['change'] > 0 else "negative"
                st.markdown(f"""
                    <div class="metric-card">
                        <div style="font-size: 1.2rem; font-weight: bold;">{item['symbol']}</div>
                        <div style="font-size: 0.9rem; color: #666;">
                            ${item['price']:.2f}
                        </div>
                        <div class="{color}">
                            {item['change']:+.2f}%
                        </div>
                    </div>
                """, unsafe_allow_html=True)
        
        # Display worst performers
        with col2:
            st.subheader("📉 Bottom Performers")
            for item in sorted_metrics[-3:]:
                color = "positive" if item['change'] > 0 else "negative"
                st.markdown(f"""
                    <div class="metric-card">
                        <div style="font-size: 1.2rem; font-weight: bold;">{item['symbol']}</div>
                        <div style="font-size: 0.9rem; color: #666;">
                            ${item['price']:.2f}
                        </div>
                        <div class="{color}">
                            {item['change']:+.2f}%
                        </div>
                    </div>
                """, unsafe_allow_html=True)
        
        # Display market stats
        with col3:
            st.subheader("📈 Market Stats")
            avg_return = np.mean([m['change'] for m in metrics])
            volatility = np.std([m['change'] for m in metrics])
            
            st.markdown(f"""
                <div class="metric-card">
                    <div style="margin-bottom: 15px;">
                        <div style="font-size: 0.9rem; color: #666;">Avg Return</div>
                        <div class="positive" style="font-size: 1.4rem;">
                            {avg_return:+.2f}%
                        </div>
                    </div>
                    <div style="margin-bottom: 15px;">
                        <div style="font-size: 0.9rem; color: #666;">Volatility</div>
                        <div style="font-size: 1.4rem; color: #1f77b4;">
                            {volatility:.2f}%
                        </div>
                    </div>
                    <div>
                        <div style="font-size: 0.9rem; color: #666;">Active Stocks</div>
                        <div style="font-size: 1.4rem; color: #1f77b4;">
                            {len(metrics)}
                        </div>
                    </div>
                </div>
            """, unsafe_allow_html=True)
        
        # Performance comparison chart
        st.subheader("Performance Comparison")
        df_metrics = pd.DataFrame(metrics)
        fig = px.bar(
            df_metrics,
            x='symbol',
            y='change',
            color='change',
            color_continuous_scale=['red', 'yellow', 'green'],
            title="30-Day Performance Comparison",
            labels={'change': 'Change (%)', 'symbol': 'Stock Symbol'},
            height=400
        )
        fig.update_layout(showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
        
    except Exception as e:
        st.error(f"Error loading dashboard: {str(e)}")

# ============================================================================
# PAGE: STOCK ANALYSIS
# ============================================================================
elif page == "Stock Analysis":
    st.header("🔍 Stock Analysis")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        symbol = st.text_input("Enter Stock Symbol:", value="AAPL", placeholder="e.g., AAPL, MSFT, GOOGL")
    
    with col2:
        analyze_btn = st.button("📊 Analyze", use_container_width=True)
    
    if analyze_btn or symbol:
        symbol = symbol.upper()
        
        try:
            # Fetch data
            with st.spinner(f"Fetching data for {symbol}..."):
                df = fetcher.fetch_stock_data(symbol, period=period)
                
                if df.empty:
                    st.error(f"No data found for {symbol}")
                else:
                    # Process data
                    df = DataProcessor.calculate_technical_indicators(df)
                    df = DataProcessor.calculate_returns(df)
                    
                    # Display stock info
                    col1, col2, col3, col4 = st.columns(4)
                    
                    with col1:
                        current_price = df['Close'].iloc[-1]
                        st.metric(
                            "Current Price",
                            f"${current_price:.2f}",
                            delta=None
                        )
                    
                    with col2:
                        high = df['Close'].max()
                        st.metric(
                            "52-Week High",
                            f"${high:.2f}",
                            delta=None
                        )
                    
                    with col3:
                        low = df['Close'].min()
                        st.metric(
                            "52-Week Low",
                            f"${low:.2f}",
                            delta=None
                        )
                    
                    with col4:
                        avg_volume = df['Volume'].mean()
                        st.metric(
                            "Avg Volume",
                            f"{avg_volume:,.0f}",
                            delta=None
                        )
                    
                    st.markdown("---")
                    
                    # Price chart
                    st.subheader(f"Price Chart - {symbol}")
                    
                    fig = go.Figure()
                    fig.add_trace(go.Scatter(
                        x=df.index,
                        y=df['Close'],
                        mode='lines',
                        name='Close Price',
                        line=dict(color='#1f77b4', width=2)
                    ))
                    
                    if show_technical and 'MA_20' in df.columns:
                        fig.add_trace(go.Scatter(
                            x=df.index,
                            y=df['MA_20'],
                            mode='lines',
                            name='MA 20',
                            line=dict(color='orange', dash='dash')
                        ))
                        fig.add_trace(go.Scatter(
                            x=df.index,
                            y=df['MA_50'],
                            mode='lines',
                            name='MA 50',
                            line=dict(color='red', dash='dash')
                        ))
                    
                    fig.update_layout(
                        title=f"{symbol} Price Movement",
                        xaxis_title="Date",
                        yaxis_title="Price ($)",
                        hovermode='x unified',
                        height=400,
                        template='plotly_white'
                    )
                    st.plotly_chart(fig, use_container_width=True)
                    
                    # Technical indicators
                    if show_technical:
                        st.subheader("📊 Technical Indicators")
                        
                        col1, col2, col3 = st.columns(3)
                        
                        with col1:
                            if 'RSI' in df.columns:
                                rsi = df['RSI'].iloc[-1]
                                color = "🔴" if rsi > 70 else "🟢" if rsi < 30 else "🟡"
                                st.metric("RSI (14)", f"{rsi:.2f}", delta=None)
                                if rsi > 70:
                                    st.warning("⚠️ Overbought condition")
                                elif rsi < 30:
                                    st.success("✅ Oversold condition")
                        
                        with col2:
                            if 'MACD' in df.columns:
                                macd = df['MACD'].iloc[-1]
                                signal = df['Signal'].iloc[-1]
                                st.metric("MACD", f"{macd:.4f}", delta=None)
                        
                        with col3:
                            volatility = DataProcessor.calculate_volatility(df)
                            st.metric("Volatility", f"{volatility:.4f}", delta=None)
                    
                    # Volume chart
                    st.subheader("Volume Analysis")
                    fig_volume = go.Figure()
                    fig_volume.add_trace(go.Bar(
                        x=df.index,
                        y=df['Volume'],
                        name='Volume',
                        marker_color='#1f77b4'
                    ))
                    
                    if 'Volume_MA' in df.columns:
                        fig_volume.add_trace(go.Scatter(
                            x=df.index,
                            y=df['Volume_MA'],
                            mode='lines',
                            name='Volume MA',
                            line=dict(color='red')
                        ))
                    
                    fig_volume.update_layout(
                        title=f"{symbol} Volume",
                        xaxis_title="Date",
                        yaxis_title="Volume",
                        height=300,
                        template='plotly_white'
                    )
                    st.plotly_chart(fig_volume, use_container_width=True)
                    
        except Exception as e:
            st.error(f"Error analyzing {symbol}: {str(e)}")

# ============================================================================
# PAGE: SECTOR ANALYSIS
# ============================================================================
elif page == "Sector Analysis":
    st.header("🏭 Sector Analysis")
    
    sector = st.selectbox(
        "Select Sector:",
        ["Technology", "Finance", "Healthcare", "Energy", "Consumer"]
    )
    
    if st.button("📊 Analyze Sector"):
        try:
            result = st.session_state.agent.process_query(f"Analyze {sector} sector")
            
            if 'stocks' in result['response']:
                st.subheader(f"{sector} Sector Performance")
                
                stocks_df = pd.DataFrame([
                    {'Symbol': k, 'Price': v['price'], 'Change %': v['change']}
                    for k, v in result['response'].get('stocks', {}).items()
                ])
                
                st.dataframe(stocks_df, use_container_width=True)
                
                # Chart
                fig = px.bar(
                    stocks_df,
                    x='Symbol',
                    y='Change %',
                    color='Change %',
                    color_continuous_scale=['red', 'yellow', 'green'],
                    title=f"{sector} Sector Performance",
                    height=400
                )
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.write(result['response'])
                
        except Exception as e:
            st.error(f"Error analyzing sector: {str(e)}")

# ============================================================================
# PAGE: COMPARE STOCKS
# ============================================================================
elif page == "Compare Stocks":
    st.header("⚖️ Compare Stocks")
    
    col1, col2 = st.columns(2)
    with col1:
        symbols_input = st.text_input(
            "Enter Stock Symbols (comma-separated):",
            value="AAPL, MSFT, GOOGL",
            placeholder="e.g., AAPL, MSFT, GOOGL"
        )
    
    with col2:
        compare_btn = st.button("⚖️ Compare", use_container_width=True)
    
    if compare_btn or symbols_input:
        symbols = [s.strip().upper() for s in symbols_input.split(',')]
        
        try:
            with st.spinner("Comparing stocks..."):
                stocks_data = fetcher.fetch_multiple_stocks(symbols, period=period)
                
                # Create comparison data
                comparison = {}
                for symbol, df in stocks_data.items():
                    if not df.empty:
                        current = df['Close'].iloc[-1]
                        prev = df['Close'].iloc[0]
                        change = ((current - prev) / prev) * 100
                        
                        comparison[symbol] = {
                            'Current Price': f"${current:.2f}",
                            'Period Change': f"{change:.2f}%",
                            'High': f"${df['Close'].max():.2f}",
                            'Low': f"${df['Close'].min():.2f}",
                            'Avg Volume': f"{df['Volume'].mean():,.0f}"
                        }
                
                comp_df = pd.DataFrame(comparison).T
                st.dataframe(comp_df, use_container_width=True)
                
                # Price comparison chart
                fig = go.Figure()
                
                for symbol, df in stocks_data.items():
                    if not df.empty:
                        # Normalize to percentage change
                        normalized = ((df['Close'] / df['Close'].iloc[0]) - 1) * 100
                        fig.add_trace(go.Scatter(
                            x=df.index,
                            y=normalized,
                            mode='lines',
                            name=symbol,
                            line=dict(width=2)
                        ))
                
                fig.update_layout(
                    title="Price Performance Comparison (Normalized)",
                    xaxis_title="Date",
                    yaxis_title="Change (%)",
                    hovermode='x unified',
                    height=400,
                    template='plotly_white'
                )
                st.plotly_chart(fig, use_container_width=True)
                
        except Exception as e:
            st.error(f"Error comparing stocks: {str(e)}")

# ============================================================================
# PAGE: AI CHAT
# ============================================================================
elif page == "AI Chat":
    st.header("🤖 Financial AI Assistant")
    st.write("Ask any question about stocks, sectors, or market analysis.")
    
    # Chat history
    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.write(message["content"])
    
    # Input
    user_input = st.chat_input("Ask a question about stocks...", key="chat_input")
    
    if user_input:
        # Display user message
        with st.chat_message("user"):
            st.write(user_input)
        
        st.session_state.chat_history.append({
            "role": "user",
            "content": user_input
        })
        
        # Get AI response
        with st.spinner("Thinking..."):
            try:
                result = st.session_state.agent.process_query(user_input)
                response_text = str(result.get('response', 'No response'))
                
                with st.chat_message("assistant"):
                    st.write(response_text)
                
                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": response_text
                })
                
            except Exception as e:
                error_msg = f"Error: {str(e)}"
                with st.chat_message("assistant"):
                    st.error(error_msg)
                
                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": error_msg
                })

# ============================================================================
# PAGE: DOCUMENTATION
# ============================================================================
elif page == "Documentation":
    st.header("📚 Documentation")
    
    st.markdown("""
    ## Financial AI RAG System
    
    ### What is this?
    This is an intelligent stock analysis system powered by:
    - **AI Agent**: Processes natural language queries and executes financial analysis tasks
    - **RAG (Retrieval-Augmented Generation)**: Retrieves relevant financial context for informed responses
    - **Technical Analysis**: Calculates indicators like RSI, MACD, Moving Averages
    - **Real-time Data**: Fetches current stock prices and historical data
    
    ### Features
    - 📊 **Dashboard**: Real-time market overview
    - 🔍 **Stock Analysis**: Detailed technical and fundamental analysis
    - 🏭 **Sector Analysis**: Compare stocks within sectors
    - ⚖️ **Stock Comparison**: Compare multiple stocks side-by-side
    - 🤖 **AI Chat**: Ask questions in natural language
    
    ### How to Use
    1. **Dashboard**: View market overview and top performers
    2. **Stock Analysis**: Enter a stock symbol to see detailed analysis
    3. **Sector Analysis**: Analyze performance of stocks in specific sectors
    4. **Compare Stocks**: Enter multiple symbols to compare performance
    5. **AI Chat**: Ask the AI assistant about stocks and market trends
    
    ### Technical Stack
    - **Frontend**: Streamlit (Python)
    - **Backend**: FastAPI / Python
    - **Data Source**: Yahoo Finance (real-time)
    - **Vector DB**: Chroma (RAG)
    - **Embeddings**: Sentence Transformers
    - **LLM**: Open-source models via Ollama
    - **Analysis**: Pandas, NumPy, TA-Lib
    
    ### Indicators Explained
    - **RSI (Relative Strength Index)**: Momentum oscillator (0-100). >70 = Overbought, <30 = Oversold
    - **MACD (Moving Average Convergence Divergence)**: Trend following momentum indicator
    - **Moving Averages**: MA 20 = short-term, MA 50 = medium-term, MA 200 = long-term
    - **Volume**: Trading activity. High volume = strong conviction
    
    ### Disclaimer
    This tool is for educational purposes. Always consult with financial advisors before making investment decisions.
    """)
    
    st.markdown("---")
    st.markdown("📧 **Contact**: For issues or suggestions, open an issue on GitHub")