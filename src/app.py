from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import subprocess
import uuid
from datetime import datetime

app = Flask(__name__)
CORS(app)  # ✅ Allow cross-origin from React (port 3000)

UPLOAD_FOLDER = os.path.join(os.getcwd(), "src", "files") # or "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# app.py
import uuid
from datetime import datetime
from flask import Flask, jsonify, request


@app.route("/generate-case", methods=["GET"])
def generate_case():
    from datetime import datetime
    import uuid
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    unique_id = uuid.uuid4().hex[:6].upper()
    case_id = f"CASE-{timestamp}-{unique_id}"
    return jsonify({"case_id": case_id})



@app.route("/upload", methods=["POST"])
def upload_files():
    if "files" not in request.files:
        return jsonify({"message": "No files found"}), 400

    files = request.files.getlist("files")
    saved = []

    case_id = request.form.get("caseId")
    print("📁 Uploading files for case:", case_id)

    for file in files:
        save_path = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(save_path)
        saved.append(file.filename)

    return jsonify({
        "message": f"Uploaded {len(saved)} files successfully ✅",
        "saved_to": UPLOAD_FOLDER
    })


    return jsonify({"message": f"Uploaded {len(saved)} files successfully ✅"})



@app.route("/run-extract", methods=["POST"])
def run_extract():
    try:
        # Run Extraction.py from the specified absolute path
        result = subprocess.run(
            ["python3", "/Users/deviprasadreddyp/Desktop/Extraction/Extraction.py"],
            capture_output=True,
            text=True,
            check=True
        )

        return jsonify({
            "message": "Extraction completed ✅",
            "output": result.stdout
        })
    except subprocess.CalledProcessError as e:
        return jsonify({
            "message": "Extraction failed ❌",
            "error": e.stderr
        }), 500
    except Exception as e:
        return jsonify({
            "message": "Unexpected error ❌",
            "error": str(e)
        }), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5049, debug=True)
