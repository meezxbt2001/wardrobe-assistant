# test_claude.py
from dotenv import load_dotenv # reads your .env file
import os
import anthropic 

# Load the .env file
load_dotenv()

# Grab API key 
api_key = os.getenv("ANTHROPIC_API_KEY")

# Create Claude client using key
client = anthropic.Anthropic(api_key=api_key)

# Step 4: Send a message to Claude
message = client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=1024,
    messages=[
        {"role": "user", "content": "Say hello and tell me what you can help with."}
    ]
)

# Step 5: Print the response
print(message.content[0].text)