# Checks and peer review

This log separates completed local checks from work that still needs to happen.

## First account and prediction slice

**Observed:** implemented registration, sign-in/out, revocable eight-hour server sessions, a repeating-symbol prediction, save-once result records, owner-filtered history, display-name updates, and password changes that revoke all sessions. Local SQLite persists records in `instance/`. No external AI service is called. AI clue comparison remains a design experiment.

**Observed checks:** `python -m pytest -q` covers incorrect password, cross-account turn access, expired session, repeated result submission, and password-change session revocation. Five tests passed. `npm ci` and `npm run docs:build` also passed for the research site.

**Still planned:** human partner review and retry, live player clue experiment, deployment of the Flask application, a real WSGI/HTTPS configuration, and persistence/backup verification on the eventual host. The GitHub Pages deployment publishes documentation only.

## Tutorial, levels, and saved progress

**Observed:** added a three-step tutorial and three ordered puzzle levels. The level map shows locked, available, and cleared states. Tutorial completion and highest cleared level are stored per account. Results continue to use the account-owned SQLite history. The first level reuses the alternating-symbol slice, followed by a three-symbol loop and a repeated three-beat group.

**Observed checks:** six pytest tests pass, including tutorial unlock, sequential level access, and progress surviving signout/signin. `npm run docs:build` passes. The neon pixel/CRT styling is implemented in CSS and is inspired by the provided visual references. A browser accessibility and responsive-layout review remains planned.

**Still planned:** playtest the tutorial and difficulty curve with a real partner, then adjust from observed feedback.

## Issue #3 · Game instructions and prediction examples

**Documentation update prepared:** added two worked sequences, a step-by-step prediction flow, and defined correct and incorrect feedback in the [project record](./project-record).

**Status: awaiting peer review.** Ask a partner to read the instructions and explain the rule in each example. Have them play and explain the feedback. Record their specific comments, any change made, and their retry in [issue #3](https://github.com/priyabriya/IS218-Signal-Garden/issues/3). Keep the issue open until the partner review is observed and documented.

## Issue #2 · README and repository links

**Documentation update prepared:** the README now identifies the public repository, links to the project documents, and states that the application and peer review remain in progress.

**Observed checks:** README document links point to the committed docs. `npm ci` and `npm run docs:build` passed after these files were applied. The updates are pushed to the repository. The issue can be closed once the repository owner confirms the Pages link is live.

Issue #3 remains open until a real partner tries the instructions and records a retry.

## Visual pass with design-taste

**Applied:** restyled the home screen around the game's own pattern interface, clarified the game name and genre in the hero, and tightened the layout for small screens. The purple, cyan, pink, and pixel-grid direction stays because it comes from the project's supplied visual brief. The home screen uses a live HTML game-screen sample because original key art is not in the repository yet.

**Observed check:** `git diff --check` passed. The design-taste gate was attempted against the local Flask page but returned **GATE: ERROR**: its page parser found no page markup and bundled Chrome exited before the consistency and layout checks. The local URL also did not respond to a follow-up request. The skill says not to rerun after this setup error. Copy lint, responsive screenshots, and performance checks therefore remain unverified; no automated application tests were run in this pass.

**Still planned:** restart the Flask app and review the hero and gameplay at desktop and phone widths; add original game-world art when it is ready; get a human partner to try the revised tutorial and leave feedback in issue #3. No peer review is claimed here.
