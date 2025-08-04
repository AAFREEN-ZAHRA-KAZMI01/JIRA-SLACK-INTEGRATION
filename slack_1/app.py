import os
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
from dotenv import load_dotenv

# 🔄 Load tokens from .env file
load_dotenv()

# 🔐 Read tokens from environment variables
SLACK_BOT_TOKEN = os.getenv("SLACK_BOT_TOKEN")
SLACK_APP_TOKEN = os.getenv("SLACK_APP_TOKEN")

# Initialize Slack app
app = App(token=SLACK_BOT_TOKEN)

# ✅ Handle incoming messages
@app.event("message")
def handle_message_events(body, say, logger):
    text = body.get("event", {}).get("text", "")
    user = body.get("event", {}).get("user", "")
    logger.info(f"Received message from user {user}: {text}")

    if "hello" in text.lower():
        say(f"Hi there <@{user}>! 👋 How can I help you today?")
    else:
        say(f"Thanks for your message, <@{user}>!")

# 🔁 Start your app
if __name__ == "__main__":
    SocketModeHandler(app, SLACK_APP_TOKEN).start()
