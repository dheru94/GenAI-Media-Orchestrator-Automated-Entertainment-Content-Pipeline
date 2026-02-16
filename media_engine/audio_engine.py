import os
import shutil
from moviepy import AudioFileClip, CompositeAudioClip, afx

from app.utils.logger import logger


class AudioEngine:

    def add_background_music(self, narration_file: str, music_file: str, output_file: str) -> str:
        """
        Mix narration with background music.

        If the music file is not available (e.g. in a constrained environment),
        gracefully fall back to using only the narration so that the pipeline
        can still complete end-to-end.
        """

        if not os.path.exists(music_file):
            logger.warning(
                "Background music not found, using narration only.",
                extra={"stage": "audio_mixing", "music_file": music_file},
            )
            # Simple fallback: copy narration file to the expected output.
            shutil.copyfile(narration_file, output_file)
            return output_file

        narration = AudioFileClip(narration_file)
        music = AudioFileClip(music_file)

        duration = narration.duration

        music = music.with_effects([afx.MultiplyVolume(0.05)])
        music = music.with_effects([afx.AudioLoop(duration=duration)])

        final_audio = CompositeAudioClip([music, narration])
        final_audio.write_audiofile(output_file)

        return output_file










# from moviepy import AudioFileClip, CompositeAudioClip, afx

# class AudioEngine:

#     def add_background_music(
#         self,
#         narration_file: str,
#         music_file: str,
#         output_file: str
#     ) -> str:

#         narration = AudioFileClip(narration_file)
#         duration = narration.duration

#         music = AudioFileClip(music_file)
#         music = music.with_effects([afx.MultiplyVolume(0.05)])
#         music = music.with_effects([afx.AudioLoop(duration=duration)])

#         final_audio = CompositeAudioClip([music, narration])
#         final_audio.write_audiofile(output_file)

#         return output_file
