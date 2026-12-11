from fastapi import FastAPI

from backend.app.api.refund import router as refund_router

app = FastAPI(
    title="Internet Acquiring System",
    description="Educational internet acquiring system",
    version="0.1.0",
)

app.include_router(refund_router)


@app.get("/")
def root():
    return {
        "message": "Internet Acquiring System",
        "version": app.version,
    }


@app.get("/health")
def health():
    return {"status": "ok"}
