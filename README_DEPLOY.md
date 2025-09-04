# Deploy (API / Render)
1) Create a new GitHub repo and add files from this folder.
2) On render.com → New → Web Service → connect the repo.
3) Build command: pip install -r requirements.txt
4) Start command: uvicorn main:app --host 0.0.0.0 --port $PORT
5) Environment → add variable: BOT_TOKEN = YOUR_TELEGRAM_BOT_TOKEN
6) Deploy → get URL like https://YOUR-API.onrender.com
7) In your web (Netlify) set window.API_BASE_URL to that URL.
