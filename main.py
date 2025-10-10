from fastapi import FastAPI, Form
from fastapi.middleware.cors import CORSMiddleware
import requests

app = FastAPI()

# ✅ Allow your Next.js domain (e.g., yoursite.vercel.app)cc
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or ["https://your-vercel-domain.vercel.app"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

FORMSPREE_URL = "https://formspree.io/f/xldppwqb"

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
        "description": description
    }

    try:
        response = requests.post(FORMSPREE_URL, data=data)

        if response.status_code in [200, 202]:
            return {"success": True, "message": "Email sent successfully!"}
        else:
            return {
                "success": False,
                "error": f"Formspree responded with {response.status_code}"
            }

    except Exception as e:
        return {"success": False, "error": str(e)}