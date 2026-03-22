import re

with open('pro-journal.html', 'r') as f:
    content = f.read()

# Add image upload handling methods to UI object
target = '            bindChecklist() {'
replacement = '''            handleImageUpload(event) {
                const file = event.target.files[0];
                if (!file) return;

                const reader = new FileReader();
                reader.onload = (e) => {
                    const img = new Image();
                    img.onload = () => {
                        const canvas = document.createElement('canvas');
                        const ctx = canvas.getContext('2d');

                        // Resize logic (max width 800px)
                        const maxWidth = 800;
                        let width = img.width;
                        let height = img.height;

                        if (width > maxWidth) {
                            height = Math.round((height * maxWidth) / width);
                            width = maxWidth;
                        }

                        canvas.width = width;
                        canvas.height = height;
                        ctx.drawImage(img, 0, 0, width, height);

                        // Compress and convert to Base64 (0.6 quality JPEG to keep size small)
                        const base64Str = canvas.toDataURL('image/jpeg', 0.6);

                        document.getElementById('j-media').value = base64Str;
                        document.getElementById('j-media-preview').src = base64Str;
                        document.getElementById('j-media-preview-container').classList.remove('hidden');
                    };
                    img.src = e.target.result;
                };
                reader.readAsDataURL(file);
            },

            clearImageUpload() {
                document.getElementById('j-media').value = '';
                document.getElementById('j-media-preview').src = '';
                document.getElementById('j-media-preview-container').classList.add('hidden');
                document.getElementById('j-image-upload').value = '';
            },

            bindChecklist() {'''

if target in content:
    content = content.replace(target, replacement)
else:
    print("Target not found.")

with open('pro-journal.html', 'w') as f:
    f.write(content)
