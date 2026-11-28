# PybrStudio Motion Comic Studio V1.1

A Codex-session workflow for narrated motion-comic videos. The approved episode 001 V2 establishes the current creative baseline. Its score and acceptance do not certify native B4 or change its review gates. See [BASELINE.md](BASELINE.md).

## Fresh Windows setup

Install Python 3.12 and FFmpeg, including FFprobe. For example, with Windows Package Manager:

```powershell
winget install --id Python.Python.3.12 --exact
winget install --id Gyan.FFmpeg --exact
```

Open a new PowerShell session so the executables are on PATH, then verify:

```powershell
py -3.12 --version
ffmpeg -version
ffprobe -version
```

From the repository root, create a virtual environment and install the pinned Python packages:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r skills/pybrstudio-motion-comic/requirements.txt
```

The assembly helper uses Arial Bold at `C:/Windows/Fonts/arialbd.ttf`. FFmpeg must include libx264, AAC, libass and the relevant drawtext support. The ImageGen tool is supplied by the active Codex session, not by these Python packages. The tested environment used Pillow 11.3.0, edge-tts 7.3.1 and Python 3.12.10.

## Install and invoke the Codex skill

From the repository root, copy the skill into the Codex skills directory. The command protects an existing installed copy:

```powershell
$skillTarget = Join-Path $env:USERPROFILE '.codex/skills/pybrstudio-motion-comic'
if (Test-Path -LiteralPath $skillTarget) { throw "Skill already exists at $skillTarget; inspect it before replacing." }
New-Item -ItemType Directory -Force -Path (Split-Path $skillTarget) | Out-Null
Copy-Item -LiteralPath 'skills/pybrstudio-motion-comic' -Destination $skillTarget -Recurse
```

Start a new Codex session if needed for skill discovery and invoke it with:

```text
$pybrstudio-motion-comic
```

The agent handles planning, reference-guided artwork, local asset management and final review in a capable Codex session. Image generation requires an available authorized built-in image tool, usable local reference files and sufficient account allowance. The local helper does not call an unattended ImageGen API. Availability, quota and any account charges must be checked in the active environment.

## Example production settings

A request may specify:

- Category: historical discovery
- Topic: a verified discovery of the agent's choosing
- Mode: episodic, with a persistent series bible
- Duration: 30 seconds
- Language and voice: conversational Tagalog, fil-PH-AngeloNeural
- Style: cinematic illustrated stickman motion comic
- Output: 1080 × 1920, 30 fps, H.264 and AAC
- Captions: outlined 64-pixel default, nominal 350-pixel bottom line-box margin
- Deliverables: thumbnail, metadata and a candidate for user approval

When settings are incomplete, the skill gives a numbered settings menu. It supports other requested durations through the project plan. The current tested assembly helper is portrait 1080 × 1920 at 30 fps. Other aspect ratios need project-local adaptation.

## Project layout

A prepared project for the current helper has this shape:

```text
series/
  series_bible.json
  Episode_001/
    project.json
    script.txt
    word_timestamps.json
    narration.mp3
    music.wav
    accent.wav
    assets/
      references/
      scenes/
    captions.srt
    storyboard.md
    asset_manifest.json
    publishing_metadata.md
    Production_Report.md
    thumbnail.jpg
    output/
      <video>.mp4
```

The agent authors the script, story-specific scene plan, caption groups, metadata and project manifest. A typical `project.json` declares duration, voice, caption word-index groups, ordered shot intervals and image paths, plus optional opening headline, crop and camera settings. It requires complete image and audio assets before assembly.

For an existing project, run:

```powershell
.\.venv\Scripts\python.exe skills/pybrstudio-motion-comic/scripts/assemble.py <project-directory>
```

The helper writes subtitles, thumbnail, video and a technical report. FFmpeg refuses to overwrite an existing video. Preserve source files and review outputs before rerunning. The Edge TTS helper takes the project directory and reads its voice from `project.json`:

```powershell
.\.venv\Scripts\python.exe skills/pybrstudio-motion-comic/scripts/record_edge.py <project-directory>
```

Recording needs a network connection and refuses to overwrite `narration.mp3`. Confirm the selected voice, timing and permitted use for each production.

## Capabilities and limitations

The current workflow uses AI-generated references and scene illustrations, still-pose progression, deliberate cuts, optional reframing, a timed opening headline, word-boundary captions, separate audio tracks and FFmpeg encoding. It records exact prompts and reference/output hashes for future generated art. The V1.1 helper was verified against episode 001 V2.

The workflow is session-assisted. It does not infer or guarantee character consistency, factual accuracy, natural voice delivery, visual contact or social-platform safe areas. The agent must inspect generated artwork and the actual encoded video and audio, disclose unperformed checks and request final creative approval. Some still-image transitions may show ghosting. The workflow does not claim fully articulated character animation.

Episode 001 image references and other generated production media are retained locally and excluded from the checkpoint. The series bible points to those local paths. Continuing its specific visual identities on a fresh computer requires authorized access to those existing reference assets or newly generated references with a disclosed continuity limitation.

The Edge TTS service is network-backed. Its commercial-use rights for this workflow are unverified. Do not claim that a voice is cleared for commercial use without checking the applicable service terms and authorization. No platform publishing, Git commit or push is automatic.