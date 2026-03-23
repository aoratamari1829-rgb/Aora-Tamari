"""
Google Veo3 video generation via Vertex AI.

Handles Scene 1 and Scene 5 for the Fruit Fortresses series.
API: Google Cloud Vertex AI — Video Generation (Veo 3)
"""

import os
import time
import json
import logging
from pathlib import Path
from typing import Optional

import vertexai
from vertexai.preview.vision_models import VideoGenerationModel

logger = logging.getLogger(__name__)


class Veo3Generator:
    """Generate cinematic video clips using Google Veo 3 via Vertex AI."""

    MODEL_ID = "veo-3.0-generate-preview"
    # Veo 3 supports up to 8 seconds; we target 4–5 per scene
    MAX_DURATION = 8

    def __init__(
        self,
        project_id: Optional[str] = None,
        location: str = "us-central1",
        output_dir: str = "outputs/videos",
    ):
        self.project_id = project_id or os.environ["GOOGLE_CLOUD_PROJECT"]
        self.location = location
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

        vertexai.init(project=self.project_id, location=self.location)
        self.model = VideoGenerationModel.from_pretrained(self.MODEL_ID)
        logger.info("Veo3Generator initialised — model: %s", self.MODEL_ID)

    def generate(self, scene: dict) -> Path:
        """
        Generate a video for a given scene definition.

        Args:
            scene: Scene dict from config/scenes_*.py with keys:
                   id, prompt, negative_prompt, duration_seconds, title

        Returns:
            Path to the saved .mp4 file.
        """
        scene_id = scene["id"]
        duration = min(scene.get("duration_seconds", 5), self.MAX_DURATION)
        output_path = self.output_dir / f"scene_{scene_id:02d}.mp4"

        logger.info(
            "Generating video — Scene %d: %s (%ds)",
            scene_id,
            scene["title"],
            duration,
        )

        generation_params = {
            "prompt": scene["prompt"],
            "negative_prompt": scene.get("negative_prompt", ""),
            "duration_seconds": duration,
            "aspect_ratio": "9:16",
            "output_gcs_uri": f"gs://{self.project_id}-veo3-outputs/scene_{scene_id:02d}.mp4",
        }

        operation = self.model.generate_video(**generation_params)

        # Poll until complete (Veo3 is async; typical wait: 2–5 min)
        logger.info("Waiting for Veo3 operation to complete...")
        video = self._wait_for_operation(operation)

        # Download from GCS to local output dir
        video.save(str(output_path))
        logger.info("Video saved — %s", output_path)
        return output_path

    def _wait_for_operation(self, operation, poll_interval: int = 30):
        """Poll a long-running Veo3 operation until it finishes."""
        while not operation.done():
            logger.info("  Still generating… checking again in %ds", poll_interval)
            time.sleep(poll_interval)
        if operation.exception():
            raise RuntimeError(f"Veo3 generation failed: {operation.exception()}")
        return operation.result()

    def generate_all_video_scenes(self, scenes: list) -> dict[int, Path]:
        """
        Generate all video-type scenes.

        Args:
            scenes: Full list of scene dicts from an episode config.

        Returns:
            Mapping of scene_id -> output Path.
        """
        results = {}
        video_scenes = [s for s in scenes if s["type"] == "video"]
        for scene in video_scenes:
            path = self.generate(scene)
            results[scene["id"]] = path
        return results
