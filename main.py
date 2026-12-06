
from src.pipelines.training_pipeline import TrainingPipeline
from src.logger import logging
import sys
from src.exception import CustomException


def main():

    try:

        logging.info("Starting ML Service")

        pipeline = TrainingPipeline()

        result = pipeline.run_pipeline()

        print(result)

        # logging.info(
        #     "Training completed successfully"
        # )

        # logging.info(
        #     "Best Model: %s",
        #     result["model_path"]
        # )

        # logging.info(
        #     "Evaluation Metrics: %s",
        #     result["evaluation_metrics"]
        # )

    except Exception as error:

        logging.exception(
            "ML Training Pipeline Failed"
        )

        raise CustomException("ML Training Pipeline Failed", sys) from error


if __name__ == "__main__":

    main()
