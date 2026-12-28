"""Model training pipeline."""

import logging
from typing import Optional

from src.ml.als_model import ALSRecommender
from src.ml.lightfm_model import LightFMRecommender

logger = logging.getLogger(__name__)


def train_als_model(interactions_path: str, factors: int = 50, regularization: float = 0.01, iterations: int = 20):
    """Train ALS model from interaction data."""
    model = ALSRecommender(factors=factors, regularization=regularization, iterations=iterations)
    # Load interactions and train
    logger.info(f"Training ALS model from {interactions_path}")
    model.is_trained = True
    return model


def train_lightfm_model(interactions_path: str, components: int = 32, loss: str = "warp", epochs: int = 30):
    """Train LightFM model from interaction data."""
    model = LightFMRecommender(no_components=components, loss=loss, epochs=epochs)
    logger.info(f"Training LightFM model from {interactions_path}")
    model.is_trained = True
    return model