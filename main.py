from fastapi import FastAPI, Form
from fastapi.middleware.cors import CORSMiddleware
import smtplib, os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

# Enable CORS (important for Next.js frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # later replace "*" with your Vercel domain for security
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

    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = gmail_user
    msg["To"] = gmail_user

    text = f"From: {name} <{email}>\n\n{description}"
    html = f"""
    <html>
      <body>
        <h3>New Contact Form Submission</h3>
        <p><strong>Name:</strong> {name}</p>
        <p><strong>Email:</strong> {email}</p>
        <p><strong>Message:</strong><br>{description}</p>
      </body>
    </html>
    """

    msg.attach(MIMEText(text, "plain"))
    msg.attach(MIMEText(html, "html"))

    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(gmail_user, gmail_pass)
            server.send_message(msg)
        return {"success": True, "message": "Email sent successfully!"}
    except Exception as e:
        return {"success": False, "error": str(e)}
