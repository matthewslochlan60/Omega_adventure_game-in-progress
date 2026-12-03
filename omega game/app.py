from flask import Flask, jsonify, render_template, request
from game_engine import CrimsonAetherGame

app = Flask(__name__)
game = CrimsonAetherGame()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/state", methods=["GET"])
def get_state():
    return jsonify(game.to_dict())


@app.route("/api/action", methods=["POST"])
def post_action():
    data = request.get_json(silent=True) or {}
    state = game.handle_action(data)
    return jsonify(state)


@app.route("/api/load", methods=["POST"])
def load_saved_state():
    saved = request.get_json(silent=True)
    if not saved or "player" not in saved or "scene_id" not in saved:
        return jsonify({"error": "Invalid save payload"}), 400

    game.player = saved["player"]
    game.scene_id = saved["scene_id"]
    game.visited_on_enter = set(saved.get("visited_on_enter", []))
    game.combat = saved.get("combat")
    game.combat_log = saved.get("combat_log", [])
    return jsonify(game.to_dict())


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5050)