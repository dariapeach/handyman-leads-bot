import requests

from app.config import settings


class NextdoorLeadSource:
    def __init__(self):
        self.base_url = "https://nextdoor.com/content_api/v2/search_post"
        self.bearer_token = settings.NEXTDOOR_BEARER_TOKEN

    def search(self, keyword: str, location):
        if not self.bearer_token:
            raise ValueError("NEXTDOOR_BEARER_TOKEN is missing")

        headers = {
            "Authorization": f"Bearer {self.bearer_token}",
            "Accept": "application/json",
        }

        params = {
            "query": keyword,
            "lat": location.latitude,
            "lon": location.longitude,
            "radius": location.radius_miles,
        }

        response = requests.get(
            self.base_url,
            headers=headers,
            params=params,
            timeout=30,
        )

        response.raise_for_status()

        data = response.json()

        return self._normalize_results(data, keyword=keyword, location=location)

    def _normalize_results(self, data, keyword: str, location):
        """
        Convert Nextdoor API response into the same structure used by the monitor.

        Expected output format:
        [
            {
                "source": "nextdoor",
                "source_post_id": "...",
                "title": "...",
                "body": "...",
                "url": "...",
            }
        ]
        """
        results = []

        raw_posts = (
            data.get("posts")
            or data.get("results")
            or data.get("data")
            or []
        )

        for item in raw_posts:
            source_post_id = str(
                item.get("id")
                or item.get("post_id")
                or item.get("uuid")
                or ""
            ).strip()

            if not source_post_id:
                continue

            title = (
                item.get("title")
                or item.get("headline")
                or item.get("subject")
                or f"Nextdoor lead for {keyword}"
            )

            body = (
                item.get("body")
                or item.get("description")
                or item.get("text")
                or ""
            )

            url = (
                item.get("url")
                or item.get("permalink")
                or item.get("link")
                or ""
            )

            results.append(
                {
                    "source": "nextdoor",
                    "source_post_id": source_post_id,
                    "title": title,
                    "body": body,
                    "url": url,
                }
            )

        return results