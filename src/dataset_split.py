import random
import shutil
from pathlib import Path
from src.config import RAW_DATA_DIR, PROCESSED_DATA_DIR, TRAIN_DIR, VAL_DIR, TEST_DIR, CLASS_NAMES, SEED
from src.dataset_utils import get_image_paths, VALID_IMAGE_EXT

TRAIN_RATIO = 0.70
VALIDATION_RATIO = 0.15


for split_name in ["train", "validation", "test"]:
    for class_name in CLASS_NAMES:
        folder_path = PROCESSED_DATA_DIR / split_name / class_name
        folder_path.mkdir(parents=True, exist_ok=True)

random.seed(SEED)
print("Splitting")
print("----------------")

for class_name in CLASS_NAMES:
    class_fokder = RAW_DATA_DIR / class_name

    image_paths = []

    for file_path in class_fokder.iterdir():
        if file_path.is_file() and file_path.suffix.lower() in VALID_IMAGE_EXT:
            image_paths.append(file_path)
    
    random.shuffle(image_paths)

    total_images = len(image_paths)

    train_count = int(total_images * TRAIN_RATIO)
    val_count = int(total_images * VALIDATION_RATIO)
    train_imgs = image_paths[:train_count]
    val_imgs = image_paths[train_count:train_count + val_count]
    test_imgs = image_paths[train_count + val_count:]

    for img_path in train_imgs:
        dest = PROCESSED_DATA_DIR / "train" / class_name / img_path.name
        shutil.copy2(img_path, dest)

    for img_path in val_imgs:
        dest = PROCESSED_DATA_DIR / "validation" / class_name / img_path.name
        shutil.copy2(img_path, dest)

    for img_path in test_imgs:
        dest = PROCESSED_DATA_DIR / "test" / class_name / img_path.name
        shutil.copy2(img_path, dest)

    print(class_name)
    print(f" Train: {len(train_imgs)}")
    print(f" Validation: {len(val_imgs)}")
    print(f" Test: {len(test_imgs)}")
    print(f" Total: {total_images}")
    print("----------------")
