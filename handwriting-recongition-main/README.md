# 🖋️ Handwriting Verification System

A professional AI-powered handwriting verification system that compares two handwriting images and determines if they're from the same person using deep learning and computer vision.

## ✨ Features

- **Modern Web Interface**: Beautiful, responsive UI with drag-and-drop functionality
- **AI-Powered Analysis**: Uses ResNet-18 deep learning model for feature extraction
- **Real-time Verification**: Fast API backend with instant results
- **Professional Design**: Clean, modern interface with smooth animations
- **Cross-Platform**: Works on Windows, macOS, and Linux
- **Easy Setup**: One-click startup scripts included

## 🚀 Quick Start

### Option 1: Automatic Setup (Recommended)
**Windows:**
```bash
start_server.bat
```

**Linux/macOS:**
```bash
chmod +x start_server.sh
./start_server.sh
```

### Option 2: Manual Setup
```bash
# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Start the server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 🌐 Access the Application
Open your browser and go to: **http://localhost:8000**

## 🎯 How to Use

1. **Upload Images**: Drag and drop or click to select two handwriting images
2. **Verify**: Click the "Verify Handwriting" button
3. **View Results**: See detailed analysis including similarity score and match decision

## 🔧 Technical Details

### Backend
- **FastAPI**: Modern, fast web framework for building APIs
- **PyTorch**: Deep learning framework for AI model
- **ResNet-18**: Pre-trained CNN for feature extraction
- **Cosine Similarity**: Algorithm for comparing handwriting features

### Frontend
- **Modern CSS**: Gradient backgrounds, animations, and responsive design
- **JavaScript**: Drag-and-drop, file preview, and API integration
- **Font Awesome**: Professional icons
- **Google Fonts**: Inter font family for clean typography

### API Endpoints
- `POST /api/verify`
  - **Input**: Two image files (`image_a`, `image_b`)
  - **Output**: `{ match: bool, score: float, threshold: float }`

## ⚙️ Configuration

Edit `app/config.py` to adjust:
- **Similarity Threshold**: Default is 0.75 (higher = more strict)
- **CORS Settings**: For cross-origin requests
- **CUDA Support**: Enable GPU acceleration

## 📁 Project Structure

```
handwriting-recognition/
├── app/
│   ├── main.py          # FastAPI application
│   ├── embeddings.py    # AI model and similarity logic
│   ├── config.py        # Configuration settings
│   └── schemas.py       # API response models
├── static/
│   ├── index.html       # Modern web interface
│   ├── style.css        # Professional styling
│   └── app.js          # Interactive functionality
├── requirements.txt     # Python dependencies
├── start_server.bat    # Windows startup script
├── start_server.sh     # Linux/macOS startup script
└── README.md           # This file
```

## 🎨 UI Features

- **Drag & Drop**: Intuitive file upload with visual feedback
- **Image Preview**: Instant preview of uploaded images
- **Loading Animation**: Professional loading spinner during analysis
- **Result Display**: Clear, color-coded results with detailed metrics
- **Responsive Design**: Works perfectly on desktop, tablet, and mobile
- **Error Handling**: User-friendly error messages and validation

## 🔬 How It Works

1. **Image Processing**: Converts images to grayscale and resizes to 224x224
2. **Feature Extraction**: Uses ResNet-18 to extract deep features
3. **Normalization**: L2 normalization for stable cosine similarity
4. **Comparison**: Computes cosine similarity between feature vectors
5. **Decision**: Compares similarity score against threshold

## 🛠️ Development

### Prerequisites
- Python 3.9+
- pip package manager

### Dependencies
- FastAPI 0.115.0+
- PyTorch 2.6.0+
- TorchVision 0.19.0+
- Pillow 10.4.0+
- NumPy 1.26.4+

## 📝 Notes

- The system uses ResNet-18 pre-trained on ImageNet as a general feature extractor
- For production use, consider training on handwriting-specific datasets
- Threshold can be fine-tuned based on your specific use case
- GPU acceleration is available if CUDA is installed

## 🤝 Contributing

Feel free to submit issues, feature requests, or pull requests to improve this project!

## 📄 License

This project is open source and available under the MIT License.
