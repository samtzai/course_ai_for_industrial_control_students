"""NEU Surface Defect Database loader for exercise 4 (P4a) and exercise 5 (P4b).

Downloads the NEU dataset into ``data/neu/`` at the repository root (the same
sources as the notebooks n12-n15), loads the grayscale images and builds a
reproducible, stratified train / validation / test split. Exercise 5 imports
this module so that both exercises use exactly the same images and split.

Run from the repository root:

    uv run python -m src.exercise_04.dataset
"""

import os
import zipfile
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import torch
from PIL import Image
from torch.utils.data import Dataset

REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = REPO_ROOT / "data" / "neu"

NEU_CLASSES = ["crazing", "inclusion", "patches", "pitted_surface", "rolled-in_scale", "scratches"]
NEU_KAGGLE_HANDLE = "kaustubhdikshit/neu-surface-defect-database"
NEU_GDRIVE_ID = "1qrdZlaDi272eA79b0uCwwqPrm2Q_WI3k"  # NEU-DET.zip, official link of the authors

IMG_SIZE = 128  # NEU images are 200x200; 128 keeps training fast on CPU
SPLIT_SEED = 42
SPLIT_FRACTIONS = (0.6, 0.2, 0.2)  # train, validation, test
BLOCK_SIZE = 10


def list_neu_images(root):
    """All NEU images below ``root``. Class and index come from the file name <class>_<index>.jpg"""
    files = {}
    for p in Path(root).rglob("*.jpg"):
        cls, _, idx = p.stem.rpartition("_")
        if cls in NEU_CLASSES and idx.isdigit():
            files.setdefault(p.name, p)  # de-duplicate by file name
    return sorted(files.values())


def download_neu(data_dir=DATA_DIR):
    """Return a folder containing the NEU images, downloading them if needed.

    Sources tried in order (no Kaggle login needed for the first two):
      1) kagglehub: public Kaggle mirror of NEU-DET
      2) official Google Drive link of NEU-DET published by the dataset authors (via gdown)
      3) manual: download NEU-DET (or NEU-CLS) and unzip it anywhere inside ``data_dir``
    """
    data_dir = Path(data_dir)
    data_dir.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("KAGGLEHUB_CACHE", str((data_dir / "kagglehub").resolve()))
    if len(list_neu_images(data_dir)) >= 1800:
        return data_dir
    errors = []
    try:
        import kagglehub

        path = kagglehub.dataset_download(NEU_KAGGLE_HANDLE)
        if len(list_neu_images(path)) >= 1800:
            return Path(path)
        errors.append(f"kagglehub: fewer than 1800 NEU images found in {path}")
    except Exception as e:  # noqa: BLE001
        errors.append(f"kagglehub: {e}")
    try:
        import gdown

        zip_path = data_dir / "NEU-DET.zip"
        if not zip_path.exists():
            gdown.download(id=NEU_GDRIVE_ID, output=str(zip_path), quiet=True)
        with zipfile.ZipFile(zip_path) as zf:
            zf.extractall(data_dir)
        if len(list_neu_images(data_dir)) >= 1800:
            return data_dir
        errors.append("Google Drive: fewer than 1800 NEU images found after extraction")
    except Exception as e:  # noqa: BLE001
        errors.append(f"Google Drive: {e}")
    raise RuntimeError(
        "Could not download NEU automatically.\n" + "\n".join(errors)
        + "\nManual option: download NEU-DET from https://www.kaggle.com/datasets/"
        + NEU_KAGGLE_HANDLE
        + " or from http://faculty.neu.edu.cn/songkc/en/zdylm/263270/list/index.htm"
        + f" and unzip it inside {data_dir}"
    )


def load_neu(root, img_size=IMG_SIZE):
    """Load all NEU images as grayscale uint8 arrays (N, H, W), with labels and image numbers."""
    paths = list_neu_images(root)
    images = np.stack(
        [
            np.array(Image.open(p).convert("L").resize((img_size, img_size), Image.BILINEAR))
            for p in paths
        ]
    )
    labels = np.array([NEU_CLASSES.index(p.stem.rpartition("_")[0]) for p in paths])
    numbers = np.array([int(p.stem.rpartition("_")[2]) for p in paths])  # number inside its class
    return images, labels, numbers


