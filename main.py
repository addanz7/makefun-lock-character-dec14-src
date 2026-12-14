import os

ENTRY = '''1 LOCK: Character reference sheet (front/side/back, 3 expressions). Identity anchors every shot: face, hair silhouette/color, outfit, palette hex, proportions (3-head). Original character.
2 SHOT: "[character anchors], [action], [setting], [shot+camera move], [lighting], [style]; negative: morphing, extra fingers, outfit change, text."
3 CONTINUITY: Fix model+seed; reference images: sheet+best frame; LoRA/adapter if available; lock wardrobe/prop/background; transitions: cut on action, match eyeline/direction.
4 SOUND: One voice profile (age/accent/pitch/pace); dialogue first, dialogue timing to beats, lip-sync to final audio; ambience, music -18 LUFS under dialogue, SFX on actions.
5 QC: Upscale 2x; frame interpolation 24/30fps if smooth; artifacts/flicker: re-roll shot, no filters; export 1080x1920/16:9, H.264, high bitrate.
FIX: Face drifts->stronger reference/less motion; outfit changes->repeat anchors; lip-sync off->re-time audio; flicker->same seed/reference, shorter shots.'''

assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
for term in ("reference sheet", "seed", "LoRA/adapter", "voice profile",
             "lip-sync", "Upscale", "frame interpolation", "FIX:"):
    assert term in ENTRY, term


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
