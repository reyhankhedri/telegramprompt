# Prompt Bot

Telegram bot that turns a Persian request into a structured prompt and translates it to English.

## Run locally (polling)

```
pip install -r requirements.txt
python bot.py
```

Put `TELEGRAM_BOT_TOKEN` in `.env` first (see `.env.example`).

## Deploy free on Vercel (webhook, no credit card)

The bot also runs as a serverless webhook on Vercel Hobby.

```
npm i -g vercel
vercel login
vercel --prod
```

Then set env vars in the Vercel project (Settings → Environment Variables):
`TELEGRAM_BOT_TOKEN`, and optional `GEMINI_API_KEY`, `WEBHOOK_SECRET`.

After the first deploy, register the webhook once (replace values):

```
curl "https://api.telegram.org/bot<TOKEN>/setWebhook" \
  -d "url=https://<project>.vercel.app/api/webhook" \
  -d "secret_token=<WEBHOOK_SECRET>"
```

The webhook handler is `api/webhook.py`. It answers Telegram at once and runs translation after the response with Vercel `waitUntil`. It needs no storage: the prompt is kept inside the bot message. `vercel.json` allows up to 60 seconds per request.

## Deploy on Render (paid Background Worker)

`render.yaml` and `Procfile` are ready. Workers on Render need the Starter plan.
For Docker on a VPS: `docker build -t prompt-bot .` then `docker run -d --env-file .env --restart unless-stopped prompt-bot`.

## Env vars

| Name | Required | Use |
| --- | --- | --- |
| `TELEGRAM_BOT_TOKEN` | yes | Bot token from BotFather |
| `WEBHOOK_SECRET` | no | Secret for the Vercel webhook |
| `GEMINI_API_KEY` | no | AI translation with Gemini |
| `OPENAI_API_KEY` | no | AI translation with OpenAI |
| `OPENAI_BASE_URL` | no | OpenAI-compatible endpoint |
| `OPENAI_MODEL` | no | OpenAI model name |
| `GEMINI_MODEL` | no | Gemini model name |

Without an AI key, the bot uses free translation (MyMemory, then Google Translate).
