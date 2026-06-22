# CodeQuiz Bot

Professional quiz bot for programming and IT topics in Uzbek language.

## Features

- Multiple programming topics
- Different difficulty levels (Junior, Middle, Senior, Expert)
- Score and level system
- Interactive quiz gameplay

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Create a Telegram bot using @BotFather and get your token

3. Update the `.env` file with your bot token:
```
TELEGRAM_BOT_TOKEN=your_actual_bot_token
```

4. Run the bot:
```bash
python bot.py
```

## Commands

- `/start` - Start the bot
- `/play` - Start a quiz
- `/topics` - List all topics
- `/score` - Show your score and level
- `/help` - Show help

## Project Structure

```
Quiz bot/
├── bot.py          # Main bot file
├── questions.py    # Questions and data
├── requirements.txt# Dependencies
├── .env           # Environment variables
└── README.md      # This file
```
