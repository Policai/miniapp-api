import hmac, hashlib, urllib.parse, os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

BOT_TOKEN = os.getenv("BOT_TOKEN", "")

app = FastAPI(title="MiniApp API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class SessionReq(BaseModel):
    initData: str

def check_webapp_signature(init_data: str, bot_token: str) -> bool:
    parsed = dict(urllib.parse.parse_qsl(init_data, keep_blank_values=True))
    received_hash = parsed.pop("hash", None)
    pairs = [f"{k}={v}" for k, v in sorted(parsed.items())]
    data_check_string = "\n".join(pairs)
    secret_key = hmac.new(b"WebAppData", bot_token.encode(), hashlib.sha256).digest()
    calc_hash = hmac.new(secret_key, data_check_string.encode(), hashlib.sha256).hexdigest()
    return received_hash and hmac.compare_digest(calc_hash, received_hash)

@app.post("/session")
def session(req: SessionReq):
    if not BOT_TOKEN:
        raise HTTPException(status_code=500, detail="BOT_TOKEN not set")
    if not check_webapp_signature(req.initData, BOT_TOKEN):
        raise HTTPException(status_code=403, detail="Invalid signature")
    return {"ok": True}

@app.get("/health")
def health():
    return {"status": "ok"}
