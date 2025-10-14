# WhatsApp FastAPI Demo

A Python WhatsApp bot using FastAPI and the Vonage Messages API. This demo receives WhatsApp messages and replies with the text reversed.

## Prerequisites

- Python 3.9+
- A [Vonage Developer Account](https://dashboard.nexmo.com/sign-up)
- A verified WhatsApp Business Account (WABA) or access to the [Vonage WhatsApp Sandbox](https://developer.vonage.com/en/messages/whatsapp/overview)
- [ngrok](https://ngrok.com/) installed for exposing your local server

## Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/whatsapp-fastapi.git
cd whatsapp-fastapi
```

### 2. Create and Activate Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Copy the example environment file and add your credentials:

```bash
cp .env.example .env
```

Edit `.env` and add your Vonage credentials:

```
VONAGE_APPLICATION_ID=your_application_id
VONAGE_PRIVATE_KEY=./private.key
VONAGE_WHATSAPP_NUMBER=your_vonage_virtual_number
```

**Important:** Download your `private.key` file from the Vonage Dashboard and place it in the project root directory.

### 5. Set Up Vonage Application

1. Create a Messages API application in the [Vonage Dashboard](https://dashboard.nexmo.com/)
2. Enable the Messages capability
3. Generate and download your private key
4. Link your WhatsApp Business Account

### 6. Expose Your Local Server

In a separate terminal, run:

```bash
ngrok http 3000
```

Copy the ngrok URL (e.g., `https://abc123.ngrok.io`) and update your Vonage application webhooks:

- **Inbound URL:** `https://abc123.ngrok.io/inbound`
- **Status URL:** `https://abc123.ngrok.io/status`

## Running the Application

Start the FastAPI server:

```bash
uvicorn main:app --reload --port 3000
```

Now send a WhatsApp message to your Vonage number and you'll receive a reversed reply!

## Sending Messages Programmatically

You can also send WhatsApp messages directly using the included script:

```bash
python send_message.py
```

Follow the prompts to enter a recipient phone number and message.

## Project Structure

```
whatsapp-fastapi/
├── main.py              # FastAPI application with webhook endpoints
├── send_message.py      # Script to send WhatsApp messages
├── requirements.txt     # Python dependencies
├── .env.example         # Environment variables template
├── .gitignore          # Git ignore rules
└── private.key         # Your Vonage private key (not in git)
```

## How It Works

1. **Receive Messages:** The `/inbound` endpoint receives incoming WhatsApp messages via webhook
2. **Process & Reply:** The app reverses the message text and sends it back using the Vonage SDK
3. **Track Status:** The `/status` endpoint receives delivery and read receipts

## Security Notes

- Never commit `.env` or `private.key` files to version control
- The `.gitignore` file is configured to exclude sensitive files
- Always use environment variables for credentials

## Learn More

- [Vonage Messages API Documentation](https://developer.vonage.com/en/messages/overview)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Full Tutorial](https://learn.vonage.com/) (link to your blog post)

## License

MIT
