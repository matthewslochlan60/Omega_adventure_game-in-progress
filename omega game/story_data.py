PLAYER_CLASSES = {
    "vanguard": {
        "name": "Vanguard",
        "sprite": "images/vanguard.png",
        "max_hp": 16,
        "defence": 3,
        "strength": 3,
        "skill1_name": "Heavy Strike",
        "skdam1": 1,
        "skill2_name": "Aether Cleave",
        "skdam2": 2,
        "desc": "Frontline bruiser with higher HP, defence, and physical power.",
    },
    "arcanist": {
        "name": "Arcanist",
        "sprite": "images/arcanist.png",
        "max_hp": 12,
        "defence": 1,
        "strength": 2,
        "skill1_name": "Spark",
        "skdam1": 1,
        "skill2_name": "Aether Surge",
        "skdam2": 3,
        "desc": "Lower vitality, but hits harder with charged Aether bursts.",
    },
    "ranger": {
        "name": "Ranger",
        "sprite": "images/ranger.png",
        "max_hp": 14,
        "defence": 2,
        "strength": 2,
        "skill1_name": "Quick Shot",
        "skdam1": 1,
        "skill2_name": "Piercing Volley",
        "skdam2": 2,
        "desc": "Balanced mobility and ranged strikes across all regions.",
    },
}

ENEMIES = {
    # Prologue Road Ambush
    "road_bandit": {
        "name": "Ash-Cloak Deserter",
        "base_hp": 9,
        "base_str": 2,
        "xp_reward": 30,
        "gold_reward": 25,
        "icon": "🗡️",
        "win_scene": "road_ambush_aftermath",
        "lose_scene": "game_over",
    },

    # Waterways
    "river_drake": {
        "name": "River Serpent",
        "base_hp": 10,
        "base_str": 2,
        "xp_reward": 35,
        "gold_reward": 25,
        "icon": "🐉",
        "win_scene": "waterways_sunken_wreck",
        "lose_scene": "game_over",
    },
    "abyss_leviathan": {
        "name": "Maelstrom Leviathan",
        "base_hp": 18,
        "base_str": 3,
        "xp_reward": 75,
        "gold_reward": 65,
        "icon": "🌊",
        "win_scene": "waterways_victory",
        "lose_scene": "game_over",
    },

    # Dragon Fire Peaks (Top-Left)
    "ash_stalker": {
        "name": "Ash Stalker",
        "base_hp": 11,
        "base_str": 2,
        "xp_reward": 40,
        "gold_reward": 30,
        "icon": "🦎",
        "win_scene": "peaks_forge",
        "lose_scene": "game_over",
    },
    "magma_wyrm": {
        "name": "Ignis, Cinder Wyrm",
        "base_hp": 20,
        "base_str": 4,
        "xp_reward": 90,
        "gold_reward": 75,
        "icon": "🔥",
        "win_scene": "peaks_victory",
        "lose_scene": "game_over",
    },

    # Serpent's Grove (Top-Right)
    "briar_fiend": {
        "name": "Briar Fang",
        "base_hp": 11,
        "base_str": 2,
        "xp_reward": 40,
        "gold_reward": 30,
        "icon": "🐍",
        "win_scene": "grove_hermit_camp",
        "lose_scene": "game_over",
    },
    "grove_warden": {
        "name": "Elder Thornbound",
        "base_hp": 19,
        "base_str": 3,
        "xp_reward": 85,
        "gold_reward": 70,
        "icon": "🌳",
        "win_scene": "grove_victory",
        "lose_scene": "game_over",
    },

    # Shadow Fell (Bottom-Left)
    "dusk_wraith": {
        "name": "Fell Stalker",
        "base_hp": 12,
        "base_str": 3,
        "xp_reward": 45,
        "gold_reward": 35,
        "icon": "🦇",
        "win_scene": "shadow_prisoner_cell",
        "lose_scene": "game_over",
    },
    "shadow_knight": {
        "name": "Malakor, Dread Sovereign",
        "base_hp": 22,
        "base_str": 4,
        "xp_reward": 95,
        "gold_reward": 85,
        "icon": "🖤",
        "win_scene": "shadow_victory",
        "lose_scene": "game_over",
    },

    # Mercy (Bottom-Right)
    "grave_wraith": {
        "name": "Barrow Wraith",
        "base_hp": 10,
        "base_str": 2,
        "xp_reward": 35,
        "gold_reward": 30,
        "icon": "👻",
        "win_scene": "mercy_citadel",
        "lose_scene": "game_over",
    },
    "crypt_warden": {
        "name": "Bone Arbiter",
        "base_hp": 19,
        "base_str": 3,
        "xp_reward": 85,
        "gold_reward": 70,
        "icon": "💀",
        "win_scene": "mercy_victory",
        "lose_scene": "game_over",
    },

    # Sunken Spire
    "tide_construct": {
        "name": "Aether Sentinel",
        "base_hp": 14,
        "base_str": 3,
        "xp_reward": 55,
        "gold_reward": 45,
        "icon": "🗿",
        "win_scene": "spire_echo_hall",
        "lose_scene": "game_over",
    },
    "spire_archon": {
        "name": "Vaelis, Spire Archon",
        "base_hp": 24,
        "base_str": 4,
        "xp_reward": 110,
        "gold_reward": 100,
        "icon": "💠",
        "win_scene": "spire_victory",
        "lose_scene": "game_over",
    },

    # Finale Boss
    "crimson_avatar": {
        "name": "Seraphina, Vessel of the Fracture",
        "base_hp": 28,
        "base_str": 5,
        "xp_reward": 160,
        "gold_reward": 150,
        "icon": "🩸",
        "win_scene": "finale_epilogue",
        "lose_scene": "game_over",
    },
}

