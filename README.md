# Aora Tamari — Fruit Fortresses Reel Pipeline

Automated content pipeline for the **Fruit Fortresses** series on the
[Aora Tamari AI](https://www.youtube.com/@AoraTamari-b7v) YouTube channel.

Generates hyper-realistic 9:16 cinematic reels where giant fruits contain
ultra-luxurious hidden penthouses, then uploads them to YouTube Shorts automatically.

---

## Episode 2 — Strawberry Fortress 🍓

| Scene | Type | Tool | Description |
|-------|------|------|-------------|
| 1 | Video | Google Veo 3 | Macro knife-cut opening of a giant dewy strawberry |
| 2 | Image | Google Imagen 3 | Crystal chandelier hotel lobby revealed inside the fruit |
| 3 | Image | Google Imagen 3 | Seed-windows living room with strawberry-flesh walls |
| 4 | Image | Google Imagen 3 | Infinity pool terrace under the strawberry crown |
| 5 | Video | Google Veo 3 | Dolly-in cozy penthouse interior reveal |

---

## Setup

### 1. Prerequisites

- Python 3.11+
- [FFmpeg](https://ffmpeg.org/download.html) (`sudo apt-get install ffmpeg`)
- Google Cloud project with **Vertex AI API** enabled
- YouTube Data API v3 OAuth 2.0 credentials

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Google Cloud

```bash
export GOOGLE_CLOUD_PROJECT=your-gcp-project-id
export GOOGLE_APPLICATION_CREDENTIALS=path/to/service-account.json
```

### 4. Configure YouTube OAuth

Place your `client_secrets.json` (from Google Cloud Console → APIs → YouTube Data API v3)
at `~/.config/aora-tamari/client_secrets.json`.

On first run the browser will open for OAuth consent. The token is saved automatically.

---

## Usage

### Full pipeline (generate → assemble → upload & schedule)

```bash
python main.py --episode strawberry
```

### Generate and assemble only (no upload)

```bash
python main.py --episode strawberry --skip-upload
```

### Upload existing outputs (skip generation)

```bash
python main.py --episode strawberry --skip-generate
```

### Publish immediately (no scheduling)

```bash
python main.py --episode strawberry --publish-now
```

---

## Output Structure

```
outputs/
├── videos/
│   ├── scene_01.mp4          # Veo 3 — Macro knife cut
│   └── scene_05.mp4          # Veo 3 — Dolly-in cozy reveal
├── images/
│   ├── scene_02_v1.png       # Imagen 3 — Lobby (variant 1, used in reel)
│   ├── scene_02_v2.png       # Imagen 3 — Lobby (variant 2, reserve)
│   ├── scene_02_v3.png
│   ├── scene_02_v4.png
│   ├── scene_03_v1.png       # Imagen 3 — Living room
│   ├── scene_04_v1.png       # Imagen 3 — Infinity pool
│   └── ...
└── fruit_fortresses_strawberry_reel.mp4   # Final assembled reel
```

---

## Series Roadmap

| Episode | Fruit | Status |
|---------|-------|--------|
| Ep. 1 | Pineapple | ✅ Published (60M+ views) |
| Ep. 2 | Strawberry | 🔄 This branch |
| Ep. 3 | Watermelon | 📋 Planned |
| Ep. 4 | Durian | 📋 Planned |
| Ep. 5 | Coconut | 📋 Planned |

---

## Publishing Schedule

The scheduler targets maximum reach across US and Japan audiences:

| Day | Time (UTC) | EST | JST |
|-----|-----------|-----|-----|
| Wednesday | 13:00 | 9:00 AM | 22:00 |
| Saturday | 14:00 | 10:00 AM | 23:00 |

---

*Aora Tamari — Where Nature Becomes Luxury*
