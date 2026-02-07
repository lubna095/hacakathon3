#!/usr/bin/env python
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    print("Testing import of app.api.auth...")
    from app.api import auth
    print("Successfully imported auth module")
    
    print("Testing import of main app without auth routes...")
    from fastapi import FastAPI
    from fastapi.middleware.cors import CORSMiddleware
    from app.db import create_db_and_tables
    
    app = FastAPI(title="Todo App Phase 2")
    
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:3000"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    @app.on_event("startup")
    def on_startup():
        create_db_and_tables()
    
    # Only include auth router to test if there's an issue with it
    from app.api import auth
    app.include_router(auth.router, prefix="/api/v1/auth", tags=["auth"])
    
    print("Successfully created app with auth routes")
    
    import uvicorn
    print("Starting server...")
    uvicorn.run(app, host="127.0.0.1", port=8000, reload=False)
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()