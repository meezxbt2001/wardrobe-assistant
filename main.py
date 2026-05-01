# main.py

import anthropic
import os
from dotenv import load_dotenv
from weather import get_weather
from wardrobe import get_wardrobe
from history import get_recent_outfits, save_outfit
from datetime import date

load_dotenv()

def get_outfit_suggestion(city, event_type):
    # Step 1: Get weather
    weather = get_weather(city)
    
    # Step 2: Get wardrobe
    wardrobe = get_wardrobe()
    
    # Step 3: Get recent outfit history
    recent_outfits = get_recent_outfits()
    
    # Step 4: Build the prompt
    prompt = f"""
You are a personal stylist assistant.

Today's weather: {weather}
Today's event type: {event_type}
Recent outfits worn (avoid repeating these): {recent_outfits}
Available wardrobe items: {wardrobe}

Suggest exactly 3 complete outfit combinations from the wardrobe items above.
For each outfit:
- List the item names
- Explain in one sentence why it works for today
"""

    # Step 5: Call Claude
    client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
    
    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    
    return message.content[0].text

# Run the app
if __name__ == "__main__":
    city = input("What city are you in? ")
    event_type = input("What type of event do you have today? (casual / smart-casual / formal) ")
    
    print("\nGenerating outfit suggestions...\n")
    
    suggestion = get_outfit_suggestion(city, event_type)
    print(suggestion)
    
    # Save to history
    today = str(date.today())
    save_outfit(today, event_type, [])