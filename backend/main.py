
from pathlib import Path
from typing import List

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.staticfiles import StaticFiles

from backend.processing import process_and_load_sales
from backend.analytics import (
    get_sales_summary,
    get_product_sales,
    get_customer_sales
)

app = FastAPI(
    title="ShopAnalytics API",
    description="E-Commerce Sales Analytics Platform",
    version="1.0.0"
)

UPLOAD_FOLDER = Path("data/raw")
UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)

ALLOWED_EXTENSIONS = {".csv", ".xlsx", ".xls"}


# Home API
@app.get("/")
def home():
    return {
        "message": "Welcome to ShopAnalytics API",
        "status": "Running successfully"
    }


# Health check API
@app.get("/health")
def health():
    return {"status": "healthy"}


# Upload files API
@app.post("/upload")
async def upload_files(files: List[UploadFile] = File(...)):

    uploaded_files = []

    for file in files:
        extension = Path(file.filename).suffix.lower()

        if extension not in ALLOWED_EXTENSIONS:
            raise HTTPException(
                status_code=400,
                detail=f"Unsupported file type: {file.filename}"
            )

        file_path = UPLOAD_FOLDER / Path(file.filename).name
        content = await file.read()

        if not content:
            raise HTTPException(
                status_code=400,
                detail=f"Empty file: {file.filename}"
            )

        file_path.write_bytes(content)
        uploaded_files.append(file.filename)

    required_files = {
        "customers.csv",
        "orders.csv",
        "products.csv"
    }

    if not required_files.issubset(set(uploaded_files)):
        raise HTTPException(
            status_code=400,
            detail="Please upload customers.csv, orders.csv and products.csv together."
        )

    try:
        result = process_and_load_sales()

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Processing failed: {str(error)}"
        )

    return {
        "message": "Files uploaded and processed successfully!",
        "uploaded_files": uploaded_files,
        "processing": result
    }


# Sales summary API
@app.get("/analytics/summary")
def sales_summary():
    return get_sales_summary()


# Product sales API
@app.get("/analytics/products")
def product_sales():
    return get_product_sales()


# Customer sales API
@app.get("/analytics/customers")
def customer_sales():
    return get_customer_sales()


# Frontend dashboard
app.mount(
    "/dashboard",
    StaticFiles(directory="frontend", html=True),
    name="dashboard"
)
