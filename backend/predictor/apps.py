import os
import sys

from django.apps import AppConfig


class PredictorConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "predictor"

    def ready(self):
        # Pre-load the Keras model once when running the dev server child process
        # (avoids blocking management commands like check, migrate, or test).
        if "runserver" in sys.argv and os.environ.get("RUN_MAIN") == "true":
            from .model_service import load_model

            load_model()
