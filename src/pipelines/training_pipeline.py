from src.components.data_ingestion import DataIngestion
from src.components.data_validation import DataValidation
# from src.components.data_transformation import DataTransformation

# from src.models.classification_model import create_detection_model

# from src.components.model_trainer import ModelTrainer
# from src.components.model_evaluation import ModelEvaluation

from src.logger import logging

# from src.utils.plotting import (
#     save_training_curves,
#     save_confusion_matrix
# )


class TrainingPipeline:

    def run_pipeline(self):

        logging.info("Starting Brain Tumor Training Pipeline")

        # STEP 2: Data Ingestion
        ingestion = DataIngestion()
        split_dirs = ingestion.initiate_data_ingestion()

        # STEP 3: Data Validation
        validation = DataValidation()
        result = validation.initiate_data_validation(split_dirs)

        return result













        # # STEP 4: Data Transformation
        # transformation = DataTransformation(
        #     self.config
        # )

        # data_loaders = transformation.initiate_data_transformation(
        #     split_dirs
        # )

        # train_loader = data_loaders["train"]
        # val_loader = data_loaders["validation"]
        # test_loader = data_loaders["test"]

        # # STEP 5: Model Creation
        # logging.info("Creating Classification Model")

        # classification_model = create_detection_model(
        #     num_classes=self.config.num_classes
        # )

        # # STEP 6: Model Training
        # trainer = ModelTrainer(
        #     classification_model,
        #     self.config,
        #     self.logger
        # )

        # training_result = trainer.initiate_model_training(
        #     train_loader,
        #     val_loader
        # )

        # history = training_result["history"]

        # best_model_path = training_result["best_model_path"]

        # # STEP 7: Save Training Curves
        # save_training_curves(
        #     history,
        #     self.config.plots_dir
        # )

        # # STEP 8: Model Evaluation
        # evaluator = ModelEvaluation(
        #     classification_model,
        #     self.config,
        #     self.logger
        # )

        # evaluation_metrics = evaluator.initiate_model_evaluation(
        #     test_loader,
        #     best_model_path
        # )

        # # STEP 9: Confusion Matrix
        # save_confusion_matrix(
        #     evaluation_metrics["confusion_matrix"],
        #     self.config.class_names,
        #     self.config.plots_dir / "confusion_matrix.png"
        # )

        # logging.info(
        #     "Brain Tumor Training Pipeline Completed"
        # )

        # return {
        #     "model_path": best_model_path,
        #     "evaluation_metrics": evaluation_metrics,
        #     "training_history": history
        # }
