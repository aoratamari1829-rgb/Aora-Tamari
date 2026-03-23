"""
Image generation for still scenes (Scenes 2, 3, 4).

Primary: Google Imagen 3 via Vertex AI (production-ready, 8K-equivalent output)
Fallback label in prompts: "NanobabanaPro" style — ultra-realistic luxury imagery.

The generator produces 9:16 vertical images at the highest available resolution.
"""

import os
import logging
from pathlib import Path
from typing import Optional

import vertexai
from vertexai.preview.vision_models import ImageGenerationModel

logger = logging.getLogger(__name__)


class ImageGenerator:
    """Generate hyper-realistic luxury images using Google Imagen 3."""

    MODEL_ID = "imagen-3.0-generate-002"  # Imagen 3, highest quality tier
    # Imagen 3 native max; we request the largest portrait size available
    OUTPUT_SIZE = "1024x1792"  # 9:16 portrait (≈ 9:16 at 1024 wide)

    def __init__(
        self,
        project_id: Optional[str] = None,
        location: str = "us-central1",
        output_dir: str = "outputs/images",
    ):
        self.project_id = project_id or os.environ["GOOGLE_CLOUD_PROJECT"]
        self.location = location
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

        vertexai.init(project=self.project_id, location=self.location)
        self.model = ImageGenerationModel.from_pretrained(self.MODEL_ID)
        logger.info("ImageGenerator initialised — model: %s", self.MODEL_ID)

    def generate(self, scene: dict, num_images: int = 4) -> list[Path]:
        """
        Generate candidate images for a still scene.

        Args:
            scene: Scene dict with id, prompt, negative_prompt, title.
            num_images: How many variants to generate (best-of selection).

        Returns:
            List of Paths to saved PNG files.
        """
        scene_id = scene["id"]
        logger.info(
            "Generating images — Scene %d: %s (%d variants)",
            scene_id,
            scene["title"],
            num_images,
        )

        images = self.model.generate_images(
            prompt=scene["prompt"],
            negative_prompt=scene.get("negative_prompt", ""),
            number_of_images=num_images,
            aspect_ratio="9:16",
            safety_filter_level="block_few",
            person_generation="allow_adult",
        )

        paths = []
        for idx, image in enumerate(images):
            out_path = self.output_dir / f"scene_{scene_id:02d}_v{idx + 1}.png"
            image.save(str(out_path), include_generation_parameters=True)
            logger.info("  Saved: %s", out_path)
            paths.append(out_path)

        return paths

    def generate_all_image_scenes(
        self, scenes: list, num_images: int = 4
    ) -> dict[int, list[Path]]:
        """
        Generate all image-type scenes.

        Args:
            scenes: Full list of scene dicts from an episode config.
            num_images: Variants per scene.

        Returns:
            Mapping of scene_id -> list of image Paths.
        """
        results = {}
        image_scenes = [s for s in scenes if s["type"] == "image"]
        for scene in image_scenes:
            paths = self.generate(scene, num_images=num_images)
            results[scene["id"]] = paths
        return results
