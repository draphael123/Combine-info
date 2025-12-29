# PDF Merger Tool

A web-based tool that allows you to combine screenshots, images, and PDF files into one master PDF document.

## Features

- 📸 Upload multiple images (PNG, JPG, JPEG, GIF, BMP, TIFF, WEBP)
- 📄 Upload existing PDF files
- 🔀 Merge all files into a single PDF
- 🎨 Modern, user-friendly interface with drag-and-drop support
- 💾 Download the merged PDF instantly
- 🔒 Files are processed temporarily and not stored permanently

## Installation

1. Make sure you have Python 3.7 or higher installed

2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

1. Start the Flask server:
```bash
python app.py
```

2. Open your web browser and navigate to:
```
http://localhost:5000
```

3. The application will be accessible on your local network at:
```
http://0.0.0.0:5000
```

## Usage

1. **Upload Files**: 
   - Drag and drop files into the upload area, or
   - Click the upload area to browse and select files

2. **Review Files**: 
   - Check the list of uploaded files
   - Remove any files you don't want by clicking "Remove"

3. **Merge**: 
   - Click the "Merge Files" button to combine all files into one PDF

4. **Download**: 
   - Once processing is complete, click "Download PDF" to save your merged document

## Supported File Types

- Images: PNG, JPG, JPEG, GIF, BMP, TIFF, WEBP
- Documents: PDF

## Deployment

To make this accessible online for anyone to use, you can deploy it to:

- **Heroku**: Create a `Procfile` with `web: python app.py`
- **PythonAnywhere**: Upload files and configure web app
- **Railway**: Connect GitHub repo and deploy
- **Render**: Connect repo and deploy as web service
- **DigitalOcean App Platform**: Deploy from GitHub

For production deployment, consider:
- Setting `debug=False` in `app.py`
- Using a production WSGI server like Gunicorn
- Configuring environment variables for secrets
- Setting up proper file storage (AWS S3, etc.)

## Technical Details

- **Backend**: Flask (Python)
- **Image Processing**: Pillow (PIL)
- **PDF Manipulation**: PyPDF2
- **Frontend**: Vanilla JavaScript, HTML5, CSS3

## License

Free to use and modify.

