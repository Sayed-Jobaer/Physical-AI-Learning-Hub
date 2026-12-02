# Contributing

Thank you for helping make Physical AI Learning Hub useful, accurate, and welcoming.

We welcome contributions from beginners, engineers, researchers, educators, and practitioners. You do not need to be an expert to report an issue, improve an explanation, fix a typo, or add a carefully tested beginner exercise.

## Ways to contribute

- Correct factual, mathematical, or code errors.
- Improve explanations and prerequisite notes.
- Add diagrams that you created or are licensed to share.
- Add runnable examples, tests, and notebooks.
- Add reproducible experiment reports and benchmark details.
- Review research-paper summaries for accuracy.
- Improve accessibility, navigation, and translations.
- Propose new modules or learning projects.

## Before contributing

1. Search existing issues and pull requests to avoid duplicate work.
2. Open an issue for substantial new modules, large refactors, or new dependencies.
3. Keep pull requests focused. One coherent change is easier to review.
4. Do not include confidential, personal, proprietary, or employer-owned material.
5. Confirm you have the right to share every image, dataset, diagram, code sample, and document you submit.

## Standard module structure

A substantial module should follow this structure where appropriate:

```text
module-name/
├── README.md
├── theory.md
├── mathematics.md
├── implementation/
│   ├── README.md
│   └── ...
├── exercises/
│   ├── README.md
│   └── ...
├── references.md
└── assets/
    └── README.md
```

Not every module needs every file. Do not create empty files just to satisfy a template.

## Content quality checklist

Before submitting:

- [ ] State the intended audience and prerequisites.
- [ ] Define learning objectives using observable verbs.
- [ ] Explain terminology and expand acronyms on first use.
- [ ] Check equations, units, dimensions, coordinate conventions, and assumptions.
- [ ] Distinguish intuition from formal statements.
- [ ] Use original wording; quote only when necessary and attribute it.
- [ ] Link to primary papers, official documentation, or authoritative sources.
- [ ] Include tested commands and dependency versions for code.
- [ ] Explain expected outputs and common failure modes.
- [ ] Report limitations; do not invent benchmark results.
- [ ] Add or update exercises when appropriate.
- [ ] Check spelling, Markdown rendering, and links.

## Code contribution guidelines

- Prefer small, readable examples over large opaque scripts.
- Use descriptive names, type hints where helpful, and meaningful comments.
- Avoid committing large model weights, datasets, generated caches, or credentials.
- Include a minimal environment specification when dependencies are needed.
- Add tests for non-trivial functionality.
- State whether code was tested on CPU, GPU, or a simulator.
- Never claim code is reproducible unless the steps and required assets are available.

## Research-paper notes

Paper notes should identify the exact paper (title, authors, venue/year, DOI or stable URL where available). Clearly separate:

- What the authors claim.
- What the experiments demonstrate.
- Your interpretation or critique.
- What you independently reproduced.

Do not upload full copyrighted PDFs unless the license explicitly permits redistribution. Link to the publisher, arXiv, OpenReview, project page, or author-provided version instead.

## Pull request process

1. Fork the repository and create a branch with a descriptive name.
2. Make the smallest complete change.
3. Run relevant checks and examples.
4. Update the module documentation.
5. Open a pull request describing the motivation, changes, tests, and limitations.
6. Respond constructively to review feedback.

Suggested branch names:

- `docs/rgbd-camera-basics`
- `feat/point-cloud-transform-example`
- `fix/coordinate-frame-equation`
- `project/simulated-mobile-robot`

## Attribution and licensing

By submitting a contribution, you confirm that you have the right to submit it and agree that your original contribution can be distributed under the repository's MIT License, unless a different license is explicitly stated and accepted before merge. Third-party material must retain its own license and attribution.

## Community standards

Be respectful, constructive, patient, and specific. Critique ideas and evidence, not people. See [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## Questions

If you are unsure whether something belongs in the repository, open an issue and explain the proposed contribution before investing substantial effort.
