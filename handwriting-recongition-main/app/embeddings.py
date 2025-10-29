from __future__ import annotations

import io
import numpy as np
import torch
import torch.nn as nn
import torchvision.transforms as T
from PIL import Image, UnidentifiedImageError
from fastapi import UploadFile

from .config import Settings


class EmbeddingService:
	"""Loads a CNN and exposes utilities to compute embeddings and similarity."""

	def __init__(self, settings: Settings):
		self.settings = settings
		self.device = torch.device("cuda" if torch.cuda.is_available() and settings.enable_cuda else "cpu")
		self.model, self.embedding_dim = self._load_model()
		self.model.eval()
		self.model.to(self.device)
		self.transform = self._build_transform()

	def _load_model(self):
		# Use torchvision ResNet-18 pretrained on ImageNet as a general feature extractor
		from torchvision.models import resnet18, ResNet18_Weights

		weights = ResNet18_Weights.DEFAULT
		model = resnet18(weights=weights)
		# Keep all convolutional layers; remove classifier and use global avg pooling output
		model.fc = nn.Identity()
		embedding_dim = 512
		return model, embedding_dim

	def _build_transform(self) -> T.Compose:
		# Convert to grayscale, repeat to 3 channels, normalize with ImageNet stats
		imagenet_mean = [0.485, 0.456, 0.406]
		imagenet_std = [0.229, 0.224, 0.225]
		return T.Compose([
			T.Grayscale(num_output_channels=3),
			T.Resize((224, 224), interpolation=T.InterpolationMode.BILINEAR, antialias=True),
			T.ToTensor(),
			T.Normalize(mean=imagenet_mean, std=imagenet_std),
		])

	def _read_image(self, data: bytes) -> Image.Image:
		try:
			img = Image.open(io.BytesIO(data)).convert("RGB")
			return img
		except UnidentifiedImageError as e:
			raise ValueError("Invalid image file") from e

	@torch.inference_mode()
	def compute_embedding(self, image: Image.Image):
		input_tensor = self.transform(image).unsqueeze(0).to(self.device)
		features: torch.Tensor = self.model(input_tensor)
		embedding = features.squeeze(0).detach().cpu().numpy()
		# L2 normalize for cosine similarity stability
		norm = np.linalg.norm(embedding) + 1e-12
		return embedding / norm

	async def compute_embedding_from_upload(self, upload: UploadFile):
		content = await upload.read()
		if not content:
			raise ValueError(f"Empty file uploaded: {upload.filename}")
		image = self._read_image(content)
		return self.compute_embedding(image)

	def compute_cosine_similarity(self, a, b) -> float:
		# Cosine similarity of L2-normalized vectors equals dot product
		return float(np.dot(a, b))
