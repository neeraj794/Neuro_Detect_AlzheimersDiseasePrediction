"""Thread-safe Keras model loading and MRI image prediction service."""

import io
import logging
import os
import threading

from django.conf import settings
from PIL import Image, UnidentifiedImageError

logger = logging.getLogger(__name__)

# Must match the exact order the model was trained on
CLASS_NAMES = getattr(
    settings,
    "CLASS_NAMES",
    ["MildDemented", "ModerateDemented", "NonDemented", "VeryMildDemented"],
)
IMAGE_SIZE = getattr(settings, "IMAGE_SIZE", (224, 224))
MODEL_PATH = getattr(
    settings,
    "MODEL_PATH",
    os.path.join(settings.BASE_DIR, "alzheimers_efficientnet_model.keras"),
)

_model = None
_model_error = None
_load_lock = threading.Lock()


class ModelNotLoadedError(RuntimeError):
    """Raised when the Keras model cannot be loaded or is unavailable."""


class InvalidImageError(ValueError):
    """Raised when the uploaded bytes cannot be decoded as an image."""


def get_model_status():
    """Return current model availability details."""
    return {
        "model_loaded": _model is not None,
        "model_file": os.path.basename(str(MODEL_PATH)),
        "model_file_exists": os.path.exists(MODEL_PATH),
        "error": _model_error,
    }


def load_model(force_reload=False):
    """Load the Keras model into memory once (thread-safe)."""
    global _model, _model_error

    if _model is not None and not force_reload:
        return _model

    with _load_lock:
        if _model is not None and not force_reload:
            return _model

        model_path_str = str(MODEL_PATH)
        if not os.path.exists(model_path_str):
            _model_error = (
                f"Model file not found at {model_path_str}. "
                "Please place your .keras file in the 'backend' folder."
            )
            logger.error(_model_error)
            _model = None
            return None

        try:
            import tensorflow as tf

            _model = tf.keras.models.load_model(model_path_str, compile=False)
            _model_error = None
            logger.info("Model %s loaded successfully.", os.path.basename(model_path_str))
        except ImportError as exc:
            _model_error = f"TensorFlow is not installed in this Python environment: {exc}"
            logger.error(_model_error)
            _model = None
        except Exception as exc:
            _model_error = f"Error loading model: {exc}"
            logger.exception(_model_error)
            _model = None

        return _model


def predict_image(image_bytes):
    """
    Takes raw image bytes, preprocesses them for EfficientNetB0, and returns
    (predicted_class, confidence).
    """
    model = load_model()
    if model is None:
        raise ModelNotLoadedError(_model_error or "Model is not loaded.")

    try:
        pil_image = Image.open(io.BytesIO(image_bytes))
        pil_image.load()
    except (UnidentifiedImageError, OSError) as exc:
        raise InvalidImageError("Invalid or corrupted image file.") from exc

    import numpy as np
    from tensorflow.keras.applications.efficientnet import preprocess_input

    img = pil_image.resize(IMAGE_SIZE)

    # Convert grayscale ('L'), RGBA, palette, etc. to 3-channel RGB
    if img.mode != "RGB":
        img = img.convert("RGB")

    img_array = np.array(img)
    img_batch = np.expand_dims(img_array, axis=0)
    img_preprocessed = preprocess_input(img_batch)

    predictions = model.predict(img_preprocessed)

    confidence = float(np.max(predictions[0]))
    predicted_index = int(np.argmax(predictions[0]))
    predicted_class = CLASS_NAMES[predicted_index]

    return predicted_class, confidence
