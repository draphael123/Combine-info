from flask import Flask, render_template, request, send_file, jsonify
import os
from werkzeug.utils import secure_filename
from PIL import Image
from PyPDF2 import PdfMerger
import tempfile
import uuid
from pathlib import Path

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024  # 100MB max file size
app.config['UPLOAD_FOLDER'] = tempfile.gettempdir()
app.config['SECRET_KEY'] = os.urandom(24)

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp', 'pdf', 'tiff', 'webp'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def convert_image_to_pdf(image_path, output_path):
    """Convert an image file to PDF"""
    with Image.open(image_path) as img:
        # Convert RGBA to RGB if necessary
        if img.mode == 'RGBA':
            rgb_img = Image.new('RGB', img.size, (255, 255, 255))
            rgb_img.paste(img, mask=img.split()[3])
            img = rgb_img
        elif img.mode not in ('RGB', 'L'):
            img = img.convert('RGB')
        img.save(output_path, 'PDF', resolution=100.0)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_files():
    try:
        if 'files' not in request.files:
            return jsonify({'error': 'No files provided'}), 400
        
        files = request.files.getlist('files')
        if not files or files[0].filename == '':
            return jsonify({'error': 'No files selected'}), 400
        
        # Create a unique session directory
        session_id = str(uuid.uuid4())
        session_dir = os.path.join(app.config['UPLOAD_FOLDER'], session_id)
        os.makedirs(session_dir, exist_ok=True)
        
        pdf_files = []
        
        for file in files:
            if file and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                filepath = os.path.join(session_dir, filename)
                file.save(filepath)
                
                # Get file extension
                ext = filename.rsplit('.', 1)[1].lower()
                
                if ext == 'pdf':
                    # Already a PDF, add to list
                    pdf_files.append(filepath)
                else:
                    # Convert image to PDF
                    pdf_path = os.path.join(session_dir, f"{filename.rsplit('.', 1)[0]}.pdf")
                    try:
                        convert_image_to_pdf(filepath, pdf_path)
                        pdf_files.append(pdf_path)
                    except Exception as e:
                        return jsonify({'error': f'Error converting {filename}: {str(e)}'}), 500
        
        if not pdf_files:
            return jsonify({'error': 'No valid files to process'}), 400
        
        # Merge all PDFs
        merger = PdfMerger()
        for pdf_path in pdf_files:
            merger.append(pdf_path)
        
        # Save merged PDF
        output_filename = 'merged_document.pdf'
        output_path = os.path.join(session_dir, output_filename)
        merger.write(output_path)
        merger.close()
        
        return jsonify({
            'success': True,
            'filename': output_filename,
            'session_id': session_id
        })
        
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@app.route('/download/<session_id>')
def download_file(session_id):
    try:
        session_dir = os.path.join(app.config['UPLOAD_FOLDER'], session_id)
        output_path = os.path.join(session_dir, 'merged_document.pdf')
        
        if not os.path.exists(output_path):
            return jsonify({'error': 'File not found'}), 404
        
        return send_file(
            output_path,
            as_attachment=True,
            download_name='merged_document.pdf',
            mimetype='application/pdf'
        )
    except Exception as e:
        return jsonify({'error': f'Error downloading file: {str(e)}'}), 500

if __name__ == '__main__':
    # For local development
    app.run(debug=True, host='0.0.0.0', port=5000)

