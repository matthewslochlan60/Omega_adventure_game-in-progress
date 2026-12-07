import uuid
from flask import Flask, jsonify, make_response, render_template, request
from game_engine import CrimsonAetherGame
from story_data import PLAYER_CLASSES

app = Flask(__name__)

# Maps client instance_id -> CrimsonAetherGame instance
instances: dict[str, CrimsonAetherGame] = {}
MAX_INSTANCES = 256


def _get_or_create_game() -> tuple[str, CrimsonAetherGame, bool]:
    req_id = (
        request.headers.get("X-Instance-Id")
        or request.cookies.get("ca_instance_id")
        or ""
    ).strip()

    is_new = False
    if not req_id or len(req_id) > 64:
        req_id = uuid.uuid4().hex
        is_new = True

    if req_id not in instances:
        if len(instances) >= MAX_INSTANCES:
            oldest_key = next(iter(instances))
            del instances[oldest_key]
        instances[req_id] = CrimsonAetherGame()

    return req_id, instances[req_id], is_new


def _json_with_instance(payload, instance_id: str, is_new: bool, status: int = 200):
    resp = make_response(jsonify(payload), status)
    resp.headers["X-Instance-Id"] = instance_id
    if is_new:
        resp.set_cookie("ca_instance_id", instance_id, samesite="Lax")
    return resp


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/state", methods=["GET"])
def get_state():
    inst_id, game, is_new = _get_or_create_game()
    data = game.to_dict()
    data["instance_id"] = inst_id
    return _json_with_instance(data, inst_id, is_new)


@app.route("/api/action", methods=["POST"])
def post_action():
    inst_id, game, is_new = _get_or_create_game()
    payload = request.get_json(silent=True) or {}
    data = game.handle_action(payload)
    data["instance_id"] = inst_id
    return _json_with_instance(data, inst_id, is_new)


@app.route("/api/load", methods=["POST"])
def load_saved_state():
    inst_id, game, is_new = _get_or_create_game()
    saved = request.get_json(silent=True)
    if not saved or "player" not in saved or "scene_id" not in saved:
        return _json_with_instance({"error": "Invalid save payload"}, inst_id, is_new, status=400)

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

    data = game.to_dict()
    data["instance_id"] = inst_id
    return _json_with_instance(data, inst_id, is_new)


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5050)
