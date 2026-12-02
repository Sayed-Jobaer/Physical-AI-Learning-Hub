# How to Use This Learning Hub

## The four-part learning loop

### 1. Understand
Read the conceptual explanation. Identify the problem, inputs, outputs, assumptions, and limitations.

### 2. Derive
Work through the mathematics. Track tensor shapes, coordinate frames, units, and sign conventions. Re-derive important equations rather than memorizing them.

### 3. Implement
Build a small, inspectable implementation. Start with synthetic data or a minimal example before using a large dataset or pretrained model.

### 4. Evaluate and explain
Test edge cases, compare against a baseline, record failures, and explain what the results do and do not show.

## Keep a learning log

For each study session, record:
- Date and topic.
- What you intended to understand.
- Sources consulted.
- Code or derivation completed.
- What worked and what failed.
- Questions that remain open.
- Next action.

## How to read a research paper

1. Read the abstract and introduction to identify the problem and claims.
2. Inspect figures and the method overview.
3. Identify the key mathematical or architectural contribution.
4. Inspect datasets, baselines, metrics, and ablations.
5. Read limitations and supplementary material.
6. Reproduce one bounded component if feasible.
7. Write a critical summary separating evidence from interpretation.

Use `10_research_and_paper_notes/paper_reading_template.md`.

## How to approach code

- First run the official or simplest baseline if available.
- Record exact package versions and hardware.
- Use a small sample to validate data flow.
- Add assertions for dimensions and coordinate conventions.
- Profile before optimizing.
- Preserve a known-good baseline.
- Record random seeds and configuration when reproducibility matters.

## Learning is not a race

A topic is not complete because a video was watched or code was copied. Aim to explain the idea, modify an implementation, identify its limitations, and evaluate it on a meaningful task.
