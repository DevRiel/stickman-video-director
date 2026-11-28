# PybrStudio Motion Comic Studio V1.1 baseline

The user approved Unexpected Discoveries episode 001 V2 as the creative production baseline and reported an external visual score of 8.75/10. This approval covers the existing motion-comic visual treatment and its accepted animation limitations. It does not represent native B4 review or certification.

The approved V2 file is retained locally at projects/Unexpected_Discoveries/Episode_001/V2/output/Unexpected_Discoveries_001_V2.mp4 with SHA-256 3b1efe4efc50abfed8abf2f2fcc20c9629a6a001c88ef62a24be9466306f702b. Episode 001 V1 remains at projects/Unexpected_Discoveries/Episode_001/output/Unexpected_Discoveries_001.mp4 with SHA-256 1c64c2468e04e0a4927887fba7195ae5e0faf3e5501c75fea7231cd0289095f8. The videos and generated media are local production assets and are not part of this proposed checkpoint.

The reusable skill uses the active Codex image-generation tool when available, story-specific visual references, timed narration, project-local artwork, FFmpeg assembly and semantic subtitles. The default portrait treatment is 1080 × 1920, 30 fps, a 64-pixel outlined caption and a nominal 350-pixel bottom line-box margin. The helper currently supports that portrait format, and agent assistance is required for story planning, art generation and review. Its reproducibility was tested against episode 001 V2 in an isolated project copy.

Persistent series context is stored in projects/Unexpected_Discoveries/series_bible.json. Its asset paths refer to local image files which are not included in this checkpoint. A checkout needs the legitimately retained local assets before continuing the same visual identities.

The sample used Microsoft Edge TTS fil-PH-AngeloNeural and service-provided WordBoundary events. Edge TTS is network-dependent. Its commercial usage rights have not been verified, and production must record actual provider terms and rights before claiming commercial clearance.

The project-local native-caption B4 candidate and all native B4 review gates are separate and remain pending. Image-generation prompts from the original episode 001 V1 were not retained; the exact V2 edit prompt is recorded locally. Future productions must save exact submitted prompts, references, settings and hashes.

## Dependencies and execution

Python 3.12, FFmpeg and FFprobe on PATH, Pillow 11.3.0 and edge-tts 7.3.1 are the tested local tools. Install Python dependencies from requirements.txt in an appropriate environment. FFmpeg is a separate executable. The current helper uses a Windows Arial font path. Image generation requires a capable Codex session and its authorized tool; the skill does not implement an unattended ImageGen API.

For a prepared project use:

    python skills/pybrstudio-motion-comic/scripts/assemble.py <project-directory>

Existing outputs are protected from overwrite by FFmpeg's no-overwrite flag. Inspect and approve the finished episode separately.