def blocked_split(
    labels, numbers, block_size=BLOCK_SIZE, fractions=SPLIT_FRACTIONS, seed=SPLIT_SEED
):
    """Stratified split by blocks of consecutive image numbers.

    NEU images are crops of the same steel strips and neighbouring numbers can be very similar,
    so each block of ``block_size`` consecutive images stays in ONE split (avoids optimistic
    test results). The split depends only on labels, numbers and seed, not on the image size.
    """
    rng = np.random.default_rng(seed)
    parts = {"train": [], "val": [], "test": []}
    for c in np.unique(labels):
        members = np.where(labels == c)[0]
        blocks = (numbers[members] - 1) // block_size
        order = rng.permutation(np.unique(blocks))
        n_train = int(round(fractions[0] * len(order)))
        n_val = int(round(fractions[1] * len(order)))
        assignment = [
            ("train", order[:n_train]),
            ("val", order[n_train : n_train + n_val]),
            ("test", order[n_train + n_val :]),
        ]
        for name, selected in assignment:
            parts[name].extend(members[np.isin(blocks, selected)])
    return tuple(np.array(sorted(parts[k])) for k in ("train", "val", "test"))


def get_neu_splits(img_size=IMG_SIZE, seed=SPLIT_SEED):
    """Download NEU if needed and return (images, labels, (train_idx, val_idx, test_idx))."""
    images, labels, numbers = load_neu(download_neu(), img_size)
    return images, labels, blocked_split(labels, numbers, seed=seed)


class NEUDataset(Dataset):
    """Subset of NEU images.

    Returns ``(image, label)`` where ``image`` is a float tensor of shape
    ``(channels, H, W)`` normalised with the training mean and std, and ``label`` is an int.
    With ``channels=3`` the gray channel is repeated three times (needed by ImageNet models).
    ``transform`` is applied to the image in [0, 1] before normalisation (data augmentation);
    use it only for the training split.
    """

    classes = NEU_CLASSES

    def __init__(self, images, labels, indices, mean, std, transform=None, channels=1):
        self.images = images
        self.labels = labels
        self.indices = np.asarray(indices)
        self.mean = mean
        self.std = std
        self.transform = transform
        self.channels = channels

    def __len__(self):
        return len(self.indices)

    def __getitem__(self, k):
        i = self.indices[k]
        image = torch.from_numpy(self.images[i]).unsqueeze(0).float() / 255.0  # (1, H, W)
        if self.transform is not None:
            image = self.transform(image)
        if self.channels == 3:
            image = image.repeat(3, 1, 1)
        image = (image - self.mean) / self.std
        return image, int(self.labels[i])


def training_statistics(images, train_idx):
    """Mean and std of the training images in [0, 1]."""
    train = images[train_idx].astype(np.float32) / 255.0
    return float(train.mean()), float(train.std())


def plot_examples(images, labels, indices, filepath, per_class=3):
    """Save a grid with ``per_class`` examples of each defect type."""
    indices = np.asarray(indices)
    fig, axes = plt.subplots(
        per_class, len(NEU_CLASSES), figsize=(2 * len(NEU_CLASSES), 2.2 * per_class)
    )
    for c, name in enumerate(NEU_CLASSES):
        members = indices[labels[indices] == c]
        for r in range(per_class):
            ax = axes[r, c]
            ax.imshow(images[members[r]], cmap="gray")
            ax.set_xticks([])
            ax.set_yticks([])
            if r == 0:
                ax.set_title(name, fontsize=9)
    fig.suptitle("NEU Surface Defect Database: examples per class")
    fig.tight_layout()
    fig.savefig(filepath, dpi=120)
    plt.close(fig)


if __name__ == "__main__":
    output_folder = REPO_ROOT / "outs" / Path(__file__).parent.name
    output_folder.mkdir(exist_ok=True, parents=True)

    images, labels, (train_idx, val_idx, test_idx) = get_neu_splits()
    print(f"All images: {images.shape} | classes: {NEU_CLASSES}")
    for name, ids in [("train", train_idx), ("val", val_idx), ("test", test_idx)]:
        counts = np.bincount(labels[ids], minlength=6).tolist()
        print(f"{name:>5}: {len(ids):4d} images | per class: {counts}")

    mean, std = training_statistics(images, train_idx)
    print(f"Training mean: {mean:.4f} | std: {std:.4f}")
    dataset_train = NEUDataset(images, labels, train_idx, mean, std)
    image, label = dataset_train[0]
    print(f"First training item: image {tuple(image.shape)}, label {label} ({NEU_CLASSES[label]})")

    figure_path = output_folder / "plot_dataset_example.png"
    plot_examples(images, labels, train_idx, figure_path)
    print(f"Dataset figure saved to {figure_path}")
