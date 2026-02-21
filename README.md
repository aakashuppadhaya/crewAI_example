# 🤖 Agentic ELT Pipeline Builder

[![Python 3.11](https://img.shields.io/badge/python-3.11-blue.svg)](https://www.python.org/downloads/release/python-3110/)
[![CrewAI](https://img.shields.io/badge/CrewAI-Multi--Agent-orange)](https://www.crewai.com/)
[![Groq](https://img.shields.io/badge/Groq-Llama_3.1_8B-black)](https://groq.com/)
[![FastMCP](https://img.shields.io/badge/FastMCP-Tool_Integration-green)](https://github.com/jlowin/fastmcp)

An autonomous, multi-agent AI system that translates natural language requirements into production-ready, validated SQL data pipelines.

## 📖 Table of Contents
- [About the Project](#about-the-project)
- [Architecture & Workflow](#architecture--workflow)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Getting Started (Installation)](#getting-started)
- [Usage](#usage)

## 🎯 About the Project
Writing complex ETL/ELT pipelines often involves hunting down table schemas, matching business logic, writing SQL, and testing execution plans. This project automates that entire lifecycle using **Agentic AI**. 

You simply provide a plain-English request (e.g., *"Calculate the 30-day rolling average of sales per region"*), and a specialized crew of AI agents collaborate to find the right tables, write the SQL code, and physically test the query against a database to ensure syntax validity before delivering the final result.

## 🧠 Architecture & Workflow
The system utilizes a sequential, 3-agent orchestration flow powered by the CrewAI framework.



1. **Agent 1: Data Mapping Specialist (RAG)**
   - Takes the user's natural language requirement.
   - Uses a custom **Retrieval-Augmented Generation (RAG)** tool to search a local `ChromaDB` vector database containing the data warehouse DDLs/schemas.
   - Outputs a strict Source-to-Target mapping document.

2. **Agent 2: Senior Data Engineer (SQL Builder)**
   - Receives the mapping document and the original requirement.
   - Writes highly optimized, dialect-specific SQL (utilizing CTEs, Window Functions, etc.).

3. **Agent 3: Lead QA Engineer (MCP Validator)**
   - Receives the raw SQL code.
   - Connects to a local SQLite database using the **Model Context Protocol (MCP)** via a custom `FastMCP` server.
   - Runs an `EXPLAIN QUERY PLAN` to validate syntax and column references.
   - *The Feedback Loop:* If it fails, it returns the exact database error to the Engineer to rewrite. If it passes, it outputs the final, validated SQL code.

## 🛠 Tech Stack
- **Orchestration:** [CrewAI](https://www.crewai.com/) (with LiteLLM router)
- **LLM / Inference:** Groq API (`llama-3.1-8b-instant`) for blazing-fast, high-token reasoning without strict rate limits.
- **RAG / Vector Database:** ChromaDB (Local).
- **Tooling:** FastMCP (Model Context Protocol standard) for secure database interactions.

## 📁 Project Structure
```text
agentic-elt-builder/
├── schemas/
│   └── snowflake_ddls.sql    # Mock database schemas for RAG ingestion
├── src/
│   ├── rag_setup.py          # Script to chunk/embed schemas into ChromaDB
│   └── mcp_server.py         # FastMCP server for SQL execution/validation
├── chroma_db/                # Local vector database storage (Generated)
├── .env                      # Environment variables (Ignored by Git)
├── .gitignore                # Git ignore rules
└── main.py                   # The main CrewAI orchestration script





🚀 Getting Started

To run this project locally, follow these steps. (Note: This project is optimized for Python 3.11, particularly on macOS Apple Silicon).
Prerequisites

    Python 3.11

    A free API key from Groq Console

Installation

    Clone the repository:
    Bash

    git clone [https://github.com/yourusername/crewAI_example.git](https://github.com/yourusername/crewAI_example.git)
    cd crewAI_example

    Create and activate a virtual environment:
    Bash

    python3.11 -m venv venv
    source venv/bin/activate

    Install dependencies:
    Bash

    pip install crewai "crewai-tools[mcp]" litellm chromadb fastmcp

    Set up Environment Variables:
    Create a .env file in the root directory and add your Groq API key:
    Plaintext

    GROQ_API_KEY=your_groq_api_key_here

💻 Usage

Step 1: Build the Knowledge Base
Run the RAG setup script to ingest the mock DDLs into the local ChromaDB vector database. You only need to run this once.
Bash

python src/rag_setup.py

Step 2: Execute the Multi-Agent Pipeline
Run the main orchestrator. The FastMCP server will automatically spin up in the background when the QA agent is ready to test the code.
Bash

python main.py

Example Interaction:
Plaintext

Welcome to the Agentic ELT Builder (Powered by Groq)!

Enter your ETL/SQL requirement: Write a query to calculate the total amount of completed sales by region using a CTE.

Starting the Agentic ELT Workflow...

(Watch the terminal as the agents fetch the schema, write the SQL, validate the execution plan, and output the final result!)


***

















