from fastapi import FastAPI

app = FastAPI(
    title="BBQ Pod API",
    root_path="/api",
    docs_url="/docs",
    openapi_url="/openapi.json"
)

@app.get("/")
def read_root():
    return {"status": "sdsdsdsd"}

@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/testing")
def health():
    return {"status": "ok"}

