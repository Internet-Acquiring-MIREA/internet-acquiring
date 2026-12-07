from fastapi import FastAPI

app = FastAPI(
    title="Internet Acquiring System",
    description="Educational internet acquiring system",
    version="0.1.0",
)


@app.get("/")
def root():
    return {
        "message": "Internet Acquiring System",
        "version": app.version,
    }


@app.get("/health")
def health():
    return {"status": "ok"}
