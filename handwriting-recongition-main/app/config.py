from typing import List


class Settings:
	"""Application settings.

	Adjust similarity_threshold to tune sensitivity.
	"""

	def __init__(self):
		self.similarity_threshold: float = 0.75
		self.cors_allow_origins: List[str] = ["*"]
		self.enable_cuda: bool = False
