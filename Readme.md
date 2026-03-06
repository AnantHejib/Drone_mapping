# Autonomous Drone Mapping & Reconstruction Pipeline

## Overview
This repository contains a robust software pipeline for **post-mission multimodal data reconstruction** and 2D/3D terrain mapping. It is engineered to process imagery captured by a drone flying at a specific 12-meter altitude in a grid (Tic-Tac-Toe / Lawnmower) flight pattern. 

The system simulates the edge AI capabilities of a Sony IMX500 camera, utilizing AI model quantization concepts to filter incoming visual data autonomously before applying advanced computer vision algorithms to stitch a high-resolution map.

## The Pipeline Architecture

The reconstruction process is divided into three core phases:

### Phase 1: Smart Edge Capture (`smart_capture.py`)
To prevent the pipeline from processing gigabytes of redundant or blurry video frames, this module acts as a smart filter. 
* **Blur Detection:** It calculates the variance of the Laplacian across grayscale images to measure sharpness.
* **Keyframe Selection:** It drops frames distorted by drone vibration or wind and isolates perfect "Keyframes" that maintain an optimal 60–70% overlap for the stitching engine.

### Phase 2: 2D Orthomosaic Stitching (`stitching_engine.py`)
This is the core mathematical engine that reconstructs the flat, top-down map.
* **Feature Detection:** Uses **SIFT (Scale-Invariant Feature Transform)** to find unique landmarks (corners/gradients) regardless of drone rotation or slight altitude shifts.
* **Feature Matching:** Utilizes **FLANN** (Fast Library for Approximate Nearest Neighbors) and Lowe's Ratio Test to pair landmarks between overlapping frames.
* **Perspective Warping:** Applies **RANSAC** to filter out false matches and calculates a $3 \times 3$ **Homography Matrix** to mathematically stretch and align the images onto a unified global XZ coordinate system.

### Phase 3: 3D Structure from Motion (Future Scope)
The final stage extracts depth data using the parallax shifts between the original unstitched keyframes. This depth map pushes the flat 2D orthomosaic into a 3D point cloud, creating a digital simulation or "construct" of the mapped terrain.

---

## Directory Structure
```text
drone_mapping_pipeline/
│
├── .gitignore                      # Prevents raw datasets and AI models from uploading
├── README.md                       # Project documentation
├── requirements.txt                # Python dependencies
│
├── data/                           # (Local Only)
│   ├── raw_captures/               # Drop raw drone footage/photos here
│   └── filtered_keyframes/         # Output folder for the Smart Capture script
│
├── src/                            # Source Code
│   ├── smart_capture.py            # The Laplacian blur filter
│   └── stitching_engine.py         # The SIFT/Homography stitching logic
│
├── models/                         # (Local Only) For edge AI weights/quantized models
└── outputs/                        # (Local Only) Where final 2D maps and 3D meshes are saved