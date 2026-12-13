import os
from functools import lru_cache


class Settings:
    app_name = "Budget Agent"
    db_path = os.environ.get("BUDGETAGENT_DB", os.path.join(os.path.expanduser("~"), ".budgetagent", "data.db"))
    gemini_api_key = property(lambda self: os.environ.get("GEMINI_API_KEY"))


@lru_cache
def get_settings() -> Settings:
    return Settings()
