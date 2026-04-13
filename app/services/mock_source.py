class MockLeadSource:
    def search(self, keyword: str, location):
        safe_keyword = keyword.lower().replace(" ", "-")
        safe_location = location.name.lower().replace(" ", "-")

        return [
            {
                "source": "mock",
                "source_post_id": f"{safe_location}-{safe_keyword}-001",
                "title": f"Need help with {keyword} in {location.name}",
                "body": f"Looking for someone near {location.name} for {keyword}.",
                "url": f"https://example.com/{safe_location}/{safe_keyword}/001",
            },
            {
                "source": "mock",
                "source_post_id": f"{safe_location}-{safe_keyword}-002",
                "title": f"Need a handyman for {keyword} in {location.name}",
                "body": f"Homeowner in {location.name} needs help with {keyword}.",
                "url": f"https://example.com/{safe_location}/{safe_keyword}/002",
            },
        ]