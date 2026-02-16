from youtube_uploader import upload_video
from app.utils.logger import logger

class UploadService:

    def publish(self, video_file: str, title: str, description: str):
        logger.info("Uploading to YouTube...")
        upload_video(video_file, title, description)