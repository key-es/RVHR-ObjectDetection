from src.database.Database import RVHR_DB
from src.inference.inference import batch_inference
from src.utils.visualisation import display_features


if __name__ == "__main__":
    image_paths = [
        "C:/Workspace/Rail Tech/RV-HR/08 - Sample Data/Data/CPH 032026 - New Model Test/260303-025143_M3_T2_LeftRail/M3_T2_021-00009_20260303_00007_200,670km.jpg",
        "C:/Workspace/Rail Tech/RV-HR/08 - Sample Data/Data/CPH 032026 - New Model Test/260303-025143_M3_T2_RightRail/M3_T2_021-00008_20260303_00007_200,670km.jpg"
    ]
    model_path = "runs/detect/3. Retrained with Improved Dataset Management 03.2026/train2/weights/best.pt"
    db_path = "C:/Workspace/Rail Tech/RV-HR/08 - Sample Data/Data/CPH 032026 - New Model Test/260303-025143_M3_T2.db"

    batch_image_data = batch_inference(image_paths, model_path)

    db = RVHR_DB(db_path)

    for image_data in batch_image_data:
        display_features(image_data)
        db.insert_detections(image_data)
