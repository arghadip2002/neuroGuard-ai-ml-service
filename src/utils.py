
import torch
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import confusion_matrix
from src.logger import logging

PLOT_PATH = Path(r"D:\Projects\neuroGuard-ai ML Service\artifacts\Plotting")

def save_checkpoint(
    model,
    optimizer,
    epoch,
    best_val_loss,
    checkpoint_path
):
    """
    Save model checkpoint containing:
        - Model state dictionary
        - Optimizer state dictionary
        - Current epoch
        - Best validation loss
        - Class-to-index mapping
    """

    checkpoint_path = Path(checkpoint_path)

    # Create directory if it doesn't exist
    checkpoint_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    checkpoint = {
        "epoch": epoch,
        "model_state_dict": model.state_dict(),
        "optimizer_state_dict": optimizer.state_dict(),
        "best_val_loss": best_val_loss
    }

    torch.save(
        checkpoint,
        checkpoint_path
    )


def save_training_curves(history):

    """
    Save training and validation loss and accuracy curves.
    """

    output_dir = Path(PLOT_PATH)
    output_dir.mkdir(parents=True, exist_ok=True)

    epochs = range(1, len(history["train_loss"]) + 1)

    # =====================================
    # LOSS CURVE
    # =====================================

    plt.figure(figsize=(10, 5))

    plt.plot(
        epochs,
        history["train_loss"],
        label="Training Loss",
        marker="o"
    )

    plt.plot(
        epochs,
        history["validation_loss"],
        label="Validation Loss",
        marker="o"
    )

    plt.title("Training and Validation Loss")
    plt.xlabel("Epochs")
    plt.ylabel("Loss")
    plt.legend()
    plt.grid(True)

    plt.tight_layout()

    plt.savefig(
        output_dir / "loss_curve.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    # =====================================
    # ACCURACY CURVE
    # =====================================

    plt.figure(figsize=(10, 5))

    plt.plot(
        epochs,
        history["train_accuracy"],
        label="Training Accuracy",
        marker="o"
    )

    plt.plot(
        epochs,
        history["validation_accuracy"],
        label="Validation Accuracy",
        marker="o"
    )

    plt.title("Training and Validation Accuracy")
    plt.xlabel("Epochs")
    plt.ylabel("Accuracy")
    plt.legend()
    plt.grid(True)

    plt.tight_layout()

    plt.savefig(
        output_dir / "accuracy_curve.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


def save_confusion_matrix(
    y_true,
    y_pred,
    class_names
):

    """
    Generate and save a confusion matrix.
    """

    output_path = Path(PLOT_PATH)

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    cm = confusion_matrix(
        y_true,
        y_pred
    )

    plt.figure(figsize=(9, 7))

    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="Blues",
        xticklabels=class_names,
        yticklabels=class_names
    )

    plt.title("Brain Tumor Classification - Confusion Matrix")
    plt.xlabel("Predicted Label")
    plt.ylabel("Actual Label")

    plt.tight_layout()

    plt.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    return cm


