from pathlib import Path

from src.database.Database import RVHR_DB
from src.inference.inference import batch_inference
from src.utils.visualisation import display_features


def get_image_path_batches(image_folder_paths, batch_size=32):
    """
    Collect all image paths from one or more folders and split them into batches.
    """
    supported_extensions = {".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff", ".webp"}
    all_image_paths = []

    for folder in image_folder_paths:
        folder_path = Path(folder)
        if not folder_path.exists():
            print(f"Warning: Folder does not exist: {folder}")
            continue

        # Collect and sort image files
        image_paths = sorted(
            str(file)
            for file in folder_path.iterdir()
            if file.is_file() and file.suffix.lower() in supported_extensions
        )
        all_image_paths.extend(image_paths)

    # Split into batches
    image_path_batches = [
        all_image_paths[i:i + batch_size]
        for i in range(0, len(all_image_paths), batch_size)
    ]

    return image_path_batches

if __name__ == "__main__":
    image_folder_paths = [
        "C:/Workspace/Rail Tech/RV-HR/08 - Sample Data/Data/CPH 032026 - New Model Test/260303-025143_M3_T2_LeftRail",
        "C:/Workspace/Rail Tech/RV-HR/08 - Sample Data/Data/CPH 032026 - New Model Test/260303-025143_M3_T2_RightRail"
    ]
    model_path = "runs/detect/3. Retrained with Improved Dataset Management 03.2026/train2/weights/best.pt"
    db_path = "C:/Workspace/Rail Tech/RV-HR/08 - Sample Data/Data/CPH 032026 - New Model Test/260303-025143_M3_T2.db"
    
    db = RVHR_DB(db_path)

    image_path_batches = get_image_path_batches(image_folder_paths, batch_size=10)
    
    for image_paths in image_path_batches:
        batch_image_data = batch_inference(image_paths, model_path)

        for image_data in batch_image_data:
            #display_features(image_data)
            db.insert_detections(image_data)
