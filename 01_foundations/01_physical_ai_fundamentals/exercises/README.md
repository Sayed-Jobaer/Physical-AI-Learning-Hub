# Exercises — Module 01

Try the questions before reading the hints. Use the starter implementation as a reference, not as a substitute for reasoning.

## Exercise 1 — Explain the loop

In your own words, explain the roles of sensing, perception, state estimation, planning, control, and feedback in a mobile robot. Give one example of an error that could occur at each stage.

**Deliverable:** 200–400 words or a clearly labelled diagram.

## Exercise 2 — Measurements and estimates

A depth camera reports a depth value for a pixel. Is this the same as the true distance to the corresponding physical surface? Explain at least three reasons why it may differ.

**Hint:** Consider sensor noise, calibration, reflective or transparent surfaces, occlusion, and the sensor's depth convention.

## Exercise 3 — Transform a point

A frame B is rotated 90 degrees counter-clockwise about the z-axis relative to frame A and translated by (1, 2, 0) in A. Transform point (1, 0, 0) from B to A.

**Expected result:** (1, 3, 0), using the convention in `mathematics.md`.

## Exercise 4 — Inverse transformation

Use the Python implementation to transform a point from B to A and then back from A to B. Change the input point and verify that the recovered point matches the original within numerical tolerance.

**Deliverable:** Code output and a short explanation of why the inverse uses the transpose of the rotation matrix.

## Exercise 5 — Compose transforms

Create two transforms:
- `T_A_from_B`: B expressed in A.
- `T_B_from_C`: C expressed in B.

Compute `T_A_from_C` and verify that transforming a point in C through the composed transform gives the same result as applying the two transforms sequentially.

## Exercise 6 — Identify frame ambiguity

A function accepts `point`, `rotation`, and `translation`, but does not document the coordinate frames or whether vectors are rows or columns. Explain why this API is risky. Propose clearer argument names and documentation.

## Exercise 7 — System design

Design a high-level perception-to-action pipeline for a robot that scans a plant in a greenhouse. Identify:
- Sensors and their measurements.
- Estimated state.
- Planning or policy output.
- Control output.
- Feedback signals.
- At least three failure modes and corresponding safeguards.

Do not assume a particular sensor or robot configuration is correct without evidence.

## Self-check

You should be able to answer these without memorized wording:

1. Why is a sensor measurement not the same as the world state?
2. Why must every 3D point have a known coordinate frame?
3. What does `T_A_from_B` mean?
4. Why does transform multiplication order matter?
5. Why does a successful simulation not prove physical safety?

## Optional extension

Add a function that transforms a direction vector. Use homogeneous coordinate 0 for the fourth component and demonstrate that translation does not change the direction.
