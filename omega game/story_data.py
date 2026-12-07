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

    # Sunken Spire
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
    "title": {
        "title": "CRIMSON AETHER",
        "subtitle": "New World Chronicle",
        "theme": "theme-void",
        "icon": "🗺️",
        "show_map": True,
        "interactive_map": False,
        "text": (
            "Chronicle Keeper: \"The Crimson Aether fractures whenever old seals weaken, {name}. As a {class_name}, your choices decide which ruins stay standing.\"\n\n"
            "Enter your name, pick your class, and step into the realm."
        ),
        "requires_name": True,
        "choices": [
            {"label": "Step Into Crimson Aether", "next_scene": "prologue_arrival"},
            {"label": "Open World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "prologue_arrival": {
        "title": "The Shattered Causeway",
        "subtitle": "Prologue — Voices in the Mist",
        "theme": "theme-void",
        "icon": "🕯️",
        "text": (
            "An old lantern-bearer named Rowan leans against a cracked milestone overlooking the valley.\n\n"
            "Rowan: \"Most travelers rush straight into the wilds and learn the hard way. Cinderbrook Town sits southeast for supplies, the Guild recruits allies, and each region holds its own guardian.\""
        ),
        "choices": [
            {"label": "Ask Rowan about the Crimson Rifts", "next_scene": "prologue_rifts_talk"},
            {"label": "Head to Cinderbrook Town First", "next_scene": "cinderbrook_town", "travel": True},
            {"label": "Open World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "prologue_rifts_talk": {
        "title": "Rowan's Warning",
        "subtitle": "Prologue — Lore & Counsel",
        "theme": "theme-void",
        "icon": "📜",
        "text": (
            "Rowan lowers his lantern toward the distant peaks and sunken towers.\n\n"
            "Rowan: \"Dragon Fire Peaks, Serpent's Grove, the Waterways, Shadow Fell, Mercy, and the Sunken Spire—none of them forgive carelessness. Speak with the locals before drawing steel; you'll see what's really going on.\""
        ),
        "choices": [
            {"label": "Open World Map", "next_scene": "world_map_hub", "travel": True},
            {"label": "Visit Cinderbrook Town", "next_scene": "cinderbrook_town", "travel": True},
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
            "Navigator's Note: \"Pick any marked region or town on the map to travel there.\"\n"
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
            {"label": "💬 Talk to Innkeeper Mara", "next_scene": "cinderbrook_innkeeper_talk"},
            {"label": "🤝 Guild & Companions", "next_scene": "ally_guild"},
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "cinderbrook_innkeeper_talk": {
        "title": "The Hearth & Lantern Inn",
        "subtitle": "Cinderbrook Town — Rumors by the Fire",
        "theme": "theme-town",
        "icon": "🍺",
        "text": (
            "Mara wipes down a wooden counter as rain taps the shutters.\n\n"
            "Mara: \"Sailors from the Waterways swear a Leviathan took the whirlpool, while scholars whisper the Sunken Spire's archon woke when the tide dropped. If you're heading into the catacombs under Mercy, bring plenty of nerve.\""
        ),
        "choices": [
            {"label": "Back to Market Square", "next_scene": "cinderbrook_town"},
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },

    # --- SUNKEN SPIRE STORYLINE ---
    "sunken_spire_gate": {
        "title": "Threshold of the Sunken Spire",
        "subtitle": "Flooded Ruins — Act I",
        "theme": "theme-tempestari",
        "icon": "💠",
        "text": (
            "Half-submerged obelisks rise from a still mirror-lake. A stone archivist's inscription glows faintly near the bridge.\n\n"
            "Inscription: \"Only those who strike true through shifting currents reach the Resonant Sanctum.\" Ahead, an Aether Sentinel locks onto your footsteps."
        ),
        "choices": [
            {"label": "Inspect the Ruined Obelisks", "next_scene": "spire_lore_talk"},
            {"label": "Engage the Aether Sentinel", "start_combat": "tide_construct"},
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "spire_lore_talk": {
        "title": "Carvings of the Tide-Scribes",
        "subtitle": "Sunken Spire — Forgotten Archive",
        "theme": "theme-tempestari",
        "icon": "📖",
        "text": (
            "Faded glyphs trace how the Spire once channeled aether from the sea floor before a surge pulled the upper tiers under.\n\n"
            "The Aether Sentinel hums louder, raising its stone shield as you step back toward the causeway."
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
            "Inside the upper chamber, floating runes orbit a crystal pillar. Vaelis, the Spire Archon, steps into the light.\n\n"
            "Vaelis: \"This archive was sealed to keep the Aether from boiling over. Prove you can command that power without breaking.\""
        ),
        "choices": [
            {"label": "Parley with Vaelis", "next_scene": "spire_vaelis_talk"},
            {"label": "Challenge Vaelis, Spire Archon", "start_combat": "spire_archon"},
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "spire_vaelis_talk": {
        "title": "Words Before the Archon",
        "subtitle": "Sunken Spire — Sanctum",
        "theme": "theme-tempestari",
        "icon": "💠",
        "text": (
            "Vaelis: \"Every relic you carry remembers the hand that wielded it. Show me your resolve.\"\n\n"
            "Aether arcs across the chamber floor as the Archon takes stance."
        ),
        "choices": [
            {"label": "Fight Vaelis, Spire Archon", "start_combat": "spire_archon"},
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
            "Vaelis bows as the crystal pillar settles into a steady glow.\n\n"
            "Vaelis: \"The archive's ward is yours, {name}.\" You claim aether-attuned plating (+5 Max HP, +1 STR) and recover full HP."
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
            "You board a weathered galleon anchored between the river forks. Captain Corvus grips the helm as dark fins circle the western rapids.\n\n"
            "Captain Corvus: \"A River Serpent has blocked our supply route to the whirlpool. Clear the channel and the galleon's armory is yours.\""
        ),
        "choices": [
            {"label": "Ask Corvus About the Crew", "next_scene": "waterways_corvus_talk"},
            {"label": "Hunt the River Serpent", "start_combat": "river_drake"},
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "waterways_corvus_talk": {
        "title": "Deck of the Crimson Galleon",
        "subtitle": "Central Waterways — Crew Briefing",
        "theme": "theme-tempestari",
        "icon": "⚓",
        "text": (
            "Captain Corvus: \"We've sailed these channels for ten winters. The serpent came up right after the whirlpool started pulling driftwood under.\"\n\n"
            "The lookout shouts from the rigging as the serpent breaks surface."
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
            "With the rapids clear, the galleon sails into the roaring whirlpool at the heart of the basin.\n\n"
            "Captain Corvus: \"Hold fast! Something colossal is rising from the abyssal current!\""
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
            "The Maelstrom Leviathan sinks into the deep and the waters calm.\n\n"
            "Captain Corvus: \"You saved the river trade today.\" You claim sea-forged plating (+1 DEF) and recover full HP."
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
            "Cinders fall like snow across obsidian cliffs. Near the base of the caldera, an Ash Stalker corners a stranded smith.\n\n"
            "Smith Gareth: \"Watch the heat—my hammer's stuck in the slag and this thing's been circling for an hour!\""
        ),
        "choices": [
            {"label": "Check on Smith Gareth", "next_scene": "peaks_gareth_talk"},
            {"label": "Defend the Smith (Fight Ash Stalker)", "start_combat": "ash_stalker"},
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "peaks_gareth_talk": {
        "title": "Ash-Choked Foothills",
        "subtitle": "Dragon Fire Peaks — Word from the Smith",
        "theme": "theme-danger",
        "icon": "⚒️",
        "text": (
            "Smith Gareth: \"Ignis woke up when the vents shifted this week. Keep your guard up—claws like these leave deep scars.\"\n\n"
            "The Ash Stalker hisses and lunges out of the smoke."
        ),
        "choices": [
            {"label": "Fight Ash Stalker", "start_combat": "ash_stalker"},
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "peaks_forge": {
        "title": "The Caldera Anvil",
        "subtitle": "Dragon Fire Peaks — Act II",
        "theme": "theme-danger",
        "icon": "⚒️",
        "text": (
            "Grateful for saving his life, Gareth tempers your blade in dragonfire (+1 STR).\n\n"
            "Smith Gareth: \"Ignis, the Cinder Wyrm, roosts right above the crater. Don't let it catch you off guard.\""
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
            "Emerald mist coils between colossal roots. A grove-keeper's warning charm hangs torn from a mossy branch.\n\n"
            "A corrupted Briar Fang uncoils from the undergrowth, blocking the path to the Great Tree."
        ),
        "choices": [
            {"label": "Listen to the Whispering Canopy", "next_scene": "grove_lore_talk"},
            {"label": "Fight the Briar Fang", "start_combat": "briar_fiend"},
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "grove_lore_talk": {
        "title": "Beneath the Ancient Boughs",
        "subtitle": "Serpent's Grove — Spirit Echo",
        "theme": "theme-forest",
        "icon": "🍃",
        "text": (
            "Leaves rustle without wind as a faint voice echoes through the roots: \"The Elder tests every visitor before granting passage to the heartwood.\"\n\n"
            "The Briar Fang bares its fangs ahead."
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
            "At the base of the Great Tree, a swirling spirit vortex pulses with ancient energy. Elder Thornbound steps forward.\n\n"
            "Elder Thornbound: \"Few walk these roots with steady intent. Show me your strength, {name}.\""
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
            "Elder Thornbound dips his boughs in respect. The Great Tree grants you +6 Max HP and restores your health completely."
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
            "Lightning illuminates the jagged towers of Shadow Fell. A scout's battered journal lies near the shattered bridge.\n\n"
            "Journal Entry: \"Malakor commands the throne room—never turn your back in the dark.\" A Fell Stalker swoops down from above."
        ),
        "choices": [
            {"label": "Read the Rest of the Journal", "next_scene": "shadow_lore_talk"},
            {"label": "Battle the Fell Stalker", "start_combat": "dusk_wraith"},
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "shadow_lore_talk": {
        "title": "The Shattered Bridge",
        "subtitle": "Shadow Fell — Scout's Notes",
        "theme": "theme-castle",
        "icon": "🕯️",
        "text": (
            "The final line reads: \"His eclipse blade strikes hardest when you hesitate.\"\n\n"
            "The Fell Stalker lands silently on the stone ahead."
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
            "Inside the citadel's obsidian hall, Malakor, the Dread Sovereign, rises from his throne.\n\n"
            "Malakor: \"Another wanderer chasing light through the ash. Let us see how long yours lasts.\""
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
            "Malakor drops to one knee as the violet flames fade.\n\n"
            "Malakor: \"Take the blade then—and bear its weight.\" Your charged skill upgrades to 'Eclipse Cleave' (4x damage)!"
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
            "Outside the walled stronghold of Mercy, restless spirits drift among crumbling headstones. A Barrow Wraith bars the gatehouse."
        ),
        "choices": [
            {"label": "Listen to the Spirits by the Gate", "next_scene": "mercy_spirits_talk"},
            {"label": "Banish the Barrow Wraith", "start_combat": "grave_wraith"},
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "mercy_spirits_talk": {
        "title": "Voices of the Old Gate",
        "subtitle": "Mercy — Outskirts",
        "theme": "theme-mountain",
        "icon": "👻",
        "text": (
            "A hollow murmur drifts from the stones: \"The Arbiter beneath the crypts judges every step into the dark.\"\n\n"
            "The Barrow Wraith rises to block the road."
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
            "Watch Commander Vance meets you inside the courtyard, gripping his spear.\n\n"
            "Commander Vance: \"Thanks for clearing the gate, {name}, but the Bone Arbiter has stirred below the catacombs. I need someone who can put it down for good.\""
        ),
        "choices": [
            {"label": "Ask Vance About the Catacombs", "next_scene": "mercy_vance_talk"},
            {"label": "Descend & Fight Bone Arbiter", "start_combat": "crypt_warden"},
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "mercy_vance_talk": {
        "title": "Courtyard of Mercy",
        "subtitle": "Mercy — Commander's Briefing",
        "theme": "theme-town",
        "icon": "🛡️",
        "text": (
            "Commander Vance: \"Our patrols sealed the upper stairs, but the crypt doors won't hold much longer. Watch your health down there.\"\n\n"
            "The stone steps lead straight into the dark."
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
            "The Bone Arbiter shatters and quiet settles back over Mercy.\n\n"
            "Commander Vance: \"Mercy owes you a debt, {name}.\" You receive royal ward-armor (+1 DEF, +1 STR) and full restoration."
        ),
        "choices": [
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },

    # --- GUILD & GAME OVER ---
    "ally_guild": {
        "title": "Crimson Aether Guild",
        "subtitle": "Recruit & Stack Companions",
        "theme": "theme-town",
        "icon": "🤝",
        "text": (
            "Guildmaster Lyra: \"Want extra blades, wards, or healing in your corner? Hire as many companions as your purse allows—their effects stack.\""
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
        "text": (
            "Rowan's lantern flickers beside you in the fading light.\n\n"
            "Rowan: \"Even the best fall once or twice out here. Ready to start a fresh chronicle?\""
        ),
        "choices": [
            {"label": "Start New Chronicle", "reset": True},
        ],
    },
}
