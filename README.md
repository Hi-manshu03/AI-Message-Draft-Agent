# ✉️ AI Message Draft Agent

An Agentic AI application that transforms rough user instructions
into polished messages using a self-critique and revision workflow.

## 🚀 Features

- Generate a first draft from a rough instruction
- Select the desired message tone
- Automatically critique the generated draft
- Evaluate clarity, tone, politeness, and completeness
- Automatically revise the draft based on the critique
- Generate a final polished message
- Interactive Chainlit interface
- Runs locally using Ollama and Llama 3.1 8B

## 🧠 Agent Workflow

User Instruction
       ↓
Draft Generation
       ↓
Self-Critique
       ↓
Revision
       ↓
Final Message

## 🏗️ Architecture

Chainlit UI
    ↓
Agent Controller
    ↓
Draft → Critique → Revision
    ↓
Ollama
    ↓
Llama 3.1 8B

## 🛠️ Technologies

- Python
- Chainlit
- Ollama
- Llama 3.1 8B

## ⚙️ Requirements

- Python 3.10+
- Ollama
- Llama 3.1 8B model
- Chainlit

## 📦 Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd AI-Message-Draft-Agent