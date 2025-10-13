# ai-customer-support-bot
AI Customer Support Bot — simulate support interactions (FAQs, escalation).


## Overview
This project simulates a real-world **AI-powered customer support chatbot** that automatically answers user queries, remembers previous interactions, and escalates unresolved cases.  
It combines rule-based logic, LLM-powered responses, and contextual memory — all accessible via a FastAPI backend and a modern web chat interface.



## Objectives
- Automate FAQs using AI
- Maintain chat context using memory & database
- Simulate escalation to a human agent
- Provide an intuitive frontend interface



## Tech Stack
- Frontend: HTML, CSS, JavaScript  
- Backend: FastAPI (Python)  
- Database: SQLite  
- AI Model: DialoGPT (Hugging Face Transformers)  



##  Features
- Handles FAQs (cancellation, refund, delivery, payment, etc.)  
- Uses LLM for open-ended queries 
- Maintains context across chats  
- Remembers previous session messages 
- Offers escalation simulation
- Works fully offline (no OpenAI key required)  



## Architecture

User → Frontend (HTML/JS)
     → Backend (FastAPI)
         → Database (SQLite)
         → LLM (Hugging Face: DialoGPT)
         
