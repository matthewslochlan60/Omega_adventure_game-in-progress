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
        "label": "🩸 Crimson Convergence",
        "next_scene": "finale_threshold",
        "completion_scene": "finale_epilogue",
        "x": 48,
        "y": 46,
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
            'Chronicle Keeper: "Three hundred years ago, the Six Wardens bound the Crimson Aether beneath anchor-seals across the realm. Tonight, red lightning splits the horizon once more."\n\n'
            '"Name yourself, {name}, choose the discipline of a {class_name}, and step onto the Shattered Causeway."'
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
            'Rowan: "Another soul drawn by the red sky? Good. Most travelers sprint straight into the wilds and end up feeding the crows before sundown."\n\n'
            "He gestures down the winding lantern-road toward warm amber lights in the valley below.\n"
            'Rowan: "Cinderbrook Town lies just down the Old King\'s Road. Speak with the townsfolk, gather coin, and learn why the seals are failing."'
        ),
        "choices": [
            {"label": "Ask Rowan About the Six Seals", "next_scene": "prologue_rifts_talk"},
            {"label": "Ask Rowan Who He Used to Be", "next_scene": "prologue_rowan_past"},
            {"label": "Walk the Old King's Road to Cinderbrook Town", "next_scene": "kings_road_ambush"},
            {"label": "Open World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "prologue_rifts_talk": {
        "title": "The Six Anchor-Seals",
        "subtitle": "Prologue — Lore & Counsel",
        "theme": "theme-void",
        "icon": "📜",
        "text": (
            "Rowan traces six points in the ash with the butt of his lantern staff.\n\n"
            'Rowan: "Dragon Fire Peaks, Serpent\'s Grove, the Central Waterways, Shadow Fell, Mercy, and the Sunken Spire. Each region holds a seal—and a guardian twisted by leaking Crimson Aether."\n\n'
            'Rowan: "They weren\'t always monsters, {name}. Speak with the locals in each region before drawing steel; you\'ll uncover what broke them—and how to survive them."'
        ),
        "choices": [
            {"label": "Ask Rowan About His Past", "next_scene": "prologue_rowan_past"},
            {"label": "Take the Old King's Road to Cinderbrook Town", "next_scene": "kings_road_ambush"},
            {"label": "Open World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "prologue_rowan_past": {
        "title": "The Last Lantern-Bearer",
        "subtitle": "Prologue — Quiet Confession",
        "theme": "theme-void",
        "icon": "🏮",
        "text": (
            "Rowan chuckles softly, tapping the brass casing of his lantern. Inside, a pale blue flame steadies against the crimson haze.\n\n"
            'Rowan: "I rode with the Concordat before it fractured. My sister Seraphina went into the Sunken Spire twenty years ago trying to mend the core—and never came back out."\n\n'
            'He looks up at you seriously: "If you reach the heart of the Spire, keep your wits sharp."'
        ),
        "choices": [
            {"label": "Travel to Cinderbrook Town", "next_scene": "kings_road_ambush"},
            {"label": "Open World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "kings_road_ambush": {
        "title": "The Old King's Road",
        "subtitle": "Prologue — Chapter II: Toll of Ash",
        "theme": "theme-mountain",
        "icon": "🛤️",
        "text": (
            "Halfway down the lantern-lit road to Cinderbrook, an overturned merchant wagon blocks the stone bridge. A deserter wearing a scorched crimson cloak steps out from behind the wheel, hand on a notched blade.\n\n"
            'Ash-Cloak Deserter: "Road\'s closed by order of the Sovereign\'s vanguard! Drop half your purse or leave your boots on the cobbles!"'
        ),
        "choices": [
            {"label": "Reason With Him ('Cinderbrook needs every fighter alive')", "next_scene": "road_ambush_parley"},
            {"label": "Draw Your Weapon & Clear the Bridge", "start_combat": "road_bandit"},
            {"label": "Slip Past to Cinderbrook Town", "next_scene": "cinderbrook_town", "travel": True},
        ],
    },
    "road_ambush_parley": {
        "title": "A Moment of Doubt",
        "subtitle": "The Old King's Road — Parley",
        "theme": "theme-mountain",
        "icon": "🗣️",
        "text": (
            "The deserter hesitates, glancing back toward the dark ridge of Shadow Fell.\n\n"
            'Ash-Cloak Deserter: "You think I chose this? Malakor\'s riders burned our outpost! Still... gold buys passage south, and I\'m not dying empty-handed."\n\n'
            "He raises his blade, though his guard looks shaken."
        ),
        "choices": [
            {"label": "Fight the Deserter", "start_combat": "road_bandit"},
            {"label": "Continue Into Cinderbrook Town", "next_scene": "cinderbrook_town", "travel": True},
        ],
    },
    "road_ambush_aftermath": {
        "title": "Bridge Cleared",
        "subtitle": "The Old King's Road — Chapter II Complete",
        "theme": "theme-town",
        "icon": "🏅",
        "on_enter": {"max_hp": 2, "heal_full": True},
        "text": (
            "The deserter drops his blade and bolts into the treeline, leaving behind a sealed supply satchel (+2 Max HP & full recovery).\n\n"
            "Just beyond the bridge, the warm lanterns and stone gatehouse of Cinderbrook Town welcome you inside."
        ),
        "choices": [
            {"label": "Enter Cinderbrook Market Square", "next_scene": "cinderbrook_town"},
        ],
    },

    # ================= WORLD MAP HUB =================
    "world_map_hub": {
        "title": "Map of Crimson Aether",
        "subtitle": "Click a Region Pin or Town on the Map",
        "theme": "theme-tempestari",
        "icon": "🧭",
        "show_map": True,
        "interactive_map": True,
        "text": (
            'Navigator\'s Note: "Select any marked region, the Crimson Convergence, or town pin on the map to journey there."\n'
            "Current Threat Scaling: Level {level} (enemies scale to match your rank)."
        ),
        "choices": [
            {"label": "🏘️ Enter Cinderbrook Town", "next_scene": "cinderbrook_town"},
            {"label": "🤝 Guild & Companions", "next_scene": "ally_guild"},
            {"label": "🩸 The Crimson Convergence (Finale)", "next_scene": "finale_threshold"},
            {"label": "⛺ Rest at Camp (Full Heal)", "next_scene": "world_map_hub", "effects": {"heal_full": True}},
        ],
    },

    # ================= CINDERBROOK TOWN =================
    "cinderbrook_town": {
        "title": "Cinderbrook Market Town",
        "subtitle": "Safe Haven, Rumors & Outfitter",
        "theme": "theme-town",
        "icon": "🏘️",
        "text": (
            "Lanterns swing gently above Cinderbrook's cobbled square. Refugees from the outer borders trade stories beside steaming soup cauldrons while merchants display tempered steel and aether charms.\n\n"
            "You currently carry {gold} Gold."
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
            {"label": "🍺 Visit Hearth & Lantern Inn (Mara)", "next_scene": "cinderbrook_innkeeper_talk"},
            {"label": "📖 Visit Chapel of Embers (Archivist Elira)", "next_scene": "cinderbrook_chapel_talk"},
            {"label": "📋 Read the Town Notice Board", "next_scene": "cinderbrook_notice_board"},
            {"label": "🤝 Guild & Companions", "next_scene": "ally_guild"},
            {"label": "🗺️ Open World Map", "next_scene": "world_map_hub"},
        ],
    },
    "cinderbrook_innkeeper_talk": {
        "title": "The Hearth & Lantern Inn",
        "subtitle": "Cinderbrook Town — Fireside Rumors",
        "theme": "theme-town",
        "icon": "🍺",
        "text": (
            "Innkeeper Mara slides a mug of spiced cider across the oak bar, lowering her voice as two riverboat captains argue by the hearth.\n\n"
            'Mara: "Captain Corvus\'s galleon is trapped in the Central Waterways—a Leviathan dragged two barges under last week. Meanwhile, refugees from Mercy say the dead won\'t stay buried beneath the citadel."\n\n'
            'She leans closer: "And if you\'re heading north toward Dragon Fire Peaks, tell Smith Gareth his daughter in Cinderbrook is safe."'
        ),
        "choices": [
            {"label": "Ask Mara About Shadow Fell", "next_scene": "cinderbrook_mara_shadow"},
            {"label": "Return to Cinderbrook Square", "next_scene": "cinderbrook_town"},
        ],
    },
    "cinderbrook_mara_shadow": {
        "title": "Whispers of Malakor",
        "subtitle": "The Hearth & Lantern Inn",
        "theme": "theme-town",
        "icon": "🕯️",
        "text": (
            "Mara glances toward the shuttered window.\n\n"
            'Mara: "Malakor used to be Commander of the Southern Watch. When the Crimson Aether bled into Shadow Fell, he locked the citadel gates and claimed the darkness would shield his men. Instead, it hollowed them out."'
        ),
        "choices": [
            {"label": "Return to Cinderbrook Square", "next_scene": "cinderbrook_town"},
            {"label": "Open World Map", "next_scene": "world_map_hub"},
        ],
    },
    "cinderbrook_chapel_talk": {
        "title": "The Chapel of Embers",
        "subtitle": "Cinderbrook Town — Archivist Elira",
        "theme": "theme-town",
        "icon": "📖",
        "text": (
            "Shelves of scorched star-charts line the quiet stone chapel. Archivist Elira looks up from a glowing brass astrolabe.\n\n"
            'Elira: "You carry the mark of someone who hasn\'t succumbed to the Aether\'s static, {name}. Every seal you restore weakens the rift at the Sunken Spire."\n\n'
            "She hands you a folded rubbing of the Spire's inner sanctum glyphs."
        ),
        "choices": [
            {"label": "Ask Elira About Vaelis & Seraphina", "next_scene": "cinderbrook_elira_lore"},
            {"label": "Return to Cinderbrook Square", "next_scene": "cinderbrook_town"},
        ],
    },
    "cinderbrook_elira_lore": {
        "title": "The Spire's True Purpose",
        "subtitle": "Chapel of Embers — Hidden History",
        "theme": "theme-town",
        "icon": "🔮",
        "text": (
            "Elira traces a diagram of a submerged tower.\n\n"
            'Elira: "The Sunken Spire wasn\'t built as a fortress—it was a pressure valve for the realm\'s magic. Archon Vaelis stayed behind to keep it balanced, while Seraphina tried to rewrite the seal entirely."'
        ),
        "choices": [
            {"label": "Return to Cinderbrook Square", "next_scene": "cinderbrook_town"},
            {"label": "Open World Map", "next_scene": "world_map_hub"},
        ],
    },
    "cinderbrook_notice_board": {
        "title": "Cinderbrook Bounty & Aid Board",
        "subtitle": "Regional Dispatches",
        "theme": "theme-town",
        "icon": "📋",
        "text": (
            "Pinned notices flutter in the breeze:\n"
            "• DRAGON FIRE PEAKS: Volcanic tremors threaten the caldera forge. Reward: Flame-tempered weapon infusion.\n"
            "• SERPENT'S GROVE: Corrupted briars choking the Great Tree's roots. Reward: Heartwood vitality blessing.\n"
            "• MERCY CITADEL: Watch Commander Vance requests immediate aid against the Barrow Wraiths."
        ),
        "choices": [
            {"label": "Return to Cinderbrook Square", "next_scene": "cinderbrook_town"},
            {"label": "Open World Map", "next_scene": "world_map_hub"},
        ],
    },

    # ================= SUNKEN SPIRE STORYLINE =================
    "sunken_spire_gate": {
        "title": "Threshold of the Sunken Spire",
        "subtitle": "Flooded Ruins — Act I: Mirror of Salt",
        "theme": "theme-tempestari",
        "icon": "💠",
        "text": (
            "Half-submerged obelisks rise from a glass-still saltwater lake. A stone archivist's inscription pulses faintly beside the causeway.\n\n"
            'Inscription: "Only those who remember why the tide was bound may ascend to the Resonant Sanctum." Ahead, an Aether Sentinel grinds to life.'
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
            "Faded reliefs depict two scholars standing before a crystal core—one holding a key of blue water, the other a shard of crimson glass.\n\n"
            "The Aether Sentinel hums louder, raising its stone shield as you step back onto the causeway."
        ),
        "choices": [
            {"label": "Engage the Aether Sentinel", "start_combat": "tide_construct"},
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "spire_echo_hall": {
        "title": "Hall of Echoing Tides",
        "subtitle": "Sunken Spire — Act II: Memory in Glass",
        "theme": "theme-tempestari",
        "icon": "🪞",
        "text": (
            "Beyond the shattered sentinel lies a flooded colonnade where ghostly blue projections replay an argument from twenty years ago.\n\n"
            'Echo of Seraphina: "If we leave the seal as it is, the outer borders will slowly starve of magic!"\n'
            'Echo of Vaelis: "And if you break the damper, Seraphina, the Aether will consume everything!"\n\n'
            "A spiral stair leads up to the Sanctum."
        ),
        "choices": [
            {"label": "Ascend to the Resonant Sanctum", "next_scene": "spire_core"},
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "spire_core": {
        "title": "The Resonant Sanctum",
        "subtitle": "Sunken Spire — Act III: The Keeper's Test",
        "theme": "theme-tempestari",
        "icon": "🔮",
        "text": (
            "Inside the upper chamber, floating runes orbit a cracked crystal pillar. Vaelis, the Spire Archon, steps into the light, armor scarred with blue and crimson veins.\n\n"
            'Vaelis: "I have held this fracture closed alone for twenty winters, {name}. If you mean to walk the deeper rifts, prove you won\'t shatter under their weight."'
        ),
        "choices": [
            {"label": "Tell Vaelis You Spoke With Rowan & Elira", "next_scene": "spire_vaelis_talk"},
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
            "Vaelis pauses, the harsh glow of his halberd dimming for a heartbeat.\n\n"
            'Vaelis: "Rowan still lives... and still keeps watch? Good. Then you know what Seraphina became when the core took her. Strike true—and earn the Spire\'s ward."'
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
            "Vaelis lowers his halberd as the crystal pillar settles into a steady azure hum.\n\n"
            'Vaelis: "The archive\'s ward is yours, {name}. When you are ready to confront Seraphina at the Crimson Convergence, the Spire will anchor you." (+5 Max HP, +1 STR, full heal).'
        ),
        "choices": [
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },

    # ================= WATERWAYS STORYLINE =================
    "waterways_galleon": {
        "title": "The Crimson Galleon",
        "subtitle": "Central Waterways — Act I: Stranded Fleet",
        "theme": "theme-tempestari",
        "icon": "⛵",
        "text": (
            "You board a weathered galleon anchored between river forks. Captain Corvus grips the wheel as dark fins circle the western rapids.\n\n"
            'Captain Corvus: "A River Serpent has choked our channel to the central basin. Clear the rapids and my crew will ferry you straight to the whirlpool\'s edge."'
        ),
        "choices": [
            {"label": "Ask Corvus About the Sunken Barges", "next_scene": "waterways_corvus_talk"},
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
            'Captain Corvus: "We were hauling ward-stones from Mercy to Cinderbrook when the river turned red overnight. Something down in the whirlpool is feeding on the sunken cargo."\n\n'
            "The lookout shouts from the crow's nest as the serpent breaches."
        ),
        "choices": [
            {"label": "Hunt the River Serpent", "start_combat": "river_drake"},
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "waterways_sunken_wreck": {
        "title": "The Half-Sunken Barge",
        "subtitle": "Central Waterways — Act II: Cargo of Wards",
        "theme": "theme-tempestari",
        "icon": "🧭",
        "text": (
            "With the serpent driven off, the galleon pulls alongside a splintered barge caught on a sandbar. Inside a watertight chest, you recover an intact river-chart and a sailor's logbook.\n\n"
            'Logbook: "The Leviathan isn\'t hunting ships—it\'s guarding the drowned seal-stone at the bottom of the whirlpool."'
        ),
        "choices": [
            {"label": "Sail Into the Eye of the Maelstrom", "next_scene": "waterways_whirlpool"},
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "waterways_whirlpool": {
        "title": "Eye of the Maelstrom",
        "subtitle": "Central Waterways — Act III: Abyssal Roar",
        "theme": "theme-tempestari",
        "icon": "🌀",
        "text": (
            "Timber groans as the galleon skirts the roaring funnel at the heart of the basin. Crimson light pulses beneath the churning water.\n\n"
            'Captain Corvus: "Hold fast to the rigging! It\'s breaching!"'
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
            "The Maelstrom Leviathan sinks into the deep, the whirlpool subsides, and the river seal shines steadily beneath the waves.\n\n"
            'Captain Corvus: "The trade lanes are open again, {name}!" You claim sea-forged plating (+1 DEF) and recover full HP.'
        ),
        "choices": [
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },

    # ================= DRAGON FIRE PEAKS STORYLINE =================
    "dragon_fire_peaks": {
        "title": "Dragon Fire Peaks",
        "subtitle": "Volcanic Highlands — Act I: Cinder Ridge",
        "theme": "theme-danger",
        "icon": "🌋",
        "text": (
            "Cinders drift like snow across jagged obsidian switchbacks. Near the lower vents, an Ash Stalker corners a broad-shouldered blacksmith beside a cooling anvil.\n\n"
            'Smith Gareth: "Watch your footing—my tongs are wedged in the slag and this beast has been circling since dawn!"'
        ),
        "choices": [
            {"label": "Call Out to Smith Gareth", "next_scene": "peaks_gareth_talk"},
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
            'Smith Gareth: "Ignis used to sleep peacefully beneath the caldera, keeping the forges warm for generations. Then a red fissure split the crater floor and drove the wyrm mad!"\n\n'
            "The Ash Stalker hisses and lunges through the smoke."
        ),
        "choices": [
            {"label": "Fight Ash Stalker", "start_combat": "ash_stalker"},
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "peaks_forge": {
        "title": "The Caldera Anvil",
        "subtitle": "Dragon Fire Peaks — Act II: Fire-Tempered",
        "theme": "theme-danger",
        "icon": "⚒️",
        "on_enter": {"strength": 1},
        "text": (
            "Grateful for saving his life—and relieved to hear his daughter is safe in Cinderbrook—Gareth quenches your weapon in dragonfire (+1 STR).\n\n"
            'Smith Gareth: "That edge will bite right through magma scale now. Ignis roosts just above the rim—end its suffering and seal the vent."'
        ),
        "choices": [
            {"label": "Ask Gareth About the Crater Seal", "next_scene": "peaks_crater_lore"},
            {"label": "Ascend to Ignis's Roost", "start_combat": "magma_wyrm"},
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "peaks_crater_lore": {
        "title": "Rim of the Caldera",
        "subtitle": "Dragon Fire Peaks — Act III: The Slumbering Wyrm",
        "theme": "theme-danger",
        "icon": "🐉",
        "text": (
            "Looking into the crater, you see a glowing rune-stone lodged between Ignis's ribs—a shard of Crimson Aether poisoning the ancient dragon's mind.\n\n"
            "Ignis spreads molten wings and roars, shaking loose a shower of sparks."
        ),
        "choices": [
            {"label": "Fight Ignis, Cinder Wyrm", "start_combat": "magma_wyrm"},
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
            "As Ignis falls, the corrupted shard shatters and the caldera's flame turns clean gold.\n\n"
            "Smith Gareth watches in awe as your weapon absorbs the hearth-fire—your basic attack evolves into 'Ember Slash' (2x damage)!"
        ),
        "choices": [
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },

    # ================= SERPENT'S GROVE STORYLINE =================
    "serpents_grove": {
        "title": "Serpent's Grove",
        "subtitle": "Ancient Canopy — Act I: Tangled Boughs",
        "theme": "theme-forest",
        "icon": "🌲",
        "text": (
            "Emerald mist coils between colossal roots older than any kingdom. A grove-keeper's warning charm hangs torn from a mossy branch.\n\n"
            "A corrupted Briar Fang uncoils from the undergrowth, blocking the lantern path toward the Great Tree."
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
            'Leaves rustle without wind as a chorus of forest spirits murmurs through the bark: "The Elder\'s roots drank crimson rain from the north... he cannot tell friend from blight."\n\n'
            "The Briar Fang lunges from the ferns."
        ),
        "choices": [
            {"label": "Fight the Briar Fang", "start_combat": "briar_fiend"},
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "grove_hermit_camp": {
        "title": "The Moss-Cloaked Hermit",
        "subtitle": "Serpent's Grove — Act II: Keeper of Roots",
        "theme": "theme-forest",
        "icon": "🌿",
        "text": (
            "Beyond the briar thicket sits Sylas, an elderly herbalist tending glowing silver saplings.\n\n"
            'Sylas: "Bless the wind, someone made it through! Elder Thornbound is tearing up the heartwood shrine in a fever. Cut away the corrupted bark and he\'ll come back to himself."'
        ),
        "choices": [
            {"label": "Proceed to the Rune Vortex", "next_scene": "grove_shrine"},
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "grove_shrine": {
        "title": "The Rune Vortex",
        "subtitle": "Serpent's Grove — Act III: Heartwood Trial",
        "theme": "theme-forest",
        "icon": "🌀",
        "text": (
            "At the base of the Great Tree, a swirling spirit vortex pulses with ancient green and crimson light. Elder Thornbound steps forward, massive branches creaking.\n\n"
            'Elder Thornbound: "Steel and ash... all visitors bring ruin. Prove your heart beats in rhythm with the grove, {name}!"'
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
            "The crimson thorns wither away and Elder Thornbound dips his boughs in gratitude.\n\n"
            'Elder Thornbound: "My mind is clear once more, traveler." The Great Tree grants you +6 Max HP and restores your health completely.'
        ),
        "choices": [
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },

    # ================= SHADOW FELL STORYLINE =================
    "shadow_fell": {
        "title": "Shadow Fell",
        "subtitle": "Obsidian Bastion — Act I: The Shattered Bridge",
        "theme": "theme-castle",
        "icon": "🌑",
        "text": (
            "Violet lightning illuminates the jagged towers of Shadow Fell. A scout's battered journal lies wedged beneath a fallen gargoyle.\n\n"
            'Journal Entry: "Malakor sealed the inner keep after the rift opened—he thinks he\'s still defending the border." A Fell Stalker swoops down from the battlements.'
        ),
        "choices": [
            {"label": "Read the Rest of the Journal", "next_scene": "shadow_lore_talk"},
            {"label": "Battle the Fell Stalker", "start_combat": "dusk_wraith"},
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "shadow_lore_talk": {
        "title": "Notes in the Ash",
        "subtitle": "Shadow Fell — Scout's Last Entry",
        "theme": "theme-castle",
        "icon": "🕯️",
        "text": (
            'The final page is stained with soot: "If anyone reaches the Throne of Eclipse, tell Malakor the war ended years ago. Only an honorable duel will break the curse on his blade."\n\n'
            "The Fell Stalker lands silently on the parapet ahead."
        ),
        "choices": [
            {"label": "Battle the Fell Stalker", "start_combat": "dusk_wraith"},
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "shadow_prisoner_cell": {
        "title": "The Obsidian Armory",
        "subtitle": "Shadow Fell — Act II: Banners of the Watch",
        "theme": "theme-castle",
        "icon": "🏴",
        "text": (
            "Inside the outer gatehouse, faded blue-and-gold banners of the Southern Watch hang tattered beside blackened shields. A dying brazier casts long shadows toward the throne room doors.\n\n"
            "Through the iron doors, heavy armored footsteps echo slowly across stone."
        ),
        "choices": [
            {"label": "Enter the Throne of Eclipse", "next_scene": "shadow_sanctum"},
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "shadow_sanctum": {
        "title": "Throne of Eclipse",
        "subtitle": "Shadow Fell — Act III: The Fallen Commander",
        "theme": "theme-castle",
        "icon": "👑",
        "text": (
            "Inside the obsidian hall, Malakor, the Dread Sovereign, rises from his throne, gripping a greatsword wreathed in violet flame.\n\n"
            'Malakor: "Another intruder sent to breach my wall? While I breathe, nothing crosses Shadow Fell!"'
        ),
        "choices": [
            {"label": "Speak to Him as a Commander of the Watch", "next_scene": "shadow_malakor_talk"},
            {"label": "Duel Malakor, Dread Sovereign", "start_combat": "shadow_knight"},
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "shadow_malakor_talk": {
        "title": "Oath of the Southern Watch",
        "subtitle": "Shadow Fell — Throne Room",
        "theme": "theme-castle",
        "icon": "⚔️",
        "text": (
            "Malakor freezes, staring at the old Watch salute.\n\n"
            'Malakor: "The Watch... Cinderbrook still stands? Then release me from this shadow, warrior. Give me a clean death on steel!"'
        ),
        "choices": [
            {"label": "Grant Malakor an Honorable Duel", "start_combat": "shadow_knight"},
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
            "Malakor drops to one knee as the violet flames dissolve into silver mist.\n\n"
            'Malakor: "Protect the realm I could not, {name}." Your charged skill upgrades to \'Eclipse Cleave\' (4x damage)!'
        ),
        "choices": [
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },

    # ================= MERCY STORYLINE =================
    "mercy_outskirts": {
        "title": "The Whispering Tombs",
        "subtitle": "Mercy — Act I: Barrow Fog",
        "theme": "theme-mountain",
        "icon": "🪦",
        "text": (
            "Outside the walled stronghold of Mercy, pale spirits drift among crumbling headstones. Lanterns on the gatehouse flicker wildly as a Barrow Wraith bars the road."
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
            'A hollow murmur drifts from the memorial stones: "We guarded Mercy in life, yet the Bone Arbiter wakes us against our will..."\n\n'
            "The Barrow Wraith surges forward out of the mist."
        ),
        "choices": [
            {"label": "Banish the Barrow Wraith", "start_combat": "grave_wraith"},
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "mercy_citadel": {
        "title": "Courtyard of Mercy",
        "subtitle": "Mercy — Act II: Siege From Below",
        "theme": "theme-town",
        "icon": "🏰",
        "text": (
            "Watch Commander Vance meets you inside the courtyard, bloodied spear in hand, surrounded by exhausted militia.\n\n"
            'Commander Vance: "Bless you for breaking the blockade, {name}. The Bone Arbiter has risen in the royal catacombs beneath us—if the crypt seal breaks, the whole town falls."'
        ),
        "choices": [
            {"label": "Ask Vance About the Royal Catacombs", "next_scene": "mercy_vance_talk"},
            {"label": "Descend & Fight Bone Arbiter", "start_combat": "crypt_warden"},
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },
    "mercy_vance_talk": {
        "title": "Steps to the Undercroft",
        "subtitle": "Mercy — Commander's Briefing",
        "theme": "theme-town",
        "icon": "🛡️",
        "text": (
            'Commander Vance: "The Arbiter was Mercy\'s first judge centuries ago. Crimson Aether seeped into the crypt and twisted his oath into wrath. Strike fast and don\'t let him wear you down."'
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
            "The Bone Arbiter shatters into harmless dust, and the restless spirits in the yard bow before fading into peace.\n\n"
            'Commander Vance: "Mercy stands because of you, {name}." You receive royal ward-armor (+1 DEF, +1 STR) and full restoration.'
        ),
        "choices": [
            {"label": "Return to World Map", "next_scene": "world_map_hub", "travel": True},
        ],
    },

    # ================= FINALE STORYLINE =================
    "finale_threshold": {
        "title": "The Crimson Convergence",
        "subtitle": "Finale — Chapter I: Where Six Currents Meet",
        "theme": "theme-void",
        "icon": "🩸",
        "text": (
            "Beneath the center of the valley, six ley-lines of light converge upon a suspended rift of crimson crystal. Rowan stands at the brink, his blue lantern shining brighter than ever.\n\n"
            'Rowan: "You\'ve walked the borders and heard the realm\'s truth, {name}. Seraphina waits inside the rift—she believes only remaking the world in Crimson Aether can save it."'
        ),
        "choices": [
            {"label": "Step Into the Rift With Rowan", "next_scene": "finale_confrontation"},
            {"label": "Return to World Map", "next_scene": "world_map_hub"},
        ],
    },
    "finale_confrontation": {
        "title": "Heart of the Fracture",
        "subtitle": "Finale — Chapter II: The Vessel's Choice",
        "theme": "theme-danger",
        "icon": "👑",
        "text": (
            "Suspended amidst orbiting shards of crimson glass, Seraphina turns toward you and Rowan.\n\n"
            'Seraphina: "Look at what the old seals wrought, brother—decay and fear! With the Fracture unbound, no mortal will ever wither again!"\n\n'
            'Rowan: "Look around you, Seraphina—it\'s burning everything we swore to protect!"'
        ),
        "choices": [
            {"label": "Stand With Rowan & Seal the Fracture", "start_combat": "crimson_avatar"},
            {"label": "Return to World Map", "next_scene": "world_map_hub"},
        ],
    },
    "finale_epilogue": {
        "title": "Dawn Over Crimson Aether",
        "subtitle": "Epilogue — A Realm Renewed",
        "theme": "theme-tempestari",
        "icon": "🌅",
        "on_enter": {"heal_full": True},
        "text": (
            "As the crimson crystal shatters, a wave of warm dawn light sweeps across Dragon Fire Peaks, Serpent's Grove, the Waterways, Shadow Fell, Mercy, and the Sunken Spire.\n\n"
            "Rowan kneels beside his exhausted sister as the red sky clears to blue.\n"
            'Rowan: "It\'s over, {name}. The seals hold—and Cinderbrook will sing of the traveler who listened before striking."'
        ),
        "choices": [
            {"label": "Continue Exploring the Realm", "next_scene": "world_map_hub"},
            {"label": "Begin a New Chronicle", "reset": True},
        ],
    },

    # ================= GUILD & GAME OVER =================
    "ally_guild": {
        "title": "Crimson Aether Guild",
        "subtitle": "Recruit & Stack Companions",
        "theme": "theme-town",
        "icon": "🤝",
        "text": (
            "Guildmaster Lyra leans over a war-table covered in scouting reports.\n\n"
            'Guildmaster Lyra: "No sense facing the border guardians alone, {name}. Hire as many companions as your purse allows—their skills stack together in battle."'
        ),
        "is_party_shop": True,
        "choices": [
            {"label": "🏘️ Return to Cinderbrook Town", "next_scene": "cinderbrook_town"},
            {"label": "🗺️ Back to World Map", "next_scene": "world_map_hub"},
        ],
    },
    "game_over": {
        "title": "Fallen in Crimson Aether",
        "subtitle": "Defeat",
        "theme": "theme-danger",
        "icon": "💀",
        "text": (
            "Rowan's blue lantern flickers beside you in the gathering ash.\n\n"
            'Rowan: "Even the sharpest blade dulls if pressed too soon, {name}. Catch your breath—and begin anew when you\'re ready."'
        ),
        "choices": [
            {"label": "Start New Chronicle", "reset": True},
        ],
    },
}
