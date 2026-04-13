# Module 01: Python Basics Through Prompting

## Introduction
In this module, learners use core Python (strings, variables, and functions) to build prompt templates. This is the first hands-on step in the browser playground workflow.

## Learning Objectives
- Use Python strings and f-strings to build prompts.
- Write small reusable functions for prompt generation.
- Keep output formats stable so tests can validate behavior.

## Core Concept: Prompt Templates
A prompt template is a Python string with placeholders:

```python
name = "Student"
prompt = f"Hello, {name}! Are you ready to learn AI?"
```

## Lab
- Implement functions in `lab/student.py`.
- Run checks with `lab/tutor.py` or `tests/test_module_01.py`.
- Goal outputs:
  - `format_prompt("Alice") -> "Hello, Alice!"`
  - `create_prompt("Bob", "AI") -> "Tell me about AI, Bob!"`
