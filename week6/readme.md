
# Week 6 – Generative AI Programming Practical

## Title
Golden Question Set and First Baseline Evaluation Using Llama 3.2

## Problem Statement
Evaluate a Large Language Model using a set of questions with expected answers, keywords, and reference sources. The program compares the model's answers with the expected keywords and generates a baseline evaluation report.

## Objectives
- Create a Golden Question Set with questions and expected answers.
- Use the Llama 3.2 model through Ollama.
- Generate answers for the questions using the LLM.
- Compare generated answers with expected keywords.
- Calculate keyword coverage scores.
- Save evaluation results in a CSV file.
- Create the first baseline release as v0.1.

## Technologies Used
- Python
- Ollama
- Llama 3.2
- Visual Studio Code
- JSON
- CSV
- Requests Library

## Project Files
- `main.py` – Sends questions to Llama 3.2, evaluates answers, and generates the baseline report.
- `golden_set.json` – Stores questions, expected answers, keywords, and source links.
- `requirements.txt` – Contains the required Python package.
- `baseline_results.csv` – Automatically generated file containing evaluation results.

## Project Structure

```text
week6/
│
├── golden_set.json
├── main.py
├── requirements.txt
└── baseline_results.csv
```

## Setup Instructions

1. Install Ollama.
2. Check the Ollama version:

```bash
ollama --version
```

3. Download the Llama 3.2 model:

```bash
ollama pull llama3.2
```

4. Open Visual Studio Code.
5. Create a folder named `week6`.
6. Create `main.py`, `requirements.txt`, and `golden_set.json`.

## Golden Question Set

The `golden_set.json` file contains 30 questions (Q001–Q030) covering topics such as:

- Tokenization and token types
- BPE, WordPiece, and SentencePiece
- Input and output tokens
- LLM API cost and rate limits
- Context windows
- Autoregressive generation
- Greedy decoding and sampling
- Temperature, Top-K, and Top-P
- Embeddings and token IDs
- Positional encoding and RoPE
- Transformers and next-token prediction

Each question contains:
- Question ID
- Question
- Expected answer
- Keywords
- Source link

## Install Required Package

Add the following package to `requirements.txt`:

```text
requests
```

Install it using:

```bash
pip install -r requirements.txt
```

## Run the Project

Make sure Ollama is running, then execute:

```bash
python main.py
```

The program sends all questions to the Llama 3.2 model and evaluates its responses.

## Evaluation Process

1. Load the Golden Question Set from JSON.
2. Send each question to the Llama 3.2 model.
3. Receive the generated answer.
4. Compare the answer with the expected keywords.
5. Calculate the keyword coverage score.
6. Assign a status:
   - **PASS:** Score is 60% or above.
   - **REVIEW:** Score is below 60%.
   - **ERROR:** Request fails.
7. Save the results in a CSV file.
8. Display the final baseline evaluation summary.

## Output Files

The program automatically creates:

`baseline_results.csv`

It contains:
- Question ID
- Question
- Expected Answer
- LLM Answer
- Matched Keywords
- Missing Keywords
- Score
- Status
- Source
- Model
- Release Version

## Expected Output

The terminal displays:
- Total number of questions
- Model name
- Generated answers
- Expected answers
- Matched and missing keywords
- Individual scores and status
- Average keyword coverage
- Number of passed, review, and failed requests
- Evaluation date

At the end, the program displays:

`BASELINE RUN COMPLETED!`

`Release v0.1 created successfully.`

## Concepts Covered
- **Golden Question Set:** A collection of questions with expected answers and sources.
- **LLM Evaluation:** Checking the quality of generated answers.
- **Keyword-Based Scoring:** Measuring how many expected keywords appear in an answer.
- **Baseline Evaluation:** Recording the first evaluation results.
- **CSV Reporting:** Saving evaluation results in a structured file.
- **Release Versioning:** Labeling the first baseline as v0.1.

## Conclusion
In this practical, we created a Golden Question Set containing 30 questions and evaluated the Llama 3.2 model using Ollama. We calculated keyword coverage scores, identified answers that needed review, and saved the results in a CSV file. Finally, we created our first baseline evaluation release, v0.1.
