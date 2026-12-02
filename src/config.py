"""
Central config for the news digest pipeline.
Edit TOPICS to change what you track.
"""



from pathlib import Path


PROJ_ROOT = Path(__file__).resolve().parent.parent
DATA = PROJ_ROOT / "data"
SITE = PROJ_ROOT / "site"
ENV = PROJ_ROOT / ".env"





TOPICS = [
    "artificial intelligence",
    "technology",
    "biotechnology",
    "health research",
    "scientific breakthrough",
]

# How many articles to fetch per topic, per run. You can change this
ARTICLES_PER_TOPIC = 20


USER_NAME = "your first name or whatever name you want in the email subject line"


