
from src.pipelines.training_pipeline import TrainingPipeline
from src.logger import logging
import sys
from src.exception import CustomException


def main():

    try:

        logging.info("Starting ML Service")

        pipeline = TrainingPipeline()
        pipeline.run_pipeline()

    except Exception as error:

        logging.error(
            "ML Training Pipeline Failed"
        )

        raise CustomException("ML Training Pipeline Failed", sys) from error


if __name__ == "__main__":

    main()
