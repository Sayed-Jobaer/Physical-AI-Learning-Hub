# Module 01 — Physical AI Fundamentals

**Level:** Beginner to intermediate  
**Estimated effort:** 5–8 hours  
**Status:** Initial release

## Why start here?

Physical AI is not simply a neural network connected to a robot. A useful way to understand it is as an integrated system that senses an environment, estimates relevant state, forms predictions or decisions, acts, and uses new observations to update its behaviour.

This module introduces that system-level perspective and the mathematical language used throughout 3D vision and robotics.

## Learning objectives

By the end of this module, you should be able to:

1. Explain the relationship between AI, embodied AI, robotics, and Physical AI.
2. Describe a perception–state estimation–planning–action feedback loop.
3. Distinguish a sensor measurement from an estimated state.
4. Explain why coordinate frames are necessary in robotics.
5. Represent a 3D point using homogeneous coordinates.
6. Compose and invert rigid transformations.
7. Run the starter Python example and verify its output.
8. Identify safety, uncertainty, and evaluation considerations in a physical system.

## Prerequisites

- Basic Python syntax.
- Basic algebra and trigonometry.
- Familiarity with vectors and matrices is helpful, but the mathematics section introduces the required notation.

## Module contents

| File | Purpose |
|---|---|
| `theory.md` | System concepts and terminology |
| `mathematics.md` | Vectors, rotations, homogeneous transforms |
| `implementation/README.md` | Setup and run instructions |
| `implementation/rigid_transform.py` | Small NumPy implementation |
| `exercises/README.md` | Exercises and expected reasoning |
| `references.md` | Starting references |

## Study sequence

1. Read `theory.md`.
2. Work through `mathematics.md` with pencil and paper.
3. Install the optional dependencies and run the implementation.
4. Complete the exercises without looking at the solution hints first.
5. Write a short learning log: what you understood, what was confusing, and what you would test next.

## Key idea

A robot does not directly observe the complete state of the world. It receives measurements from sensors. A perception and state-estimation system turns those measurements into estimates. Planning or a learned policy uses those estimates to choose actions. The physical system then changes the environment, producing new measurements.

```text
Environment
    ↓
Sensors → Perception → State estimate
                         ↓
                Prediction / reasoning
                         ↓
                Planning or policy
                         ↓
                 Controller / action
                         ↓
                    Environment
```

The diagram is a simplified teaching model. Real systems may contain parallel pipelines, feedback at multiple rates, asynchronous sensors, safety supervisors, and uncertainty-aware components.

## Completion checklist

- [ ] I can explain the full feedback loop in my own words.
- [ ] I can distinguish a measurement from an estimate.
- [ ] I understand what a coordinate frame represents.
- [ ] I can multiply and invert rigid transforms.
- [ ] I ran the Python example successfully.
- [ ] I completed at least three exercises.
- [ ] I recorded one limitation or open question.
