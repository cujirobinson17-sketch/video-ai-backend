from flask import Flask, request, send_file
import os
import subprocess

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "output"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

@app.route('/process', methods=['POST'])
def process_video():
    file = request.files['file']

    input_path = os.path.join(UPLOAD_FOLDER, file.filename)
    output_path = os.path.join(OUTPUT_FOLDER, "edited_" + file.filename)

    file.save(input_path)

    # 🎬 Estilo TikTok: vertical + texto ejemplo
    command = [
        "ffmpeg",
        "-i", input_path,
        "-vf",
        "scale=720:1280,drawtext=text='OFERTA HOY':fontcolor=white:fontsize=48:x=(w-text_w)/2:y=50",
        "-c:a", "copy",
        output_path
    ]

    subprocess.run(command)

    return send_file(output_path, as_attachment=True)

if __name__ == "__main__":
    app.run()
