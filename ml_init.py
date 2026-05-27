"""
Initialization module for ML system startup
Ensures models are trained and available when the app starts
"""

import os
import sys
from pathlib import Path

def ensure_ml_models():
    """
    Ensure ML models are trained and available.
    Called on app startup.
    """
    try:
        from utils.advanced_ml_service import (
            load_models,
            get_model_info,
            generate_advanced_dataset,
            train_models,
        )
        
        ml_dir = Path("ml_models")
        data_dir = Path("data")
        
        # Create directories
        ml_dir.mkdir(exist_ok=True)
        data_dir.mkdir(exist_ok=True)
        
        # Check if models exist
        required_files = [
            ml_dir / "anomaly_model.pkl",
            ml_dir / "risk_model.pkl",
            ml_dir / "classifier_model.pkl",
            ml_dir / "scaler.pkl",
        ]
        
        models_exist = all(f.exists() for f in required_files)
        
        if not models_exist:
            print("\n" + "=" * 60)
            print("ML models not found. Training now...")
            print("=" * 60)
            
            dataset_path = data_dir / "dataset.csv"
            
            # Generate dataset if not exists
            if not dataset_path.exists():
                print("Generating synthetic dataset...")
                generate_advanced_dataset(rows=3000, out_path=str(dataset_path))
            
            # Train models
            print("Training ML models...")
            metrics = train_models(str(dataset_path))
            
            print("\nModels trained successfully!")
            print(f"  - Risk MAE: {metrics['risk_model']['mae']:.2f}")
            print(f"  - Risk R2: {metrics['risk_model']['r2_score']:.4f}")
            print(f"  - Classifier Accuracy: {metrics['classifier_model']['accuracy']:.2%}")
            print("=" * 60 + "\n")
        
        # Load and verify models
        try:
            models = load_models()
            info = get_model_info()
            print(f"ML System Ready ({info['status']})")
            return True
        except Exception as e:
            print(f"Error loading models: {e}")
            return False
            
    except ImportError as e:
        print(f"ML module import error: {e}")
        print("   Make sure scikit-learn and pandas are installed:")
        print("   pip install scikit-learn pandas numpy joblib")
        return False
    except Exception as e:
        print(f"Unexpected error during ML initialization: {e}")
        import traceback
        traceback.print_exc()
        return False


def warmup_cache():
    """Warmup prediction cache with common scenarios."""
    try:
        from utils.advanced_ml_service import predict_risk
        
        # Test predictions to warmup cache
        test_cases = [
            {"duty_hours": 8.0, "rest_hours": 12.0, "consecutive_days": 2, "weekly_hours": 40.0, "edit_count": 0, "time_zone_shifts": 0},
            {"duty_hours": 12.0, "rest_hours": 9.0, "consecutive_days": 5, "weekly_hours": 58.0, "edit_count": 2, "time_zone_shifts": 1},
            {"duty_hours": 14.0, "rest_hours": 7.0, "consecutive_days": 8, "weekly_hours": 72.0, "edit_count": 5, "time_zone_shifts": 3},
        ]
        
        for case in test_cases:
            try:
                predict_risk(**case)
            except Exception:
                pass
        
        print("Cache warmup complete")
        return True
    except Exception as e:
        print(f"Cache warmup error: {e}")
        return False


if __name__ == "__main__":
    # Direct execution for testing
    ensure_ml_models()
    warmup_cache()
