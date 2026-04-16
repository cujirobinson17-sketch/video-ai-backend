from flask import Flask, request, send_file
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/process', methods=['POST'])
def process_video():
    file = request.files['file']

    input_path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(input_path)

    return send_file(input_path, as_attachment=True)

if __name__ == "__main__":
    if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
