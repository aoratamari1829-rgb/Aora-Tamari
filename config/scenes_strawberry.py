"""
Fruit Fortresses — Episode: Strawberry (完熟イチゴ)
Scene definitions with optimized prompts for each generation tool.
"""

EPISODE = {
    "id": "strawberry",
    "title": "Strawberry Fortress — The Hidden Palace Inside a Strawberry",
    "title_ja": "イチゴの城 — 完熟イチゴの中に隠された宮殿",
    "description": (
        "Discover the impossible: a fully-realized luxury penthouse hidden "
        "inside a single, ripe strawberry. Every seed is a window. "
        "Every droplet of juice, a waterfall pool. Welcome to Aora Tamari's "
        "Fruit Fortresses — where nature becomes architecture."
    ),
    "target_views": "60M+",
    "fruit": "Strawberry (完熟イチゴ)",
}

SCENES = [
    # ─────────────────────────────────────────────────────
    # Scene 1 — VIDEO (Google Veo3)
    # ─────────────────────────────────────────────────────
    {
        "id": 1,
        "type": "video",
        "tool": "google_veo3",
        "duration_seconds": 4,
        "title": "The Cut — Macro Opening",
        "prompt": (
            "Extreme macro cinematic shot of a giant ripe strawberry surface "
            "covered in morning dew droplets, glistening under soft golden "
            "sunrise light. The strawberry fills the entire 9:16 frame. "
            "A silver knife blade slowly enters from the top of frame and "
            "begins to slice through the strawberry in ultra-slow motion. "
            "The juice begins to seep. Hyper-realistic 8K texture. "
            "ASMR-quality sound design with the soft crunch of the flesh. "
            "Cinematic depth of field. Aspect ratio 9:16. "
            "Shot style: extreme macro photography, luxury product reveal."
        ),
        "negative_prompt": (
            "cartoon, anime, flat, low quality, text, watermark, "
            "artificial lighting, studio background"
        ),
        "camera": "Extreme macro, slow push-in, 120fps slow motion",
        "audio": "ASMR: dew droplets, soft knife slice, ambient morning birds",
    },
    # ─────────────────────────────────────────────────────
    # Scene 2 — IMAGE (NanobabanaPro / Imagen 3)
    # ─────────────────────────────────────────────────────
    {
        "id": 2,
        "type": "image",
        "tool": "nanobanana_pro",
        "title": "The Reveal — Crystal Lobby Inside the Strawberry",
        "prompt": (
            "Cross-section of a giant ripe strawberry cut open, revealing "
            "a breathtaking 5-star hotel lobby hidden inside. The red flesh "
            "walls curve organically around the space. A monumental crystal "
            "chandelier hangs from the center, refracting warm rose-gold light "
            "across the interior. White marble floors reflect the chandelier. "
            "Spiral golden staircases rise along the inner walls of the "
            "strawberry. Lush tropical plants placed between the seed-windows. "
            "The exterior cut shows vivid red strawberry flesh contrasting "
            "with the impossible luxury within. "
            "Hyper-realistic, 8K, cinematic, luxury hotel interior design. "
            "Aspect ratio 9:16. Shot from slightly above looking down into "
            "the open strawberry."
        ),
        "negative_prompt": (
            "cartoon, flat, dark, dirty, low quality, text, watermark, ugly"
        ),
        "style": "Hyper-realistic architectural visualization, cinematic 8K",
    },
    # ─────────────────────────────────────────────────────
    # Scene 3 — IMAGE (NanobabanaPro / Imagen 3)
    # ─────────────────────────────────────────────────────
    {
        "id": 3,
        "type": "image",
        "tool": "nanobanana_pro",
        "title": "The Seed Windows — Modern Living Room",
        "prompt": (
            "Ultra-luxury modern living room inside a giant strawberry. "
            "The walls are made of living strawberry flesh — warm red, "
            "glistening, organic texture like the most expensive red marble. "
            "Each strawberry seed on the exterior has become a diamond-shaped "
            "floor-to-ceiling window, flooding the room with warm natural "
            "sunlight and green garden views outside. "
            "Interior: cream and ivory minimalist furniture, floating shelves, "
            "a fireplace set into the flesh wall, a plush white sofa, "
            "and a low Japanese-inspired coffee table with a gold pineapple "
            "sculpture as a nod to the Aora Tamari brand. "
            "The organic curved ceiling slopes with the natural strawberry "
            "shape. Mood lighting: warm amber and rose gold. "
            "8K, hyper-realistic, architectural photography, 9:16 aspect ratio."
        ),
        "negative_prompt": (
            "cartoon, anime, flat, dark, cluttered, low quality, watermark"
        ),
        "style": "Luxury interior architectural photography, 8K hyper-real",
    },
    # ─────────────────────────────────────────────────────
    # Scene 4 — IMAGE (NanobabanaPro / Imagen 3)
    # ─────────────────────────────────────────────────────
    {
        "id": 4,
        "type": "image",
        "tool": "nanobanana_pro",
        "title": "The Infinity Pool — Strawberry Crown Terrace",
        "prompt": (
            "Rooftop terrace of a luxury strawberry penthouse. "
            "An infinity pool filled with crystal-clear water tinted the "
            "faintest rose-pink sits at the edge of the terrace. "
            "Juice drips cascade off the pool's edge like a waterfall into "
            "the sky below — an impossible but beautiful illusion. "
            "The giant green strawberry crown leaves (hulls) arch above like "
            "organic architectural fronds, backlit by a vivid sunset sky in "
            "orange, pink, and purple. "
            "A cityscape far below. Champagne glasses on the pool ledge. "
            "Sun loungers with white cushions. Ambient lanterns. "
            "A guest in the pool silhouetted against the sunset. "
            "Shot from inside the pool looking toward the horizon through "
            "the strawberry leaves. 8K hyper-realistic, cinematic, 9:16."
        ),
        "negative_prompt": (
            "cartoon, dark, dull, low quality, watermark, crowded, text"
        ),
        "style": "Luxury resort photography, golden hour, 8K cinematic",
    },
    # ─────────────────────────────────────────────────────
    # Scene 5 — VIDEO (Google Veo3)
    # ─────────────────────────────────────────────────────
    {
        "id": 5,
        "type": "video",
        "tool": "google_veo3",
        "duration_seconds": 5,
        "title": "The Cozy Reveal — Dolly-In to Ultimate Comfort",
        "prompt": (
            "Smooth cinematic dolly-in shot moving slowly through the "
            "interior of the strawberry fortress penthouse. "
            "The camera begins in the hallway — strawberry-flesh red walls "
            "with seed windows glowing amber — and glides forward into the "
            "living room. A fire crackles in the organic flesh-wall fireplace. "
            "Soft jazz plays. A fluffy white throw blanket is draped over "
            "a deep cream sofa facing the seed-windows. "
            "A cup of steaming tea sits on the coffee table. "
            "Candlelight flickers. The camera slows as it approaches the "
            "sofa and gently comes to rest. Extreme cozy, warm, intimate mood. "
            "The Aora Tamari logo subtly appears bottom-center as the shot "
            "comes to a peaceful end. "
            "8K hyper-realistic, cinematic depth of field, 9:16 aspect ratio. "
            "Dolly-in camera movement, 24fps cinematic."
        ),
        "negative_prompt": (
            "jittery camera, cartoon, flat, cold lighting, empty, sterile, "
            "text overlay except logo, watermark"
        ),
        "camera": "Smooth dolly-in, 24fps cinematic, shallow depth of field",
        "audio": "Soft jazz, crackling fire, ambient warmth, gentle breeze",
    },
]
