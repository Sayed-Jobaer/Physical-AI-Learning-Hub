# Learning Roadmap

This roadmap is a suggested sequence, not a rigid prerequisite chain. The repository serves beginners through advanced researchers, so each module should state its own prerequisites and offer beginner-friendly entry points.

## North-star capability

Develop the ability to design, understand, implement, evaluate, and deploy intelligent systems that connect:

**Perception → Representation → Prediction / Reasoning → Planning → Action → Feedback**

A strong learner should understand both the research ideas and the engineering needed to make a system work reliably.

## Suggested 18-month path

The schedule assumes roughly 8–12 hours of focused study per week alongside work or study. Adjust the pace to your circumstances. Do not rush a topic just to meet a calendar date.

| Phase | Suggested period | Main themes | Evidence of learning |
|---|---:|---|---|
| 0. Foundations | Weeks 1–4 | Linear algebra, coordinate frames, probability, Python, system thinking | Explain frames and implement 3D transforms |
| 1. AI foundations | Months 2–3 | CNNs, optimization, Transformers, attention | Train and evaluate a small model; explain attention |
| 2. 3D perception | Months 4–5 | Camera models, calibration, RGB-D, point clouds, 3D geometry | Build a calibrated RGB-D point-cloud pipeline |
| 3. Robotics foundations | Months 6–7 | ROS 2, kinematics, state estimation, VIO/SLAM, planning | Run a simulated robot and inspect its pose/map |
| 4. Robot learning | Months 8–10 | MDPs, reinforcement learning, imitation learning, robot policies | Train or reproduce a small policy in simulation |
| 5. Embodied foundation models | Months 11–13 | World models, multimodal learning, VLA, RT-2/OpenVLA/Octo as research systems | Reproduce a bounded experiment or evaluate a policy |
| 6. Simulation and systems | Months 14–15 | Isaac Sim/Lab, MuJoCo, Habitat, ManiSkill; ONNX and inference optimization | Compare simulation settings and deploy a model |
| 7. Scalable AI | Months 16–17 | FSDP, DeepSpeed, Megatron, SGLang, attention optimization, GPU/NPU/OpenCL concepts | Run a small distributed or serving experiment |
| 8. Capstone | Month 18 | Integrated Physical AI project, evaluation, documentation | Reproducible project report and public demonstration |

## Priority tiers

### Tier 1 — Build the shared foundation first

- Python, NumPy, PyTorch, Git, Linux, and basic software testing
- Linear algebra, probability, optimization, and 3D coordinate geometry
- CNNs, Transformers, and attention
- Camera geometry, RGB-D, point clouds, and sensor calibration
- Robotics basics: coordinate frames, kinematics, ROS 2 concepts, and state estimation

### Tier 2 — Develop the research and robotics specialization

- Visual SLAM and visual-inertial odometry
- Reinforcement learning and imitation learning
- Diffusion models and DiT
- World models and multimodal representation learning
- VLA and generalist robot policies
- Robot simulation and benchmark design

### Tier 3 — Learn when a project requires them

- DeepSpeed, FSDP, and Megatron for larger training workloads
- SGLang and attention optimizations for model serving
- TensorRT and OpenVINO for target-specific inference
- NPU and OpenCL for hardware-specific or heterogeneous computing

Do not learn distributed training frameworks before understanding ordinary single-device training, profiling, and memory use. Do not learn every simulator at once: choose one based on the task and add another when a comparison is meaningful.

## Weekly study rhythm

A sustainable 8–10 hour week could look like:

| Activity | Hours |
|---|---:|
| Theory and mathematics | 2 |
| Read a paper or official documentation | 1.5 |
| Implement a concept | 3 |
| Experiment, debug, and evaluate | 2 |
| Write notes and update the repository | 1 |

The exact split can change. The important habit is to write down what was tested, what happened, and what remains uncertain.

## Project ladder

1. **3D geometry sandbox:** coordinate frames, rotations, camera projection, and point-cloud transformations.
2. **RGB-D perception pipeline:** align depth and color, back-project pixels, and inspect a point cloud.
3. **Visual localization:** run a small visual odometry or SLAM example and evaluate trajectory/map quality.
4. **Simulated robot task:** create an environment, define observations/actions/rewards, and evaluate a simple controller or learned policy.
5. **Embodied AI experiment:** evaluate a language-conditioned or vision-conditioned policy in a controlled benchmark.
6. **Capstone:** combine perception, state estimation, planning or learned control, and a transparent evaluation report.

## Research and evaluation habits

For every substantial experiment:

- Define the research or engineering question before changing code.
- Record dataset and split, software versions, hardware, configuration, and random seeds where relevant.
- Establish a baseline before claiming an improvement.
- Report metrics that match the task, plus latency, memory, and failure cases where relevant.
- Separate measured results from hypotheses and interpretation.
- Include limitations and steps needed for reproduction.

## Milestones

- [ ] Complete Module 01 and its exercises.
- [ ] Implement and test 3D coordinate transforms.
- [ ] Explain CNNs, attention, and Transformers without relying only on analogies.
- [ ] Build an RGB-D point-cloud pipeline.
- [ ] Run a ROS 2 simulation and understand coordinate frames.
- [ ] Complete a small SLAM or state-estimation experiment.
- [ ] Train or evaluate a robot policy in simulation.
- [ ] Read and critically summarize one foundational VLA or world-model paper.
- [ ] Publish a reproducible capstone with documented limitations.

## Adaptation rule

This roadmap is deliberately broad. Choose a primary project and let it determine which advanced tools you learn next. The objective is capability and depth, not the largest possible list of frameworks.
