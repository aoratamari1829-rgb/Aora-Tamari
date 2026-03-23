#!/usr/bin/env python3
"""
Aora Tamari — Fruit Fortresses Reel Pipeline
============================================

Orchestrates the full pipeline for one episode:
  1. Generate video scenes with Google Veo 3
  2. Generate image scenes with Google Imagen 3
  3. Assemble all scenes into a final 9:16 reel via FFmpeg
  4. Upload & schedule the reel on YouTube Shorts

Usage:
    python main.py [--episode strawberry] [--skip-generate] [--skip-upload]

Environment variables required:
    GOOGLE_CLOUD_PROJECT   — GCP project with Vertex AI enabled
    GOOGLE_APPLICATION_CREDENTIALS — Path to service account JSON
    (YouTube OAuth handled interactively on first run)
"""

import argparse
import logging
import sys
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-8s  %(name)s — %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("aora_tamari")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Aora Tamari Fruit Fortresses pipeline")
    parser.add_argument(
        "--episode", default="strawberry",
        choices=["strawberry"],
        help="Which episode to produce",
    )
    parser.add_argument(
        "--skip-generate", action="store_true",
        help="Skip AI generation (use existing files in outputs/)",
    )
    parser.add_argument(
        "--skip-upload", action="store_true",
        help="Skip YouTube upload (assemble reel only)",
    )
    parser.add_argument(
        "--publish-now", action="store_true",
        help="Publish immediately instead of scheduling",
    )
    return parser.parse_args()


def run_strawberry_episode(args: argparse.Namespace) -> None:
    from config.scenes_strawberry import SCENES
    from generators.veo3_generator import Veo3Generator
    from generators.image_generator import ImageGenerator
    from generators.reel_assembler import assemble_reel
    from youtube.uploader import YouTubeUploader
    from youtube.metadata import build_metadata
    from youtube.scheduler import iso_publish_time

    scene_assets: dict[int, Path] = {}

    # ── Step 1 & 2: Generate content ──────────────────────────────────────────
    if not args.skip_generate:
        logger.info("=== STEP 1: Generating video scenes (Veo 3) ===")
        veo = Veo3Generator(output_dir="outputs/videos")
        video_results = veo.generate_all_video_scenes(SCENES)
        scene_assets.update(video_results)

        logger.info("=== STEP 2: Generating image scenes (Imagen 3) ===")
        img = ImageGenerator(output_dir="outputs/images")
        image_results = img.generate_all_image_scenes(SCENES, num_images=4)
        # Use the first variant for the reel; rest kept for manual selection
        for scene_id, paths in image_results.items():
            scene_assets[scene_id] = paths[0]
            logger.info(
                "Scene %d — %d image variants generated; using: %s",
                scene_id, len(paths), paths[0].name,
            )
    else:
        logger.info("Skipping generation — loading existing assets from outputs/")
        for f in sorted(Path("outputs/videos").glob("scene_*.mp4")):
            scene_id = int(f.stem.split("_")[1])
            scene_assets[scene_id] = f
        for f in sorted(Path("outputs/images").glob("scene_*_v1.png")):
            scene_id = int(f.stem.split("_")[1])
            scene_assets[scene_id] = f

    logger.info("Assets loaded for scenes: %s", sorted(scene_assets.keys()))

    # ── Step 3: Assemble reel ──────────────────────────────────────────────────
    logger.info("=== STEP 3: Assembling reel ===")
    reel_path = assemble_reel(
        scene_assets,
        output_path="outputs/fruit_fortresses_strawberry_reel.mp4",
    )
    logger.info("Reel ready: %s", reel_path)

    # ── Step 4: Upload to YouTube ──────────────────────────────────────────────
    if args.skip_upload:
        logger.info("Skipping YouTube upload (--skip-upload flag set).")
        return

    logger.info("=== STEP 4: Uploading to YouTube Shorts ===")
    meta = build_metadata("strawberry")
    publish_at = None if args.publish_now else iso_publish_time()
    if publish_at:
        logger.info("Scheduled publish time (UTC): %s", publish_at)
    else:
        logger.info("Publishing immediately.")

    uploader = YouTubeUploader()
    response = uploader.upload_short(
        video_path=reel_path,
        title=meta["title"],
        description=meta["description"],
        tags=meta["tags"],
        publish_at=publish_at,
        category_id=meta["category_id"],
    )

    video_id = response["id"]
    logger.info(
        "Done! YouTube Shorts URL: https://www.youtube.com/shorts/%s", video_id
    )


EPISODE_RUNNERS = {
    "strawberry": run_strawberry_episode,
}


def main() -> None:
    args = parse_args()
    runner = EPISODE_RUNNERS.get(args.episode)
    if not runner:
        logger.error("Unknown episode: %s", args.episode)
        sys.exit(1)
    runner(args)


if __name__ == "__main__":
    main()
