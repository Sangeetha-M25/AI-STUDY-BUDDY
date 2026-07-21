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

app = FastAPI()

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
    return {"message": "AI Study Buddy Backend Running Successfully"}

@app.post("/generate")
def generate(request: StudyRequest):

    if request.mode == "notes":
        prompt = f"""
Generate easy-to-understand study notes on {request.topic}.

Include:
1. Definition
2. Explanation
3. Key Points
4. Summary
"""

    elif request.mode == "mcq":
        prompt = f"Generate 10 MCQs with answers on {request.topic}."

    else:
        prompt = f"Generate 5 interview questions with answers on {request.topic}."

    try:

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b:free",
            messages=[
                {
                    "role":"user",
                    "content":prompt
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