// DOM Elements
const imageA = document.getElementById('image_a');
const imageB = document.getElementById('image_b');
const previewA = document.getElementById('preview_a');
const previewB = document.getElementById('preview_b');
const previewContainerA = document.getElementById('preview-container-a');
const previewContainerB = document.getElementById('preview-container-b');
const uploadAreaA = document.getElementById('upload-area-a');
const uploadAreaB = document.getElementById('upload-area-b');
const verifyBtn = document.getElementById('verify-btn');
const resultSection = document.getElementById('result-section');
const resultContent = document.getElementById('result-content');
const loadingOverlay = document.getElementById('loading-overlay');

// State
let files = { a: null, b: null };

// Initialize
document.addEventListener('DOMContentLoaded', function() {
    setupEventListeners();
    updateVerifyButton();
});

function setupEventListeners() {
    // File input changes
    imageA.addEventListener('change', (e) => handleFileSelect(e, 'a'));
    imageB.addEventListener('change', (e) => handleFileSelect(e, 'b'));

    // Drag and drop
    setupDragAndDrop(uploadAreaA, 'a');
    setupDragAndDrop(uploadAreaB, 'b');

    // Verify button
    verifyBtn.addEventListener('click', handleVerify);
}

function setupDragAndDrop(element, type) {
    element.addEventListener('dragover', (e) => {
        e.preventDefault();
        element.classList.add('dragover');
    });

    element.addEventListener('dragleave', (e) => {
        e.preventDefault();
        element.classList.remove('dragover');
    });

    element.addEventListener('drop', (e) => {
        e.preventDefault();
        element.classList.remove('dragover');
        
        const file = e.dataTransfer.files[0];
        if (file && file.type.startsWith('image/')) {
            handleFile(file, type);
        }
    });
}

function handleFileSelect(event, type) {
    const file = event.target.files[0];
    if (file) {
        handleFile(file, type);
    }
}

function handleFile(file, type) {
    if (!file.type.startsWith('image/')) {
        showError(`Please select a valid image file for ${type === 'a' ? 'first' : 'second'} image.`);
        return;
    }

    files[type] = file;
    showPreview(file, type);
    updateVerifyButton();
}

function showPreview(file, type) {
    const reader = new FileReader();
    reader.onload = (e) => {
        const preview = type === 'a' ? previewA : previewB;
        const container = type === 'a' ? previewContainerA : previewContainerB;
        
        preview.src = e.target.result;
        container.classList.add('show');
        container.classList.add('fade-in');
    };
    reader.readAsDataURL(file);
}

function removeImage(type) {
    files[type] = null;
    const preview = type === 'a' ? previewA : previewB;
    const container = type === 'a' ? previewContainerA : previewContainerB;
    const input = type === 'a' ? imageA : imageB;
    
    preview.src = '';
    container.classList.remove('show');
    input.value = '';
    updateVerifyButton();
    hideResult();
}

function updateVerifyButton() {
    const hasBothFiles = files.a && files.b;
    verifyBtn.disabled = !hasBothFiles;
    
    if (hasBothFiles) {
        verifyBtn.classList.add('slide-up');
    }
}

function showLoading() {
    loadingOverlay.classList.add('show');
}

function hideLoading() {
    loadingOverlay.classList.remove('show');
}

function showResult(data) {
    resultSection.classList.add('show', 'fade-in');
    
    const matchClass = data.match ? 'result-match' : 'result-no-match';
    const matchIcon = data.match ? 'fas fa-check-circle' : 'fas fa-times-circle';
    const matchText = data.match ? 'MATCH' : 'NO MATCH';
    
    resultContent.innerHTML = `
        <div class="result-item ${matchClass}">
            <span class="result-label">
                <i class="${matchIcon}"></i>
                Verification Result
            </span>
            <span class="result-value">${matchText}</span>
        </div>
        <div class="result-item score-display">
            <span class="result-label">Similarity Score</span>
            <span class="result-value score-number">${data.score.toFixed(4)}</span>
        </div>
        <div class="result-item score-display">
            <span class="result-label">Threshold</span>
            <span class="result-value score-number">${data.threshold.toFixed(2)}</span>
        </div>
        <div class="result-item score-display">
            <span class="result-label">Confidence</span>
            <span class="result-value score-number">${Math.abs(data.score - data.threshold).toFixed(4)}</span>
        </div>
    `;
}

function hideResult() {
    resultSection.classList.remove('show');
}

function showError(message) {
    resultSection.classList.add('show', 'fade-in');
    resultContent.innerHTML = `
        <div class="result-item result-no-match">
            <span class="result-label">
                <i class="fas fa-exclamation-triangle"></i>
                Error
            </span>
            <span class="result-value">${message}</span>
        </div>
    `;
}

async function handleVerify() {
    if (!files.a || !files.b) {
        showError('Please select both images before verifying.');
        return;
    }

    showLoading();
    hideResult();

    try {
        const formData = new FormData();
        formData.append('image_a', files.a);
        formData.append('image_b', files.b);

        const response = await fetch('/api/verify', {
            method: 'POST',
            body: formData
        });

        if (!response.ok) {
            const errorData = await response.json().catch(() => ({ detail: 'Request failed' }));
            throw new Error(errorData.detail || 'Request failed');
        }

        const result = await response.json();
        showResult(result);
        
    } catch (error) {
        console.error('Verification error:', error);
        showError(error.message || 'An error occurred while verifying the images.');
    } finally {
        hideLoading();
    }
}

// Global functions for HTML onclick handlers
window.removeImage = removeImage;

// Utility functions
function formatFileSize(bytes) {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
}

// Add some visual feedback for better UX
function addVisualFeedback() {
    // Add hover effects
    document.querySelectorAll('.upload-area').forEach(area => {
        area.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-2px)';
        });
        
        area.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0)';
        });
    });
}

// Initialize visual feedback
addVisualFeedback();