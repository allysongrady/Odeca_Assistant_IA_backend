"""
Flood Risk Model - ML prediction wrapper
"""
from pathlib import Path
from typing import Optional
import joblib
import numpy as np
from django.conf import settings


class FloodRiskModel:
    """
    ML model (or heuristic) for flood risk prediction.
    
    - If a trained scikit-learn model exists (joblib), it is loaded and used.
    - Otherwise, a simple heuristic function is used.
    """
    
    def __init__(self, model_path: Optional[Path] = None):
        if model_path is None:
            model_path = settings.FLOOD_MODEL_PATH
        
        self.model_path = Path(model_path)
        self.model = None
        
        if self.model_path.exists():
            try:
                self.model = joblib.load(self.model_path)
            except Exception as e:
                print(f"Warning: Could not load ML model from {self.model_path}: {e}")
                self.model = None
    
    @staticmethod
    def _features_from_zone_data(zone_data) -> list:
        """
        Extract features from ZoneData model instance.
        Order must match training data.
        """
        return [
            float(zone_data.pluie_mm_24h),
            float(zone_data.niveau_riviere_m),
            float(zone_data.pente_moyenne),
            float(zone_data.population),
            float(zone_data.infrastructures_critiques),
            float(zone_data.incidents_historiques),
        ]
    
    def _predict_with_sklearn(self, zone_data) -> Optional[float]:
        """Use scikit-learn model if available"""
        if self.model is None:
            return None
        
        try:
            features = self._features_from_zone_data(zone_data)
            
            # Assume binary classification model with predict_proba
            if hasattr(self.model, 'predict_proba'):
                proba = self.model.predict_proba([features])[0][1]
            else:
                # Regression model
                proba = self.model.predict([features])[0]
            
            return float(np.clip(proba, 0.0, 1.0))
        except Exception as e:
            print(f"Warning: ML prediction failed: {e}")
            return None
    
    @staticmethod
    def _heuristic_score(zone_data) -> float:
        """
        Simple heuristic fallback based on weighted features.
        Returns score between 0 and 1.
        """
        score = 0.0
        score += min(zone_data.pluie_mm_24h / 100.0, 1.0) * 0.4
        score += min(zone_data.niveau_riviere_m / 5.0, 1.0) * 0.3
        score += min(zone_data.incidents_historiques / 10.0, 1.0) * 0.2
        score += min(zone_data.population / 100_000.0, 1.0) * 0.1
        
        return float(np.clip(score, 0.0, 1.0))
    
    def predict_score(self, zone_data) -> float:
        """
        Main entry point: returns risk score [0, 1]
        Tries ML model first, falls back to heuristic
        """
        ml_score = self._predict_with_sklearn(zone_data)
        if ml_score is not None:
            return ml_score
        
        return self._heuristic_score(zone_data)
