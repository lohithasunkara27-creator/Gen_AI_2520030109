
# Week 3 – LLM Monitoring with MongoDB

## Problem Statement
Extend the provider-agnostic LLM client from Week 2 by tracking token usage, response time, and estimated cost for every LLM request. Store the details in MongoDB and handle temporary failures using timeouts and retries.

## Objectives
- Track input and output tokens from Gemini and Ollama.
- Measure the response time of each request.
- Estimate Gemini API cost using token rates.
- Store successful and failed request details in MongoDB.
- Use timeouts and retries to improve reliability.

## Technologies Used
- Python
- Gemini API
- Ollama
- Llama 3.2
- MongoDB Atlas
- PyMongo
- Python Requests
- Python Dotenv
- Pytest

## Project Files
- `main.py` – Runs the application and selects the AI provider.
- `llm_client.py` – Handles Gemini and Ollama requests, token tracking, latency, cost estimation, and retries.
- `usage_logger.py` – Stores LLM usage details in MongoDB.
- `test_client.py` – Tests the LLM client using a fake provider and logger.
- `requirements.txt` – Contains the required Python packages.
- `.env` – Stores the Gemini API key and MongoDB connection string.

## MongoDB Setup
1. Create a MongoDB Atlas account.
2. Create a free cluster (M0), if available.
3. Create a database user.
4. Add your current IP address under Network Access.
5. Connect to the cluster and copy the MongoDB connection string.
6. Add the Gemini API key and MongoDB connection string to the `.env` file.

**Note:** Do not upload the `.env` file or API keys to GitHub.

## Installation

Install the required packages using:

```bash
pip install -r requirements.txt
```

Required packages:
- google-genai
- requests
- python-dotenv
- pymongo
- pytest

## Run the Project

First, run the test:

```bash
python -m unittest test_client.py
```

Then start the application:

```bash
python main.py
```

Choose the provider:
- `gemini` – Uses the hosted Gemini API.
- `ollama` – Uses the local Llama 3.2 model.

For Ollama, make sure it is running and the model is downloaded:

```bash
ollama pull llama3.2
ollama run llama3.2
```

## MongoDB Output
The application creates:
- Database: `llm_monitoring`
- Collection: `api_usage`

Each usage record stores details such as provider, model, input tokens, output tokens, total tokens, latency, estimated cost, request status, attempts, and timestamp.

## Concepts Covered
- **Token Tracking:** Measures prompt and generated tokens.
- **Latency Monitoring:** Measures request time in milliseconds.
- **Cost Estimation:** Calculates estimated hosted API cost using token rates.
- **MongoDB Logging:** Stores usage details for successful requests and final failures.
- **Timeouts:** Prevents requests from waiting indefinitely.
- **Retries:** Tries selected temporary failures again with delays.
- **LLM Observability:** Helps compare usage, performance, cost, and reliability.

## Conclusion
In this week, we extended the LLM client by adding monitoring features using MongoDB. We learned how to track tokens, measure response time, estimate API cost, and handle temporary failures using timeouts and retries.
