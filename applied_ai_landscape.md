# The Applied AI Tooling Landscape

This document serves as a reference for the essential tools used in the development, orchestration, and monitoring of AI-driven applications.

## 1. Orchestration & Agentic Frameworks (The "Brain")
*Tools used to define logic, loops, and decision-making processes.*
- **LangChain / LangGraph**: Industry standard for chaining prompts and building stateful, multi-agent systems.
- **LlamaIndex**: Specialized in RAG (Retrieval-Augmented Generation) and connecting LLMs to private data.
- **AutoGen (Microsoft)**: Focuses on multi-agent conversation patterns.
- **CrewAI**: High-level orchestration for defining "Roles" and "Tasks" for agents.

## 2. Observability & Evaluation (The "Eyes")
*Tools used to monitor traces, costs, and accuracy.*
- **Langfuse**: Open-source tracing and monitoring for LLM applications.
- **LangSmith**: Proprietary, integrated debugging and testing for LangChain.
- **Arize Phoenix**: Focus-driven on embedding drift and RAG evaluation.
- **DeepEval / Ragas**: Frameworks for "LLM-as-a-judge" to score faithfulness and precision.

## 3. Vector Databases & Memory (The "Long-term Memory")
*Tools used to store and search high-dimensional embeddings.*
- **Pinecone**: Managed, cloud-native vector database for high-scale production.
- **Chroma / Qdrant / Weaviate**: Open-source, self-hostable alternatives.
- **Milvus**: Enterprise-grade, highly scalable vector database.

## 4. Guardrails & Safety (The "Safety Layer")
*Tools used to ensure structured, safe, and private outputs.*
- **NeMo Guardrails (NVIDIA)**: Programmable guardrails for conversational agents.
- **Guardrails AI**: Ensures LLM outputs follow specific schemas and constraints.

---
*Last Updated: 2024*
