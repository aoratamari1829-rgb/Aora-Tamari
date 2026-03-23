"""
YouTube Shorts uploader for the Aora Tamari channel.

Uses the YouTube Data API v3 to:
  1. Upload a video file as a YouTube Short
  2. Set optimised metadata (title, description, tags, thumbnail)
  3. Schedule publication or publish immediately

Authentication: OAuth 2.0 with offline refresh token stored in
  ~/.config/aora-tamari/youtube_token.json
  (or set YOUTUBE_TOKEN_FILE env var)
"""

import os
import json
import logging
from pathlib import Path
from typing import Optional

from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

logger = logging.getLogger(__name__)

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]
DEFAULT_TOKEN_PATH = Path.home() / ".config" / "aora-tamari" / "youtube_token.json"
SECRETS_PATH = Path.home() / ".config" / "aora-tamari" / "client_secrets.json"


def _get_credentials() -> Credentials:
    """Load or refresh OAuth2 credentials for the YouTube API."""
    token_path = Path(os.environ.get("YOUTUBE_TOKEN_FILE", DEFAULT_TOKEN_PATH))
    creds = None

    if token_path.exists():
        creds = Credentials.from_authorized_user_file(str(token_path), SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                str(SECRETS_PATH), SCOPES
            )
            creds = flow.run_local_server(port=0)
        token_path.parent.mkdir(parents=True, exist_ok=True)
        token_path.write_text(creds.to_json())

    return creds


class YouTubeUploader:
    """Upload and manage Aora Tamari videos on YouTube."""

    def __init__(self):
        creds = _get_credentials()
        self.youtube = build("youtube", "v3", credentials=creds)
        logger.info("YouTubeUploader authenticated.")

    def upload_short(
        self,
        video_path: str | Path,
        title: str,
        description: str,
        tags: list[str],
        thumbnail_path: Optional[str | Path] = None,
        publish_at: Optional[str] = None,  # ISO 8601 datetime string or None
        category_id: str = "22",  # People & Blogs; 22 = common for lifestyle
    ) -> dict:
        """
        Upload a video as a YouTube Short.

        Args:
            video_path: Path to the .mp4 file (must be 9:16, ≤60s for Shorts).
            title: Video title (max 100 chars).
            description: Video description with hashtags.
            tags: List of tag strings.
            thumbnail_path: Optional custom thumbnail image.
            publish_at: Schedule time (ISO 8601). None = publish immediately.
            category_id: YouTube category ID string.

        Returns:
            YouTube API response dict containing the new video ID.
        """
        video_path = Path(video_path)
        status_body = {
            "privacyStatus": "private" if publish_at else "public",
            "selfDeclaredMadeForKids": False,
        }
        if publish_at:
            status_body["publishAt"] = publish_at

        body = {
            "snippet": {
                "title": title[:100],
                "description": description,
                "tags": tags,
                "categoryId": category_id,
                "defaultLanguage": "en",
            },
            "status": status_body,
        }

        media = MediaFileUpload(
            str(video_path),
            chunksize=256 * 1024,  # 256 KB chunks
            resumable=True,
            mimetype="video/mp4",
        )

        logger.info("Uploading: %s → YouTube Shorts", video_path.name)
        request = self.youtube.videos().insert(
            part=",".join(body.keys()),
            body=body,
            media_body=media,
        )

        response = None
        while response is None:
            status, response = request.next_chunk()
            if status:
                pct = int(status.progress() * 100)
                logger.info("  Upload progress: %d%%", pct)

        video_id = response["id"]
        logger.info("Upload complete — video ID: %s", video_id)

        if thumbnail_path:
            self._set_thumbnail(video_id, thumbnail_path)

        return response

    def _set_thumbnail(self, video_id: str, thumbnail_path: str | Path) -> None:
        """Set a custom thumbnail for the uploaded video."""
        media = MediaFileUpload(str(thumbnail_path), mimetype="image/png")
        self.youtube.thumbnails().set(
            videoId=video_id, media_body=media
        ).execute()
        logger.info("Thumbnail set for video %s", video_id)
