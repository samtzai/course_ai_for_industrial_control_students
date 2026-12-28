"""NEU dataset for exercise 5 (P4b): fine-tuning a pre-trained ResNet18.

Reuses the download, loading and split of ``src.exercise_04.dataset`` so that
exercise 4 (P4a) and exercise 5 (P4b) use exactly the same images and the same
train / validation / test split. The only differences are the input format
expected by an ImageNet model: images resized to 224x224 (or 128x128 on CPU),
repeated to 3 channels and normalised with the ImageNet mean and std.

Run from the repository root:

    uv run python -m src.exercise_05.dataset
"""

import sys
from pathlib import Path

import torch

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from src.exercise_04.dataset import (  # noqa: E402
    NEU_CLASSES,
    REPO_ROOT,
    NEUDataset,
    get_neu_splits,
    plot_examples,
)

IMG_SIZE = 224  # ResNet18 was pre-trained on 224x224 images; use 128 on a CPU if too slow
IMAGENET_MEAN = torch.tensor([0.485, 0.456, 0.406]).view(3, 1, 1)
IMAGENET_STD = torch.tensor([0.229, 0.224, 0.225]).view(3, 1, 1)


def get_datasets(img_size=IMG_SIZE, train_transform=None):
    """Return (train, val, test) NEUDataset objects prepared for an ImageNet model.

    ``train_transform`` is applied only to the training split (data augmentation).
    """
    images, labels, (train_idx, val_idx, test_idx) = get_neu_splits(img_size=img_size)
    common = {"mean": IMAGENET_MEAN, "std": IMAGENET_STD, "channels": 3}
    train = NEUDataset(images, labels, train_idx, transform=train_transform, **common)
    val = NEUDataset(images, labels, val_idx, **common)
    test = NEUDataset(images, labels, test_idx, **common)
    return train, val, test, (images, labels, train_idx)


if __name__ == "__main__":
    output_folder = REPO_ROOT / "outs" / Path(__file__).parent.name
    output_folder.mkdir(exist_ok=True, parents=True)

    train, val, test, (images, labels, train_idx) = get_datasets()
    print(f"Classes: {NEU_CLASSES}")
    print(f"Images: train={len(train)} val={len(val)} test={len(test)}")
    image, label = train[0]
    print(f"First training item: image {tuple(image.shape)}, label {label} ({NEU_CLASSES[label]})")

    # Same split as exercise 4: compare the indices with the ones printed by src.exercise_04.dataset
    splits = get_neu_splits(img_size=IMG_SIZE)[2]
    sizes = [len(s) for s in splits]
    print("Split sizes (train, val, test):", sizes)

    figure_path = output_folder / "plot_dataset_example.png"
    plot_examples(images, labels, train_idx, figure_path)
    print(f"Dataset figure saved to {figure_path}")
