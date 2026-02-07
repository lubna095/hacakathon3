import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Add more explicit error handling
try:
    print("Starting import process...")
    
    from fastapi import FastAPI
    print("FastAPI imported")
    
    from fastapi.middleware.cors import CORSMiddleware
    print("CORS middleware imported")
    
    from app.db import create_db_and_tables
    print("DB functions imported")
    
    # Test importing the auth module specifically
    from app.api import auth
    print("Auth module imported successfully")
    
    # Create the app
    app = FastAPI(title="Todo App Phase 2")
    print("FastAPI app created")
    
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:3000"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    print("CORS middleware added")
    
    @app.on_event("startup")
    def on_startup():
        create_db_and_tables()
    print("Startup event handler added")
    
    # Include routers
    from app.api import tasks, auth
    app.include_router(tasks.router, prefix="/api/v1/tasks", tags=["tasks"])
    app.include_router(auth.router, prefix="/api/v1/auth", tags=["auth"])
    
    print("Routers included")
    
    @app.get("/")
    def read_root():
        return {"status": "Backend is running"}
    print("Root endpoint added")
    
    print("App setup complete!")
    
    # Try to run the server
    import uvicorn
    print("Attempting to start server...")
    
    if __name__ == "__main__":
        uvicorn.run(app, host="127.0.0.1", port=8000, log_level="info")
        
except ImportError as e:
    print(f"Import error: {e}")
    import traceback
    traceback.print_exc()
except Exception as e:
    print(f"General error: {e}")
    import traceback
    traceback.print_exc()