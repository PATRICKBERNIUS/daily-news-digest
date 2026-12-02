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

# replace this with your name for the email subject line
USER_NAME = "Patrick"


