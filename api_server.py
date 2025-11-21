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

        # Debug: Log the received email (first 200 chars)
        print(f"\n=== Received Email (first 200 chars) ===")
        print(email_text[:200] if email_text else "(empty)")
        print("=" * 50)

        if not email_text:
            return jsonify({"error": "email_text is required"}), 400

        analysis = analyze_email_function(email_text)
        return jsonify({"success": True, "analysis": analysis}), 200

    except Exception as e:
        import traceback
        error_msg = str(e)
        error_trace = traceback.format_exc()
        
        # Log the full error for debugging
        print(f"Error in /api/analyze: {error_msg}")
        print(f"Traceback: {error_trace}")
        
        # Check for quota/rate limit errors
        if "429" in error_msg or "quota" in error_msg.lower() or "rate limit" in error_msg.lower():
            return jsonify({
                "success": False,
                "error": "API quota exceeded. Please check your API plan and billing details.",
                "error_type": "quota_exceeded"
            }), 429
        
        # Check for API key errors
        if "api key" in error_msg.lower() or "token" in error_msg.lower() or "authentication" in error_msg.lower():
            return jsonify({
                "success": False,
                "error": "API key error. Please check your HUGGINGFACE_API_KEY in .env file.",
                "error_type": "api_key_error"
            }), 401
        
        return jsonify({
            "success": False,
            "error": error_msg,
            "error_type": "server_error"
        }), 500


@app.route("/api/draft", methods=["POST"])
def draft():
    """Draft a reply email."""
    try:
        data = request.get_json()
        email_text = data.get("email_text", "")
        analysis = data.get("analysis", {})
        contract_text = data.get("contract_text", "")  # Optional - can be empty

        if not email_text:
            return jsonify({"error": "email_text is required"}), 400
        if not analysis:
            return jsonify({"error": "analysis is required"}), 400
        # Contract text is now optional - use empty string if not provided

        reply = draft_reply_function(email_text, analysis, contract_text)
        return jsonify({"success": True, "reply": reply}), 200

    except Exception as e:
        import traceback
        error_msg = str(e)
        error_trace = traceback.format_exc()
        
        # Log the full error for debugging
        print(f"Error in /api/draft: {error_msg}")
        print(f"Traceback: {error_trace}")
        
        # Check for quota/rate limit errors
        if "429" in error_msg or "quota" in error_msg.lower() or "rate limit" in error_msg.lower():
            return jsonify({
                "success": False,
                "error": "API quota exceeded. Please check your API plan and billing details.",
                "error_type": "quota_exceeded"
            }), 429
        
        # Check for API key errors
        if "api key" in error_msg.lower() or "token" in error_msg.lower():
            return jsonify({
                "success": False,
                "error": "API key error. Please check your HUGGINGFACE_API_KEY in .env file.",
                "error_type": "api_key_error"
            }), 401
        
        return jsonify({
            "success": False,
            "error": error_msg,
            "error_type": "server_error"
        }), 500


@app.route("/api/analyze-and-draft", methods=["POST"])
def analyze_and_draft():
    """Analyze an email and draft a reply in one request."""
    try:
        data = request.get_json()
        email_text = data.get("email_text", "")
        contract_text = data.get("contract_text", "")

        # Debug: Log the received email (first 200 chars)
        print(f"\n=== Received Email for Analyze & Draft (first 200 chars) ===")
        print(email_text[:200] if email_text else "(empty)")
        print("=" * 50)

        if not email_text:
            return jsonify({"error": "email_text is required"}), 400
        # Contract text is now optional - use empty string if not provided
        if not contract_text:
            contract_text = ""

        # Step 1: Analyze
        analysis = analyze_email_function(email_text)

        # Step 2: Draft reply
        reply = draft_reply_function(email_text, analysis, contract_text)

        return (
            jsonify({"success": True, "analysis": analysis, "reply": reply}),
            200,
        )

    except Exception as e:
        import traceback
        error_msg = str(e)
        error_trace = traceback.format_exc()
        
        # Log the full error for debugging
        print(f"Error in /api/analyze-and-draft: {error_msg}")
        print(f"Traceback: {error_trace}")
        
        # Check for quota/rate limit errors
        if "429" in error_msg or "quota" in error_msg.lower() or "rate limit" in error_msg.lower():
            return jsonify({
                "success": False,
                "error": "API quota exceeded. Please check your API plan and billing details.",
                "error_type": "quota_exceeded"
            }), 429
        
        # Check for API key errors
        if "api key" in error_msg.lower() or "token" in error_msg.lower():
            return jsonify({
                "success": False,
                "error": "API key error. Please check your HUGGINGFACE_API_KEY in .env file.",
                "error_type": "api_key_error"
            }), 401
        
        return jsonify({
            "success": False,
            "error": error_msg,
            "error_type": "server_error"
        }), 500


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)

