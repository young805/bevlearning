import csv
from pathlib import Path

import torch
import torch.nn as nn
from torch.utils.data import DataLoader, Dataset


torch.manual_seed(42)


class SignalImageDataset(Dataset):
    """Tiny learnable image dataset.

    Label rule:
    - class 0: channel 0 is brighter
    - class 1: channel 1 is brighter
    - class 2: channel 2 is brighter
    """

    def __init__(self, samples_per_class: int = 30, image_size: int = 16):
        images = []
        labels = []
        for class_id in range(3):
            for _ in range(samples_per_class):
                image = torch.rand(3, image_size, image_size) * 0.2
                image[class_id] += 0.8
                images.append(image)
                labels.append(class_id)

        self.images = torch.stack(images)
        self.labels = torch.tensor(labels, dtype=torch.long)

    def __len__(self):
        return len(self.labels)

    def __getitem__(self, idx):
        return self.images[idx], self.labels[idx]


def build_model(image_size: int = 16):
    return nn.Sequential(
        nn.Flatten(),
        nn.Linear(3 * image_size * image_size, 3),
    )


def parameter_norm(model):
    return sum(param.detach().norm().item() for param in model.parameters())


def gradient_norm(model):
    total = 0.0
    for param in model.parameters():
        if param.grad is not None:
            total += param.grad.detach().norm().item()
    return total


def run_experiment(name, batch_size, learning_rate, do_backward=True, do_step=True):
    torch.manual_seed(42)
    dataset = SignalImageDataset()
    loader = DataLoader(dataset, batch_size=batch_size, shuffle=True)
    model = build_model()
    criterion = nn.CrossEntropyLoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=learning_rate)

    losses = []
    first_batch_grad_norm = None
    first_batch_param_before = None
    first_batch_param_after = None

    for epoch in range(3):
        total_loss = 0.0
        for batch_idx, (images, labels) in enumerate(loader):
            outputs = model(images)
            loss = criterion(outputs, labels)

            optimizer.zero_grad()
            if do_backward:
                loss.backward()

            if epoch == 0 and batch_idx == 0:
                first_batch_grad_norm = gradient_norm(model)
                first_batch_param_before = parameter_norm(model)

            if do_step:
                optimizer.step()

            if epoch == 0 and batch_idx == 0:
                first_batch_param_after = parameter_norm(model)

            total_loss += loss.item()

        losses.append(total_loss / len(loader))

    param_change = (
        first_batch_param_after - first_batch_param_before
        if first_batch_param_before is not None and first_batch_param_after is not None
        else 0.0
    )

    return {
        "experiment": name,
        "batch_size": batch_size,
        "learning_rate": learning_rate,
        "do_backward": do_backward,
        "do_step": do_step,
        "num_batches": len(loader),
        "epoch_1_loss": losses[0],
        "epoch_2_loss": losses[1],
        "epoch_3_loss": losses[2],
        "first_batch_grad_norm": first_batch_grad_norm,
        "first_batch_param_change": param_change,
    }


def main():
    experiments = [
        run_experiment("normal_lr_0.01_bs_8", batch_size=8, learning_rate=0.01),
        run_experiment("no_optimizer_step", batch_size=8, learning_rate=0.01, do_step=False),
        run_experiment("lr_0.001", batch_size=8, learning_rate=0.001),
        run_experiment("lr_0.1", batch_size=8, learning_rate=0.1),
        run_experiment("batch_size_4", batch_size=4, learning_rate=0.01),
        run_experiment("batch_size_16", batch_size=16, learning_rate=0.01),
    ]

    output_dir = Path("outputs")
    output_dir.mkdir(exist_ok=True)
    output_path = output_dir / "week04_training_mechanics_results.csv"

    fieldnames = list(experiments[0].keys())
    with output_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(experiments)

    for result in experiments:
        print(
            f"{result['experiment']}: "
            f"loss {result['epoch_1_loss']:.4f} -> "
            f"{result['epoch_2_loss']:.4f} -> "
            f"{result['epoch_3_loss']:.4f}, "
            f"grad_norm={result['first_batch_grad_norm']:.4f}, "
            f"param_change={result['first_batch_param_change']:.6f}, "
            f"batches={result['num_batches']}"
        )

    print(f"Saved results to {output_path}")


if __name__ == "__main__":
    main()
