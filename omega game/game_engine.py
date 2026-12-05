import copy
import datetime
import random
from story_data import ENEMIES, MAP_HOTSPOTS, PARTY_MEMBERS, PLAYER_CLASSES, SCENES


class CrimsonAetherGame:
    def __init__(self):
        self.reset()

    def _default_class_key(self):
        return "vanguard" if "vanguard" in PLAYER_CLASSES else next(iter(PLAYER_CLASSES))

    def _sync_party_summary(self):
        members = self.player.setdefault("party_members", [])
        if not members:
            self.player["party_member"] = None
            return
        counts = {}
        order = []
        for m in members:
            if m not in counts:
                counts[m] = 0
                order.append(m)
            counts[m] += 1
        self.player["party_member"] = ", ".join(
            f"{name} x{counts[name]}" if counts[name] > 1 else name for name in order
        )

    def _party_count(self, member_name):
        return sum(1 for m in self.player.get("party_members", []) if m == member_name)

    def reset(self):
        class_key = self._default_class_key()
        class_data = PLAYER_CLASSES[class_key]
        self.player = {
            "name": "Traveler",
            "class_key": class_key,
            "class_name": class_data["name"],
            "sprite": class_data["sprite"],
            "level": 1,
            "xp": 0,
            "xp_to_next": 60,
            "hp": class_data["max_hp"],
            "max_hp": class_data["max_hp"],
            "defence": class_data["defence"],
            "strength": class_data["strength"],
            "gold": 150,
            "skill1_name": class_data["skill1_name"],
            "skdam1": class_data["skdam1"],
            "skill2_name": class_data["skill2_name"],
            "skdam2": class_data["skdam2"],
            "charge_ready": True,
            "party_members": [],
            "party_member": None,
            "purchased_items": [],
        }
        self.scene_id = "title"
        self.visited_on_enter = set()
        self.combat = None
        self.combat_log = []
        self.shop_message = None
        self.timestamp = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    def set_class(self, class_key, heal_full=True):
        if class_key not in PLAYER_CLASSES:
            return
        class_data = PLAYER_CLASSES[class_key]
        self.player["class_key"] = class_key
        self.player["class_name"] = class_data["name"]
        self.player["sprite"] = class_data["sprite"]
        self.player["max_hp"] = class_data["max_hp"]
        self.player["defence"] = class_data["defence"]
        self.player["strength"] = class_data["strength"]
        self.player["skill1_name"] = class_data["skill1_name"]
        self.player["skdam1"] = class_data["skdam1"]
        self.player["skill2_name"] = class_data["skill2_name"]
        self.player["skdam2"] = class_data["skdam2"]
        if heal_full:
            self.player["hp"] = self.player["max_hp"]
        elif self.player["hp"] > self.player["max_hp"]:
            self.player["hp"] = self.player["max_hp"]

    def buy_item(self, item_id):
        scene = SCENES.get(self.scene_id, {})
        shop_items = scene.get("shop_items", [])
        item = next((entry for entry in shop_items if entry["id"] == item_id), None)
        if not item:
            self.shop_message = "Item unavailable here."
            return

        purchased = self.player.setdefault("purchased_items", [])
        if not item.get("repeatable", True) and item_id in purchased:
            self.shop_message = f"You already bought {item['name']}."
            return

        cost = item["cost"]
        if self.player["gold"] < cost:
            self.shop_message = f"Not enough Gold for {item['name']} (costs {cost} Gold)."
            return

        self.player["gold"] -= cost
        self._apply_effects(item.get("effects"))
        if not item.get("repeatable", True):
            purchased.append(item_id)
        self.shop_message = f"Purchased {item['name']} for {cost} Gold!"

    def get_effective_strength(self):
        vanguard_count = self._party_count("Vanguard")
        bonus = 2 * vanguard_count
        return self.player["strength"] + bonus

    def _gain_xp(self, amount, logs):
        self.player["xp"] += amount
        logs.append(f"Gained {amount} XP!")
        while self.player["xp"] >= self.player["xp_to_next"]:
            self.player["xp"] -= self.player["xp_to_next"]
            self.player["level"] += 1
            self.player["xp_to_next"] = int(self.player["xp_to_next"] * 1.45)
            self.player["max_hp"] += 4
            self.player["hp"] = self.player["max_hp"]
            self.player["strength"] += 1
            if self.player["level"] % 2 == 0:
                self.player["defence"] += 1
            logs.append(
                f"LEVEL UP! Reached Level {self.player['level']} (+4 Max HP, +1 STR)!"
            )

    def _apply_effects(self, effects):
        if not effects:
            return
        if "max_hp" in effects:
            self.player["max_hp"] += effects["max_hp"]
        if effects.get("heal_full"):
            self.player["hp"] = self.player["max_hp"]
        if "strength" in effects:
            self.player["strength"] += effects["strength"]
        if "defence" in effects:
            self.player["defence"] += effects["defence"]
        if "skill1_name" in effects:
            self.player["skill1_name"] = effects["skill1_name"]
        if "skdam1" in effects:
            self.player["skdam1"] = effects["skdam1"]
        if "skill2_name" in effects:
            self.player["skill2_name"] = effects["skill2_name"]
        if "skdam2" in effects:
            self.player["skdam2"] = effects["skdam2"]

    def enter_scene(self, scene_id):
        self.scene_id = scene_id
        self.combat = None
        self.shop_message = None
        scene = SCENES[scene_id]
        if scene_id.endswith("_victory"):
            self.visited_on_enter.add(scene_id)
        if "on_enter" in scene and scene_id not in self.visited_on_enter:
            self._apply_effects(scene["on_enter"])
            self.visited_on_enter.add(scene_id)

    def start_combat(self, enemy_key):
        template = copy.deepcopy(ENEMIES[enemy_key])
        lv = self.player["level"]
        scale_factor = lv - 1

        scaled_hp = template["base_hp"] + (scale_factor * 6)
        scaled_str = template["base_str"] + scale_factor
        scaled_gold = template["gold_reward"] + (scale_factor * 15)
        scaled_xp = template["xp_reward"] + (scale_factor * 15)

        self.combat = {
            "name": f"Lv.{lv} {template['name']}",
            "hp": scaled_hp,
            "max_hp": scaled_hp,
            "strength": scaled_str,
            "gold_reward": scaled_gold,
            "xp_reward": scaled_xp,
            "icon": template["icon"],
            "win_scene": template["win_scene"],
            "lose_scene": template["lose_scene"],
        }
        self.player["charge_ready"] = True
        self.combat_log = [f"{self.combat['name']} engages you!"]

    def hire_party_member(self, member_name):
        if member_name not in PARTY_MEMBERS:
            return
        cost = PARTY_MEMBERS[member_name]["cost"]
        if self.player["gold"] >= cost:
            self.player["gold"] -= cost
            self.player.setdefault("party_members", []).append(member_name)
            self._sync_party_summary()

    def perform_attack(self, skill_slot):
        if not self.combat:
            return

        logs = []
        eff_str = self.get_effective_strength()
        scout_count = self._party_count("Scout")
        arcanist_count = self._party_count("Arcanist")
        cleric_count = self._party_count("Cleric")

        hit_chance = min(0.99, 0.78 + (0.17 * scout_count)) if scout_count > 0 else 0.78
        if random.random() <= hit_chance:
            if skill_slot == "skill1":
                dmg = eff_str * self.player["skdam1"]
                skill_used = self.player["skill1_name"]
                if not self.player["charge_ready"]:
                    self.player["charge_ready"] = True
                    logs.append(f"{self.player['skill2_name']} is ready again!")
            else:
                skill_used = self.player["skill2_name"]
                if self.player["charge_ready"]:
                    dmg = eff_str * self.player["skdam2"]
                    self.player["charge_ready"] = False
                else:
                    dmg = max(1, eff_str)
                    logs.append(f"{skill_used} was uncharged and dealt reduced damage!")

            crit_rolls = scout_count
            for _ in range(crit_rolls):
                if random.random() <= 0.30:
                    dmg = int(dmg * 1.5) + 1
                    logs.append(f"CRITICAL HIT! {skill_used} dealt {dmg} damage!")
                    break
            else:
                logs.append(f"{skill_used} hit {self.combat['name']} for {dmg} damage!")

            self.combat["hp"] = max(0, self.combat["hp"] - dmg)
        else:
            logs.append(f"Your attack missed {self.combat['name']}!")
            if skill_slot == "skill1" and not self.player["charge_ready"]:
                self.player["charge_ready"] = True

        if arcanist_count > 0 and self.combat["hp"] > 0:
            single_bolt = 2 + (self.player["level"] // 2)
            total_bolt = single_bolt * arcanist_count
            self.combat["hp"] = max(0, self.combat["hp"] - total_bolt)
            label = f"Arcanists (x{arcanist_count})" if arcanist_count > 1 else "Arcanist"
            logs.append(f"{label} fire an Aether Bolt for {total_bolt} bonus damage!")

        if self.combat["hp"] <= 0:
            reward = self.combat["gold_reward"]
            xp = self.combat["xp_reward"]
            self.player["gold"] += reward
            self.player["hp"] = self.player["max_hp"]
            logs.append(f"Victory! Defeated {self.combat['name']} (+{reward} Gold).")
            self._gain_xp(xp, logs)
            self.combat["victory"] = True
            self.combat_log = logs
            return

        mitigated_dmg = max(1, self.combat["strength"] - (self.player["defence"] // 2))
        self.player["hp"] = max(0, self.player["hp"] - mitigated_dmg)
        logs.append(f"{self.combat['name']} hits you for {mitigated_dmg} damage!")

        if cleric_count > 0 and self.player["hp"] > 0:
            single_heal = 3 + (self.player["level"] // 2)
            total_heal = min(single_heal * cleric_count, self.player["max_hp"] - self.player["hp"])
            if total_heal > 0:
                self.player["hp"] += total_heal
                label = f"Clerics (x{cleric_count})" if cleric_count > 1 else "Cleric"
                logs.append(f"{label} restores {total_heal} HP!")

        if self.player["hp"] <= 0:
            logs.append("You have fallen in battle!")
            self.combat["defeat"] = True

        self.combat_log = logs

    def handle_action(self, payload):
        action_type = payload.get("type")

        if action_type == "reset":
            self.reset()
            return self.to_dict()

        if action_type == "set_name":
            name = payload.get("name", "").strip()
            if name:
                self.player["name"] = name
            return self.to_dict()

        if action_type == "set_class":
            class_key = payload.get("class_key")
            heal_full = payload.get("heal_full", True)
            self.set_class(class_key, heal_full=heal_full)
            return self.to_dict()

        if action_type == "buy_item":
            self.buy_item(payload.get("item_id"))
            return self.to_dict()

        if action_type == "travel_to":
            target_scene = payload.get("scene_id")
            if target_scene in SCENES:
                self.enter_scene(target_scene)
            return self.to_dict()

        if action_type == "choice":
            idx = payload.get("index", 0)
            scene = SCENES[self.scene_id]
            choice = scene["choices"][idx]
            if choice.get("reset"):
                self.reset()
                return self.to_dict()
            self._apply_effects(choice.get("effects"))
            if "start_combat" in choice:
                self.start_combat(choice["start_combat"])
            elif "next_scene" in choice:
                self.enter_scene(choice["next_scene"])

        elif action_type == "attack":
            self.perform_attack(payload.get("skill", "skill1"))

        elif action_type == "end_combat":
            if self.combat and self.combat.get("victory"):
                self.enter_scene(self.combat["win_scene"])
            elif self.combat and self.combat.get("defeat"):
                self.enter_scene(self.combat["lose_scene"])

        elif action_type == "hire_party":
            self.hire_party_member(payload.get("member"))

        return self.to_dict()

    def to_dict(self):
        self._sync_party_summary()
        scene = SCENES[self.scene_id]
        default_key = self._default_class_key()
        default_class = PLAYER_CLASSES[default_key]
        class_key = self.player.get("class_key", default_key)
        class_info = PLAYER_CLASSES.get(class_key, default_class)
        purchased = set(self.player.get("purchased_items", []))
        visited = set(self.visited_on_enter)
        if self.scene_id.endswith("_victory"):
            visited.add(self.scene_id)

        party_list = list(self.player.get("party_members", []))
        party_counts = {}
        for name in PARTY_MEMBERS:
            party_counts[name] = sum(1 for m in party_list if m == name)

        player_payload = {
            **self.player,
            "class_key": class_key,
            "class_name": self.player.get("class_name", class_info["name"]),
            "sprite": self.player.get("sprite", class_info["sprite"]),
            "party_members": party_list,
            "party_counts": party_counts,
            "purchased_items": list(purchased),
        }

        hotspots_payload = []
        for spot in MAP_HOTSPOTS:
            completion_scene = spot.get("completion_scene")
            completed = bool(completion_scene and completion_scene in visited)
            hotspots_payload.append({
                **spot,
                "completed": completed,
                "display_label": f"{spot['label']} ✓" if completed else spot["label"],
            })

        shop_items_payload = []
        for item in scene.get("shop_items", []):
            is_one_time = not item.get("repeatable", True)
            already_owned = is_one_time and item["id"] in purchased
            shop_items_payload.append({
                **item,
                "already_owned": already_owned,
                "can_afford": self.player["gold"] >= item["cost"] and not already_owned,
            })

        return {
            "player": player_payload,
            "effective_strength": self.get_effective_strength(),
            "class_catalog": PLAYER_CLASSES,
            "scene_id": self.scene_id,
            "visited_on_enter": list(visited),
            "scene": {
                "title": scene["title"],
                "subtitle": scene["subtitle"],
                "theme": scene["theme"],
                "icon": scene["icon"],
                "show_map": scene.get("show_map", False),
                "interactive_map": scene.get("interactive_map", False),
                "text": scene["text"].format(
                    name=self.player["name"],
                    level=self.player["level"],
                    class_name=player_payload["class_name"],
                    gold=self.player["gold"],
                ),
                "requires_name": scene.get("requires_name", False),
                "is_party_shop": scene.get("is_party_shop", False),
                "is_item_shop": scene.get("is_item_shop", False),
                "shop_items": shop_items_payload,
                "shop_message": self.shop_message,
                "choices": scene["choices"],
            },
            "map_hotspots": hotspots_payload,
            "combat": self.combat,
            "combat_log": self.combat_log,
            "party_catalog": PARTY_MEMBERS,
            "timestamp": datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
        }
