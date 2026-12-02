#!/usr/bin/env python3
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / 'book_src'
CONTENT_DIRS = ['docs', '01_foundations', '02_deep_learning_and_foundation_models',
 '03_3d_computer_vision', '04_robotics_and_state_estimation',
 '05_robot_learning_and_embodied_ai', '06_simulation_and_benchmarks',
 '07_ai_engineering_and_deployment', '08_scalable_ai_systems',
 '09_practical_projects', '10_research_and_paper_notes']
if DEST.exists():
    shutil.rmtree(DEST)
DEST.mkdir(parents=True)
for dirname in CONTENT_DIRS:
    source = ROOT / dirname
    if source.exists():
        for file in source.rglob('*.md'):
            target = DEST / dirname / file.relative_to(source)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(file, target)
for name in ['ROADMAP.md', 'BOOK_SETUP.md']:
    shutil.copy2(ROOT / name, DEST / name)
shutil.copytree(ROOT / 'stylesheets', DEST / 'stylesheets', dirs_exist_ok=True)
home = '''# Physical AI

## A Practical and Mathematical Guide to Intelligent Autonomous Systems

**An open-source textbook and learning resource for research and engineering.**

Physical AI Learning Hub connects advanced AI research with robotics and systems engineering. It helps readers understand, implement, evaluate, and deploy systems that perceive and act in the physical world.

## Explore the textbook

- **AI research:** deep learning, Transformers, diffusion models, world models, multimodal learning, and vision-language-action systems.
- **Robotics and embodied AI:** 3D perception, RGB-D, SLAM/VIO, sensor fusion, robot learning, simulation, planning, and deployment.
- **Theory and mathematics:** build intuition, study equations, and understand assumptions and limitations.
- **Implementation and projects:** work through code, experiments, exercises, and reproducible project workflows.

## How to use this textbook

1. Start with [Module 01 — Physical AI Fundamentals](01_foundations/01_physical_ai_fundamentals/README.md).
2. Follow the [learning roadmap](ROADMAP.md).
3. Read the [learning method](docs/learning-method.md).
4. Consult the [glossary](docs/glossary.md) and [starting resources](docs/resources.md).
5. Contribute using the [contribution guidelines](https://github.com/Sayed-Jobaer/Physical-AI-Learning-Hub/blob/main/CONTRIBUTING.md).

## Textbook status

This is an evolving open-source textbook. **Module 01 is the initial learning module.** Other topic pages currently include learning outlines or scaffolds unless they explicitly state otherwise. A topic heading does not imply that a complete lesson, implementation, or benchmark is already available.

## Download

The PDF edition is generated during the published textbook build.

[Download the textbook PDF](https://sayed-jobaer.github.io/Physical-AI-Learning-Hub/assets/downloads/Physical-AI-Learning-Hub.pdf)

## Community

- [Source repository](https://github.com/Sayed-Jobaer/Physical-AI-Learning-Hub)
- [Open an issue](https://github.com/Sayed-Jobaer/Physical-AI-Learning-Hub/issues)

**Founder and initial maintainer:** Dr. Sayed Jobaer  
**Project model:** Community-driven open source
'''
(DEST / 'index.md').write_text(home, encoding='utf-8')
