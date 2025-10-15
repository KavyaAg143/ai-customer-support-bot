## AI Customer Support Bot

An AI-powered chatbot that simulates real-world customer support interactions using FastAPI, Hugging Face LLM, and a simple frontend chat interface.  
It can handle FAQs, retain previous conversation context, and simulate escalation to a human agent when needed.

## Project Overview

This project demonstrates how AI can be used to automate customer support systems while maintaining a human-like conversational experience.  
It integrates a Lightweight Language Model (LLM) for intelligent responses and supports memory-based context tracking.

## Objectives
- Simulate AI-driven customer support
- Maintain contextual memory between messages
- Handle FAQ-based queries
- Escalate to human agent when AI cannot assist
- Provide a simple and responsive frontend UI

##  Tech Stack

| Component | Technology Used |
|------------|----------------|
| Backend | FastAPI (Python) |
| AI Model | Microsoft DialoGPT-small (Hugging Face Transformers) |
| Frontend | HTML, CSS, JavaScript |
| Database | SQLite for chat history |
| Environment | Python Virtual Environment (venv) |


##  How to Run Locally

### Step 1: Clone the Repository
git clone https://github.com/KavyaAg143/ai-customer-support-bot.git
cd ai-customer-support-bot
### Step 2: Setup Backend
cd backend
python -m venv venv
venv\Scripts\activate   
pip install -r requirements.txt
uvicorn main:app --reload
The backend will start at:
http://127.0.0.1:8000
### Step 3: Open Frontend
Open the file:
frontend/index.html in your browser.

## Features
- AI-Powered Conversations using DialoGPT
- FAQ Handling for order, payment, refund, etc.
- Contextual Memory to remember past user queries
- Escalation Simulation when AI cannot answer
- Frontend Chat UI for real-time interaction
- REST API Integration (FastAPI endpoints)

## Prompt Documentation
The AI model uses a dynamic prompt to generate natural replies.

Prompt Template:
Customer: {user_query}
Agent:

Example:
Customer: Tell me about your services
Agent:
Generated Response (Example):
We offer order tracking, product replacement, refund assistance, and customer feedback support.

Model Used:
microsoft/DialoGPT-small via Hugging Face Transformers (pipeline("text-generation"))

## Folder Structure
ai-customer-support-bot/
│
├── backend/
│   ├── main.py              # FastAPI backend with AI integration
│   ├── database.py          # Session tracking logic
│   ├── requirements.txt     # Dependencies
│
├── frontend/
│   └── index.html           # Chat UI interface
│
├── README.md
└── .gitignore

## Demo Video
Demo Link (Google Drive): https://drive.google.com/file/d/1YkCM76UuY0cq4c-MUl-hQg5sxMPh3npB/view?usp=drive_link


## Conclusion
This project showcases an AI-driven Customer Support Bot capable of handling customer FAQs, remembering conversations, and simulating escalation — all built with FastAPI and an integrated LLM.

Developed by: Kavya Agarwal