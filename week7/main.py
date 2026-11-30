
import time
import torch
from transformers import (
    pipeline,
    AutoTokenizer,
    AutoModelForSeq2SeqLM
)

print("BERT vs GPT vs T5 - HR Automation")
print("----------------------------------")

# Load BERT for text classification
print("\nLoading BERT...")
bert = pipeline(
    "text-classification",
    model="distilbert/distilbert-base-uncased-finetuned-sst-2-english"
)

# Load GPT-2 for text generation
print("\nLoading GPT-2...")
gpt = pipeline(
    "text-generation",
    model="openai-community/gpt2"
)

# Load T5 for text-to-text tasks
print("\nLoading T5...")
t5_tokenizer = AutoTokenizer.from_pretrained("google-t5/t5-small")
t5_model = AutoModelForSeq2SeqLM.from_pretrained("google-t5/t5-small")

# HR sample tasks
tasks = {
    "Resume Classification": "This candidate has 3 years of Python and Java experience.",
    "HR Question Answering": "What are the benefits of employee training?",
    "Job Description Generation": "Write a job description for a Python developer.",
    "Employee Feedback Summary": "The employee is punctual, hardworking and communicates well."
}

# BERT task
print("\n1. BERT - Text Classification")
start = time.time()
result = bert(tasks["Resume Classification"])
print("Result:", result)
print("Time:", round(time.time() - start, 2), "seconds")

# GPT task
print("\n2. GPT-2 - Text Generation")
start = time.time()
result = gpt(
    tasks["Job Description Generation"],
    max_new_tokens=60,
    do_sample=False,
    pad_token_id=50256
)
print("Result:", result[0]["generated_text"])
print("Time:", round(time.time() - start, 2), "seconds")

# T5 task
print("\n3. T5 - Text Summarization")
start = time.time()
inputs = t5_tokenizer(
    "summarize: " + tasks["Employee Feedback Summary"],
    return_tensors="pt",
    max_length=512,
    truncation=True
)
with torch.no_grad():
    output = t5_model.generate(**inputs, max_new_tokens=60)

print("Result:", t5_tokenizer.decode(output[0], skip_special_tokens=True))
print("Time:", round(time.time() - start, 2), "seconds")

print("\n----------------------------------")
print("HR MODEL COMPARISON COMPLETED")
print("----------------------------------")
