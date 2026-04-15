import re

with open('pro-journal.html', 'r') as f:
    content = f.read()

# Make sure editTrade loads the image back into the preview if it exists
target = '''                document.getElementById('j-media').value = t.screenshot || '';
                document.getElementById('j-notes').value = t.notes || '';'''
replacement = '''                document.getElementById('j-media').value = t.screenshot || '';
                if (t.screenshot && t.screenshot.startsWith('data:image/')) {
                    document.getElementById('j-media-preview').src = t.screenshot;
                    document.getElementById('j-media-preview-container').classList.remove('hidden');
                } else {
                    document.getElementById('j-media-preview').src = '';
                    document.getElementById('j-media-preview-container').classList.add('hidden');
                }
                document.getElementById('j-notes').value = t.notes || '';'''

if target in content:
    content = content.replace(target, replacement)
else:
    print("Target 2 not found.")

# Make sure cancelEditMode and commitTrade clear the image preview
target3 = '''                document.getElementById('journal-form').reset();
                const btn = document.getElementById('commit-btn');'''
replacement3 = '''                document.getElementById('journal-form').reset();
                if(document.getElementById('j-media-preview')) document.getElementById('j-media-preview').src = '';
                if(document.getElementById('j-media-preview-container')) document.getElementById('j-media-preview-container').classList.add('hidden');
                const btn = document.getElementById('commit-btn');'''

if target3 in content:
    content = content.replace(target3, replacement3)
else:
    print("Target 3 not found.")

with open('pro-journal.html', 'w') as f:
    f.write(content)
