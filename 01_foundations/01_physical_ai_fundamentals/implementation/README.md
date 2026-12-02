# Implementation — Rigid Transform Example

## Requirements

- Python 3.9 or later
- NumPy

Create an isolated environment if desired:

```bash
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows PowerShell
.venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
python -m pip install numpy
```

Run from this directory:

```bash
python rigid_transform.py
```

Expected key output:

```text
Point in frame A: [1. 3. 0.]
Recovered point in frame B: [1. 0. 0.]
Inverse check passed: True
```

The example uses column-vector homogeneous coordinates and the convention `T_A_from_B`: it maps a point expressed in B into coordinates expressed in A.

This is a teaching example, not a robot calibration or motion-control program.
