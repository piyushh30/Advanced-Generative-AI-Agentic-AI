# Advanced Generative AI, RAG & Agentic AI Bootcamp

A practical, student-facing repository for the five-session placement-readiness program covering Generative AI and LLM fundamentals, prompt engineering, Retrieval-Augmented Generation (RAG), Agentic AI, and deployment.

## Course outcomes

By the end of the program, students should be able to:
- Explain LLM capabilities, limitations, and core concepts.
- Design effective prompts for practical tasks.
- Build LLM-powered applications using APIs.
- Build a RAG application over custom documents.
- Create agents that use tools and perform multi-step tasks.
- Implement basic memory, state, error handling, and human approval.
- Evaluate accuracy, relevance, hallucinations, and reliability.
- Deploy a working AI-powered application.

## Syllabus roadmap

| Session | Theme | Practical challenge |
|---|---|---|
| 01 | Generative AI and LLM Fundamentals | Python AI assistant for Q&A and summarization |
| 02 | Advanced Prompt Engineering | Resume analyser for skills, experience, and improvement suggestions |
| 03 | Retrieval-Augmented Generation (RAG) | University Knowledge Assistant over university documents |
| 04 | Agentic AI and AI Agents | AI placement assistant that analyses job descriptions and recommends a preparation roadmap |
| 05 | Integrated Project, Deployment and Assessment | AI Placement Preparation Assistant combining RAG, prompts, tools, and a chatbot interface |

See each `Session-XX-*` folder for the session guide, labs, exercises, and knowledge checks.

## Repository structure

```text
.
├── Session-01-LLM-Fundamentals/
├── Session-02-Prompt-Engineering/
├── Session-03-RAG/
├── Session-04-Agentic-AI/
├── Session-05-Integrated-Project/
├── Assignments/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Getting started

1. Install Python 3.10 or newer.
2. Clone this repository:
   ```bash
   git clone https://github.com/piyushh30/Advanced-Generative-AI-Agentic-AI.git
   cd Advanced-Generative-AI-Agentic-AI
   ```
3. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   # Windows PowerShell
   .venv\Scripts\Activate.ps1
   # macOS / Linux
   source .venv/bin/activate
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Copy `.env.example` to `.env` and add your own API key only when a lab requires one.

## API key safety

- Never commit `.env`, API keys, passwords, or tokens.
- Keep secrets in environment variables.
- Use `.env.example` only for placeholder variable names.
- Do not paste personal or confidential documents into public demos.

## Lab conventions

Each lab should include:
- A concise README with objectives and concepts.
- Setup and run instructions.
- Beginner-friendly, commented code.
- Expected output or a sample run.
- Practice questions or a short reflection.

## Suggested learning workflow

Read the session guide, run the starter lab, change one parameter at a time, inspect the output, and complete the practice task. Treat model output as untrusted until checked. For agent labs, inspect tool permissions and require human approval before consequential actions.

## Disclaimer

This repository is an educational resource. APIs, model names, SDKs, and free-tier limits can change; check the provider's current documentation before running a lab. Never use generated output as the sole basis for high-impact decisions.
