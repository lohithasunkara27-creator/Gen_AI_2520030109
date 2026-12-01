
# Week 8 – Scaled Dot-Product Attention and Multi-Head Attention Using PyTorch

## Overview
In this practical, we learn how attention works using PyTorch.

The program uses Query, Key, and Value tensors to calculate attention. It also explains how Multi-Head Attention works using multiple attention heads.

## Objectives
- Understand Scaled Dot-Product Attention.
- Create Query, Key, and Value tensors.
- Calculate attention scores using matrix multiplication.
- Use Softmax to calculate attention weights.
- Apply causal masking.
- Understand Multi-Head Attention.
- Observe the output of attention.

## Technologies Used
- Python
- PyTorch
- Visual Studio Code

## Project Structure

```text
Week8/
├── main.py
├── requirements.txt
└── README.md
```

## Concepts Implemented

### 1. Scaled Dot-Product Attention

Scaled Dot-Product Attention is used to find the relationship between Query and Key. It calculates attention scores and uses them to get the final output with Value.

Formula:

Attention(Q, K, V) = Softmax((Q × Kᵀ) / √dk) × V

### 2. Causal Masking

Causal masking stops a token from looking at future tokens. It helps the model process tokens in the correct order.

### 3. Multi-Head Attention

Multi-Head Attention uses multiple attention heads. Each head learns different information from the input. Finally, all heads are combined to get the output.

## Implementation

1. Import PyTorch and required libraries.
2. Create Query, Key, and Value tensors.
3. Calculate attention scores.
4. Scale the attention scores.
5. Apply causal masking.
6. Use Softmax to calculate attention weights.
7. Multiply attention weights with Value.
8. Create the Multi-Head Attention class.
9. Divide the input into multiple heads.
10. Calculate attention for each head.
11. Combine all attention heads.
12. Display the final output.

## Execution

Install the required package:

```bash
pip install -r requirements.txt
```

Run the Python program:

```bash
python main.py
```

## Sample Input Dimensions

### Scaled Dot-Product Attention
- Query shape: (1, 3, 4)
- Key shape: (1, 3, 4)
- Value shape: (1, 3, 4)

### Multi-Head Attention
- Embedding dimension: 8
- Number of attention heads: 2
- Input shape: (1, 3, 8)

## Expected Output

The program displays:

- Query, Key, and Value shapes.
- Attention weights.
- Scaled Dot-Product Attention output.
- Multi-Head Attention input shape.
- Number of attention heads.
- Final output shape.

### Expected Tensor Shapes

| Output | Shape |
|---|---|
| Scaled Attention Output | (1, 3, 4) |
| Multi-Head Attention Weights | (1, 2, 3, 3) |
| Multi-Head Attention Output | (1, 3, 8) |

The output values may change every time because random values are used.

## Key Concepts Covered
- Query, Key, and Value
- Matrix Multiplication
- Scaled Dot-Product Attention
- Softmax Function
- Causal Masking
- Attention Weights
- Multi-Head Attention
- PyTorch

## Expected Outcome

Successfully implement Scaled Dot-Product Attention and Multi-Head Attention using PyTorch and understand how attention works.

## Key Learnings
- Learned how attention works.
- Understood Query, Key, and Value.
- Learned how Softmax calculates attention weights.
- Understood the use of causal masking.
- Learned how multiple attention heads work together.
- Practiced implementing attention using PyTorch.
