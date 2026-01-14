# AI Twitter Bot 🤖

Automated Twitter bot that generates and posts crypto-related tweets using OpenAI GPT.

## Features

- 🧠 AI-generated tweets using OpenAI GPT-3.5
- 🐦 Automatic posting to Twitter/X
- 💾 Tweet caching to reduce API calls
- ⏰ Posts every hour automatically
- 🔄 Rate limit handling with exponential backoff

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/ai-twitter-bot.git
cd ai-twitter-bot
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Copy the example environment file and fill in your credentials:

```bash
cp .env.example .env
```

Edit `.env` with your API keys:
- Get Twitter API keys from [Twitter Developer Portal](https://developer.twitter.com/)
- Get OpenAI API key from [OpenAI Platform](https://platform.openai.com/)

### 4. Run the bot

```bash
python aibot.py
```

## Configuration

| Variable | Description |
|----------|-------------|
| `TWITTER_BEARER_TOKEN` | Twitter API Bearer Token |
| `TWITTER_API_KEY` | Twitter API Key |
| `TWITTER_API_SECRET_KEY` | Twitter API Secret Key |
| `TWITTER_ACCESS_TOKEN` | Twitter Access Token |
| `TWITTER_ACCESS_TOKEN_SECRET` | Twitter Access Token Secret |
| `OPENAI_API_KEY` | OpenAI API Key |

## License

MIT License
