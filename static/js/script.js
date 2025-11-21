// Mobile Navigation
const hamburger = document.querySelector('.hamburger');
const navLinks = document.querySelector('.nav-links');

hamburger.addEventListener('click', () => {
    navLinks.classList.toggle('active');
    hamburger.classList.toggle('active');
});

// Close mobile menu when clicking on a link
document.querySelectorAll('.nav-links a').forEach(link => {
    link.addEventListener('click', () => {
        navLinks.classList.remove('active');
        hamburger.classList.remove('active');
    });
});

// Webcam functionality
if (document.getElementById('webcam')) {
    const video = document.getElementById('webcam');
    const captureBtn = document.getElementById('capture-btn');
    const resultDiv = document.getElementById('result');
    const canvas = document.createElement('canvas');
    const ctx = canvas.getContext('2d');
    
    // Set canvas dimensions to match video
    canvas.width = video.width;
    canvas.height = video.height;
    
    // Access webcam
    if (navigator.mediaDevices && navigator.mediaDevices.getUserMedia) {
        navigator.mediaDevices.getUserMedia({ video: true })
            .then(stream => {
                video.srcObject = stream;
                video.play();
            })
            .catch(error => {
                console.error("Webcam access error:", error);
                alert("Could not access the webcam. Please ensure you've granted permission.");
            });
    }
    
    // Capture image
    captureBtn.addEventListener('click', () => {
        // Check if video is actually playing and has content
        if (!video.srcObject || video.readyState !== video.HAVE_ENOUGH_DATA) {
            alert('Please wait for the webcam to initialize before capturing.');
            return;
        }
        
        // Check if video is actually showing a stream
        if (video.videoWidth === 0 || video.videoHeight === 0) {
            alert('Webcam is not ready. Please ensure your camera is working and permissions are granted.');
            return;
        }
        
        // Draw current video frame to canvas
        ctx.drawImage(video, 0, 0, canvas.width, canvas.height);
        
        // Convert canvas to blob and send to server
        canvas.toBlob((blob) => {
            if (!blob) {
                alert('Failed to capture image. Please try again.');
                return;
            }
            
            // Show loading state
            resultDiv.innerHTML = '<div class="result-box"><p>Processing image...</p></div>';
            captureBtn.disabled = true;
            captureBtn.textContent = 'Processing...';
            
            // Create form data to send to server
            const formData = new FormData();
            formData.append('file', blob, 'captured_image.png');
            
            // Send to server for processing
            fetch('/process_webcam', {
                method: 'POST',
                body: formData
            })
            .then(response => response.json())
            .then(data => {
                captureBtn.disabled = false;
                captureBtn.textContent = 'Capture Image';
                
                if (data.error) {
                    resultDiv.innerHTML = `<div class="result-box"><p style="color: red;">Error: ${data.error}</p></div>`;
                    return;
                }
                
                // Display captured image
                const resultImg = document.createElement('img');
                resultImg.src = URL.createObjectURL(blob);
                resultImg.classList.add('result-image');
                
                // Display result
                const resultBox = document.createElement('div');
                resultBox.classList.add('result-box');
                
                resultBox.innerHTML = `
                    <h2>Analysis Result</h2>
                    <p>Condition: <strong>${data.result}</strong></p>
                    <p>Confidence: <strong>${data.confidence}%</strong></p>
                    <div class="confidence-meter">
                        <div class="confidence-level" style="width: ${data.confidence}%"></div>
                    </div>
                    <p>${getRecommendation(data.result)}</p>
                    <a href="${data.result_url || '/find_dermatologist'}" class="btn btn-primary">Find a Dermatologist</a>
                `;
                
                resultDiv.innerHTML = '';
                resultDiv.appendChild(resultImg);
                resultDiv.appendChild(resultBox);
            })
            .catch(error => {
                captureBtn.disabled = false;
                captureBtn.textContent = 'Capture Image';
                resultDiv.innerHTML = `<div class="result-box"><p style="color: red;">Error processing image: ${error.message}</p></div>`;
                console.error('Error:', error);
            });
        }, 'image/png');
    });
    
    function getRecommendation(result) {
        const recommendations = {
            'Melanoma': 'This requires immediate medical attention. Please consult a dermatologist as soon as possible.',
            'Basal cell carcinoma': 'This requires medical evaluation. Please consult a dermatologist.',
            'Squamous cell carcinoma': 'This requires medical evaluation. Please consult a dermatologist.',
            'Actinic keratosis': 'This may require treatment. Please consult a dermatologist.',
            'Melanocytic nevus': 'This appears to be a benign mole, but we recommend consulting with a dermatologist for confirmation.',
            'Benign keratosis': 'This appears benign, but we recommend consulting with a dermatologist for confirmation.',
            'Dermatofibroma': 'This appears benign, but we recommend consulting with a dermatologist for confirmation.',
            'Vascular lesion': 'This appears benign, but we recommend consulting with a dermatologist for confirmation.'
        };
        return recommendations[result] || 'Please consult with a dermatologist for proper diagnosis.';
    }
}

// Form submission
const contactForm = document.getElementById('contact-form');
if (contactForm) {
    contactForm.addEventListener('submit', (e) => {
        e.preventDefault();
        
        // Get form values
        const name = document.getElementById('name').value;
        const email = document.getElementById('email').value;
        const message = document.getElementById('message').value;
        
        // Here you would typically send the data to your server
        // For now, we'll just show a confirmation
        alert(`Thank you, ${name}! Your message has been sent. We'll get back to you soon.`);
        contactForm.reset();
    });
    document.addEventListener("DOMContentLoaded", function () {
        const form = document.querySelector(".appointment-form");
    
        if (form) {
            form.addEventListener("submit", function (e) {
                e.preventDefault();
    
                const formData = new FormData(form);
    
                fetch("/submit_appointment", {
                    method: "POST",
                    body: formData
                })
                .then(response => {
                    if (response.ok) {
                        return response.text();
                    } else {
                        throw new Error("Appointment submission failed.");
                    }
                })
                .then(data => {
                    alert("Appointment booked successfully!");
                    form.reset();
                })
                .catch(error => {
                    console.error("Error:", error);
                    alert("Something went wrong. Please try again.");
                });
            });
        }
    });
    
}