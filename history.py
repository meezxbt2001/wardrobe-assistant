import json
import os

HISTORY_FILE = "outfit_history.json"

def load_history():
    if not os.path.exists(HISTORY_FILE):
        return []
    
    with open(HISTORY_FILE, "r") as f:
        return json.load(f)
    
def save_outfit(date, event, items_worn):
    history = load_history()

    new_entry = {
        "date": date,
        "event": event,
        "items_worn": items_worn
    }

    history.append(new_entry)

    with open(HISTORY_FILE, 'w') as f:
        json.dump(history, f, indent=2)

def get_recent_outfits(limit=5):
    history = load_history()
    return history[-limit:]