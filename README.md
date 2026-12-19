# Prompt Bot

Telegram bot that turns a Persian request into a structured prompt and translates it to English.

## Run locally

```
pip install -r requirements.txt
python bot.py
```

Put `TELEGRAM_BOT_TOKEN` in `.env` first (see `.env.example`).

## Run on a server (no laptop needed)

The bot uses long polling, so it needs an always-on worker process.

### Render (Background Worker)

1. Push this folder to a GitHub repository.
2. In Render: **New +** → **Background Worker** → select the repo.
3. Build command: `pip install -r requirements.txt`
4. Start command: `python bot.py`
5. Add env vars: `TELEGRAM_BOT_TOKEN` and (optional) `GEMINI_API_KEY`.
6. Deploy.

Or use the blueprint: **New +** → **Blueprint** → select the repo. Render reads `render.yaml`.

Note: on Render, Background Workers need the Starter plan. The free Web Service plan sleeps when idle, so it is not good for a polling bot.

### Docker (any VPS)

```
docker build -t prompt-bot .
docker run -d --env-file .env --restart unless-stopped prompt-bot
```

## Env vars

| Name | Required | Use |
| --- | --- | --- |
| `TELEGRAM_BOT_TOKEN` | yes | Bot token from BotFather |
| `GEMINI_API_KEY` | no | AI translation with Gemini |
| `OPENAI_API_KEY` | no | AI translation with OpenAI |
| `OPENAI_BASE_URL` | no | OpenAI-compatible endpoint |
| `OPENAI_MODEL` | no | OpenAI model name |
| `GEMINI_MODEL` | no | Gemini model name |

Without an AI key, the bot uses free translation (MyMemory, then Google Translate).
