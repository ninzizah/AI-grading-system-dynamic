import os
import sys
from dotenv import load_dotenv
from flask import Flask, send_from_directory
from flask_cors import CORS

# Load environment variables
load_dotenv()

# Ensure project root is in sys.path
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

# Import blueprints
from src.routes.auth import auth_bp
from src.routes.papers import papers_bp
from src.routes.grading import grading_bp
from src.routes.questions import questions_bp
from src.routes.statistics import statistics_bp
from src.routes.admin import admin_bp

# Import MongoDB initializer
from src.database.mongodb import init_db

# Create Flask app
app = Flask(
    __name__,
    static_folder=os.path.join(os.path.dirname(__file__), "static")
)

# Secret key (used for JWT/session)
app.config["SECRET_KEY"] = os.getenv("JWT_SECRET", "asdf#FGSgvasgf$5$WGT")

# Enable CORS
CORS(app, origins="*")

# Initialize MongoDB connection
init_db()

# Register blueprints
app.register_blueprint(auth_bp, url_prefix="/api/auth")
app.register_blueprint(papers_bp, url_prefix="/api/papers")
app.register_blueprint(grading_bp, url_prefix="/api/grading")
app.register_blueprint(questions_bp, url_prefix="/api/questions")
app.register_blueprint(statistics_bp, url_prefix="/api/statistics")
app.register_blueprint(admin_bp, url_prefix="/api/admin")

# Serve frontend (if built into static folder)
@app.route("/", defaults={"path": ""})
@app.route("/<path:path>")
def serve(path):
    static_folder_path = app.static_folder
    if static_folder_path is None:
        return "Static folder not configured", 404

    if path != "" and os.path.exists(os.path.join(static_folder_path, path)):
        return send_from_directory(static_folder_path, path)
    else:
        index_path = os.path.join(static_folder_path, "index.html")
        if os.path.exists(index_path):
            return send_from_directory(static_folder_path, "index.html")
        else:
            return "index.html not found", 404

# Health check endpoint
@app.route("/api/health")
def health_check():
    return {
        "status": "healthy",
        "message": "AI Grading System API is running",
        "mongo": "connected"
    }

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.getenv("PORT", 5000)),
        debug=True
    )
