# Telegram Warning Bot
A Telegram bot that monitors messages in groups for banned words. If a user sends a message containing such words, the bot issues warnings and mutes the user after 3 warnings.
When a banned word is detected in a user's message, the bot does the following:

The warning system is persistent, meaning it keeps track of each user's warning count and timestamps using a warnings.json file.
This allows the bot to maintain user warning history even if restarted.
### This bot is ideal for:

1. Telegram groups that require moderation against bad language
2. Community managers who want automated enforcement of chat rules
3. Use cases where automated temporary silencing is preferred over banning

The bot communicates in Persian (Farsi) for all user-facing warning messages, but the source code and structure are easy to customize for other languages.

---
# How it works?
- Reads banned words from a text file (a.txt)

- Detects banned words in group messages

- Issues warnings to users who break the rules

- Automatically mutes users for 5 minutes after 3 warnings

- Saves warning data (name, count, timestamps) in a JSON file (warnings.json)

- Persian (Farsi) warning messages

- Automatically unmutes users after the mute duration
- ---

# Requirements
`bash`
- you must create venv by using:
    - python -m venv .venv


- and active it by using:
  - .venv\scripts\activate


- pip install python-telegram-bot


- pip install nest_asyncio


- pip install python-telegram-bot nest_asyncio


- import: 
```python
import asyncio
import json
import os
import nest_asyncio
from datetime import datetime, timedelta
from telegram import ChatPermissions, Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)
```
---
# Setup

1. Create a new bot via @BotFather and copy the bot token.


2. Replace the placeholder your-token in the script with your real token:
` TOKEN = "your-token"` 


3. Create a.txt and add your banned words (one per line).


4. (Optional) Create an empty warnings.json file:
` {} `

---
## Run the Bot
`bash`

Make sure your virtual environment is activated:

run code by using:
- python 1.py
You should see:

✅ Bot is running...

---
## Notes

1. The bot must be an admin in the group with permission to restrict members.

2. Warning messages are shown in Persian and are customizable.

3. The warnings.json stores warning data like this:

```json{
  "-1001234567890_987654321": {
    "count": 2,
    "timestamps": [
      "2025-08-06 12:45:00",
      "2025-08-06 12:50:30"
    ],
    "name": "UserFirstName"
  }
}
```
---
### Author

Developed by Sheydamd
