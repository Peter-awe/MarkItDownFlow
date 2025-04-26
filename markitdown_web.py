from flask import Flask, request, send_file
from markitdown import MarkItDown
import os
import tempfile

app = Flask(__name__, static_url_path='', static_folder='static')
converter = MarkItDown()

@app.route('/')
def index():
    return '''
    <!doctype html>
    <html>
    <head>
        <title>MarkItDown Web Converter</title>
        <style>
            body { font-family: Arial; max-width: 800px; margin: 0 auto; padding: 20px; }
            .dropzone { 
                border: 2px dashed #ccc; padding: 20px; text-align: center;
                margin: 20px 0; cursor: pointer;
            }
        </style>
    </head>
    <body>
        <h1>MarkItDown 文件转换器</h1>
        <div id="dropzone" class="dropzone">
            <p>拖放文件到此处或点击选择文件</p>
            <input type="file" id="fileInput" style="display:none">
        </div>
        <script>
            document.getElementById('dropzone').addEventListener('click', () => {
                document.getElementById('fileInput').click();
            });
            
            document.getElementById('fileInput').addEventListener('change', (e) => {
                uploadFile(e.target.files[0]);
            });
            
            function uploadFile(file) {
                const formData = new FormData();
                formData.append('file', file);
                
                fetch('/convert', {
                    method: 'POST',
                    body: formData
                })
                .then(response => response.blob())
                .then(blob => {
                    const url = window.URL.createObjectURL(blob);
                    const a = document.createElement('a');
                    a.href = url;
                    a.download = file.name + '.md';
                    document.body.appendChild(a);
                    a.click();
                    window.URL.revokeObjectURL(url);
                });
            }
        </script>
    </body>
    </html>
    '''

@app.route('/convert', methods=['POST'])
def convert():
    if 'file' not in request.files:
        return 'No file uploaded', 400
        
    file = request.files['file']
    if file.filename == '':
        return 'No selected file', 400
        
    temp_dir = tempfile.mkdtemp()
    input_path = os.path.join(temp_dir, file.filename)
    output_path = os.path.join(temp_dir, 'output.md')
    
    file.save(input_path)
    result = converter.convert(input_path)
    
    with open(output_path, 'w') as f:
        f.write(result.text_content)
    
    return send_file(output_path, as_attachment=True, download_name=file.filename+'.md')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, debug=True)
