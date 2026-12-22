import io
from unittest.mock import patch

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from PIL import Image

from .model_service import InvalidImageError, ModelNotLoadedError


def _make_test_image_bytes(fmt="PNG", mode="RGB", size=(224, 224)):
    buf = io.BytesIO()
    img = Image.new(mode, size, color=128 if mode == "L" else (128, 128, 128))
    img.save(buf, format=fmt)
    return buf.getvalue()


class PredictorAPITests(TestCase):
    def test_health_endpoint(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["message"], "Alzheimer's API is running!")
        self.assertEqual(data["status"], "ok")
        self.assertIn("model_loaded", data)

    def test_api_health_endpoint(self):
        response = self.client.get("/api/health/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["message"], "Alzheimer's API is running!")

    def test_predict_missing_file_returns_400(self):
        response = self.client.post("/api/predict/", {})
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json()["error"], "No 'file' part in the request.")

    def test_predict_legacy_route_without_trailing_slash(self):
        response = self.client.post("/predict", {})
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json()["error"], "No 'file' part in the request.")

    @patch("predictor.views.predict_image", return_value=("NonDemented", 0.993))
    def test_predict_success(self, mock_predict):
        image_file = SimpleUploadedFile(
            "scan.png",
            _make_test_image_bytes(),
            content_type="image/png",
        )
        response = self.client.post("/api/predict/", {"file": image_file})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json(),
            {"class": "NonDemented", "confidence": 0.993},
        )
        mock_predict.assert_called_once()

    @patch("predictor.views.predict_image", side_effect=ModelNotLoadedError("Model is not loaded."))
    def test_predict_model_not_loaded_returns_500(self, _mock_predict):
        image_file = SimpleUploadedFile(
            "scan.png",
            _make_test_image_bytes(),
            content_type="image/png",
        )
        response = self.client.post("/api/predict/", {"file": image_file})
        self.assertEqual(response.status_code, 500)
        self.assertEqual(response.json()["error"], "Model is not loaded.")

    @patch("predictor.views.predict_image", side_effect=InvalidImageError("bad image"))
    def test_predict_invalid_image_returns_400(self, _mock_predict):
        bad_file = SimpleUploadedFile(
            "not_an_image.png",
            b"not-valid-image-bytes",
            content_type="image/png",
        )
        response = self.client.post("/api/predict/", {"file": bad_file})
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json()["error"], "Failed to process image.")

    def test_cors_header_on_api_response(self):
        response = self.client.get("/api/health/", HTTP_ORIGIN="http://localhost:5173")
        self.assertEqual(response.status_code, 200)
        self.assertIn("Access-Control-Allow-Origin", response.headers)
