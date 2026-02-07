#!/usr/bin/env python
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from main import app
    print("Successfully imported app from main.py")
    
    import uvicorn
    print("Successfully imported uvicorn")
    
    if __name__ == "__main__":
        print("Starting server...")
        uvicorn.run(app, host="127.0.0.1", port=8000, reload=False)
        print("Server started successfully")
        
except Exception as e:
    print(f"Error running server: {e}")
    import traceback
    traceback.print_exc()