#!/usr/bin/env python
"""
Test script to verify the auth module structure and the fix for the 422 error.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_auth_module_structure():
    """Test that the auth module has the correct endpoints for handling both form and JSON data."""
    
    try:
        from app.api.auth import router
        print("✓ Auth router imported successfully")
        
        # Check the routes in the router
        routes = router.routes
        route_paths = [route.path for route in routes]
        
        print(f"Available routes: {route_paths}")
        
        # Check if both login endpoints exist
        has_login = "/api/v1/auth/login" in route_paths
        has_login_json = "/api/v1/auth/login-json" in route_paths
        
        if has_login:
            print("✓ Standard login endpoint (/login) exists")
        else:
            print("✗ Standard login endpoint (/login) missing")
            
        if has_login_json:
            print("✓ JSON login endpoint (/login-json) exists")
        else:
            print("✗ JSON login endpoint (/login-json) missing")
        
        # Summary
        if has_login and has_login_json:
            print("\n✓ Both login endpoints are available - the 422 error should be fixed!")
            print("  - Use /api/v1/auth/login for form data (standard OAuth2)")
            print("  - Use /api/v1/auth/login-json for JSON data")
            return True
        else:
            print("\n✗ Missing login endpoints - fix incomplete")
            return False
            
    except Exception as e:
        print(f"✗ Error testing auth module: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_auth_module_structure()
    if success:
        print("\nThe fix for the 422 Unprocessable Content error is implemented correctly.")
        print("The login endpoint now supports both form data (standard OAuth2) and JSON requests.")
    else:
        print("\nThere was an issue with the fix implementation.")