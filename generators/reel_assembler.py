"""
Reel assembler — stitches video clips and still images into a single
9:16 Instagram / YouTube Shorts reel using FFmpeg.

Scene order: 1 (video) → 2 (image) → 3 (image) → 4 (image) → 5 (video)
Still images are displayed for a configurable duration with a Ken Burns effect.
"""

import subprocess
import logging
import shutil
from pathlib import Path

logger = logging.getLogger(__name__)

# How long each still image is shown in the final reel (seconds)
STILL_DURATION = 4
# Fade between scenes (seconds)
FADE_DURATION = 0.5


def _check_ffmpeg() -> None:
    if not shutil.which("ffmpeg"):
        raise EnvironmentError(
            "ffmpeg not found. Install it: sudo apt-get install ffmpeg"
        )


def _build_ken_burns_filter(duration: float, idx: int) -> str:
    """Return an FFmpeg filter chain for a gentle Ken Burns (zoom-pan) effect."""
    # Alternate between zoom-in and subtle pan to add motion to stills
    fps = 30
    frames = int(duration * fps)
    if idx % 2 == 0:
        # Slow zoom in from 1.0x to 1.05x
        zoom = f"zoompan=z='min(zoom+0.0015,1.05)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s=1080x1920:fps={fps}"
    else:
        # Slow pan right + zoom
        zoom = f"zoompan=z='1.05':x='min(iw*0.01*on/{frames},iw*0.01)':y='ih/2-(ih/zoom/2)':d={frames}:s=1080x1920:fps={fps}"
    return zoom


def assemble_reel(
    scene_assets: dict[int, Path],
    output_path: str = "outputs/fruit_fortresses_strawberry_reel.mp4",
) -> Path:
    """
    Assemble the final reel from scene assets.

    Args:
        scene_assets: {scene_id: Path} — videos as .mp4, images as .png/.jpg
        output_path: Where to save the final reel.

    Returns:
        Path to the assembled reel.
    """
    _check_ffmpeg()
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)

    # Build intermediate clips for each scene
    clip_paths = []
    still_idx = 0
    for scene_id in sorted(scene_assets.keys()):
        asset = scene_assets[scene_id]
        clip_out = output.parent / f"clip_{scene_id:02d}.mp4"

        if asset.suffix in {".mp4", ".mov", ".webm"}:
            # Video: scale to 1080x1920, ensure 30fps
            cmd = [
                "ffmpeg", "-y", "-i", str(asset),
                "-vf", "scale=1080:1920:force_original_aspect_ratio=decrease,"
                       "pad=1080:1920:(ow-iw)/2:(oh-ih)/2,fps=30",
                "-c:v", "libx264", "-preset", "slow", "-crf", "18",
                "-c:a", "aac", "-b:a", "192k",
                str(clip_out),
            ]
        else:
            # Still image: Ken Burns effect → video clip
            kb_filter = _build_ken_burns_filter(STILL_DURATION, still_idx)
            still_idx += 1
            cmd = [
                "ffmpeg", "-y",
                "-loop", "1", "-t", str(STILL_DURATION), "-i", str(asset),
                "-vf", kb_filter + ",format=yuv420p",
                "-c:v", "libx264", "-preset", "slow", "-crf", "18",
                "-r", "30",
                "-an",
                str(clip_out),
            ]

        logger.info("Encoding clip for scene %d: %s", scene_id, " ".join(cmd))
        subprocess.run(cmd, check=True, capture_output=True)
        clip_paths.append(clip_out)

    # Concatenate all clips with cross-dissolve fade
    concat_list = output.parent / "concat_list.txt"
    with open(concat_list, "w") as f:
        for cp in clip_paths:
            f.write(f"file '{cp.resolve()}'\n")

    # Simple concat (no audio crossfade for now — music added in post)
    concat_cmd = [
        "ffmpeg", "-y",
        "-f", "concat", "-safe", "0", "-i", str(concat_list),
        "-c:v", "libx264", "-preset", "slow", "-crf", "17",
        "-movflags", "+faststart",
        str(output),
    ]
    logger.info("Concatenating clips into final reel…")
    subprocess.run(concat_cmd, check=True, capture_output=True)

    logger.info("Reel assembled: %s", output)
    return output
