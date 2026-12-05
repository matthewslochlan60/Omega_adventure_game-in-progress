from flask import Flask, jsonify, render_template, request
from game_engine import CrimsonAetherGame
from story_data import PLAYER_CLASSES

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

    player = saved["player"]
    default_key = "vanguard" if "vanguard" in PLAYER_CLASSES else next(iter(PLAYER_CLASSES))
    class_key = player.get("class_key", default_key)
    class_info = PLAYER_CLASSES.get(class_key, PLAYER_CLASSES[default_key])
    player["class_key"] = class_key
    player["class_name"] = class_info["name"]
    player["sprite"] = class_info["sprite"]
    player.setdefault("purchased_items", [])

    if "party_members" not in player or not isinstance(player["party_members"], list):
        legacy_member = player.get("party_member")
        player["party_members"] = [legacy_member] if legacy_member and legacy_member != "None" else []

    game.player = player
    game._sync_party_summary()
    game.scene_id = saved["scene_id"]
    game.visited_on_enter = set(saved.get("visited_on_enter", []))
    game.combat = saved.get("combat")
    game.combat_log = saved.get("combat_log", [])
    game.shop_message = None
    return jsonify(game.to_dict())


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5050)
