from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="financial-ai-rag",
    version="0.1.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="Local agentic RAG system for financial stock analysis",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yukthapriya/financial-ai-rag",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
    ],
    python_requires=">=3.10",
    install_requires=[
        "python-dotenv>=1.0.0",
        "yfinance>=0.2.32",
        "pandas>=2.1.1",
        "langchain>=0.0.341",
        "chromadb>=0.4.13",
        "sentence-transformers>=2.2.2",
    ],
)