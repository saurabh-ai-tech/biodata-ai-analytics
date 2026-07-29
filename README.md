# Biodata AI Analytics

Biodata AI Analytics is an AI-powered analytics assistant for querying MongoDB data using natural language. It combines FastAPI, LangGraph, and Google Gemini to turn a user question into a validated MongoDB query, execute it, and return structured analytics, charts, and insights.

## Features

- Natural-language question handling through a LangGraph workflow
- Schema-aware query generation for MongoDB
- Query validation before execution
- KPI, statistics, insight, and chart generation
- FastAPI endpoints for chat, analytics, schema, and health checks
- Conversation memory support for multi-turn workflows

## Project Structure

- app/api/routes/ - FastAPI routes for chat, analytics, schema, and health
- app/agents/ - LLM-based agents for intent, schema, context, query generation, and validation
- app/services/ - MongoDB execution, analytics, statistics, chart, and insight services
- app/graph/ - LangGraph workflow definition and state management
- app/database/ - MongoDB connection and collection helpers
- app/llm/ - LLM integration, currently using Google Gemini

## Tech Stack

- Python 3.13+
- FastAPI
- LangGraph
- LangChain
- Pydantic
- MongoDB / PyMongo
- Google Gemini API

## Prerequisites

Before running the project, make sure you have:

- Python 3.13 or newer
- A MongoDB instance running
- A Google Gemini API key

## Environment Variables

Create a .env file in the project root with values similar to:

```env
APP_NAME=biodata-ai-analytics
DEBUG=true
API_VERSION=v1

MONGODB_URI=mongodb://localhost:27017
DATABASE_NAME=your_database_name
GOOGLE_API_KEY=your_google_api_key
```

## Installation

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

## Running the Application

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

The API will be available at:

- http://127.0.0.1:8000/docs for Swagger UI

## API Endpoints

Common endpoints include:

- POST /chat - Send a natural-language question to the analytics workflow
- GET /health - Health check
- GET /schema - Retrieve schema information
- GET /analytics - Analytics-related endpoints

## Example Usage

Send a request to the chat endpoint:

```bash
curl -X POST "http://127.0.0.1:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{"message":"How many blogs are in the database?"}'
```

## Notes

- This project is designed for local development and experimentation.
- The workflow can be extended with additional agents, services, or visualization types.
- Ensure your MongoDB connection and API credentials are configured correctly before running queries.
