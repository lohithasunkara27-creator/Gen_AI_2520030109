
# Week 5 – Token Economics

## Title
Cost and Rate-Limit Budgeting Before Building an LLM Feature

## Problem Statement
Before building an LLM-powered feature, we need to estimate its token usage, expected API cost, and traffic requirements. This project develops a Python budgeting tool to calculate usage and cost, check RPM and TPM limits, and determine whether the feature is within the configured budget.

## Objectives
- Understand input tokens, output tokens, and total tokens.
- Estimate daily and monthly token consumption.
- Calculate API cost using input and output token prices.
- Check Requests Per Minute (RPM) and Tokens Per Minute (TPM).
- Apply a safety margin to usage estimates.
- Check daily and monthly budget limits.
- Generate a go/no-go recommendation before building an LLM feature.

## Technologies Used
- Python
- Visual Studio Code
- Python Dotenv
- Python Dataclasses
- Unittest

## Project Files
- `budget.py` – Calculates token usage, estimated cost, and capacity checks.
- `test_budget.py` – Tests the budget calculations and limits.
- `.env` – Stores the planning assumptions and budget values.
- `requirements.txt` – Contains the required Python package.

## Project Structure

```text
TokenEconomics/
│
├── .env
├── budget.py
├── test_budget.py
└── requirements.txt
```

## Setup Instructions

1. Create a folder named `TokenEconomics`.
2. Open the folder in Visual Studio Code.
3. Create the required project files.
4. Create a virtual environment:

```bash
python -m venv .venv
```

5. Activate the virtual environment.

For Windows:

```bash
.venv\Scripts\activate
```

For macOS/Linux:

```bash
source .venv/bin/activate
```

## Install Required Package

Add this package to `requirements.txt`:

```text
python-dotenv
```

Install it using:

```bash
pip install -r requirements.txt
```

## Configuration

Add the planning values to the `.env` file:

```env
INPUT_PRICE_PER_MILLION=0.30
OUTPUT_PRICE_PER_MILLION=1.20

REQUESTS_PER_DAY=2000
AVG_INPUT_TOKENS=1200
AVG_OUTPUT_TOKENS=300
PEAK_REQUESTS_PER_MINUTE=30

RPM_LIMIT=60
TPM_LIMIT=100000

MONTHLY_BUDGET_USD=50
DAILY_BUDGET_USD=2
SAFETY_MARGIN_PERCENT=20
```

These are illustrative values. Actual prices and provider limits should be checked for the selected model and account.

## Run the Project

Execute the following command:

```bash
python budget.py
```

The program generates a Token Economics Report containing:
- Input tokens per day
- Output tokens per day
- Total tokens per day
- Estimated daily cost
- Estimated monthly cost
- Peak RPM with safety margin
- Peak TPM with safety margin
- Budget and capacity check results

## Expected Output

Using the sample values, the approximate results are:

| Metric | Expected Value |
|---|---:|
| Input tokens/day | 2,400,000 |
| Output tokens/day | 600,000 |
| Total tokens/day | 3,000,000 |
| Daily estimated cost | $1.44 |
| Monthly estimated cost | $43.20 |
| Peak RPM with margin | 36 |
| Peak total TPM with margin | 54,000 |

The recommendation is **WITHIN configured planning limits** for the sample assumptions.

## Run Automated Tests

Execute:

```bash
python -m unittest test_budget.py
```

The tests check:
- Cost estimation
- RPM and TPM capacity
- RPM limit failure
- Monthly budget failure

Expected result: All four tests should pass.

## What-If Analysis

Change one assumption at a time and run the program again.

- Increase requests per day to observe the cost increase.
- Increase input tokens to check the effect of longer context.
- Increase output tokens to observe output cost.
- Increase peak requests per minute to test capacity limits.
- Reduce prompt size to reduce input token usage.
- Reduce repeated model calls through caching to reduce cost and rate-limit pressure.

## Concepts Covered
- **Token Budgeting:** Forecasts input and output token consumption.
- **Cost Estimation:** Calculates expected API spending.
- **RPM:** Requests allowed per minute.
- **TPM:** Tokens allowed per minute.
- **Safety Margin:** Provides room for estimation errors and traffic changes.
- **Budget Thresholds:** Checks daily and monthly spending limits.
- **What-If Analysis:** Studies how changes in assumptions affect cost and capacity.
- **Pre-Build Decision:** Helps decide whether to build or redesign a feature.

## Conclusion
In this practical, we developed a Python-based token budget planner. We learned how to estimate token usage, calculate API costs, check RPM and TPM limits, apply safety margins, and perform what-if analysis before implementing an LLM-powered feature.
