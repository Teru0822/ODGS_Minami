# ODGS Minami: Panoramic 3D Reconstruction Pipeline

This project implements a 3D reconstruction pipeline using the latest **Omnidirectional Gaussian Splatting (ODGS)** techniques. It allows you to create high-quality, textured 3D models from a series of panoramic (equirectangular) images.

## Features
- **Panoramic SfM**: Uses COLMAP's Spherical camera model for accurate pose estimation from 360 images.
- **ODGS Integration**: Designed to handle the unique distortions of omnidirectional imagery via tangent-plane projection concepts.
- **Automated Pipeline**: Just put your images in `/panorama` and run the script.

## Setup

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **COLMAP**:
   Ensure `colmap` is installed and available in your PATH.

## Usage

1. Place your panoramic `.jpg` or `.png` images in the `panorama/` directory.
2. Run the pipeline:
   ```bash
   python pipeline.py
   ```

## Output
- The reconstructed 3D model will be saved in the `output/` directory as a `.ply` file.
- Intermediate COLMAP data can be found in `output/workspace/`.

## Technical Details (ODGS)
This pipeline follows the ODGS methodology which maps Gaussians onto tangent planes of a unit sphere to avoid the artifacts caused by directly rasterizing onto an equirectangular projection. This ensures higher fidelity in the reconstructed 3D scene compared to traditional cubemap-based methods.
