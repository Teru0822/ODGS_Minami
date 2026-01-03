import os
import subprocess
import shutil

class ColmapWrapper:
    def __init__(self, workspace_path):
        self.workspace_path = workspace_path
        self.database_path = os.path.join(workspace_path, "database.db")
        self.image_path = os.path.join(workspace_path, "panorama")
        self.sparse_path = os.path.join(workspace_path, "sparse")
        
        if not os.path.exists(self.sparse_path):
            os.makedirs(self.sparse_path)

    def run_sfm(self):
        print("Starting COLMAP SfM process for panoramas...")
        
        # 1. Feature extraction
        # We use SPHERICAL camera model for panoramas (Equirectangular)
        extract_cmd = [
            "colmap", "feature_extractor",
            "--database_path", self.database_path,
            "--image_path", self.image_path,
            "--ImageReader.camera_model", "SPHERICAL",
            "--ImageReader.single_camera", "1"
        ]
        result = subprocess.run(extract_cmd, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"Error in feature_extractor: {result.stderr}")
            result.check_returncode()
        
        # 2. Matching
        # For panoramas, sequential or exhaustive matching is often used.
        # Since they are "slightly moved shots", sequential matching is appropriate.
        match_cmd = [
            "colmap", "exhaustive_matcher", # Using exhaustive for better robustness with few images
            "--database_path", self.database_path
        ]
        subprocess.run(match_cmd, check=True)
        
        # 3. Mapping
        if not os.path.exists(os.path.join(self.sparse_path, "0")):
            os.makedirs(os.path.join(self.sparse_path, "0"))
            
        mapper_cmd = [
            "colmap", "mapper",
            "--database_path", self.database_path,
            "--image_path", self.image_path,
            "--output_path", self.sparse_path
        ]
        subprocess.run(mapper_cmd, check=True)
        
        print("COLMAP SfM completed.")

if __name__ == "__main__":
    # Test stub
    wrapper = ColmapWrapper(os.getcwd())
    wrapper.run_sfm()
