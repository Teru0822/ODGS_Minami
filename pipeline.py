import os
import sys
import argparse
from src.colmap_wrapper import ColmapWrapper
from src.gaussian_splatting import GaussianSplattingTrainer

def run_pipeline(panorama_dir, output_dir):
    print("========================================")
    print("   ODGS 3D Reconstruction Pipeline     ")
    print("========================================")
    
    # Check if panorama directory exists and has images
    if not os.path.exists(panorama_dir):
        print(f"Error: {panorama_dir} does not exist.")
        return
    
    images = [f for f in os.listdir(panorama_dir) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    if not images:
        print(f"Error: No images found in {panorama_dir}.")
        return
    
    print(f"Found {len(images)} images in {panorama_dir}.")
    
    # Create workspace
    workspace = os.path.join(output_dir, "workspace")
    if not os.path.exists(workspace):
        os.makedirs(workspace)
        
    # Copy images to workspace if needed (COLMAP works better if images are in a local dir)
    # But here we can point directly to panorama_dir
    
    # 1. Run COLMAP
    colmap = ColmapWrapper(workspace)
    # We need to make sure the images are accessible to colmap_wrapper
    # In colmap_wrapper.py, image_path is set to workspace/panorama
    # Let's symlink or copy them
    ws_image_path = os.path.join(workspace, "panorama")
    if not os.path.exists(ws_image_path):
        import shutil
        shutil.copytree(panorama_dir, ws_image_path)
    
    try:
        colmap.run_sfm()
    except Exception as e:
        print(f"SfM failed: {e}")
        return

    # 2. Run Gaussian Splatting
    sparse_path = os.path.join(workspace, "sparse", "0")
    trainer = GaussianSplattingTrainer(sparse_path, ws_image_path, output_dir)
    trainer.train(iterations=500) # Fast run for demonstration
    
    print("========================================")
    print(f"Pipeline finished successfully!")
    print(f"3D Model saved in: {output_dir}")
    print("========================================")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="ODGS Pipeline")
    parser.add_argument("--input", default="panorama", help="Path to panorama images")
    parser.add_argument("--output", default="output", help="Path to output directory")
    args = parser.parse_args()
    
    run_pipeline(args.input, args.output)
