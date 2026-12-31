# Status

Updated 30 December 2026.

## Done

- Episodes 1 to 21 are on `main` and in the feed.
- **Episodes 22 and 23**, 30 December 2026, on branch `digger-winch-track-episodes-22-23`: the rock digger (designs 4 to 7, tree winch, screw forks) and growing the forest track with water. About eleven minutes each, usual Kokoro voices, with handouts in `handouts/`. They reach the feed when the branch is merged. Not listened to before posting.
- **Episodes 19 to 21**, 30 December 2026: the Mountain Buggy, the forest track, and the 2018 laser against 2026 drone tree heights. Made in about 15 minutes on request, with quicker Piper voices instead of the usual Kokoro ones. Not listened to before posting.
- **Episodes 16 to 18 (trees)**, published 29 December 2026: scripts, audio, figures, README sources and feed entries.
  - 16: flying, processing, tree heights, the flow chart and draping, phenology
  - 17: bark, cambium, branching, the growth model, and the stem fit (QSM)
  - 18: ecosystem wicks, effective rain and the Avonside trees
- `figures/` holds the numbered follow-along figures and one PDF of all of them.

## Next

- Re-render 19 to 21 with `make_audio.py` if Justin wants the usual voices (about 50 minutes on two cores; faster on his Mac).
- Visit tree 520 (17.6 m in 2018, 8.9 m by drone) and the three others over 3 m shorter: 1185, 835 and 492.
- Later episode: re-run the wick with 6-minute rain, then report whether it changes the answer.

## Decisions

- Episodes 22 and 23 are about 11 minutes, short at Justin's request. They are design updates, so they do not lead with recent papers as `EDITORIAL.md` asks.
- About 25 to 30 minutes an episode is fine (Justin, 29 December 2026). These run 26, 21 and 22.
- The feed reads audio from `main`, so an episode reaches podcast apps only once its branch is merged.
- In `make_audio.py`, respell names in lower case. The voice reads capitals as separate letters.
- Episode 16 says draping is new as a combination, not as a technique: following fixed crown outlines through time is already published. This rests on a quick search, not a full review.
- Savings quoted in episode 16 are worked out from `docs/DATA.md` in ForestPoints2Trees: 950 route photos a visit, 2,000 more to circle 50 trees, one photo every 2 s, about an hour of computing for 130 photos. Draping itself has not been timed.
- Written from the repositories and claude.ai artifacts. The chats themselves could not be opened.

## Open questions for Justin

- Screw fork: does the fork spin, does the nut spin, or is the screw hidden inside? Should corners move alone or together?
- Should the winch ride on the digger or stay at the tree?
- The 81-tree map and 38 stem fits exist only in the private "Duffy Ainslie trees and stems" viewer. Should the code and data go into ForestPoints2Trees?
- Branch thickness in that fit is modelled, and 43% of pieces sit at a 7 cm minimum. Is that a display setting or part of the fit?
- Was anything about cambium or branching said in a chat that is missing from episode 17?

## Where things are

- Tree surveys: https://github.com/jborevitz/ForestPoints2Trees (newest work on `ribbon-oaks-flights-2026-12-27`)
- Growth under effective rain: https://github.com/jborevitz/terrasim-avonside (branch `plan/tree-growth-effective-rain`)
- Flow chart whiteboard: https://claude.ai/artifact/6kn86YeeW3XD6KiwdncS9g (private)
- Digger and track designs (private): https://claude.ai/artifact/2QVkCZKLwqf1cAnWq7i9RM (version 8, a copy is in `handouts/`), https://claude.ai/artifact/FEHywNE27DJCZqeuzirfLo (track)
- Tree crown and stem analysis (private; belongs with ForestPoints2Trees): https://claude.ai/artifact/B2XNxhs5StjE9U2kpku9TW
- Voice model files: kokoro-onnx GitHub release `model-files-v1.0`; set `KOKORO_DIR` to their folder.
