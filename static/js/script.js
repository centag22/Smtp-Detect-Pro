document.addEventListener('DOMContentLoaded', function() {
    // File Drag and Drop
    const fileDropZone = document.getElementById('fileDropZone');
    const fileInput = document.getElementById('fileInput');
    const filePreview = document.getElementById('filePreview');

    if (fileDropZone && fileInput) {
        fileDropZone.addEventListener('dragover', (e) => {
            e.preventDefault();
            fileDropZone.classList.add('dragover');
        });

        fileDropZone.addEventListener('dragleave', () => {
            fileDropZone.classList.remove('dragover');
        });

        fileDropZone.addEventListener('drop', (e) => {
            e.preventDefault();
            fileDropZone.classList.remove('dragover');
            
            const files = e.dataTransfer.files;
            if (files.length > 0) {
                fileInput.files = files;
                updateFilePreview(files[0]);
            }
        });

        fileInput.addEventListener('change', (e) => {
            if (e.target.files.length > 0) {
                updateFilePreview(e.target.files[0]);
            }
        });

        function updateFilePreview(file) {
            if (file) {
                const fileSize = (file.size / 1024 / 1024).toFixed(2);
                filePreview.innerHTML = `
                    <div class="file-info">
                        <i class="fas fa-file-alt"></i>
                        <div>
                            <strong>${file.name}</strong>
                            <span>${fileSize} MB</span>
                        </div>
                    </div>
                `;
                filePreview.classList.add('active');
            }
        }
    }

    // Form submission handling
    const form = document.querySelector('.upload-form');
    if (form) {
        form.addEventListener('submit', function(e) {
            const fileInput = document.getElementById('fileInput');
            if (!fileInput || !fileInput.files.length) {
                e.preventDefault();
                alert('Please select a file first!');
                return;
            }
            
            const submitBtn = this.querySelector('button[type="submit"]');
            if (submitBtn) {
                submitBtn.disabled = true;
                submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Processing...';
            }
        });
    }
});