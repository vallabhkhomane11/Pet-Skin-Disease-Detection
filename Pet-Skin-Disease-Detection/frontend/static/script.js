// Update the uploadImage function to work with the new UI
function uploadImage() {
    const fileInput = document.getElementById('fileInput');
    const detectButton = document.getElementById('detectButton');
    const predictionResult = document.getElementById('predictionResult');
    const resultStatus = document.getElementById('resultStatus');
    // Get the selected pet type
    const petType = document.getElementById('petType').value;
    
    if (!fileInput.files.length) {
        alert('Please select an image first');
        return;
    }

    let formData = new FormData();
    formData.append("file", fileInput.files[0]);
    // Use the selected pet type instead of defaulting to dog
    formData.append("pet_type", petType);
    
    // Log formData for debugging
    // Show loading state
    detectButton.disabled = true;
    detectButton.textContent = 'Analyzing...';
    predictionResult.innerHTML = `
        <div class="loading-indicator">
            <span class="spinner" aria-hidden="true"></span>
            <div>
                <h3>Analyzing image</h3>
                <p>Please hold on while we inspect fur texture, color, and lesion patterns.</p>
            </div>
        </div>
    `;
    predictionResult.className = 'result-box';
    resultStatus.textContent = 'Analyzing...';
    resultStatus.className = 'status-chip status-chip--processing';

    fetch("/predict", {
        method: "POST",
        body: formData
    })
    .then(response => {
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        return response.json();
    })
    .then(data => {
        // Check if the response has an error property
        if (data.error) {
            predictionResult.innerHTML = `
                <h3>We couldn’t complete the scan</h3>
                <p>${data.error}</p>
            `;
            predictionResult.className = 'result-box error';
            resultStatus.textContent = 'Action needed';
            resultStatus.className = 'status-chip status-chip--error';
        } else {
            // Create recommendations HTML
            const recommendations = data.recommendations;
            let recommendationsHtml = '';
            
            if (recommendations) {
                recommendationsHtml = `
                    <div class="recommendations">
                        <div class="severity-indicator">
                            <strong>Severity Level:</strong>
                            <span class="severity-badge">${recommendations.severity}</span>
                        </div>
                        
                        <div class="recommendation-section">
                            <h4>🏥 Treatment</h4>
                            <ul>
                                ${recommendations.treatment.map(item => `<li>${item}</li>`).join('')}
                            </ul>
                        </div>
                        
                        <div class="recommendation-section">
                            <h4>🏠 Home Care</h4>
                            <ul>
                                ${recommendations.home_care.map(item => `<li>${item}</li>`).join('')}
                            </ul>
                        </div>
                        
                        <div class="recommendation-section">
                            <h4>👨‍⚕️ When to See a Vet</h4>
                            <ul>
                                ${recommendations.vet_visit.map(item => `<li>${item}</li>`).join('')}
                            </ul>
                        </div>
                        
                        <div class="recommendation-section">
                            <h4>🛡️ Prevention</h4>
                            <ul>
                                ${recommendations.prevention.map(item => `<li>${item}</li>`).join('')}
                            </ul>
                        </div>
                    </div>
                `;
            }
            
            predictionResult.innerHTML = `
                <div class="prediction-header">
                    <h3>Disease Detected: ${data.prediction}</h3>
                    <p>Analysis complete for ${data.pet_type || petType}</p>
                </div>
                ${recommendationsHtml}
                <div class="disclaimer">
                    <p><strong>Note:</strong> These recommendations are for informational purposes only. 
                    Always consult with a veterinarian for proper diagnosis and treatment.</p>
                </div>
            `;
            predictionResult.className = 'result-box success';
            resultStatus.textContent = 'Results ready';
            resultStatus.className = 'status-chip status-chip--success';
        }
    })
    .catch(error => {
        console.error("Error:", error);
        predictionResult.innerHTML = `
            <h3>Something went wrong</h3>
            <p>Please try again in a moment or choose a different image.</p>
        `;
        predictionResult.className = 'result-box error';
        resultStatus.textContent = 'Action needed';
        resultStatus.className = 'status-chip status-chip--error';
    })
    .finally(() => {
        // Reset button state
        detectButton.disabled = false;
        detectButton.textContent = 'Run Detection';
    });
}

document.addEventListener('DOMContentLoaded', function() {
    const uploadArea = document.getElementById('uploadArea');
    const fileInput = document.getElementById('fileInput');
    const browseButton = document.getElementById('browseButton');
    const detectButton = document.getElementById('detectButton');
    const imagePreview = document.getElementById('imagePreview');
    const previewContainer = document.getElementById('previewContainer');
    const removeImageButton = document.getElementById('removeImageButton');
    const predictionResult = document.getElementById('predictionResult');
    const resultStatus = document.getElementById('resultStatus');

    // Open file dialog when browse button is clicked
    browseButton.addEventListener('click', (e) => {
        e.preventDefault();
        fileInput.click();
    });

    // Open file dialog when upload area is clicked
    uploadArea.addEventListener('click', (e) => {
        // Prevent click event when clicking on the browse button
        if (e.target !== browseButton) {
            fileInput.click();
        }
    });

    // Handle drag and drop events
    uploadArea.addEventListener('dragover', (e) => {
        e.preventDefault();
        e.stopPropagation();
        uploadArea.classList.add('drag-over');
    });

    uploadArea.addEventListener('dragleave', (e) => {
        e.preventDefault();
        e.stopPropagation();
        uploadArea.classList.remove('drag-over');
    });

    uploadArea.addEventListener('drop', (e) => {
        e.preventDefault();
        e.stopPropagation();
        uploadArea.classList.remove('drag-over');
        
        if (e.dataTransfer.files.length) {
            handleFile(e.dataTransfer.files[0]);
        }
    });

    // Handle file selection
    fileInput.addEventListener('change', (e) => {
        e.preventDefault();
        if (fileInput.files.length) {
            handleFile(fileInput.files[0]);
        }
    });

    // Remove image
    removeImageButton.addEventListener('click', (e) => {
        e.preventDefault();
        fileInput.value = '';
        previewContainer.style.display = 'none';
        uploadArea.style.display = 'block';
        detectButton.disabled = true;
        predictionResult.innerHTML = '';
        predictionResult.className = 'result-box';
        predictionResult.innerHTML = '<p>Upload an image to view insights.</p>';
        resultStatus.textContent = 'Awaiting image';
        resultStatus.className = 'status-chip';
    });

    // Run detection
    detectButton.addEventListener('click', function(e) {
        e.preventDefault();
        uploadImage();
    });

    // Initialize detect button as disabled
    detectButton.disabled = true;

    function handleFile(file) {
        // Check if file is an image
        if (!file.type.match('image.*')) {
            alert('Please select an image file');
            return;
        }

        // Display image preview
        const reader = new FileReader();
        reader.onload = (e) => {
            imagePreview.src = e.target.result;
            previewContainer.style.display = 'flex';
            uploadArea.style.display = 'none';
            detectButton.disabled = false;
            resultStatus.textContent = 'Image ready';
            resultStatus.className = 'status-chip status-chip--ready';
            predictionResult.innerHTML = `
                <h3>Great capture!</h3>
                <p>Click “Run Detection” to analyze this photo with our AI model.</p>
            `;
            predictionResult.className = 'result-box';
        };
        reader.readAsDataURL(file);
    }

    // Make the uploadImage function globally accessible
    window.uploadImage = uploadImage;
});