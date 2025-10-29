from fastapi import FastAPI, File, UploadFile, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from starlette.staticfiles import StaticFiles
from starlette.responses import RedirectResponse
from starlette.responses import JSONResponse
from PIL import Image
import numpy as np
import io
import hashlib
from typing import List
import logging
import traceback

app = FastAPI(title="Handwriting Verification API", version="1.0.0")
# Configure basic logging
logging.basicConfig(level=logging.INFO, format='[%(asctime)s] %(levelname)s in %(module)s: %(message)s')
logger = logging.getLogger(__name__)

# Global exception handler to ensure JSON errors
@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception):
    logger.error("Unhandled exception while processing %s %s", request.method, request.url.path)
    logger.error("%s: %s\n%s", type(exc).__name__, str(exc), ''.join(traceback.format_exc()))
    return JSONResponse(status_code=500, content={"detail": f"Internal error: {type(exc).__name__}: {str(exc)}"})

# CORS (allow all by default for local dev)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Static files and index
app.mount("/static", StaticFiles(directory="static"), name="static")

class SimpleImageProcessor:
    """Simple image processing for handwriting comparison without PyTorch"""
    
    def __init__(self):
        self.similarity_threshold = 0.75
    
    def process_image(self, image_bytes: bytes) -> dict:
        """Process image and extract basic features"""
        try:
            img = Image.open(io.BytesIO(image_bytes)).convert("L")  # Convert to grayscale
            img = img.resize((224, 224))  # Resize to standard size
            
            # Convert to numpy array
            img_array = np.array(img)
            
            # Extract basic features
            features = {
                'mean_brightness': float(np.mean(img_array)),
                'std_brightness': float(np.std(img_array)),
                'edge_density': self._calculate_edge_density(img_array),
                'texture_variance': float(np.var(img_array)),
                'histogram': self._calculate_histogram(img_array),
                'hash': hashlib.md5(image_bytes).hexdigest()[:16]  # Simple hash
            }
            
            return features
            
        except Exception as e:
            raise ValueError(f"Error processing image: {str(e)}")
    
    def _calculate_edge_density(self, img_array):
        """Calculate edge density using simple gradient"""
        # Simple edge detection using gradient
        grad_x = np.abs(np.diff(img_array, axis=1))
        grad_y = np.abs(np.diff(img_array, axis=0))
        edge_density = float(np.mean(grad_x) + np.mean(grad_y))
        return edge_density
    
    def _calculate_histogram(self, img_array):
        """Calculate normalized histogram"""
        hist, _ = np.histogram(img_array, bins=32, range=(0, 256))
        return (hist / np.sum(hist)).tolist()
    
    def compare_images(self, features_a: dict, features_b: dict) -> float:
        """Compare two image feature sets"""
        # Calculate similarity based on multiple features
        similarities = []
        
        # Brightness similarity
        brightness_sim = 1 - abs(features_a['mean_brightness'] - features_b['mean_brightness']) / 255
        similarities.append(brightness_sim)
        
        # Edge density similarity
        edge_sim = 1 - abs(features_a['edge_density'] - features_b['edge_density']) / max(features_a['edge_density'], features_b['edge_density'], 1)
        similarities.append(edge_sim)
        
        # Texture similarity
        texture_sim = 1 - abs(features_a['texture_variance'] - features_b['texture_variance']) / max(features_a['texture_variance'], features_b['texture_variance'], 1)
        similarities.append(texture_sim)
        
        # Histogram similarity (correlation)
        hist_a = np.array(features_a['histogram'])
        hist_b = np.array(features_b['histogram'])
        hist_sim = np.corrcoef(hist_a, hist_b)[0, 1]
        if np.isnan(hist_sim):
            hist_sim = 0
        similarities.append(max(0, hist_sim))
        
        # Weighted average
        weights = [0.2, 0.3, 0.2, 0.3]  # Edge density and histogram are more important
        final_similarity = sum(s * w for s, w in zip(similarities, weights))
        
        return max(0, min(1, final_similarity))

# Initialize processor
processor = SimpleImageProcessor()

@app.get("/")
async def root_index():
    return RedirectResponse(url="/static/simple.html", status_code=307)

@app.post("/api/verify")
async def verify(
    image_a: UploadFile = File(...),
    image_b: UploadFile = File(...),
):
    """Compare two handwriting images and return similarity and match decision."""
    try:
        # Read image data
        content_a = await image_a.read()
        content_b = await image_b.read()
        
        if not content_a or not content_b:
            raise HTTPException(status_code=400, detail="Empty file uploaded")
        
        # Process images
        features_a = processor.process_image(content_a)
        features_b = processor.process_image(content_b)
        
        # Compare images
        score = float(processor.compare_images(features_a, features_b))
        match = bool(score >= float(processor.similarity_threshold))
        
        return {
            "match": match,
            "score": score,
            "threshold": float(processor.similarity_threshold),
            "features_a": {
                "brightness": features_a['mean_brightness'],
                "edge_density": features_a['edge_density'],
                "hash": features_a['hash']
            },
            "features_b": {
                "brightness": features_b['mean_brightness'],
                "edge_density": features_b['edge_density'],
                "hash": features_b['hash']
            }
        }
        
    except ValueError as ve:
        logger.warning("Validation error in /api/verify: %s", str(ve))
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        logger.error("Error in /api/verify: %s\n%s", str(e), ''.join(traceback.format_exc()))
        raise HTTPException(status_code=500, detail=f"Internal error: {type(e).__name__}: {str(e)}")

@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "message": "Handwriting Verification API is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)