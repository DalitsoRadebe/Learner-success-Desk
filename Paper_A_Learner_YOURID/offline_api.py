
def future_rest_endpoint() -> dict:
    """Return a documented future REST payload shape; no network call is made."""
    
    
    return {
        "base_url": "https://api.example.local",
        "endpoints": [
            {"method": "GET", "path": "/learners", "purpose": "Retrieve learners"},
            {"method": "POST", "path": "/learners", "purpose": "Create a learner"},
            {"method": "PUT", "path": "/learners/{id}", "purpose": "Update a learner"},
            {"method": "DELETE", "path": "/learners/{id}", "purpose": "Delete a learner"},
        ],
        "status": "offline placeholder - no API access in the examination environment",
    }
