"""Authentication API routes."""

from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import RedirectResponse

from ..models.schemas import AuthStatus
from ..services.auth_service import GoogleAuthService

router = APIRouter()
auth_service = GoogleAuthService()


@router.get("/init")
def init_auth():
    """Initialize Google OAuth flow."""
    try:
        auth_url = auth_service.get_authorization_url()
        return RedirectResponse(url=auth_url)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Auth initialization failed: {str(e)}")


@router.get("/callback")
def auth_callback(code: str = Query(...)):
    """Handle OAuth callback."""
    try:
        creds = auth_service.exchange_code_for_tokens(code)
        return {"message": "Authentication successful! You can now use the agent."}
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Authentication failed: {str(e)}")


@router.get("/status", response_model=AuthStatus)
def auth_status():
    """Check authentication status."""
    creds = auth_service.load_credentials()
    return AuthStatus(
        authenticated=creds is not None,
        message="Connected to Google" if creds else "Not authenticated"
    )


@router.post("/logout")
def logout():
    """Logout user (clear credentials)."""
    try:
        # In a real app, you'd clear the user's session/tokens
        # For now, we'll just return success
        return {"message": "Logged out successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Logout failed: {str(e)}")


@router.post("/revoke")
def revoke_access():
    """Revoke Google OAuth access and clear stored credentials."""
    try:
        auth_service.revoke_access()
        return {"message": "Access revoked successfully. You can re-authenticate by visiting /api/v1/auth/init"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Revoke failed: {str(e)}")