import sys
import os
import traceback

# Add the backend directory to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def main():
    try:
        print("Starting server setup...")
        
        # Import required modules
        from fastapi import FastAPI
        from fastapi.middleware.cors import CORSMiddleware
        from app.db import create_db_and_tables
        from app.api import tasks, auth
        
        print("All modules imported successfully")
        
        # Create the app
        app = FastAPI(title="Todo App Phase 2")
        print("FastAPI app created")
        
        # Add CORS middleware
        app.add_middleware(
            CORSMiddleware,
            allow_origins=["http://localhost:3000"],
            allow_credentials=True,
            allow_methods=["*"],
            allow_headers=["*"],
        )
        print("CORS middleware added")
        
        # Add startup event
        @app.on_event("startup")
        def on_startup():
            print("Running startup tasks...")
            create_db_and_tables()
            print("Database tables created")
        
        print("Startup event handler added")
        
        # Include routers
        app.include_router(tasks.router, prefix="/api/v1/tasks", tags=["tasks"])
        app.include_router(auth.router, prefix="/api/v1/auth", tags=["auth"])
        print("Routers included")
        
        # Root endpoint
        @app.get("/")
        def read_root():
            return {"status": "Backend is running"}
        
        print("All setup completed successfully!")
        
        # Try to run the server
        import uvicorn
        print("Starting uvicorn server...")
        uvicorn.run(app, host="127.0.0.1", port=8002, log_level="info")
        
    except Exception as e:
        print(f"Error during setup: {e}")
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()