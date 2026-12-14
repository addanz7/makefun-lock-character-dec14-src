# Lock the Character, Lock the Look

[![make.fun](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/addanz7/makefun-lock-character-dec14-src/rank.svg)
![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/addanz7/makefun-lock-character-dec14-src/reward.svg)

A reusable AI video formula that keeps an original animated character consistent, with steady voice and clean sound.

## Entry

1 LOCK: Character reference sheet (front/side/back, 3 expressions). Identity anchors every shot: face, hair silhouette/color, outfit, palette hex, proportions (3-head). Original character.
2 SHOT: "[character anchors], [action], [setting], [shot+camera move], [lighting], [style]; negative: morphing, extra fingers, outfit change, text."
3 CONTINUITY: Fix model+seed; reference images: sheet+best frame; LoRA/adapter if available; lock wardrobe/prop/background; transitions: cut on action, match eyeline/direction.
4 SOUND: One voice profile (age/accent/pitch/pace); dialogue first, dialogue timing to beats, lip-sync to final audio; ambience, music -18 LUFS under dialogue, SFX on actions.
5 QC: Upscale 2x; frame interpolation 24/30fps if smooth; artifacts/flicker: re-roll shot, no filters; export 1080x1920/16:9, H.264, high bitrate.
FIX: Face drifts->stronger reference/less motion; outfit changes->repeat anchors; lip-sync off->re-time audio; flicker->same seed/reference, shorter shots.

## Run

python3 main.py
