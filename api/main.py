from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "Welcome to the AI Ticket Agent"}


@app.get("/health")
def health():
    """Health check endpoint to verify the API is running."""
    return {"status": "ok"}
