import os

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Query
from groq import Groq
from fastapi.middleware.cors import CORSMiddleware

load_dotenv()

app = FastAPI(title="Groq Joke API")



app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


print("API Key loaded:", bool(os.getenv("GROQ_API_KEY")))

def generate_joke(topic: str) -> str:
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise HTTPException(status_code=500, detail="Missing GROQ_API_KEY in environment")

    client = Groq()
    model = os.getenv("GROQ_MODEL")

    completion = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": "You are a concise joke writer."},
            {"role": "user", "content": f"Write one short, funny joke about {topic}."},
        ],
        temperature=0.8,
        max_tokens=100,
    )

    joke = completion.choices[0].message.content
    if not joke:
        raise HTTPException(status_code=502, detail="LLM returned an empty joke")

    return joke.strip()

@app.get("/")
def read_root():
    return {"message": "Welcome to the Groq Joke API! Visit /docs for the interactive API documentation or /joke?topic=dogs for a joke."}

@app.get("/joke")
def get_joke(topic: str = Query(..., min_length=1, description="Topic for the joke")) -> dict[str, str]:
    return {"topic": topic, "joke": generate_joke(topic)}