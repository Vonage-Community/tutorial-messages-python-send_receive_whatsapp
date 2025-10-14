# main.py
import os
import json
import logging
from dotenv import load_dotenv
from fastapi import FastAPI, Request, Response
from vonage import Auth, Vonage
from vonage_messages import WhatsappText

# Load environment variables
load_dotenv()

# Enable basic logging
logging.basicConfig(level=logging.INFO)

# Initialize Vonage client
auth = Auth(
    application_id=os.getenv("VONAGE_APPLICATION_ID"),
    private_key=os.getenv("VONAGE_PRIVATE_KEY"),
)
vonage_client = Vonage(auth)

# Initialize FastAPI app
app = FastAPI()

# WhatsApp sender number (your business number)
WHATSAPP_NUMBER = os.getenv("VONAGE_WHATSAPP_NUMBER")


@app.post("/inbound")
async def receive_whatsapp_message(request: Request):
    """Handle incoming WhatsApp messages via webhook."""
    # Try to parse the request body safely
    try:
        data = await request.json()
    except Exception:
        raw_body = await request.body()
        try:
            data = json.loads(raw_body.decode("utf-8", errors="replace"))
        except Exception:
            data = {}

    logging.info("🔍 Full inbound payload:\n%s", json.dumps(data, indent=2))

    sender = data.get("from")
    message = data.get("text")

    logging.info(f"📥 Incoming message from {sender}: {message}")

    if sender and message:
        reversed_text = message[::-1]
        reply = WhatsappText(
            from_=WHATSAPP_NUMBER,
            to=sender,
            text=f"Here's your message in reverse: {reversed_text}",
        )

        response = vonage_client.messages.send(reply)
        logging.info(f"📤 Sent reply: {response}")

    return Response(status_code=200)


@app.post("/status")
async def message_status_update(request: Request):
    """Handle message status updates (delivered, read, failed, etc.)."""
    try:
        data = await request.json()
    except Exception:
        data = {}

    logging.info(f"📬 Status update: {json.dumps(data, indent=2)}")
    return Response(status_code=204)
