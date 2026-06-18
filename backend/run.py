import uvicorn

if __name__ == "__main__":
    # The protective clause prevents Windows from looping during process spawning
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )