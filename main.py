from pathlib import Path

LOCKS_SECTION = (
    "CHARACTER LOCK: one character sheet (front, side, back, outfit, palette hex codes) "
    "plus seed 42 and the same reference image in every scene prompt. "
    "SOUND LOCK: one voice profile and one music track reused across scenes; "
    "generate all dialogue first, then cut visuals to the audio. "
    "QUALITY LOCK: fixed 16:9, 24fps, same negative prompt "
    "(blurry, extra fingers, warped faces) and same sampler on every shot."
)

WORKFLOW_AND_TOOLS_SECTION = (
    "WORKFLOW: 1) lock the character sheet. 2) generate voiceover and music. "
    "3) storyboard 6 shots with the seed fixed. 4) render each shot with the reference image. "
    "5) edit to the audio, grade once, export. "
    "TOOLS: Flux for frames, Kling for motion, ElevenLabs for voice, CapCut for edit. "
    "Rerun tomorrow with the same seed, sheet and prompts for the same result."
)

ENTRY = " ".join((LOCKS_SECTION, WORKFLOW_AND_TOOLS_SECTION))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
