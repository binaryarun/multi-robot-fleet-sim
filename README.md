# multi-robot-fleet-sim

A simulated robot fleet, built step by step as a robotics research portfolio. Stage 0 is a single box that falls under gravity in the MuJoCo physics simulator, which checks that the setup works.

[![ci](https://github.com/binaryarun/multi-robot-fleet-sim/actions/workflows/ci.yml/badge.svg)](https://github.com/binaryarun/multi-robot-fleet-sim/actions/workflows/ci.yml)

## Requirements

- Python 3.13.13 (the version is pinned in `.python-version`)
- macOS or Linux

## Run it

```bash
pyenv local 3.13.13
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python hello_arm.py
```

Expected output:

```
Box height: 0.1
```

## Files

- `hello_arm.py`: builds the scene, runs 1,000 simulation steps, and prints the box height.
- `requirements.txt`: the pinned Python packages.
- `.python-version`: the Python version for this project.
- `.github/workflows/ci.yml`: runs the script on GitHub for every push.

## Status

- [x] Stage 0: setup and simulation run
- [ ] Stage 1: arm demo
