
# import torch
# import numpy as np
# import json

# from pathlib import Path

# from src.utils.metrics import calculate_metrics
# from src.utils.checkpoint import load_checkpoint


# class ModelEvaluation:

#     def __init__(self, model, config, logger):

#         self.model = model
#         self.config = config
#         self.logger = logger

#         self.device = torch.device(
#             "cuda:0" if (
#                 config.device.startswith("cuda")
#                 and torch.cuda.is_available()
#             ) else "cpu"
#         )

#         self.model.to(self.device)

#     def initiate_model_evaluation(
#         self,
#         test_loader,
#         best_model_path
#     ):

#         self.logger.info("Starting model evaluation")

#         # Load best checkpoint
#         load_checkpoint(
#             best_model_path,
#             self.model,
#             self.device
#         )

#         self.model.eval()

#         all_preds = []
#         all_labels = []
#         all_probs = []

#         with torch.no_grad():

#             for inputs, labels in test_loader:

#                 inputs = inputs.to(self.device)

#                 outputs = self.model(inputs)

#                 probabilities = torch.softmax(
#                     outputs,
#                     dim=1
#                 )

#                 predictions = torch.argmax(
#                     outputs,
#                     dim=1
#                 )

#                 all_probs.extend(
#                     probabilities.cpu().numpy()
#                 )

#                 all_preds.extend(
#                     predictions.cpu().numpy()
#                 )

#                 all_labels.extend(
#                     labels.numpy()
#                 )

#         all_preds = np.array(all_preds)
#         all_labels = np.array(all_labels)
#         all_probs = np.array(all_probs)

#         metrics = calculate_metrics(
#             all_labels,
#             all_preds,
#             all_probs,
#             self.config.class_names
#         )

#         # Save evaluation results
#         output_dir = Path(self.config.evaluation_dir)
#         output_dir.mkdir(parents=True, exist_ok=True)

#         with open(
#             output_dir / "test_metrics.json",
#             "w"
#         ) as file:

#             json.dump(
#                 {
#                     key: value
#                     for key, value in metrics.items()
#                     if key != "confusion_matrix"
#                 },
#                 file,
#                 indent=4
#             )

#         self.logger.info(
#             "Test Accuracy: %.4f",
#             metrics["accuracy"]
#         )

#         self.logger.info(
#             "Test Precision: %.4f",
#             metrics["precision"]
#         )

#         self.logger.info(
#             "Test Recall: %.4f",
#             metrics["recall"]
#         )

#         self.logger.info(
#             "Test F1: %.4f",
#             metrics["f1_score"]
#         )

#         self.logger.info(
#             "Test ROC-AUC: %.4f",
#             metrics["roc_auc"]
#         )

#         self.logger.info("Evaluation completed")

#         return metrics