PARTY_MEMBERS = {
    "Vanguard": {
        "cost": 50,
        "icon": "⚔️",
        "desc": "+2 Strength per Vanguard stacked to all physical attacks.",
    },
    "Arcanist": {
        "cost": 75,
        "icon": "🔮",
        "desc": "Each Arcanist fires an Aether Bolt (+2 + Level flat damage) every turn.",
    },
    "Scout": {
        "cost": 60,
        "icon": "🏹",
        "desc": "Boosts hit accuracy and adds critical strike rolls per Scout.",
    },
    "Cleric": {
        "cost": 80,
        "icon": "✨",
        "desc": "Each Cleric restores +3 HP at the end of every combat turn.",
    },
}

MAP_HOTSPOTS = [
    {
        "label": "🔥 Dragon Fire Peaks",
        "next_scene": "dragon_fire_peaks",
        "completion_scene": "peaks_victory",
        "x": 23,
        "y": 14,
    },
    {
        "label": "🌿 Serpent's Grove",
        "next_scene": "serpents_grove",
        "completion_scene": "grove_victory",
        "x": 82,
        "y": 14,
    },
    {
        "label": "⛵ Central Waterways",
        "next_scene": "waterways_galleon",
        "completion_scene": "waterways_victory",
        "x": 38,
        "y": 58,
    },
    {
        "label": "🌑 Shadow Fell",
        "next_scene": "shadow_fell",
        "completion_scene": "shadow_victory",
        "x": 13,
        "y": 82,
    },
    {
        "label": "🏰 Mercy",
        "next_scene": "mercy_outskirts",
        "completion_scene": "mercy_victory",
        "x": 87,
        "y": 82,
    },
    {
        "label": "💠 Sunken Spire",
        "next_scene": "sunken_spire_gate",
        "completion_scene": "spire_victory",
        "x": 55,
        "y": 32,
    },
    {
        "label": "🏘️ Cinderbrook Town",
        "next_scene": "cinderbrook_town",
        "x": 62,
        "y": 72,
    },
]

SCENES = {
    # ================= PROLOGUE =================
    "title": {
        "title": "CRIMSON AETHER",
        "subtitle": "New World Chronicle",
        "theme": "theme-void",
        "icon": "🗺️",
        "show_map": True,
        "interactive_map": False,
        "text": (
            "Chronicle Keeper: \"Three hundred years ago, the Six Wardens bound the Crimson Aether beneath anchor-seals across the realm. Tonight, red lightning splits the horizon once more.\"\n\n"
            "\"Name yourself, {name}, choose the discipline of a {class_name}, and step onto the Shattered Causeway.\""
        ),
        "requires_name": True,
        "choices": [
            {"label": "Step Onto the Shattered Causeway", "next_scene": "prologue_arrival"},
            {"label": "Skip Straight to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "prologue_arrival": {
        "title": "The Shattered Causeway",
        "subtitle": "Prologue — Chapter I: Ashes on the Wind",
        "theme": "theme-void",
        "icon": "🕯️",
        "text": (
            "Mist coils around broken stone pillars along the ridge overlooking the valley. An old lantern-bearer named Rowan sits beside a low camp brazier, warming scarred hands.\n\n"
            "Rowan: \"Another soul drawn by the red sky? Good. Most travelers sprint straight into the wilds and end up feeding the crows before sundown.\"\n\n"
            "He gestures down the winding lantern-road toward warm amber lights in the valley below.\n"
