"""
Pinterest API v5 Client
Handles data extraction from Pinterest API
"""

from typing import Optional, Dict, List, Any
from datetime import datetime, timedelta
import time

import requests
from .auth import PinterestAuth, RateLimiter


class PinterestAPIClient:
    """Client for interacting with Pinterest API v5"""

    BASE_URL = "https://api.pinterest.com/v5"

    def __init__(self, auth: PinterestAuth):
        """
        Initialize Pinterest API client

        Args:
            auth: PinterestAuth instance
        """
        self.auth = auth
        self.rate_limiter = RateLimiter(calls_per_minute=200)
        self.session = requests.Session()

    def _make_request(
        self,
        method: str,
        endpoint: str,
        params: Optional[Dict] = None,
        json_data: Optional[Dict] = None,
        retry_count: int = 3,
    ) -> Dict[str, Any]:
        """
        Make API request with rate limiting and error handling

        Args:
            method: HTTP method (GET, POST, etc.)
            endpoint: API endpoint
            params: Query parameters
            json_data: JSON body data
            retry_count: Number of retries on failure

        Returns:
            Response JSON data
        """
        if not self.auth.is_authenticated():
            raise ValueError("Not authenticated. Please authenticate first.")

        url = f"{self.BASE_URL}/{endpoint.lstrip('/')}"
        headers = self.auth.get_headers()

        for attempt in range(retry_count):
            try:
                # Wait for rate limiting
                self.rate_limiter.wait_if_needed()

                response = self.session.request(
                    method=method,
                    url=url,
                    headers=headers,
                    params=params,
                    json=json_data,
                    timeout=30,
                )

                # Handle rate limiting
                self.rate_limiter.handle_rate_limit_response(response)

                # Check for errors
                if response.status_code == 429:
                    # Rate limited - wait and retry
                    retry_after = int(response.headers.get("Retry-After", 60))
                    print(f"Rate limited. Waiting {retry_after} seconds...")
                    time.sleep(retry_after)
                    continue

                response.raise_for_status()
                return response.json()

            except requests.exceptions.RequestException as e:
                if attempt == retry_count - 1:
                    raise
                print(f"Request failed (attempt {attempt + 1}/{retry_count}): {e}")
                time.sleep(2 ** attempt)  # Exponential backoff

        raise RuntimeError("Max retries exceeded")

    # User Account Methods

    def get_user_account(self) -> Dict[str, Any]:
        """
        Get authenticated user's account information

        Returns:
            User account data
        """
        return self._make_request("GET", "/user_account")

    # Board Methods

    def get_boards(self, page_size: int = 25) -> List[Dict[str, Any]]:
        """
        Get user's boards

        Args:
            page_size: Number of boards per page

        Returns:
            List of board data
        """
        boards = []
        bookmark = None

        while True:
            params = {"page_size": page_size}
            if bookmark:
                params["bookmark"] = bookmark

            response = self._make_request("GET", "/boards", params=params)

            items = response.get("items", [])
            boards.extend(items)

            bookmark = response.get("bookmark")
            if not bookmark:
                break

        return boards

    def get_board_analytics(
        self,
        board_id: str,
        start_date: str,
        end_date: str,
        metric_types: Optional[List[str]] = None,
    ) -> Dict[str, Any]:
        """
        Get analytics for a specific board

        Args:
            board_id: Board ID
            start_date: Start date (YYYY-MM-DD)
            end_date: End date (YYYY-MM-DD)
            metric_types: List of metrics to retrieve

        Returns:
            Board analytics data
        """
        if metric_types is None:
            metric_types = ["IMPRESSION", "SAVE", "PIN_CLICK", "OUTBOUND_CLICK"]

        params = {
            "start_date": start_date,
            "end_date": end_date,
            "metric_types": ",".join(metric_types),
        }

        return self._make_request(
            "GET", f"/boards/{board_id}/analytics", params=params
        )

    # Pin Methods

    def get_pins(self, board_id: Optional[str] = None, page_size: int = 25) -> List[Dict[str, Any]]:
        """
        Get user's pins

        Args:
            board_id: Optional board ID to filter pins
            page_size: Number of pins per page

        Returns:
            List of pin data
        """
        pins = []
        bookmark = None

        while True:
            params = {"page_size": page_size}
            if bookmark:
                params["bookmark"] = bookmark

            endpoint = f"/boards/{board_id}/pins" if board_id else "/pins"
            response = self._make_request("GET", endpoint, params=params)

            items = response.get("items", [])
            pins.extend(items)

            bookmark = response.get("bookmark")
            if not bookmark:
                break

        return pins

    def get_pin_analytics(
        self,
        pin_id: str,
        start_date: str,
        end_date: str,
        metric_types: Optional[List[str]] = None,
    ) -> Dict[str, Any]:
        """
        Get analytics for a specific pin

        Args:
            pin_id: Pin ID
            start_date: Start date (YYYY-MM-DD)
            end_date: End date (YYYY-MM-DD)
            metric_types: List of metrics to retrieve

        Returns:
            Pin analytics data
        """
        if metric_types is None:
            metric_types = [
                "IMPRESSION",
                "SAVE",
                "PIN_CLICK",
                "OUTBOUND_CLICK",
                "VIDEO_MRC_VIEW",
                "VIDEO_AVG_WATCH_TIME",
                "VIDEO_V50_WATCH_TIME",
            ]

        params = {
            "start_date": start_date,
            "end_date": end_date,
            "metric_types": ",".join(metric_types),
        }

        return self._make_request(
            "GET", f"/pins/{pin_id}/analytics", params=params
        )

    # Search Methods

    def search_pins(
        self,
        query: str,
        page_size: int = 25,
        max_results: Optional[int] = None,
    ) -> List[Dict[str, Any]]:
        """
        Search for pins by query

        Args:
            query: Search query
            page_size: Number of results per page
            max_results: Maximum total results to return

        Returns:
            List of pin search results
        """
        pins = []
        bookmark = None
        total_fetched = 0

        while True:
            if max_results and total_fetched >= max_results:
                break

            params = {"query": query, "page_size": page_size}
            if bookmark:
                params["bookmark"] = bookmark

            response = self._make_request("GET", "/search/pins", params=params)

            items = response.get("items", [])
            pins.extend(items)
            total_fetched += len(items)

            bookmark = response.get("bookmark")
            if not bookmark:
                break

        if max_results:
            pins = pins[:max_results]

        return pins

    # Analytics Methods

    def get_user_analytics(
        self,
        start_date: str,
        end_date: str,
        metric_types: Optional[List[str]] = None,
        split_field: str = "NO_SPLIT",
    ) -> Dict[str, Any]:
        """
        Get user account analytics

        Args:
            start_date: Start date (YYYY-MM-DD)
            end_date: End date (YYYY-MM-DD)
            metric_types: List of metrics to retrieve
            split_field: How to split the data (NO_SPLIT, OWNED_CONTENT, etc.)

        Returns:
            User analytics data
        """
        if metric_types is None:
            metric_types = [
                "IMPRESSION",
                "SAVE",
                "PIN_CLICK",
                "OUTBOUND_CLICK",
                "ENGAGEMENT",
            ]

        params = {
            "start_date": start_date,
            "end_date": end_date,
            "metric_types": ",".join(metric_types),
            "split_field": split_field,
        }

        return self._make_request("GET", "/user_account/analytics", params=params)

    def get_top_pins_analytics(
        self,
        start_date: str,
        end_date: str,
        sort_by: str = "IMPRESSION",
        num_results: int = 50,
    ) -> Dict[str, Any]:
        """
        Get top performing pins analytics

        Args:
            start_date: Start date (YYYY-MM-DD)
            end_date: End date (YYYY-MM-DD)
            sort_by: Metric to sort by
            num_results: Number of results

        Returns:
            Top pins analytics data
        """
        params = {
            "start_date": start_date,
            "end_date": end_date,
            "sort_by": sort_by,
            "num_of_pins": num_results,
        }

        return self._make_request(
            "GET", "/user_account/analytics/top_pins", params=params
        )

    # Audience Insights Methods

    def get_audience_insights(self) -> Dict[str, Any]:
        """
        Get audience demographic insights

        Returns:
            Audience insights data
        """
        # Note: This endpoint may require business account
        try:
            return self._make_request("GET", "/user_account/analytics/audience_insights")
        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 403:
                return {
                    "error": "Audience insights require a business account",
                    "demographics": None,
                }
            raise

    # Trending Methods

    def get_trending_keywords(
        self,
        region: str = "US",
        trend_type: str = "growing",
    ) -> List[Dict[str, Any]]:
        """
        Get trending keywords (Note: This may require special access)

        Args:
            region: Region code (e.g., "US", "GB")
            trend_type: Type of trend ("growing", "popular")

        Returns:
            List of trending keywords
        """
        # Note: Trending API may require special partner access
        # This is a placeholder for the structure
        try:
            params = {"region": region, "trend_type": trend_type}
            return self._make_request("GET", "/trends/keywords", params=params)
        except requests.exceptions.HTTPError as e:
            if e.response.status_code in [403, 404]:
                return []
            raise

    # Helper Methods

    def get_date_range(self, days_back: int = 30) -> tuple[str, str]:
        """
        Get date range for analytics queries

        Args:
            days_back: Number of days to look back

        Returns:
            Tuple of (start_date, end_date) in YYYY-MM-DD format
        """
        end_date = datetime.now()
        start_date = end_date - timedelta(days=days_back)

        return (
            start_date.strftime("%Y-%m-%d"),
            end_date.strftime("%Y-%m-%d"),
        )

    def batch_get_pin_analytics(
        self,
        pin_ids: List[str],
        start_date: str,
        end_date: str,
    ) -> Dict[str, Dict[str, Any]]:
        """
        Get analytics for multiple pins

        Args:
            pin_ids: List of pin IDs
            start_date: Start date (YYYY-MM-DD)
            end_date: End date (YYYY-MM-DD)

        Returns:
            Dictionary mapping pin_id to analytics data
        """
        results = {}

        for pin_id in pin_ids:
            try:
                analytics = self.get_pin_analytics(pin_id, start_date, end_date)
                results[pin_id] = analytics
            except Exception as e:
                print(f"Error getting analytics for pin {pin_id}: {e}")
                results[pin_id] = {"error": str(e)}

        return results
