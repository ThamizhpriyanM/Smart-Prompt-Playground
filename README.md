# Smart Prompt Playground

Smart Prompt Playground is a Python-based AI experimentation tool built using Groq API, LangChain, and Prompt Engineering concepts. It allows users to test and compare different prompting techniques interactively from the command line.

---

# Features

✅ Zero-shot Prompting  
✅ Few-shot Prompting  
✅ Chain-of-Thought Prompting  
✅ AI Persona-based System Prompts  
✅ Temperature Control  
✅ Token Usage Tracking  
✅ Save Prompt Results  
✅ Export Results to JSON  

---

# Prompting Techniques Included

## Zero-shot Prompting
Directly asking the AI without examples.

## Few-shot Prompting
Providing examples before asking the main question.

## Chain-of-Thought Prompting
Encouraging step-by-step reasoning.

## Persona-based System Prompts
Giving the AI a specific role/personality like:
- Strict Teacher
- Startup Advisor
- Socratic Coach

---

# Project Structure

```bash
Smart Prompt Playground/
│
├── test.py
├── example_prompts
├── prompt_result.json
├── .env
├── .gitignore
└── README.md
```

---

# Example Prompt File

The project also includes:

```bash
example_prompts
```

This file contains sample prompts for:
- Zero-shot prompting
- Few-shot prompting
- Chain-of-Thought reasoning
- Persona/system prompts

Useful for learning and experimenting with Prompt Engineering techniques.

---

# Technologies Used

- Python
- Groq API
- OpenAI SDK
- LangChain
- dotenv
- JSON

---

# Installation

## Clone Repository

```bash
git clone <your-repo-url>
cd Smart-Prompt-Playground
```

---

## Install Dependencies

```bash
pip install openai python-dotenv langchain langchain-openai
```

---

# Setup API Key

Create a `.env` file:

```env
OPENAI_API_KEY=your_groq_api_key
```

---

# Run the Project

```bash
python test.py
```

---

# Learning Outcomes

This project helped in understanding:
- Prompt Engineering
- LLM Workflows
- AI Response Optimization
- Token Usage
- API Integration
- Conversational AI Design
- LangChain Basics

---

# Author

Thamizhpriyan