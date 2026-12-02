# Theory — What Is Physical AI?

## 1. From digital prediction to physical interaction

Many AI systems process digital inputs and return digital outputs: a classifier receives an image and predicts a class; a language model receives text and generates text.

A physical or embodied system has an additional challenge: its outputs can change the world. A mobile robot may move, a manipulator may grasp an object, and an autonomous vehicle may steer or brake. The system must therefore connect perception and decision-making with timing, dynamics, uncertainty, and safety.

**Physical AI** is used here as an umbrella term for AI systems that perceive, reason about, and act in physical environments. **Embodied AI** emphasizes the role of an agent's body, sensors, actions, and interaction with an environment. These terms overlap in current usage; this repository uses them as practical learning labels rather than claiming a single universal definition.

## 2. A simplified intelligent robot loop

A useful conceptual pipeline is:

1. **Environment:** the physical scene and objects with which the robot interacts.
2. **Sensing:** cameras, depth sensors, LiDAR, IMUs, encoders, force sensors, and other devices measure aspects of the scene or robot.
3. **Perception:** algorithms extract useful information, such as objects, surfaces, features, depth, or semantic labels.
4. **State estimation:** measurements are combined with models to estimate quantities such as robot pose, velocity, map structure, or object state.
5. **Prediction and reasoning:** the system estimates what may happen next or evaluates possible outcomes.
6. **Planning or policy:** a planner or learned policy selects a desired action.
7. **Control:** a controller converts the desired action into commands appropriate for the robot.
8. **Feedback:** new measurements reveal the consequences of the action.

These stages are not always separate software modules. A learned policy may map observations directly to actions, while a safety layer or controller handles constraints. A research system should make these design choices explicit.

## 3. Measurements are not the same as state

A camera produces pixel values. A depth camera produces depth measurements under a particular sensor model. An IMU produces acceleration and angular-rate measurements. None of these, by itself, is the complete state of the world.

A state estimator uses measurements, assumptions, and often a motion or observation model to infer hidden quantities. Its output is an **estimate**, not guaranteed ground truth.

This distinction matters because:
- Sensors have noise, bias, limited field of view, and failure modes.
- Measurements may arrive at different rates and times.
- Parts of the environment may be occluded.
- Estimated pose and depth can drift or be ambiguous.
- A system should represent uncertainty when it affects decisions.

## 4. Coordinate frames: a shared language for 3D systems

A 3D point has meaning only relative to a coordinate frame. For example, a point may be expressed in:
- the camera frame,
- the robot base frame,
- a tool or end-effector frame,
- a world or map frame.

To use a camera observation for robot motion, the system must know how these frames relate. Those relationships are represented by transformations.

A common convention is to write:

`T_A_from_B`

This means a transform that converts coordinates expressed in frame B into coordinates expressed in frame A. Naming the direction explicitly helps avoid one of the most common robotics errors: applying a valid transform in the wrong direction.

## 5. Why time matters

A robot's sensors and actuators do not necessarily operate at the same rate. Camera frames, IMU measurements, wheel odometry, planning updates, and motor commands may have different timestamps and delays.

A system that combines measurements without considering time can produce inconsistent state estimates. Real implementations need timestamp handling, synchronization strategies, and a clear policy for stale data.

## 6. Model-based and learned components

A Physical AI system may combine:
- geometric models and optimization,
- classical estimation and control,
- neural perception models,
- learned world or dynamics models,
- reinforcement or imitation learning,
- language-conditioned or multimodal policies.

These approaches are complementary. A learned policy does not remove the need to understand sensors, coordinate frames, physical constraints, evaluation, or safety.

## 7. Evaluation: what does success mean?

A convincing demonstration is not enough. Evaluation should match the system's purpose.

Examples:
- Perception: precision, recall, localization error, depth error.
- State estimation: trajectory error, drift, consistency, robustness.
- Planning: success rate, path length, clearance, completion time.
- Control: tracking error, stability, constraint violations.
- Robot learning: task success, generalization, sample efficiency, failure rate.
- Deployment: latency, throughput, memory, reliability, and hardware compatibility.

Report the test conditions and failure cases. Do not compare numbers from different datasets or protocols as if they were directly equivalent.

## 8. Safety and responsible experimentation

Simulation is useful for development but does not prove real-world safety. Physical experiments should use controlled environments, appropriate protective measures, emergency stops, speed and force limits, and supervision appropriate to the system. Never run an educational example on a real robot without reviewing the hardware, workspace, and safety controls.

## Summary

Physical AI is best understood as an integrated perception-and-action problem. AI models are important components, but coordinate geometry, state estimation, timing, control, evaluation, and safety are also essential.
