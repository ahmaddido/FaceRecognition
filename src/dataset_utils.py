from pathlib import Path
from PIL import Image
from src.config import RAW_DATA_DIR, CLASS_NAMES

VALID_IMAGE_EXT = [".jpg", ".jpeg", ".png"]

def get_image_paths(class_name: str, data_dir: Path = RAW_DATA_DIR) -> list[Path]:

    """
    Get all image paths for a given class name in the specified data directory.

    Returns a list of image pathss
    """

    class_dir = data_dir / class_name

    if not class_dir.exists():
        raise FileNotFoundError(f"No Class directory for '{class_dir}'")
    
    image_paths = [
        path
        for path in class_dir.iterdir()
        if path.is_file() and path.suffix.lower() in VALID_IMAGE_EXT
    ]
    return sorted(image_paths)


def count_images_class(data_dir: Path = RAW_DATA_DIR) -> dict[str, int]:
    """
    Count number of images for each class

    Returns a dictionary with class names and image counts
    """

    return {
        class_name: len(get_image_paths(class_name, data_dir))
        for class_name in CLASS_NAMES
    }

def dataset_summary(data_dir: Path = RAW_DATA_DIR) -> None:
    """
    Print a summary of the dataset
    """
    image_counts = count_images_class(data_dir)

    print("Dataset Summary:")
    print("----------------")

    total_images = 0
    for class_name, count in image_counts.items():
        print(f"{class_name}: {count} images")
        total_images += count
    
    print("----------------")
    print(f"Total images: {total_images}")




        











