from fastapi import FastAPI

app = FastAPI(title="PennylessTrack")

@app.get("/health")
def health():
    return {"status": "ok"}
