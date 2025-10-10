from fastapi import FastAPI, Form
from fastapi.middleware.cors import CORSMiddleware
import requests
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or your Vercel domain for security
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

FORMSPREE_URL = os.getenv("FORMSPREE_URL")

@app.get("/")
def home():
    return {"message": "Contact API is live on Render!"}

@app.post("/contact")
def contact(
    name: str = Form(...),
    email: str = Form(...),
    subject: str = Form(...),
    description: str = Form(...)
):
    data = {
        "name": name,
        "email": email,
        "subject": subject,
        "message": description
    }

    try:
        response = requests.post(FORMSPREE_URL, json=data, headers={"Accept": "application/json"})

        if response.status_code in [200, 202]:
            return {"success": True, "message": "Email sent successfully!"}
        else:
            return {
                "success": False,
                "error": f"Formspree responded with {response.status_code}",
                "details": response.text
            }

    except Exception as e:
        return {"success": False, "error": str(e)}
