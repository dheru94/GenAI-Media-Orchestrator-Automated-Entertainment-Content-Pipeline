## GenAI Media Orchestrator

AI-powered pipeline that converts a short topic (for example, "Aries today") into a ready-to-publish Hindi horoscope video by chaining LLM script generation, TTS narration, background music mixing, and FFmpeg-based video composition.

### Features

- **End-to-end generative media pipeline**: topic → script → voice + music → video.
- **Configurable script generation**: control content type (e.g. daily horoscope), language, tone, and target duration.
- **Batch generation**: generate horoscope videos for all 12 zodiac signs in a single run.
- **Pluggable providers**: LLM and TTS providers are abstracted with simple factory interfaces.
- **Production-style logging**: structured logs for each stage (script, audio, video, batch) to assist in debugging and performance analysis.

### Tech Stack

- Python
- Google Gemini (`google-genai`) for LLM-based script generation
- gTTS for Hindi text-to-speech
- MoviePy for audio processing and background music mixing
- FFmpeg for final video composition
- `python-dotenv` for configuration via environment variables

### Setup

1. **Create and activate a virtual environment (recommended)**.
2. **Install dependencies**:

```bash
pip install -r requirements.txt
```

3. **Create a `.env` file** in the project root:

```bash
GEMINI_API_KEY=your_gemini_api_key_here
```

4. **Prepare assets**:

- `assets/background.mp4` — base background video loop.
- `assets/music.mp3` — background music track.

5. **Create output folders** (the orchestrator also ensures they exist):

```bash
mkdir -p outputs/audio outputs/video
```

### Usage

#### Single video generation

Generate a single horoscope video (default: "Aries today"):

```bash
python -m app.orchestrator
```

or import and call from Python:

```python
from app.orchestrator import run_single_video

run_single_video(topic="Aries today")
```

You can customize the script behaviour:

```python
run_single_video(
    topic="Weekly love horoscope for Aries",
    content_type="weekly_horoscope",
    language="hi",
    tone="dramatic and hopeful",
    duration_seconds=60,
)
```

#### Batch generation for all zodiac signs

Generate horoscope videos for all 12 zodiac signs in a single batch:

```python
from app.orchestrator import run_batch_horoscope_for_all_signs

results = run_batch_horoscope_for_all_signs()
print(results)
```

This will create separate audio and video files per sign under `outputs/audio` and `outputs/video`.

### Project Structure

```
GenAI-Media-Orchestrator/
│
├── app/                          # Application layer - high-level orchestration
│   ├── orchestrator.py          # Main entry point: single & batch video generation
│   ├── config.py                # Configuration management (env vars, settings)
│   │
│   ├── services/                # Service layer - business logic abstraction
│   │   ├── script_service.py    # LLM-based script generation with configurable parameters
│   │   ├── voice_service.py     # TTS synthesis + background music mixing
│   │   ├── video_service.py     # Video composition orchestration
│   │   ├── music_service.py     # Music mixing utilities (extensible)
│   │   └── upload_service.py    # Upload/publishing utilities (extensible)
│   │
│   ├── pipelines/               # Specialized pipeline implementations
│   │   └── longform_pipeline.py # Long-form content pipeline (extensible)
│   │
│   └── utils/                   # Shared utilities
│       ├── logger.py            # Structured logging configuration
│       └── retry.py             # Retry logic for API calls
│
├── media_engine/                # Media processing layer - low-level operations
│   ├── audio_engine.py          # MoviePy-based audio processing & mixing
│   ├── video_engine.py          # FFmpeg-based video composition
│   │
│   └── providers/              # Pluggable AI provider abstractions
│       ├── base_llm.py          # Abstract base class for LLM providers
│       ├── llm_factory.py       # Factory pattern for LLM provider selection
│       ├── llm_gemini.py        # Google Gemini LLM implementation
│       ├── base_tts.py          # Abstract base class for TTS providers
│       ├── tts_factory.py       # Factory pattern for TTS provider selection
│       ├── tts_gtts.py          # Google TTS (gTTS) implementation
│       └── gtts_provider.py     # Alternative gTTS wrapper (extensible)
│
├── tests/                       # Test suite
│   ├── test_full_pipeline.py   # End-to-end pipeline integration tests
│   ├── test_tts.py             # TTS service unit tests
│   └── test_llm.py             # LLM service unit tests
│
├── assets/                      # Media assets (user-provided)
│   ├── background.mp4          # Background video loop
│   └── music.mp3               # Background music track
│
├── outputs/                     # Generated content (auto-created)
│   ├── audio/                   # Generated audio files
│   │   ├── narration.mp3       # TTS narration output
│   │   └── final_audio.mp3     # Mixed audio (narration + music)
│   └── video/                   # Generated video files
│       └── final_video.mp4     # Final composed video
│
├── requirements.txt             # Python dependencies
├── .env                         # Environment variables (API keys, config)
└── README.md                    # Project documentation
```

#### Architecture Overview

The project follows a **layered architecture** with clear separation of concerns:

1. **Application Layer (`app/`)**: High-level orchestration and business logic
   - `orchestrator.py` provides the main API for single and batch generation
   - Services abstract complex operations (script generation, voice synthesis, video composition)
   - Utilities provide cross-cutting concerns (logging, retry logic)

2. **Media Engine Layer (`media_engine/`)**: Low-level media processing
   - `audio_engine.py` handles audio mixing using MoviePy
   - `video_engine.py` handles video composition using FFmpeg
   - Provider pattern allows easy swapping of AI models (Gemini → OpenAI, gTTS → other TTS)

3. **Provider Abstraction**: Factory pattern enables pluggable AI providers
   - `BaseLLM` / `BaseTTS` define interfaces
   - Factory classes (`LLMFactory`, `TTSFactory`) handle provider instantiation
   - New providers can be added without changing orchestration code

**Data Flow**: `Topic` → `ScriptService` → `VoiceService` → `VideoService` → `Final Video`

### Notes

This project was built to explore **next-gen entertainment pipelines** for automated audio/video content creation, with a focus on Hindi short-form storytelling (horoscopes). It is designed so that new content types, models, and TTS providers can be plugged in with minimal changes to the orchestration layer.