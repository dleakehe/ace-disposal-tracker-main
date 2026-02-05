"""
ACE Disposal Tracker - Backend API (Week 1)

This is the foundation of our FastAPI backend. It provides three simple endpoints
to prove that frontend-backend communication works properly.

Students: Read through the comments to understand:
1. How FastAPI structure works
2. How to define HTTP endpoints
3. How CORS works for cross-origin requests
4. How to return JSON responses

Week 1 Goals:
- Establish communication between React frontend and FastAPI backend
- Both running locally on different ports (8000 for backend, 5173 for frontend)
- Frontend successfully fetches data from backend endpoints
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import os
from datetime import datetime

from fastapi import UploadFile, File
import pandas as pd
from io import StringIO
from app.utils import validate_csv_structure


# Create FastAPI application instance
# This is the core object that defines our API
app = FastAPI(
    title="ACE Disposal Tracker API",
    description="Backend for ACE Disposal Tracker - Address Cleaning & Mapping",
    version="0.1.0"
)

# Configure CORS (Cross-Origin Resource Sharing)
# This allows our React frontend (running on port 5173) to make requests
# to our backend (running on port 8000)
# 
# In production, we'd restrict this to specific domains, but for local
# development, we allow localhost for both ports
origins = [
    "http://localhost",
    "http://localhost:3000",
    "http://localhost:5173",  # Vite dev server default port
    "http://localhost:8000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============================================================================
# WEEK 1: FOUNDATION ENDPOINTS
# ============================================================================
# These three endpoints demonstrate that the system works end-to-end.
# Later weeks will add more sophisticated endpoints for data processing.

@app.get("/")
def read_root():
    """
    Root endpoint - returns basic API information
    
    Purpose: Provides users/developers with API metadata
    HTTP Method: GET
    Response: JSON object with API details
    """
    return {
        "message": "Welcome to ACE Disposal Tracker API",
        "version": "0.1.0",
        "status": "running",
        "documentation": "/docs"
    }


@app.get("/health")
def health_check():
    """
    Health check endpoint - confirms the backend is running
    
    Purpose: Simple endpoint to verify backend is responsive
    HTTP Method: GET
    Response: JSON object with health status
    
    Use Case: Frontend or monitoring tools can periodically call this
    to ensure the backend is available
    """
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "message": "Backend is running successfully"
    }


@app.get("/test")
def test_endpoint():
    """
    Test endpoint - returns sample address data for frontend testing
    
    Purpose: Provides realistic sample data so frontend developers
    can test the UI without a real database
    HTTP Method: GET
    Response: JSON object containing sample addresses
    
    Week 1 Context: This endpoint lets the frontend test the connection
    and verify that data is flowing correctly from backend to frontend.
    
    Later: This endpoint will be replaced with /api/addresses or similar,
    and will return real data from the database.
    """
    return {
        "message": "Connection successful! Backend is working.",
        "timestamp": datetime.now().isoformat(),
        "sample_data": [
            {
                "id": 1,
                "address": "6551 S Luminous Wy",
                "status": "pending",
                "notes": "Original address from dataset"
            },
            {
                "id": 2,
                "address": "1234 Main St",
                "status": "pending",
                "notes": "Test address for validation"
            },
            {
                "id": 3,
                "address": "999 Oak Avenue",
                "status": "pending",
                "notes": "Another test case"
            }
        ]
    }


# ============================================================================
# WEEK 2: PLACEHOLDER ENDPOINTS (to be implemented)
# ============================================================================
# These endpoints will be implemented in Week 2 and beyond.
# Keeping them as comments here for team reference.

@app.post("/upload")
async def upload_csv(file: UploadFile = File(...)):
    contents = await file.read()
    df = pd.read_csv(StringIO(contents.decode("utf-8"))).fillna("")

    validation = validate_csv_structure(df)

    return {
        "validation": validation,
        "columns": df.columns.tolist(),
        "rows": df.to_dict(orient="records")
    }

# def upload_csv(file: UploadFile = File(...)):
#     """Week 2: Handle CSV file uploads"""
#     # TODO: Implement CSV parsing and validation
#     pass


# @app.post("/api/addresses")
# def create_address(address_data: dict):
#     """Week 3: Create new address records in database"""
#     # TODO: Implement database integration
#     pass


# @app.get("/api/addresses")
# def get_addresses(skip: int = 0, limit: int = 100):
#     """Week 3: Retrieve addresses from database with pagination"""
#     # TODO: Implement database queries
#     pass


# @app.post("/api/clean")
# def clean_address(address: str):
#     """Week 3: Clean and standardize address format"""
#     # TODO: Implement address cleaning logic
#     pass


# @app.get("/api/addresses/{address_id}/location")
# def get_address_location(address_id: int):
#     """Week 4: Get geocoded coordinates for address mapping"""
#     # TODO: Integrate geocoding service
#     pass


# ============================================================================
# STARTUP/SHUTDOWN EVENTS
# ============================================================================
# These optional events run when the server starts/stops

@app.on_event("startup")
async def startup_event():
    """
    This function runs when the server starts.
    
    Use this for initializing connections, loading configs, etc.
    Currently just prints a message, but could do more later.
    """
    import sys
    try:
        print("✅ Backend server starting...", file=sys.stderr)
        print("📚 API docs available at http://localhost:8000/docs", file=sys.stderr)
        print("🔄 CORS configured for localhost:5173 (frontend dev server)", file=sys.stderr)
    except:
        pass


@app.on_event("shutdown")
async def shutdown_event():
    """
    This function runs when the server shuts down.
    Use this for cleanup, closing database connections, etc.
    """
    import sys
    try:
        print("❌ Backend server shutting down...", file=sys.stderr)
    except:
        pass


# ============================================================================
# RUNNING THE SERVER
# ============================================================================
# To run this server locally during development, use:
#
#   cd backend
#   source venv/bin/activate    # On Windows: venv\Scripts\activate
#   uvicorn app.main:app --reload
#
# This starts the server on http://localhost:8000 with auto-reload enabled.
# The --reload flag means the server automatically restarts when you
# save changes to this file.
#
# If you want to access from another machine on your network, use:
#   uvicorn app.main:app --host 0.0.0.0 --port 8000
#
# For production, see deployment guide in docs/


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
