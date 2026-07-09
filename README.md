# 🤖 ask-ai: Personal Command-Line AI Agent

A lightweight, fast, and secure Command-Line Interface (CLI) AI assistant that lets you prompt an LLM directly from your terminal without opening a browser. Powered by Google Gemini (`gemini-2.5-flash`), featuring a persistent local memory layer that allows it to retain conversation context for intelligent follow-up questions.

---

## ✨ Features

* **Zero-Browser Workflow:** Ask coding, math, or general knowledge questions straight from your favorite terminal.
* **Smart Conversation Memory:** Automatically tracks conversation history (`.ai_session.json`) so you can ask contextual follow-up questions (e.g., *"How do I reverse a string in Python?"* followed by *"Now convert that to JavaScript"*).
* **Stateless Reset:** Easily wipe conversation history with a built-in utility command.
* **Completely Free Tier:** Built using the official Google Gen AI library leveraging Gemini's highly accessible free usage tier.

---

## 🛠️ Project Structure

```text
ask-ai/
├── .env                  # Hidden local file holding your private API key
├── .ai_session.json      # Automatically generated conversation history log
├── cli.py                # Core application logic and Click configuration
├── memory.py             # File I/O utilities for managing chat session states
└── setup.py              # Packaging script for system-wide command registration
