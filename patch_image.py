import re

with open('pro-journal.html', 'r') as f:
    content = f.read()

# Replace the input type="text" id="j-media" with a container holding both a text input (for URLs) and a file upload button.
# Also add an image preview element.
old_media = '<input type="text" id="j-media" placeholder="Screenshot URL (TradingView Link)"\n                                class="w-full p-3 rounded-xl text-xs">'

new_media = '''<div class="space-y-2">
                                <div class="flex gap-2 relative">
                                    <input type="text" id="j-media" placeholder="Screenshot URL or Base64 Image" class="flex-grow p-3 rounded-xl text-xs">
                                    <label class="bg-indigo-600/20 border border-indigo-500/40 text-indigo-300 px-4 py-3 rounded-xl text-[10px] font-black uppercase tracking-widest hover:bg-indigo-500 hover:text-white transition cursor-pointer flex items-center justify-center whitespace-nowrap">
                                        🖼️ Upload
                                        <input type="file" id="j-image-upload" accept="image/*" class="hidden" onchange="UI.handleImageUpload(event)">
                                    </label>
                                </div>
                                <div id="j-media-preview-container" class="hidden relative mt-2 w-full max-h-32 overflow-hidden rounded-xl border border-white/10 group">
                                    <img id="j-media-preview" src="" alt="Screenshot Preview" class="w-full h-auto object-cover opacity-80 group-hover:opacity-100 transition">
                                    <button type="button" onclick="UI.clearImageUpload()" class="absolute top-2 right-2 bg-rose-600 text-white w-6 h-6 rounded-full flex items-center justify-center text-xs font-black shadow-lg opacity-0 group-hover:opacity-100 transition">✕</button>
                                </div>
                            </div>'''

content = content.replace(old_media, new_media)

with open('pro-journal.html', 'w') as f:
    f.write(content)
