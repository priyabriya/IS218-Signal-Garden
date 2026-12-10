# Signal Garden

GitHub Pages Link: https://priyabriya.github.io/IS218-Signal-Garden 

A working research and planning notebook for Signal Garden, a small pattern prediction game exploring whether clear examples and carefully reviewed clues help a first-time player explain a repeating sequence.

**Repository:** [priyabriya/IS218-Signal-Garden](https://github.com/priyabriya/IS218-Signal-Garden)  
**Status:** Local game slice expanded with a quick tutorial, three levels, persistent unlock progress, saved predictions, private history, and account updates. Public app hosting and peer review remain planned.

<!-- pages-link:start -->
[Open Game Fieldnotes](https://priyabriya.github.io/IS218-Signal-Garden/)
<!-- pages-link:end -->

## Project documents

- [Project record and player instructions](docs/project-record.md)
- [Research notes](docs/research.md)
- [Checks and peer review log](docs/review.md)
- [Project issues](https://github.com/priyabriya/IS218-Signal-Garden/issues)

## What I Built and Why

Signal Garden is a retro neon pattern puzzle: players learn the rules in a quick tutorial, predict symbols across three levels, and can save their progress. I added accounts, private result history, and display-name/password updates so each player can return to their own records. The arcade-inspired pixel look follows your references and supports the game’s puzzle theme. I also set up a VitePress research notebook for the project’s sources and planning. It’s published on [GitHub Pages](https://priyabriya.github.io/IS218-Signal-Garden/). The Flask game itself isn’t publicly hosted yet: its accounts and saved records need a server and database, which GitHub Pages doesn’t provide.

## Publishing

This repository uses VitePress and GitHub Actions for the research site. In the repository, choose **Settings → Pages → Build and deployment → Source → GitHub Actions**. The workflow builds the docs and publishes them when changes are pushed to `main`.

The public research site is [Game Fieldnotes](https://priyabriya.github.io/IS218-Signal-Garden/). Check the latest deployment in [GitHub Actions](https://github.com/priyabriya/IS218-Signal-Garden/actions) if the page does not load.

## Run the game locally

Use Python 3.11 or newer. From a terminal in this repository:

```sh
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements-dev.txt
flask --app app run --host 127.0.0.1 --port 5001
```

Open `http://127.0.0.1:5000`, create a synthetic account, finish the quick tutorial, and clear levels 1–3. Tutorial completion, unlocked levels, and results are saved in the ignored `instance/` SQLite database and persist between runs. Set `SIGNAL_GARDEN_SECRET` to a private random value before hosting. GitHub Pages hosts the research docs only. The Flask game needs a separate server and persistent database before public use.

Run the automated checks with `python -m pytest -q`.

## Local documentation checks

With Node.js 22 or 24 installed:

```sh
npm ci
npm run docs:build
```

The AI clue comparison, player testing, peer review, and public application deployment are still planned. Record observed results in the review log.
