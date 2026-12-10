# Training
This folder contains the code for training and retraining an RVHR object detection model.

## Incoming Data
Incoming data should be in the form of an RVHR run folder. It should contain:
1. Folder of Left Rail Images
2. Folder of Right Rail Images
3. .rvhr file containing the meta data for the run
4. .db file containing the labelled features for the run

Existing Training Runs are stored in RVHR Training Runs {See Rail Data Hardrive}

## Workflow
The workflow should be as follows:

### 1. Standardise Database (if neccessary)
Run *standardise_database.py* on each database to ensure that feature_type are consistently ordered accross each db.
It is essential that Feature Type IDs in the database are consistent with the label numbering for the model.
*standardise_database.py* will:
1. Create a duplicate of the database with the suffix "_training" to avoid overwriting.
2. Reorders the feature types to match the training labels.
3. Combines specific feature types as needed (eg. Microcorrugation -> Corrugation).

### 2. Generate Training Dataset
Run *generate_training_dataset.py* on each database to create the training tiles and save them in the correct format for yolo training.
*generate_training_dataset.py* will:
1. Connects to the specified database containing image information and annotations.
2. Retrieves images to input into the training dataset. These images can be:
    - Images with manually added features (Confidence=1 AND status=1)
    - Images with automatic labels that have been manually removed (Confidence<1 AND status=0)
3. Preprocesses each image by cropping and splitting it into tiles.
4. Applies data augmentation techniques to the preprocessed images and annotations.
5. Saves the processed images and annotations to a specified training dataset dir.
6. Split the dataset into training and validation sets using the ratio defined in src.training.training.py
7. Create a YOLO data.yaml file in the training dataset folder for training purposes.

The output training dataset should have the folder structure:
- /all
    - /images - folder containing all the .jpg training image tiles (including all augmented tiles)
    - /labels - folder containing all the .txt label files with YOLO formatting and the same name as its corresponding image
- /splits
    - train.txt - text file containing all the training images
    - val.txt - text file containing all the validation images
- data.yaml - yaml file to point the model to during training

### Train the Model
Run *train.py* to train the YOLO model.
Either point to an existing model file to continue training or train a model from scratch.