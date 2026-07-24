from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

app = FastAPI(
    title="AI Study Buddy",
    description="AI-powered Study Notes, MCQs and Interview Question Generator",
    version="1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class StudyRequest(BaseModel):
    topic: str
    mode: str


@app.get("/")
def home():
    return {
        "application": "AI Study Buddy",
        "version": "1.0",
        "status": "Running",
        "developer": "Sangeetha M",
        "description": "AI-powered Study Assistant using FastAPI, OpenRouter and Docker deployed on AWS EC2.",
        "documentation": "/docs"
    }


@app.post("/generate")
def generate(request: StudyRequest):

    if request.mode.lower() == "notes":

        prompt = f"""
You are an expert Engineering Professor.

Generate detailed and well-structured study notes on the topic:

{request.topic}

Follow EXACTLY this format.

# {request.topic}

## 1. Definition
Explain in 3-5 lines.

## 2. Introduction
Explain why this topic is important.

## 3. Explanation
Explain the concept in simple language suitable for engineering students.

## 4. Key Features
- Feature 1
- Feature 2
- Feature 3
- Feature 4
- Feature 5

## 5. Advantages
- Advantage 1
- Advantage 2
- Advantage 3

## 6. Disadvantages
- Disadvantage 1
- Disadvantage 2

## 7. Applications
- Application 1
- Application 2
- Application 3
- Application 4

## 8. Real-Life Example

## 9. Important Interview Questions
Provide 5 interview questions.

## 10. Summary
Summarize in 5-6 points.

Rules:
- Use proper Markdown headings.
- Use bullet points wherever possible.
- Use simple English.
- Do NOT generate random symbols or unrelated text.
- Return only the study notes.
"""

    elif request.mode.lower() == "mcq":

        prompt = f"""
Generate 10 multiple-choice questions on:

{request.topic}

For each question use this format.

Question 1

A.

B.

C.

D.

Correct Answer:

Explanation:

Repeat the same format for all 10 questions.

Rules:
- Questions should be suitable for engineering students.
- Provide only one correct answer.
- Give a short explanation.
"""

    else:

        prompt = f"""
Generate 10 interview questions with answers on:

{request.topic}

Format:

Question 1

Answer

Question 2

Answer

...

Use simple and professional language.
"""

    try:

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b:free",
            temperature=0.3,
            max_tokens=1800,
            messages=[
                {
                    "role": "system",
                    "content": "You are an expert AI Study Assistant. Always generate clean, structured Markdown without unnecessary symbols."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return {
            "response": response.choices[0].message.content
        }

    except Exception as e:
        return {
            "error": str(e)
        }