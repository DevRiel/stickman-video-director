---
name: pybrstudio-motion-comic
description: Produce narrated portrait motion-comic videos and episodic social-media stories from topics or scripts using authorized image tools, timed narration and local FFmpeg assembly.
---

# PybrStudio Motion Comic Studio

If settings are incomplete, present one numbered menu covering 1 story category, 2 specified or random topic, 3 single or episodic, 4 duration (15, 30, 45, 60, 90, 120, 180 seconds or custom), 5 Tagalog/English/Taglish, 6 voice, 7 delivery, 8 visual style, 9 mood, 10 aspect ratio, 11 platform, 12 music, 13 effects, 14 subtitles, and 15 thumbnail. Offer sensible defaults and random choices, reuse authorized choices, and avoid asking again about decided settings.

Research factual claims against reliable sources. Write an engaging natural script, record sources, create a story bible for episodic work, and retain cast, locations, props, visual locks, episode history, unresolved story threads, used topics and voice settings. Plan semantic beats against actual speech and select story-specific character, location and prop references.

Use the current Codex built-in image generation tool when authorized and available. Attach real local references, save generated images automatically, preserve previous art, check character consistency, anatomy and contact, and repair significant defects. Do not promise unattended API access, image quotas, costs or licensing beyond what can be verified. Never request manual image generation when the tool is available. Follow user budget restrictions.

Use a selected authorized narration provider, retain audio at its native rate, record provider/rights status and actual word timestamps. Edge TTS is a network-backed option, not an offline or verified-commercial-rights promise. Align semantic caption groups with actual speech. At 1080x1920 the default is 64 output-pixel text with outline and shadow and a 350-pixel bottom line-box margin. Fit phrases without truncation and verify text and safe areas at phone size.

Use existing FFmpeg composition for visual cuts, restrained camera movement, separate voice/music/effects and H.264/AAC export. Do not represent still-pose motion comics as fully animated or native B4 certified. Retain prompt and asset provenance and inspect the actual final MP4 and audio when playback is available. Reject significant anatomy, contact, narration, caption, factual, clipping or decode errors. Disclose limitations and present the candidate for explicit user creative approval. Produce video, thumbnail, source script, storyboard, reference and scene art, narration, word timestamps, SRT, asset manifest, production report, metadata, and a reproducible command. Do not publish, commit or push without authorization.

## Local assembly

For projects matching the pilot manifest, run python scripts/assemble.py PROJECT_DIRECTORY with Pillow and FFmpeg installed. It expects scene files, actual word timestamps, caption groups, narration, music and an accent specified in the project. Adapt the project-local assembly for other audio arrangements or aspect ratios. The current helper supports 1080 x 1920 at 30 fps and uses 64-pixel captions by default, fits down to 50 pixels when needed, and asks the agent to regroup any cue that still cannot fit. The agent authors prompts and scene content and calls ImageGen through the active Codex session. scripts/record_edge.py PROJECT_DIRECTORY uses the voice in the project manifest and requires the edge-tts package and network.

## Creative direction

Open within the first 1-3 seconds with a brief curiosity-driven headline that preserves the subject and withholds the central answer. Use large cinematic text, contrasting emphasis and safe placement. Check the actual opening with captions.

Plan approximately 8-12 meaningful beats for 30 seconds and 16-20 for 60 seconds. Let the story determine the precise pacing. Combine establishing, medium, close-up, object, reaction, reveal and consequence views. Reuse existing artwork through purposeful framing when it retains character, prop and setting continuity. Reframing alone does not create new character action. Vary camera motion and avoid excessively static or empty compositions.

Maintain the character reference library across scenes. When distinct historical figures appear, give each a distinguishable silhouette, hair, facial details or clothing informed by reliable references. Label invented or simplified likenesses as stylized, and avoid presenting unverified details as fact.

Write conversational, natural Filipino narration when Tagalog or Taglish is selected. Use a hook, narrative tension, discovery and a satisfying conclusion without distorting facts. Caption groups must respect actual provider word boundaries and meaningful pauses. Inspect readability, phrase grouping and unnecessary gaps at mobile display size without advancing the next spoken sentence.

Thumbnails should use a short, natural, grammatically complete headline, deliberate hierarchy and contrasting emphasis. Keep the main subject and important prop visible, measure text fit and inspect a phone-sized rendering.

For every new generated or edited image, save the exact text submitted to the image tool, every reference path and content hash, generation settings actually provided, output path and hash, tool identity, and any disclosed limits or errors. Record narrator provider, timestamp method and actual voice usage-rights status. Never reconstruct an unrecorded historical prompt as exact. Preserve earlier assets and label gaps in older provenance.
