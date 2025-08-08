\from fastapi import FastAPI, HTTPException
import redis
import os
from urllib.parse import urlparse

app = FastAPI()

# Redis connection settings

redis_url = os.getenv("REDIS_PORT", "tcp://localhost:6379")
parsed = urlparse(redis_url)

REDIS_HOST = parsed.hostname or "localhost"
REDIS_PORT = parsed.port or 6379
REDIS_DB = int(os.getenv("REDIS_DB", 0))



r = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, db=REDIS_DB, decode_responses=True)

@app.get("/")
def root():
    return {"message": "FastAPI + Redis is running!"}

@app.post("/set/{key}")
def set_value(key: str, value: str):
    try:
        r.set(key, value)
        return {"status": "success", "key": key, "value": value}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/get/{key}")
def get_value(key: str):
    try:
        value = r.get(key)
        if value is None:
            raise HTTPException(status_code=404, detail="Key not found")
        return {"key": key, "value": value}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
