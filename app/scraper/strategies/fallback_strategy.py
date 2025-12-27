def fallback(page):
    return {
        "name": page.title(),
        "description": None,
        "followers_count": None
    }
