"""
Pinterest API v5 Authentication Module
Handles OAuth 2.0 flow, token management, and rate limiting
"""

import os
import time
import json
from typing import Optional, Dict, Any
from datetime import datetime, timedelta
from pathlib import Path

import requests
from requests_oauthlib import OAuth2Session
from dotenv import load_dotenv

load_dotenv()


class PinterestAuth:
    """Handle Pinterest API v5 OAuth 2.0 authentication"""

    BASE_URL = "https://api.pinterest.com/v5"
    AUTH_URL = "https://www.pinterest.com/oauth/"
    TOKEN_URL = "https://api.pinterest.com/v5/oauth/token"

    # Pinterest API scopes
    SCOPES = [
        "ads:read",
        "boards:read",
        "boards:write",
        "pins:read",
        "pins:write",
        "user_accounts:read",
    ]

    def __init__(
        self,
        app_id: Optional[str] = None,
        app_secret: Optional[str] = None,
        access_token: Optional[str] = None,
        redirect_uri: Optional[str] = None,
    ):
        """
        Initialize Pinterest authentication

        Args:
            app_id: Pinterest App ID
            app_secret: Pinterest App Secret
            access_token: Existing access token (if available)
            redirect_uri: OAuth redirect URI
        """
        self.app_id = app_id or os.getenv("PINTEREST_APP_ID")
        self.app_secret = app_secret or os.getenv("PINTEREST_APP_SECRET")
        self.access_token = access_token or os.getenv("PINTEREST_ACCESS_TOKEN")
        self.redirect_uri = redirect_uri or os.getenv(
            "PINTEREST_REDIRECT_URI", "http://localhost:8501/callback"
        )

        self.token_file = Path.home() / ".pinterest_token.json"
        self.session = None

        # Load saved token if available
        if not self.access_token:
            self._load_token()

    def get_authorization_url(self) -> tuple[str, str]:
        """
        Generate OAuth authorization URL

        Returns:
            Tuple of (authorization_url, state)
        """
        if not self.app_id:
            raise ValueError("Pinterest App ID is required")

        oauth = OAuth2Session(
            client_id=self.app_id,
            redirect_uri=self.redirect_uri,
            scope=self.SCOPES,
        )

        authorization_url, state = oauth.authorization_url(self.AUTH_URL)
        return authorization_url, state

    def exchange_code_for_token(self, code: str) -> Dict[str, Any]:
        """
        Exchange authorization code for access token

        Args:
            code: Authorization code from OAuth callback

        Returns:
            Token response dictionary
        """
        if not self.app_id or not self.app_secret:
            raise ValueError("Pinterest App ID and Secret are required")

        data = {
            "grant_type": "authorization_code",
            "code": code,
            "redirect_uri": self.redirect_uri,
        }

        response = requests.post(
            self.TOKEN_URL,
            data=data,
            auth=(self.app_id, self.app_secret),
        )
        response.raise_for_status()

        token_data = response.json()
        self.access_token = token_data.get("access_token")

        # Save token with expiration info
        self._save_token(token_data)

        return token_data

    def refresh_token(self, refresh_token: str) -> Dict[str, Any]:
        """
        Refresh an expired access token

        Args:
            refresh_token: Refresh token

        Returns:
            New token response dictionary
        """
        if not self.app_id or not self.app_secret:
            raise ValueError("Pinterest App ID and Secret are required")

        data = {
            "grant_type": "refresh_token",
            "refresh_token": refresh_token,
        }

        response = requests.post(
            self.TOKEN_URL,
            data=data,
            auth=(self.app_id, self.app_secret),
        )
        response.raise_for_status()

        token_data = response.json()
        self.access_token = token_data.get("access_token")

        self._save_token(token_data)

        return token_data

    def _save_token(self, token_data: Dict[str, Any]) -> None:
        """Save token data to file"""
        token_info = {
            "access_token": token_data.get("access_token"),
            "refresh_token": token_data.get("refresh_token"),
            "expires_in": token_data.get("expires_in"),
            "created_at": datetime.now().isoformat(),
        }

        self.token_file.write_text(json.dumps(token_info, indent=2))

    def _load_token(self) -> None:
        """Load token data from file"""
        if not self.token_file.exists():
            return

        try:
            token_info = json.loads(self.token_file.read_text())

            # Check if token is expired
            created_at = datetime.fromisoformat(token_info["created_at"])
            expires_in = token_info.get("expires_in", 3600)
            expires_at = created_at + timedelta(seconds=expires_in)

            if datetime.now() < expires_at:
                self.access_token = token_info["access_token"]
            elif token_info.get("refresh_token"):
                # Try to refresh the token
                self.refresh_token(token_info["refresh_token"])
        except Exception as e:
            print(f"Warning: Could not load saved token: {e}")

    def get_headers(self) -> Dict[str, str]:
        """
        Get authorization headers for API requests

        Returns:
            Dictionary of headers
        """
        if not self.access_token:
            raise ValueError(
                "No access token available. Please authenticate first."
            )

        return {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json",
        }

    def is_authenticated(self) -> bool:
        """Check if user is authenticated"""
        return bool(self.access_token)


class RateLimiter:
    """Handle Pinterest API rate limiting"""

    def __init__(self, calls_per_minute: int = 200):
        """
        Initialize rate limiter

        Args:
            calls_per_minute: Maximum API calls per minute
        """
        self.calls_per_minute = calls_per_minute
        self.min_interval = 60.0 / calls_per_minute
        self.last_call_time = 0.0

    def wait_if_needed(self) -> None:
        """Wait if necessary to respect rate limits"""
        current_time = time.time()
        time_since_last_call = current_time - self.last_call_time

        if time_since_last_call < self.min_interval:
            sleep_time = self.min_interval - time_since_last_call
            time.sleep(sleep_time)

        self.last_call_time = time.time()

    def handle_rate_limit_response(self, response: requests.Response) -> None:
        """
        Handle rate limit headers from API response

        Args:
            response: API response object
        """
        # Check for rate limit headers
        remaining = response.headers.get("X-RateLimit-Remaining")
        reset_time = response.headers.get("X-RateLimit-Reset")

        if remaining is not None and int(remaining) == 0 and reset_time:
            # Wait until rate limit resets
            reset_timestamp = int(reset_time)
            wait_time = max(0, reset_timestamp - time.time())

            if wait_time > 0:
                print(f"Rate limit reached. Waiting {wait_time:.0f} seconds...")
                time.sleep(wait_time + 1)  # Add 1 second buffer
