# Visual SLAM

A sequence-generic stereo visual SLAM pipeline implemented in Python using OpenCV and GTSAM.

The system is organized as a modular pipeline covering stereo visual tracking, keyframe selection, bundle adjustment, pose-graph optimization, and loop closure.

## Main Components

* **Frontend & Tracking** — stereo feature processing and track management
* **Geometry** — camera geometry and triangulation
* **Bundle Adjustment** — local factor-graph optimization
* **Keyframes** — keyframe selection and management
* **Pose Graph** — global trajectory optimization
* **Loop Closure** — candidate detection, geometric verification, and graph updates
* **Analysis & Artifacts** — evaluation and run outputs

## Requirements

* Python 3.8.19
* OpenCV
* GTSAM
* NumPy
* Matplotlib

Install the dependencies with:

```bash
pip install -r requirements.txt
```

## Usage

From the repository root:

```bash
python -m stereo_slam \
  --dataset-root /path/to/kitti/odometry \
  --sequence 00 \
  --output-root /path/to/output
```

Optional arguments include configuration overrides and ground-truth pose convention selection:

```bash
python -m stereo_slam --help
```

## Dataset

The current implementation targets the KITTI stereo odometry dataset and is designed to support different sequences through the same pipeline and configuration interface.

## Project Background

Originally developed as part of a university Vision-Aided Navigation project and later refactored and extended into a sequence-generic implementation.

The repository is currently being further validated and refined across additional KITTI sequences.

## Project History

This repository is a cleaned and generalized continuation of a university Vision-Aided Navigation project originally developed as part of the SLAM course project.

The original coursework repository contains the earlier exercise-by-exercise implementation and development history: https://github.com/avishay377/SLAM_Yair.b-Avishay.h/tree/main

The current repository focuses on the refactored, sequence-generic implementation and ongoing validation across KITTI sequences.

## Experimental Results

On KITTI Sequence 00 (3,360 stereo frames, 356 keyframes),
Loop Closure reduced the mean absolute position error by
approximately 91%.

| Metric | Before LC | After LC |
|---|---:|---:|
| Mean position error | 20.05 m | 1.82 m |
| Position RMSE | 26.46 m | 2.06 m |
| Mean rotation error | 6.13° | 0.90° |

These results were obtained with the original course
implementation, prior to its refactoring into a
sequence-independent SLAM pipeline.

The refactored pipeline was also evaluated on KITTI
Sequences 00 and 05.

![KITTI 00 Trajectory Comparison](docs/trajectory_all_stages.png)

[Full Technical Project Report (PDF)](docs/Vision%20Aided%20Navigation%20-Project%20Report.pdf)
The report documents the original course implementation.
While code references correspond to that version rather than
the refactored pipeline, the experimental results, analysis,
and conclusions remain relevant.
