"""
This script is used to standardise the database for training purposes.
1. Copies the original database
2. Reorders the feature types to match the training labels
3. Combines specific feature types as needed.

This script should be run before generating the training dataset (generate_training_dataset.py) 
to ensure that all databases are consistent in their feature type ordering
"""


import shutil
import os

from database.Database import RVHR_DB


# Define labels
LABELS = {
    0: "Weld",
    1: "Corrugation",
    2: "Pit",
    3: "Block Joint",
    4: "Squat",
}


def main(db_path: str):
    """
    Standardise the database for training purposes.
    
    :param db_path: Path to the original database.
    :return: None
    """
    # Create training DB
    base, ext = os.path.splitext(db_path)
    training_db_path = f"{base}_training{ext}"
    shutil.copy2(db_path, training_db_path)
    print(f"Copied DB to: {training_db_path}")
    
    # Connect to the new training DB
    db = RVHR_DB(training_db_path)
    
    # Reorder Feature Type Table to match training labels
    db.reorder_feature_types(LABELS)
    
    # Combine specific feature types as needed
    db.combine_feature_type(ftr_type_src="Microcorrugation", ftr_type_dst="Corrugation")
    
    print("Training DB prepared successfully.")

if __name__ == "__main__":
    db_paths = [
            "C:/Workspace/Rail Tech/RV-HR/08 - Sample Data/Training Runs/4 FB-FOR/240429-025515_M1+M2_T1.db",
            "C:/Workspace/Rail Tech/RV-HR/08 - Sample Data/Training Runs/5 SOT-FB/240429-025115_M1+M2_T1.db",
            "C:/Workspace/Rail Tech/RV-HR/08 - Sample Data/Training Runs/5 UNI-ISB/240430-005054_M1_T1.db",
            "C:/Workspace/Rail Tech/RV-HR/08 - Sample Data/Training Runs/6 ISB-JUNCTION/240430-005855_M1_T1.db",
            "C:/Workspace/Rail Tech/RV-HR/08 - Sample Data/Training Runs/13 Rhp - Kh/241010-020838_RHP-KH_2_021.db",
            "C:/Workspace/Rail Tech/RV-HR/08 - Sample Data/Training Runs/ISB-UNI/240429-035248_M1_T1.db",
            "C:/Workspace/Rail Tech/RV-HR/08 - Sample Data/Training Runs/T1_KGN-MMK_20221114/T1_KGN-MMK_20221114.db",
            "C:/Workspace/Rail Tech/RV-HR/08 - Sample Data/Training Runs/UNI-KHS/240429-041228_M1_T1.db",
            "C:/Workspace/Rail Tech/RV-HR/08 - Sample Data/Training Runs/London Overground RVHR Data/261128-060239_Whitechapel-dalston junction switch_1.db",
    ]
    db_paths = ["C:/Workspace/Rail Tech/RV-HR/08 - Sample Data/Training Runs/4 FB-FOR/240429-025515_M1+M2_T1.db"] # Test on a single DB

    for db_path in db_paths:
        main(db_path)

