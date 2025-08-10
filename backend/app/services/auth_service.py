"""Google OAuth and authentication service."""

import os
import pickle
from typing import Optional
from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import Flow
from google.oauth2.credentials import Credentials


class GoogleAuthService:
    """Handle Google OAuth authentication."""
    
    def __init__(self):
        self.scopes = [
            'https://www.googleapis.com/auth/calendar',
            'https://www.googleapis.com/auth/calendar.events',
            'https://www.googleapis.com/auth/calendar.readonly',
            'https://www.googleapis.com/auth/gmail.send',
            'https://www.googleapis.com/auth/gmail.readonly'
        ]
        self.redirect_uri = "http://localhost:8000/api/v1/auth/callback"
    
    def get_authorization_url(self) -> str:
        """Get Google OAuth authorization URL."""
        flow = Flow.from_client_config(
            {
                "web": {
                    "client_id": os.getenv("GOOGLE_CLIENT_ID"),
                    "client_secret": os.getenv("GOOGLE_CLIENT_SECRET"),
                    "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                    "token_uri": "https://oauth2.googleapis.com/token",
                    "redirect_uris": [self.redirect_uri]
                }
            },
            scopes=self.scopes
        )
        flow.redirect_uri = self.redirect_uri
        
        authorization_url, _ = flow.authorization_url(
            access_type='offline',
            include_granted_scopes='true',
            prompt='consent'  # Force consent screen to ensure refresh token
        )
        return authorization_url
    
    def exchange_code_for_tokens(self, code: str) -> Credentials:
        """Exchange authorization code for tokens."""
        flow = Flow.from_client_config(
            {
                "web": {
                    "client_id": os.getenv("GOOGLE_CLIENT_ID"),
                    "client_secret": os.getenv("GOOGLE_CLIENT_SECRET"),
                    "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                    "token_uri": "https://oauth2.googleapis.com/token",
                    "redirect_uris": [self.redirect_uri]
                }
            },
            scopes=self.scopes
        )
        flow.redirect_uri = self.redirect_uri
        
        # Fetch tokens
        flow.fetch_token(code=code)
        
        # Get credentials from flow
        creds = flow.credentials
        
        # Verify we have a refresh token
        if not creds.refresh_token:
            raise ValueError("No refresh token received. This may happen if the user has already authorized the app. Try revoking access and re-authenticating.")
        
        # Save credentials
        self.save_credentials(creds)
        return creds
    
    def save_credentials(self, creds: Credentials, user_id: str = "me"):
        """Save credentials to file."""
        import os
        # Create tokens directory if it doesn't exist
        os.makedirs('tokens', exist_ok=True)
        
        # Verify credentials have required fields before saving
        if not creds.refresh_token:
            raise ValueError("Cannot save credentials without refresh token")
        
        with open(f'tokens/token_{user_id}.pickle', 'wb') as token:
            pickle.dump(creds, token)
        
        print(f"Credentials saved successfully for user {user_id}")
        print(f"Has refresh_token: {bool(creds.refresh_token)}")
        print(f"Expires at: {creds.expiry}")
    
    def load_credentials(self, user_id: str = "me") -> Optional[Credentials]:
        """Load credentials from file."""
        try:
            with open(f'tokens/token_{user_id}.pickle', 'rb') as token:
                creds = pickle.load(token)
                
            # Refresh if expired
            if creds and creds.expired and creds.refresh_token:
                try:
                    creds.refresh(Request())
                    self.save_credentials(creds, user_id)
                    print("Credentials refreshed successfully")
                except Exception as e:
                    print(f"Failed to refresh credentials: {str(e)}")
                    # If refresh fails, return None to force re-authentication
                    return None
            
            return creds
        except FileNotFoundError:
            return None
        except Exception as e:
            print(f"Error loading credentials: {str(e)}")
            return None
    
    def is_authenticated(self, user_id: str = "me") -> bool:
        """Check if user is authenticated."""
        creds = self.load_credentials(user_id)
        return creds is not None and not creds.expired
    
    def revoke_access(self, user_id: str = "me"):
        """Revoke access and clear stored credentials."""
        try:
            creds = self.load_credentials(user_id)
            if creds:
                # Revoke the token with Google
                from google.auth.transport.requests import Request
                import requests
                
                revoke_url = "https://oauth2.googleapis.com/revoke"
                requests.post(revoke_url, data={"token": creds.token})
            
            # Remove stored credentials
            import os
            token_file = f'tokens/token_{user_id}.pickle'
            if os.path.exists(token_file):
                os.remove(token_file)
                print(f"Credentials revoked and removed for user {user_id}")
            
        except Exception as e:
            print(f"Error revoking access: {str(e)}")
            # Still try to remove the file
            import os
            token_file = f'tokens/token_{user_id}.pickle'
            if os.path.exists(token_file):
                os.remove(token_file)