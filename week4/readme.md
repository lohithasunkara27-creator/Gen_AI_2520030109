
# Week 4 – Tokenizer Lab

## Title
Comparison of BPE, WordPiece and SentencePiece Tokenizers

## Aim
To implement and compare three subword tokenization methods (BPE, WordPiece and SentencePiece) using English, Telugu and Hindi text.

## Objectives
- Understand why tokenization is needed in language models.
- Learn the difference between word-level and subword-level tokenization.
- Run pretrained tokenizers.
- Compare token pieces and token counts for English, Telugu and Hindi.
- Understand why different tokenizers produce different token counts.

## Technologies Used
- Python 3.10 or later
- Visual Studio Code
- Hugging Face Transformers
- SentencePiece
- Pretrained tokenizer models

## Tokenizers Used
1. **BPE (GPT-2):** Builds subword units by merging frequently occurring symbol pairs.
2. **WordPiece (Multilingual BERT):** Splits words into smaller pieces when the complete word is not in its vocabulary.
3. **SentencePiece (XLM-R):** Learns subword units directly from raw text.

## Project Files
- `tokenizer_comparison.py` – Contains the code to load and compare the tokenizers.
- `requirements.txt` – Contains the required Python libraries.

## Installation

Activate the existing virtual environment in the VS Code terminal:

```bash
..\.MyEnv\Scripts\Activate.ps1
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

## Requirements

Add the following packages to `requirements.txt`:

```text
transformers
sentencepiece
```

## Run the Project

Execute the following command:

```bash
python tokenizer_comparison.py
```

The program loads the three pretrained tokenizers and compares their results using the same English, Telugu and Hindi sentences.

## Expected Output

The program displays:
- Language name
- Input text
- Token pieces
- Token IDs
- Total token count

The output contains results for all three tokenizers.

## Concepts Covered
- **Tokenization:** Converting text into smaller units called tokens.
- **BPE:** Merging frequently occurring adjacent symbol pairs.
- **WordPiece:** Splitting words into subword pieces.
- **SentencePiece:** Learning subword units directly from raw text.
- **Token IDs:** Numeric values assigned to tokens.
- **Token Count:** Total number of tokens produced for a sentence.

## Conclusion
In this practical, we compared BPE, WordPiece and SentencePiece tokenizers using English, Telugu and Hindi text. We observed how different tokenizers split the same text into tokens and produce different token counts.
