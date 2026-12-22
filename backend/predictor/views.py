"""REST API views for Alzheimer's stage classification."""

import logging

from rest_framework import status
from rest_framework.decorators import api_view, parser_classes
from rest_framework.parsers import FormParser, MultiPartParser
from rest_framework.response import Response

from .model_service import (
    InvalidImageError,
    ModelNotLoadedError,
    get_model_status,
    predict_image,
)

logger = logging.getLogger(__name__)


@api_view(["GET"])
def index(request):
    """Health check route confirming the Django API is running."""
    model_status = get_model_status()
    return Response(
        {
            "message": "Alzheimer's API is running!",
            "status": "ok",
            "model_loaded": model_status["model_loaded"],
            "model_file_exists": model_status["model_file_exists"],
        },
        status=status.HTTP_200_OK,
    )


@api_view(["POST"])
@parser_classes([MultiPartParser, FormParser])
def handle_prediction(request):
    """Handles MRI image upload and EfficientNetB0 model prediction."""
    if "file" not in request.FILES:
        return Response(
            {"error": "No 'file' part in the request."},
            status=status.HTTP_400_BAD_REQUEST,
        )

    uploaded_file = request.FILES["file"]
    if not uploaded_file or not uploaded_file.name:
        return Response(
            {"error": "No selected file."},
            status=status.HTTP_400_BAD_REQUEST,
        )

    try:
        image_bytes = uploaded_file.read()
        predicted_class, confidence = predict_image(image_bytes)
        return Response(
            {
                "class": predicted_class,
                "confidence": confidence,
            },
            status=status.HTTP_200_OK,
        )
    except ModelNotLoadedError as exc:
        return Response(
            {"error": str(exc) or "Model is not loaded."},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )
    except InvalidImageError:
        return Response(
            {"error": "Failed to process image."},
            status=status.HTTP_400_BAD_REQUEST,
        )
    except Exception as exc:
        logger.exception("Unexpected error during prediction")
        return Response(
            {"error": f"An error occurred: {str(exc)}"},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )
