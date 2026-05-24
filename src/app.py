"""
MIMO Dungeon Master — Flask Web Application
"""

import os
import asyncio
import logging
from flask import Flask, request, jsonify, render_template
from src.core.engine import DndMasterEngine

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
engine = DndMasterEngine()


@app.route("/")
def index():
    return render_template("index.html", title="MIMO Dungeon Master", tagline="AI D&D Dungeon Master Assistant")


@app.route("/api/process", methods=["POST"])
def api_process():
    data = request.get_json()
    if not data or "input" not in data:
        return jsonify({"error": "Missing 'input' field"}), 400
    result = asyncio.run(engine.process(data))
    return jsonify(result)

    @app.route("/api/encounter", methods=["POST"])
    def api_encounter():
        """Generate encounter"""
        data = request.get_json() or {}
        result = asyncio.run(engine.process(data))
        return jsonify(result)

    @app.route("/api/npc", methods=["POST"])
    def api_npc():
        """Create NPC"""
        data = request.get_json() or {}
        result = asyncio.run(engine.process(data))
        return jsonify(result)

    @app.route("/api/narrate", methods=["POST"])
    def api_narrate():
        """Narrate action"""
        data = request.get_json() or {}
        result = asyncio.run(engine.process(data))
        return jsonify(result)


@app.route("/api/health")
def api_health():
    return jsonify({"status": "healthy", "model": "MiMo-V2.5", "name": "MIMO Dungeon Master"})


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    debug = os.getenv("DEBUG", "false").lower() == "true"
    logger.info(f"Starting MIMO Dungeon Master on port {port}")
    app.run(host="0.0.0.0", port=port, debug=debug)
