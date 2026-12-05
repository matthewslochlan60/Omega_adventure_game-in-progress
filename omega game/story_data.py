PLAYER_CLASSES = {
    "vanguard": {
        "name": "Vanguard",
        "sprite": "images/classes/vanguard.png",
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
        "sprite": "images/classes/arcanist.png",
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
        "sprite": "images/classes/ranger.png",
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
    # Waterways
    "river_drake": {
        "name": "River Serpent",
        "base_hp": 10,
        "base_str": 2,
        "xp_reward": 35,
        "gold_reward": 25,
        "icon": "🐉",
        "win_scene": "waterways_whirlpool",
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
        "win_scene": "grove_shrine",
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
        "win_scene": "shadow_sanctum",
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

    # Sunken Spire (New Area)
    "tide_construct": {
        "name": "Aether Sentinel",
        "base_hp": 14,
        "base_str": 3,
        "xp_reward": 55,
        "gold_reward": 45,
        "icon": "🗿",
        "win_scene": "spire_core",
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
}

PARTY_MEMBERS = {
    "Vanguard": {
        "cost": 50,
        "icon": "⚔️",
        "desc": "+2 Strength to all physical attacks. (1 active companion at a time)",
    },
    "Arcanist": {
        "cost": 75,
        "icon": "🔮",
        "desc": "Fires an Aether Bolt (+2 + Level flat damage) every turn. (1 active companion at a time)",
    },
    "Scout": {
        "cost": 60,
        "icon": "🏹",
        "desc": "Boosts hit accuracy to 95% and adds critical strikes. (1 active companion at a time)",
    },
    "Cleric": {
        "cost": 80,
        "icon": "✨",
        "desc": "Restores +3 HP at the end of every combat turn. (1 active companion at a time)",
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
    "title": {
        "title": "CRIMSON AETHER",
        "subtitle": "New World Chronicle",
        "theme": "theme-void",
        "icon": "🗺️",
        "show_map": True,
        "interactive_map": False,
        "text": (
            "Welcome to Crimson Aether, {name} ({class_name}).\n\n"
            "Every territory can be explored in any order—enemies grow stronger as your Level rises.\n"
            "Enter your name and choose your class to begin."
        ),
        "requires_name": True,
        "choices": [
            {"label": "Open World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "world_map_hub": {
        "title": "Map of Crimson Aether",
        "subtitle": "Click a Region Pin or Town on the Map",
        "theme": "theme-tempestari",
        "icon": "🧭",
        "show_map": True,
        "interactive_map": True,
        "text": (
            "Click any region or town directly on the map to travel there, or visit the Guild to recruit an ally.\n"
            "Completed regions stay replayable for XP & Gold, while one-time region stat/skill rewards are already claimed.\n"
            "Current Threat Scaling: Level {level} (enemies scale to match your rank)."
        ),
        "choices": [
            {"label": "🏘️ Visit Cinderbrook Town", "next_scene": "cinderbrook_town", "travel": True},
            {"label": "🤝 Guild & Companions", "next_scene": "ally_guild"},
            {"label": "⛺ Rest at Camp (Full Heal)", "next_scene": "world_map_hub", "effects": {"heal_full": True}},
        ],
    },

    # --- TOWN & SHOP ---
    "cinderbrook_town": {
        "title": "Cinderbrook Market Town",
        "subtitle": "Outpost & Merchant Quarter",
        "theme": "theme-town",
        "icon": "🏘️",
        "text": (
            "Lanterns flicker above Cinderbrook's cobbled square. Merchants hawk remedies, tempered blades, and aether charms.\n"
            "You currently have {gold} Gold."
        ),
        "is_item_shop": True,
        "shop_items": [
            {
                "id": "aether_draught",
                "name": "Aether Draught",
                "cost": 25,
                "icon": "🧪",
                "repeatable": True,
                "desc": "Restores your HP to full immediately.",
                "effects": {"heal_full": True},
            },
            {
                "id": "iron_whetstone",
                "name": "Runed Whetstone",
                "cost": 65,
                "icon": "🗡️",
                "repeatable": False,
                "desc": "Permanently grants +1 Strength.",
                "effects": {"strength": 1},
            },
            {
                "id": "ward_buckler",
                "name": "Aether Ward Buckler",
                "cost": 65,
                "icon": "🛡️",
                "repeatable": False,
                "desc": "Permanently grants +1 Defence.",
                "effects": {"defence": 1},
            },
            {
                "id": "vitality_charm",
                "name": "Heartstone Charm",
                "cost": 80,
                "icon": "💎",
                "repeatable": False,
                "desc": "Permanently grants +5 Max HP and heals to full.",
                "effects": {"max_hp": 5, "heal_full": True},
            },
        ],
        "choices": [
            {"label": "🤝 Guild & Companions", "next_scene": "ally_guild"},
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },

    # --- SUNKEN SPIRE STORYLINE (NEW AREA) ---
    "sunken_spire_gate": {
        "title": "Threshold of the Sunken Spire",
        "subtitle": "Flooded Ruins — Act I",
        "theme": "theme-tempestari",
        "icon": "💠",
        "text": (
            "Half-submerged obelisks rise from a still mirror-lake. A dormant Aether Sentinel powers on as you step onto the causeway."
        ),
        "choices": [
            {"label": "Engage the Aether Sentinel", "start_combat": "tide_construct"},
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "spire_core": {
        "title": "The Resonant Sanctum",
        "subtitle": "Sunken Spire — Act II",
        "theme": "theme-tempestari",
        "icon": "🔮",
        "text": (
            "Inside the upper chamber, floating runes orbit a crystal pillar. Vaelis, the Spire Archon, manifests to guard the archive."
        ),
        "choices": [
            {"label": "Challenge Vaelis, Spire Archon", "start_combat": "spire_archon"},
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "spire_victory": {
        "title": "Master of the Sunken Spire",
        "subtitle": "Sunken Spire Complete",
        "theme": "theme-tempestari",
        "icon": "✨",
        "on_enter": {"max_hp": 5, "strength": 1, "heal_full": True},
        "text": (
            "The crystal archive hums in harmony. You claim aether-attuned plating (+5 Max HP, +1 STR) and recover full HP."
        ),
        "choices": [
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },

    # --- WATERWAYS STORYLINE ---
    "waterways_galleon": {
        "title": "The Crimson Galleon",
        "subtitle": "Central Waterways — Act I",
        "theme": "theme-tempestari",
        "icon": "⛵",
        "text": (
            "You board a weathered galleon anchored between the river forks. The captain points toward dark fins circling the western rapids.\n\n"
            "\"A River Serpent has blocked our supply route to the whirlpool. Clear the channel and the galleon's armory is yours.\""
        ),
        "choices": [
            {"label": "Hunt the River Serpent", "start_combat": "river_drake"},
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "waterways_whirlpool": {
        "title": "Eye of the Maelstrom",
        "subtitle": "Central Waterways — Act II",
        "theme": "theme-tempestari",
        "icon": "🌀",
        "text": (
            "With the rapids clear, the galleon sails into the roaring whirlpool at the heart of the basin.\n"
            "Something colossal rises from the abyssal current!"
        ),
        "choices": [
            {"label": "Face the Maelstrom Leviathan", "start_combat": "abyss_leviathan"},
            {"label": "Retreat to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "waterways_victory": {
        "title": "Master of the Tides",
        "subtitle": "Waterways Story Complete",
        "theme": "theme-tempestari",
        "icon": "🔱",
        "on_enter": {"defence": 1, "heal_full": True},
        "text": (
            "The Maelstrom Leviathan sinks into the deep. From the galleon's hold, you claim sea-forged plating (+1 DEF) and recover full HP."
        ),
        "choices": [
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },

    # --- DRAGON FIRE PEAKS STORYLINE ---
    "dragon_fire_peaks": {
        "title": "Dragon Fire Peaks",
        "subtitle": "Volcanic Highlands — Act I",
        "theme": "theme-danger",
        "icon": "🌋",
        "text": (
            "Cinders fall like snow across obsidian cliffs. Near the base of the caldera, an Ash Stalker ambushes a stranded smith."
        ),
        "choices": [
            {"label": "Defend the Smith (Fight Ash Stalker)", "start_combat": "ash_stalker"},
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "peaks_forge": {
        "title": "The Caldera Anvil",
        "subtitle": "Dragon Fire Peaks — Act II",
        "theme": "theme-danger",
        "icon": "⚒️",
        "text": (
            "Grateful for saving his life, the smith tempers your blade in dragonfire (+1 STR) and warns you that Ignis, the Cinder Wyrm, roosts above the crater."
        ),
        "on_enter": {"strength": 1},
        "choices": [
            {"label": "Ascend to Ignis's Roost", "start_combat": "magma_wyrm"},
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "peaks_victory": {
        "title": "Heart of Dragon Fire",
        "subtitle": "Dragon Fire Peaks Complete",
        "theme": "theme-danger",
        "icon": "🔥",
        "on_enter": {"skill1_name": "Ember Slash", "skdam1": 2, "heal_full": True},
        "text": (
            "Ignis collapses into the glowing magma. You absorb the caldera's flame—your basic attack evolves into 'Ember Slash' (2x damage)!"
        ),
        "choices": [
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },

    # --- SERPENT'S GROVE STORYLINE ---
    "serpents_grove": {
        "title": "Serpent's Grove",
        "subtitle": "Ancient Canopy — Act I",
        "theme": "theme-forest",
        "icon": "🌲",
        "text": (
            "Emerald mist coils between colossal roots. A corrupted Briar Fang lunges from the undergrowth to guard the inner glade."
        ),
        "choices": [
            {"label": "Fight the Briar Fang", "start_combat": "briar_fiend"},
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "grove_shrine": {
        "title": "The Rune Vortex",
        "subtitle": "Serpent's Grove — Act II",
        "theme": "theme-forest",
        "icon": "🌀",
        "text": (
            "At the base of the Great Tree, a swirling spirit vortex pulses with ancient energy. Elder Thornbound steps forward to test your worth."
        ),
        "choices": [
            {"label": "Challenge Elder Thornbound", "start_combat": "grove_warden"},
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "grove_victory": {
        "title": "Blessing of the Great Tree",
        "subtitle": "Serpent's Grove Complete",
        "theme": "theme-forest",
        "icon": "🌿",
        "on_enter": {"max_hp": 6, "heal_full": True},
        "text": (
            "The Great Tree accepts you as a guardian of the Grove, granting +6 Max HP and restoring your health completely."
        ),
        "choices": [
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },

    # --- SHADOW FELL STORYLINE ---
    "shadow_fell": {
        "title": "Shadow Fell",
        "subtitle": "Obsidian Bastion — Act I",
        "theme": "theme-castle",
        "icon": "🌑",
        "text": (
            "Lightning illuminates the jagged towers of Shadow Fell. Along the bridge, a Fell Stalker swoops down from the dark."
        ),
        "choices": [
            {"label": "Battle the Fell Stalker", "start_combat": "dusk_wraith"},
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "shadow_sanctum": {
        "title": "Throne of Eclipse",
        "subtitle": "Shadow Fell — Act II",
        "theme": "theme-castle",
        "icon": "👑",
        "text": (
            "Inside the citadel's obsidian hall, Malakor, the Dread Sovereign, draws a greatsword wreathed in violet flame."
        ),
        "choices": [
            {"label": "Duel Malakor, Dread Sovereign", "start_combat": "shadow_knight"},
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "shadow_victory": {
        "title": "Sovereign of Shadow Fell",
        "subtitle": "Shadow Fell Complete",
        "theme": "theme-castle",
        "icon": "⚔️",
        "on_enter": {"skill2_name": "Eclipse Cleave", "skdam2": 4, "heal_full": True},
        "text": (
            "Malakor kneels in defeat. You claim his dark relic, upgrading your charged skill to 'Eclipse Cleave' (4x damage)!"
        ),
        "choices": [
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },

    # --- MERCY STORYLINE ---
    "mercy_outskirts": {
        "title": "The Whispering Tombs",
        "subtitle": "Mercy — Act I",
        "theme": "theme-mountain",
        "icon": "🪦",
        "text": (
            "Outside the walled stronghold of Mercy, restless spirits drift among crumbling headstones. A Barrow Wraith blocks the gatehouse."
        ),
        "choices": [
            {"label": "Banish the Barrow Wraith", "start_combat": "grave_wraith"},
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "mercy_citadel": {
        "title": "Catacombs Beneath Mercy",
        "subtitle": "Mercy — Act II",
        "theme": "theme-town",
        "icon": "🏰",
        "text": (
            "The Watch Commander of Mercy thanks you for clearing the road, but begs you to descend into the crypts where the Bone Arbiter has awakened."
        ),
        "choices": [
            {"label": "Descend & Fight Bone Arbiter", "start_combat": "crypt_warden"},
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "mercy_victory": {
        "title": "Savior of Mercy",
        "subtitle": "Mercy Story Complete",
        "theme": "theme-town",
        "icon": "🛡️",
        "on_enter": {"defence": 1, "strength": 1, "heal_full": True},
        "text": (
            "Peace returns to Mercy. The citadel gifts you royal ward-armor (+1 DEF, +1 STR) and full restoration."
        ),
        "choices": [
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },

    # --- GUILD & GAME OVER ---
    "ally_guild": {
        "title": "Crimson Aether Guild",
        "subtitle": "Recruit Companion (1 Active at a Time)",
        "theme": "theme-town",
        "icon": "🤝",
        "text": (
            "Hire a companion to fight alongside you across Crimson Aether.\n"
            "Note: You can only have ONE active companion at a time—hiring a new one replaces your current ally."
        ),
        "is_party_shop": True,
        "choices": [
            {"label": "Back to World Map", "next_scene": "world_map_hub"},
        ],
    },
    "game_over": {
        "title": "Fallen in Crimson Aether",
        "subtitle": "Defeat",
        "theme": "theme-danger",
        "icon": "💀",
        "text": "Your strength gave out in the wilds of Crimson Aether.",
        "choices": [
            {"label": "Start New Chronicle", "reset": True},
        ],
    },
}
