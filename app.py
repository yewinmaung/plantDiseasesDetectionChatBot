from flask import Flask, render_template, request, jsonify,send_from_directory
from model import Detector
from disease_info import get_suggestion
import mysql.connector, os

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'

os.makedirs("uploads", exist_ok=True)
os.makedirs("static/results", exist_ok=True)

detector = Detector("best.pt")

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="dam"
)
cursor = db.cursor(dictionary=True)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/detect", methods=["POST"])
def detect():
    file = request.files["file"]
    upload_path = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(upload_path)

    disease, confidence, image_path = detector.detect(upload_path)
    suggestion = get_suggestion(disease)

    image_url = "/" + image_path.replace("\\", "/")

    cursor.execute("""
        INSERT INTO detections (disease, confidence, image_path, suggestion)
        VALUES (%s, %s, %s, %s)
    """, (disease, confidence, image_url, suggestion))
    db.commit()

    return jsonify({
        "disease": disease,
        "confidence": confidence,
        "suggestion": suggestion,
        "image": image_url
    })
# Start New 
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/uploads/<filename>")
def uploaded_file(filename):
    return send_from_directory(UPLOAD_FOLDER, filename)

@app.route("/feedback", methods=["POST"])
def feedback():
    name = request.form["name"]
    msg = request.form["message"]

    file = request.files.get("image")
    image_url = None

    if file:
        filename = file.filename
        path = os.path.join(UPLOAD_FOLDER, filename)
        file.save(path)

        #  FULL URL for PHP
        image_url = f"http://127.0.0.1:5000/uploads/{filename}"

    cursor.execute(
        "INSERT INTO feedback (user_name, message, image_path) VALUES (%s, %s, %s)",
        (name, msg, image_url)
    )
    db.commit()

    return jsonify({
        "status": "Feedback sent successfully",
        "image_url": image_url
    })

# End New

# @app.route("/feedback", methods=["POST"])
# def feedback():
#     name = request.form["name"]
#     msg = request.form["message"]

#     # Handle optional feedback image
#     file = request.files.get("image")
#     image_url = None
#     if file:
#         os.makedirs("uploads", exist_ok=True)
#         path = os.path.join("uploads", file.filename)
#         file.save(path)
#         image_url = "/" + path.replace("\\", "/")

#     # Save to database
#     cursor.execute(
#         "INSERT INTO feedback (user_name, message, image_path) VALUES (%s, %s, %s)",
#         (name, msg, image_url)
#     )
#     db.commit()

#     return jsonify({"status": "Feedback sent successfully"})


    
@app.route("/admin")
def admin():
    cursor.execute("SELECT * FROM feedback ORDER BY created_at DESC")
    data = cursor.fetchall()
    return render_template("admin.html", feedbacks=data)

if __name__ == "__main__":
    app.run(debug=True)
