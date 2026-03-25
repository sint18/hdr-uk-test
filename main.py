from fastapi import FastAPI
from app.api.endpoints import datasets

app = FastAPI(
    title="HDR UK Tech Test API",
    description="Dataset metadata viewing API via Clean Architecture",
    version="1.0.0"
)

app.include_router(datasets.router, prefix="/api/v1", tags=["Datasets"])

@app.get("/")
def read_root():
    return {"message": "Welcome to the HDR UK Dataset API. Visit /docs to see the available endpoints."}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
