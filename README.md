# Signal Garden

GitHub Pages Link: https://priyabriya.github.io/IS218-Signal-Garden 

A working research and planning notebook for Signal Garden, a small pattern prediction game exploring whether clear examples and carefully reviewed clues help a first-time player explain a repeating sequence.

**Repository:** [priyabriya/IS218-Signal-Garden](https://github.com/priyabriya/IS218-Signal-Garden)  
**Status:** Planning and documentation in progress. The game application is not implemented yet.

<!-- pages-link:start -->
[Open Game Fieldnotes](https://priyabriya.github.io/IS218-Signal-Garden/)
<!-- pages-link:end -->

## Project documents

- [Project record and player instructions](docs/project-record.md)
- [Research notes](docs/research.md)
- [Checks and peer review log](docs/review.md)
- [Project issues](https://github.com/priyabriya/IS218-Signal-Garden/issues)

## Publishing

This repository uses VitePress and GitHub Actions for the research site. In the repository, choose **Settings → Pages → Build and deployment → Source → GitHub Actions**. The workflow builds the docs and publishes them when changes are pushed to `main`.

The public research site is expected at [https://priyabriya.github.io/IS218-Signal-Garden/](https://priyabriya.github.io/IS218-Signal-Garden/). Check the latest successful deployment in [GitHub Actions](https://github.com/priyabriya/IS218-Signal-Garden/actions) if the page does not load.

## Local documentation checks

With Node.js 22 or 24 installed:

```sh
npm ci
npm run docs:build
```

The game implementation, player testing, and peer review are still planned. Update this status as work is completed and record observed results in the review log.
