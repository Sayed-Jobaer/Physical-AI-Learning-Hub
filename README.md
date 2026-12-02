# Physical AI Learning Hub

**An open-source learning path from intelligent perception to autonomous action.**

Physical AI Learning Hub is a community-driven educational repository for people who want to understand, implement, evaluate, and deploy AI systems that perceive and act in the physical world.

It brings together two closely connected disciplines:

- **Advanced AI research:** deep learning, Transformers, diffusion models, world models, multimodal learning, and vision-language-action (VLA) systems.
- **Robotics and Physical AI engineering:** 3D perception, RGB-D, SLAM/VIO, sensor fusion, ROS 2, robot learning, simulation, planning, and deployment.

The goal is not to collect links or reproduce tutorials without understanding. Each learning module should connect **theory, mathematics, implementation, experiments, and practical projects**.

## Who is this for?

The material is designed for a broad audience:

- Beginners building foundations in AI, mathematics, and robotics.
- Computer-vision and machine-learning engineers expanding into 3D and embodied systems.
- Robotics engineers learning modern AI architectures.
- Graduate students and researchers exploring Physical AI and embodied intelligence.
- Contributors who want to improve explanations, code, experiments, and learning resources.

Prerequisites vary by module and will be stated clearly. You do not need to know every topic before getting started.

## Learning philosophy

Each substantial topic should answer five questions:

1. **What problem does it solve?**
2. **What are the mathematical and conceptual foundations?**
3. **How does the method work internally?**
4. **Can we implement and test a small version ourselves?**
5. **When does it work, fail, and become useful in a real system?**

We value clear explanations, reproducible experiments, honest limitations, and carefully attributed sources.

## Repository map

```text
Physical-AI-Learning-Hub/
├── README.md
├── ROADMAP.md
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── LICENSE
├── CITATION.cff
├── CHANGELOG.md
├── .gitignore
├── .editorconfig
├── docs/
│   ├── learning-method.md
│   ├── glossary.md
│   └── resources.md
├── 01_foundations/
│   └── 01_physical_ai_fundamentals/
├── 02_deep_learning_and_foundation_models/
│   ├── cnn/
│   ├── transformers_and_attention/
│   ├── diffusion_and_dit/
│   ├── multimodal_models/
│   └── world_models/
├── 03_3d_computer_vision/
│   ├── camera_geometry/
│   ├── rgbd_and_depth/
│   ├── point_clouds/
│   ├── 3d_reconstruction/
│   ├── nerf/
│   └── gaussian_splatting/
├── 04_robotics_and_state_estimation/
│   ├── ros2/
│   ├── kinematics_and_dynamics/
│   ├── visual_slam/
│   ├── vio/
│   ├── sensor_fusion/
│   └── motion_planning_and_control/
├── 05_robot_learning_and_embodied_ai/
│   ├── reinforcement_learning/
│   ├── imitation_learning/
│   ├── robot_policies/
│   ├── vision_language_action/
│   └── research_systems/
├── 06_simulation_and_benchmarks/
│   ├── isaac_sim_and_lab/
│   ├── mujoco/
│   ├── habitat/
│   └── maniskill/
├── 07_ai_engineering_and_deployment/
│   ├── opencv_and_ocr/
│   ├── onnx/
│   ├── tensorrt/
│   ├── openvino/
│   └── profiling_and_quantization/
├── 08_scalable_ai_systems/
│   ├── deepspeed/
│   ├── fsdp/
│   ├── megatron/
│   ├── sglang/
│   ├── attention_optimization/
│   └── gpu_npu_opencl/
├── 09_practical_projects/
│   ├── 3d_perception_pipeline/
│   ├── visual_slam_robot/
│   ├── simulated_robot_learning/
│   └── agricultural_physical_ai/
├── 10_research_and_paper_notes/
│   ├── paper_reading_template.md
│   └── implementation_log_template.md
└── templates/
    ├── module-template/
    └── project-template/
```

Some topic directories are intentionally scaffolds. They are not claims that complete lessons or implementations already exist. Contributions should add content gradually and maintain quality.

## Start here

1. Read [the learning roadmap](ROADMAP.md).
2. Read [the learning method](docs/learning-method.md).
3. Start with [Module 01: Physical AI Fundamentals](01_foundations/01_physical_ai_fundamentals/README.md).
4. Set up the optional Python environment described in that module.
5. Work through the exercises and record what you learn.

## Learning modules

| Module | Focus | Status |
|---|---|---|
| 01 | Physical AI fundamentals and system thinking | Initial release |
| 02 | Deep learning, CNNs, and Transformers | Planned |
| 03 | Camera geometry, RGB-D, and point clouds | Planned |
| 04 | Robotics foundations, ROS 2, and state estimation | Planned |
| 05 | Robot learning, world models, and VLA | Planned |
| 06 | Simulation, evaluation, and deployment | Planned |

A module is considered complete only when its learning objectives, explanations, references, exercises, and reproducible code have been reviewed.

## Topics covered by the roadmap

**AI and foundation models**
- CNNs, Transformers, attention, diffusion models, and Diffusion Transformers (DiT)
- Multimodal models, world models, and vision-language-action systems
- Robot learning, reinforcement learning, and imitation learning

**3D vision and robotics**
- Camera geometry, RGB-D, point clouds, 3D reconstruction, NeRF, and Gaussian Splatting
- Visual SLAM, visual-inertial odometry (VIO), sensor fusion, and state estimation
- ROS 2, kinematics, dynamics, motion planning, and control

**Robot simulation**
- NVIDIA Isaac Sim and Isaac Lab, MuJoCo, Habitat, and ManiSkill

**Engineering and systems**
- OpenCV, OCR, ONNX, TensorRT, OpenVINO
- Profiling, quantization, GPU/NPU computing, and OpenCL
- Distributed training with FSDP, DeepSpeed, and Megatron
- Inference serving with SGLang and attention optimization topics such as Multi-head Latent Attention (MLA)

The roadmap distinguishes concepts, libraries, frameworks, hardware, and research systems; they are not interchangeable categories.

## Contributing

Contributions are welcome: explanations, corrections, diagrams, tested code, notebooks, benchmarks, translations, and carefully selected resources.

Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request. Do not upload copyrighted books, papers, course materials, private datasets, credentials, or employer-confidential information.

## Responsible use and safety

Robotics software can affect physical systems. Simulation results do not establish real-world safety. Test hardware changes in controlled conditions, use appropriate emergency stops and safeguards, and follow the robot and environment manufacturer's safety requirements. Do not deploy example code directly on a physical robot without an independent safety review.

## License

Unless otherwise stated, original repository content is released under the MIT License. Third-party assets and referenced materials remain subject to their own licenses and terms. See [LICENSE](LICENSE).

## A note on scope

This repository is an educational project, not an official course or an endorsement by any company, university, framework maintainer, or research group. Names such as RT-2, OpenVLA, Octo, Isaac, MuJoCo, and ROS are used to identify topics and projects for study.


## Read the textbook online

This repository can be published as a searchable, chapter-based textbook using MkDocs Material.

- **Online textbook:** https://sayed-jobaer.github.io/Physical-AI-Learning-Hub/
- **Downloadable PDF:** generated automatically during the first successful textbook deployment.

The numbered learning folders remain the canonical source content. The textbook build stages their Markdown files into a temporary directory; it does not replace the original chapters.

### Preview locally

```bash
python -m pip install -r requirements.txt
python scripts/prepare_book.py
mkdocs serve
```

See [BOOK_SETUP.md](BOOK_SETUP.md) for GitHub Pages, PDF, and maintenance instructions.
