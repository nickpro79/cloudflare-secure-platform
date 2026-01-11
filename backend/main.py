from fastapi import FastAPI, Request, HTTPException

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Origin server reached"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/login")
async def login(request: Request):
    return {"message": "Login attempt recorded"}

@app.get("/admin")
def admin():
    raise HTTPException(status_code=403, detail="Admin area protected")
