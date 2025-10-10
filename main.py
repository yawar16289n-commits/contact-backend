from fastapi import FastAPI, Form
from fastapi.middleware.cors import CORSMiddleware
import smtplib, os
from email.mime.text import MIMEText
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

# ✅ Allow your Next.js domain (e.g., yoursite.vercel.app)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or ["https://your-vercel-domain.vercel.app"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Contact API is running"}

@app.post("/contact")
def contact(
    name: str = Form(...),
    email: str = Form(...),
    subject: str = Form(...),
    description: str = Form(...),
):
    gmail_user = os.getenv("GMAIL_USER")
    gmail_pass = os.getenv("GMAIL_PASS")

    msg = MIMEText(f"From: {name} <{email}>\n\n{description}")
    msg["Subject"] = subject
    msg["From"] = gmail_user
    msg["To"] = gmail_user

    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(gmail_user, gmail_pass)
            server.send_message(msg)
        print("✅ Email sent successfully")
        return {"success": True, "message": "Email sent successfully"}
    except Exception as e:
        print(f"❌ Error: {e}")
        return {"success": False, "error": str(e)}
