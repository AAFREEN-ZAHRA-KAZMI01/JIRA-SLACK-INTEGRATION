import os
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
from openai import OpenAI
from dotenv import load_dotenv

# Load .env variables
load_dotenv()

# Set up Slack bot
app = App(token=os.getenv("SLACK_BOT_TOKEN"))

# Set up OpenAI client (v1.0+ compatible)
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Function to ask GPT
def ask_gpt(message):
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",  # You can use "gpt-4" if available
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": message}
            ],
            max_tokens=1000,
            temperature=0.7
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Error talking to GPT: {e}"

# Handle @bot mentions in Slack
@app.event("app_mention")
def handle_app_mention_events(body, say):
    text = body.get("event", {}).get("text", "")
    user = body.get("event", {}).get("user", "")
    if user and text:
        reply = ask_gpt(text)
        say(f"<@{user}> {reply}")

# Optional: ignore all unhandled messages
@app.event("message")
def handle_unhandled_messages(body, logger):
    logger.info("Ignoring unhandled message event.")

# Start the Slack bot
if __name__ == "__main__":
    print("🤖 Bot is running...")
    SocketModeHandler(app, os.getenv("SLACK_APP_TOKEN")).start()
