import os
import shutil
import subprocess

from app.utils.logger import logger


class VideoEngine:

    def compose_video(
        self,
        background_video: str,
        audio_file: str,
        output_file: str,
    ) -> str:
        """
        Compose a short video by looping a background clip and muxing it with audio.

        If the background video is missing (for example when only audio assets are
        available), gracefully fall back to exporting an audio-only file so that
        the orchestration pipeline still completes.
        """

        if not os.path.exists(background_video):
            logger.warning(
                "Background video not found, exporting audio-only output.",
                extra={"stage": "video_composition", "background_video": background_video},
            )
            shutil.copyfile(audio_file, output_file)
            return output_file

        cmd = [
            "ffmpeg",
            "-stream_loop",
            "-1",
            "-i",
            background_video,
            "-i",
            audio_file,
            "-map",
            "0:v",
            "-map",
            "1:a",
            "-shortest",
            "-c:v",
            "copy",
            "-c:a",
            "aac",
            "-y",
            output_file,
        ]

        subprocess.run(cmd, check=True)
        return output_file
