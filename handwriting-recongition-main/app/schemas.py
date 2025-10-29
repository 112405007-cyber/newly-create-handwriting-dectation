from pydantic import BaseModel


class VerificationResponse(BaseModel):
	match: bool
	score: float
	threshold: float
