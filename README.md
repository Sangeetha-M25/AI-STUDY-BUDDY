# AI Study Buddy

## Overview
AI Study Buddy is an AI-powered learning assistant that helps students generate study notes, multiple-choice questions (MCQs), and interview/viva questions from any topic using a Large Language Model (LLM).

## Features
- Generate concise study notes
- Generate MCQs with answers
- Generate interview/viva questions
- FastAPI backend
- Dockerized application
- Interactive Swagger UI
- Secure API key using environment variables

## Technologies Used
- Python
- FastAPI
- HTML
- CSS
- JavaScript
- Docker
- OpenRouter/OpenAI Compatible API

## Project Structure

```
AI_STUDY_BUDDY/
│
├── backend/
│   ├── main.py
│   ├── requirements.txt
│   ├── Dockerfile
│   ├── .env
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
└── README.md
```

## Installation

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run Backend

```bash
uvicorn main:app --reload
```

### Open Swagger

```
http://localhost:8000/docs
```

### Docker

Build:

```bash
docker build -t ai-study-buddy .
```

Run:

```bash
docker run -d -p 8000:8000 --env-file .env ai-study-buddy
```

## Future Enhancements

- PDF Notes Generation
- User Login
- Save Study History
- Voice Assistant
- AWS Cloud Deployment

## Author

Sangeetha M
Computer Science and Engineering