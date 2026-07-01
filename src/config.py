from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
TRAIN_DIR = PROCESSED_DATA_DIR / "train"
VAL_DIR = PROCESSED_DATA_DIR / "validation"
TEST_DIR = PROCESSED_DATA_DIR / "test"

MODELS_DIR = PROJECT_ROOT / "models"
REPORTS_DIR = PROJECT_ROOT / "reports"
FIGURES_DIR = REPORTS_DIR / "figures"



# classes 
CLASS_NAMES = ["my_face", "other_faces", "objects"]

# imagess

IMAGE_SIZE = (224, 224)
BATCH_SIZE = 16
SEED = 42

# training parameters

INITIAL_EPOCHS = 10
FINE_TUNE_EPOCHS = 5
LEARNING_RATE = 0.001


