"""
YouTube metadata builder for Aora Tamari Fruit Fortresses series.

Generates optimised titles, descriptions, and tag sets for each episode
to maximise discoverability and watch-time on YouTube Shorts.
"""

from config.brand import BRAND
from config.scenes_strawberry import EPISODE


# ─── Strawberry Episode Metadata ──────────────────────────────────────────────

STRAWBERRY_METADATA = {
    "title": (
        "Inside the Strawberry Fortress 🍓 — Aora Tamari | Fruit Fortresses Ep.2"
    ),
    "description": """\
🍓 What if the world's most luxurious penthouse was hidden inside a ripe strawberry?

Welcome to Fruit Fortresses — where Aora Tamari reimagines nature as the ultimate luxury architecture.

In this episode: a fully-realized 5-star hotel lobby, seed-window living rooms, a rooftop infinity pool, and the coziest retreat you've never imagined — all inside a single, perfect strawberry.

✨ Hyper-realistic AI Cinematic | 8K | Veo 3 + Imagen 3

─────────────────────────────
🏰 FRUIT FORTRESSES Series
─────────────────────────────
Ep.1 — The Pineapple Palace (60M+ views)
Ep.2 — The Strawberry Fortress ← YOU ARE HERE
More coming soon…

─────────────────────────────
🔔 Subscribe to Aora Tamari AI for weekly Fruit Fortresses drops:
https://www.youtube.com/@AoraTamari-b7v

─────────────────────────────
#FruitFortresses #AoraTamari #StrawberryFortress #LuxuryLiving \
#AIArt #HyperRealistic #Shorts #CGI #InteriorDesign #DreamHome \
#ArchitectureDesign #Surrealism #Veo3 #Imagen3 #AIVideo
""",
    "tags": [
        "Fruit Fortresses",
        "Aora Tamari",
        "Strawberry Fortress",
        "luxury penthouse",
        "AI art",
        "hyper realistic",
        "CGI architecture",
        "interior design",
        "AI video",
        "YouTube Shorts",
        "Veo3",
        "Imagen 3",
        "surrealism",
        "dream home",
        "luxury interior",
        "AI generated",
        "cinematic AI",
        "architecture",
        "pineapple building",
        "fruit building",
    ],
    "category_id": "22",  # People & Blogs
    "thumbnail_prompt": (
        "Split-frame thumbnail: left half shows a giant ripe red strawberry "
        "exterior; right half reveals a stunning crystal chandelier luxury "
        "hotel lobby hidden inside. Bold text at bottom: 'INSIDE THE STRAWBERRY'. "
        "Deep red and gold color grading. 1280x720. Eye-catching, high contrast."
    ),
}


def build_metadata(episode_key: str = "strawberry") -> dict:
    """Return the full metadata dict for the given episode."""
    registry = {
        "strawberry": STRAWBERRY_METADATA,
    }
    if episode_key not in registry:
        raise ValueError(f"Unknown episode: {episode_key}. Available: {list(registry)}")
    return registry[episode_key]
