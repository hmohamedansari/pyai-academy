# 🚀 Project Plan: PyAI Academy

## 🎯 Vision
**PyAI Academy** is an interactive learning platform designed to teach Python programming through the lens of modern AI engineering. Instead of learning syntax in a vacuum, students learn Python by building increasingly complex AI agents, moving from simple prompt templates to sophisticated, tool-using autonomous agents.

---

## 🗺️ The Curriculum Roadmap

### Phase 1: The Foundations (The Prompt Engineer)
*Focus: Syntax, Strings, and Basic Logic*

*   **Module 1: Strings & Templates**
    *   **Python:** Strings, f-strings, basic types.
    *   **AI Concept:** Prompt Engineering, System vs. User messages.
    *   **Project:** A "Persona Generator" that uses f-strings to wrap user input into a predefined persona template.
*   **Module 2: Control Flow & Logic**
    *   **Python:** `if/else`, `while` loops, basic operators.
    *   **AI Concept:** Deterministic logic vs. Probabilistic AI.
   *   **Project:** A "Safety Guardrail" script that intercepts prompts containing forbidden keywords before they reach the LLM.

### Phase 2: The Architect (Data & Structure)
*Focus: Collections, Dictionaries, and External Data*

*   **Module 3: Data Structures & Context**
    *   **Python:** Lists, Dictionaries, JSON parsing.
    *   **AI Concept:** Managing Context Windows & Chat History.
    *   **Project:** A "Chat Memory" system that stores and retrieves the last $N$ messages in a dictionary.
*   **Module 4: Functions & Modular Logic**
    *   **Python:** Functions, arguments, `*args`, `**kwargs`.
    *   **AI Concept:** Tool Calling (The precursor to Function Calling).
    *   **Project:** A "Modular Prompt Factory" where different functions generate different types of prompts.

### Phase 3: The Engineer (The Agentic Workflow)
*Focus: I/O, Error Handling, and Integration*

*   **Module 5: Error Handling & Robustness**
    *   **Python:** `try/except`, custom exceptions, logging.
    *   **AI Concept:** Self-Correction & Hallucination Mitigation.
    *   **Project:** An "Auto-Correcting Agent" that re-runs a prompt if the LLM output fails a regex validation.
*   **Module 6: APIs & The Real World**
    *   **Python:** `requests`, JSON APIs, Environment Variables.
    *   **AI Concept:** Tool Use / Function Calling (ReAct pattern).
    *   **Project:** A "Weather Agent" that uses a Python function to fetch real-time weather data and provides it to the LLM as context.

### Phase 4: The Professional (Scalability & Production)
*Focus: Asynchronous Programming & Deployment*

*   **Module 7: Asynchronous Python**
    *   **Python:** `asyncio`, `await`, `async` functions.
    *   **AI Concept:** Parallel Agent Execution & Latency Management.
    *   **Project:** A "Multi-Agent Researcher" that queries three different sources concurrently.
*   **Module 8: Deployment & APIs**
    *   **Python:** FastAPI, Web Servers, Docker.
    *   **AI Concept:** Serving Models as a Service (MaaS).
    *   **Project:** Deploying the entire Agent system as a production-ready API endpoint.

---

## 🛠️ Tech Stack
*   **Language:** Python 3.10+
*   **Core Libraries:** `pydantic` (Data validation), `openai`/`anthropic` (LLM integration), `FastAPI` (API layer), `pytest` (Testing).
*   **Environment:** Jupyter Notebooks (for learning) & VS Code (for building).

## 📈 Learning Outcomes
By the end of this course, a student will transition from **"I know some Python"** to **"I can build, test, and deploy production-grade AI agents."**
