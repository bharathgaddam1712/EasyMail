"""
Flask API server for the Legal Email Assistant frontend.
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from email_assistant import analyze_email_function, draft_reply_function
import os

app = Flask(__name__)
CORS(app)  # Enable CORS for React frontend


@app.route("/api/health", methods=["GET"])
def health_check():
    """Health check endpoint."""
    return jsonify({"status": "ok", "message": "Legal Email Assistant API is running"})


@app.route("/api/analyze", methods=["POST"])
def analyze():
    """Analyze an email and return structured JSON."""
    try:
        data = request.get_json()
        email_text = data.get("email_text", "")

        if not email_text:
            return jsonify({"error": "email_text is required"}), 400

        analysis = analyze_email_function(email_text)
        return jsonify({"success": True, "analysis": analysis}), 200

    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


@app.route("/api/draft", methods=["POST"])
def draft():
    """Draft a reply email."""
    try:
        data = request.get_json()
        email_text = data.get("email_text", "")
        analysis = data.get("analysis", {})
        contract_text = data.get("contract_text", "")

        if not email_text:
            return jsonify({"error": "email_text is required"}), 400
        if not analysis:
            return jsonify({"error": "analysis is required"}), 400
        if not contract_text:
            return jsonify({"error": "contract_text is required"}), 400

        reply = draft_reply_function(email_text, analysis, contract_text)
        return jsonify({"success": True, "reply": reply}), 200

    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


@app.route("/api/analyze-and-draft", methods=["POST"])
def analyze_and_draft():
    """Analyze an email and draft a reply in one request."""
    try:
        data = request.get_json()
        email_text = data.get("email_text", "")
        contract_text = data.get("contract_text", "")

        if not email_text:
            return jsonify({"error": "email_text is required"}), 400
        if not contract_text:
            return jsonify({"error": "contract_text is required"}), 400

        # Step 1: Analyze
        analysis = analyze_email_function(email_text)

        # Step 2: Draft reply
        reply = draft_reply_function(email_text, analysis, contract_text)

        return (
            jsonify({"success": True, "analysis": analysis, "reply": reply}),
            200,
        )

    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)

