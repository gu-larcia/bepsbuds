"""WiseOldMan API client for Competition Analytics."""

import requests
from typing import Dict, List, Optional, Any
from datetime import datetime
import time


class WOMClient:
    """Client for WiseOldMan API v2 focused on competition data."""
    
    def __init__(
        self, 
        base_url: str = "https://api.wiseoldman.net/v2",
        api_key: Optional[str] = None,
        user_agent: str = "Competition-Analytics/2.0"
    ):
        self.base_url = base_url
        self._session = requests.Session()
        self.api_key = api_key
        
        headers = {"User-Agent": user_agent}
        if api_key:
            headers["x-api-key"] = api_key
        
        self._session.headers.update(headers)
        
        # Track rate limiting
        self._last_request_time = 0
        self._min_request_interval = 0.1  # 100ms between requests
    
    def _rate_limit(self):
        """Ensure we don't exceed rate limits."""
        elapsed = time.time() - self._last_request_time
        if elapsed < self._min_request_interval:
            time.sleep(self._min_request_interval - elapsed)
        self._last_request_time = time.time()
    
    def _get(self, endpoint: str, params: Optional[Dict] = None) -> Any:
        """Make GET request to API with rate limiting."""
        self._rate_limit()
        url = f"{self.base_url}{endpoint}"
        response = self._session.get(url, params=params, timeout=30)
        response.raise_for_status()
        return response.json()
    
    # ===== Group Endpoints =====
    
    def get_group(self, group_id: int) -> Dict:
        """
        Get group details.
        
        Returns: {
            id, name, clanChat, description, homeworld, verified,
            memberCount, createdAt, updatedAt, patron, profileImage, bannerImage
        }
        """
        return self._get(f"/groups/{group_id}")
    
    def get_group_competitions(self, group_id: int) -> List[Dict]:
        """
        Get all competitions for a group.
        
        Returns list of: {
            id, title, metric, type, startsAt, endsAt, 
            groupId, score, createdAt, updatedAt, group,
            participantCount
        }
        """
        return self._get(f"/groups/{group_id}/competitions")
    
    # ===== Competition Endpoints =====
    
    def get_competition(self, competition_id: int) -> Dict:
        """
        Get full competition details with all participants.
        
        Returns: {
            id, title, metric, type, startsAt, endsAt, groupId,
            score, createdAt, updatedAt, group, participantCount,
            participations: [{
                playerId, competitionId, teamName, createdAt, updatedAt,
                player: {id, username, displayName, ...},
                progress: {start, end, gained}
            }]
        }
        """
        return self._get(f"/competitions/{competition_id}")
    
    def get_competition_csv(self, competition_id: int) -> str:
        """Get competition results as CSV (useful for export)."""
        self._rate_limit()
        url = f"{self.base_url}/competitions/{competition_id}/csv"
        response = self._session.get(url, timeout=30)
        response.raise_for_status()
        return response.text
    
    # ===== Utility Methods =====
    
    def search_groups(self, name: str, limit: int = 20) -> List[Dict]:
        """Search for groups by name."""
        return self._get("/groups", params={"name": name, "limit": limit})
    
    def get_rate_limit_status(self) -> Dict[str, Any]:
        """Return info about API key status."""
        return {
            "has_api_key": bool(self.api_key),
            "rate_limit": "100 req/min" if self.api_key else "20 req/min",
        }
    
    def validate_group(self, group_id: int) -> Optional[Dict]:
        """
        Validate a group ID exists and return basic info.
        Returns None if group doesn't exist.
        """
        try:
            return self.get_group(group_id)
        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 404:
                return None
            raise


def parse_wom_datetime(dt_string: Optional[str]) -> Optional[datetime]:
    """Parse WOM API datetime string to datetime object."""
    if not dt_string:
        return None
    
    try:
        # Handle both formats
        if dt_string.endswith("Z"):
            dt_string = dt_string[:-1] + "+00:00"
        return datetime.fromisoformat(dt_string)
    except (ValueError, AttributeError):
        return None
