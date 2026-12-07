const SAVES_STORE_KEY = "crimson_aether_save_slots_v1";
const LEGACY_SAVE_KEY = "crimson_aether_save_v2";
const INSTANCE_STORAGE_KEY = "crimson_aether_instance_id_v1";
const SAVE_SLOT_COUNT = 3;

const CLASS_FALLBACK_ICONS = {
  vanguard: "🛡️",
  arcanist: "🔮",
  ranger: "🏹",
};

let lastLoggedTurnSignature = "";
let isTraveling = false;
let slotPanelMode = null; // "save" | "load" | null

function getInstanceId() {
  let id = sessionStorage.getItem(INSTANCE_STORAGE_KEY) || localStorage.getItem(INSTANCE_STORAGE_KEY);
  if (!id) {
    id = (window.crypto && crypto.randomUUID ? crypto.randomUUID() : String(Date.now()) + "_" + Math.random().toString(36).slice(2, 10));
  }
  sessionStorage.setItem(INSTANCE_STORAGE_KEY, id);
  localStorage.setItem(INSTANCE_STORAGE_KEY, id);
  return id;
}

function storeInstanceId(id) {
  if (!id) return;
  sessionStorage.setItem(INSTANCE_STORAGE_KEY, id);
  localStorage.setItem(INSTANCE_STORAGE_KEY, id);
}

async function apiFetch(url, options = {}) {
  const headers = {
    ...(options.headers || {}),
    "X-Instance-Id": getInstanceId(),
  };
  const res = await fetch(url, { ...options, headers });
  const headerId = res.headers.get("X-Instance-Id");
  if (headerId) {
    storeInstanceId(headerId);
  }
  return res;
}

function loadAllSlots() {
  let slots = {};
  try {
    const raw = localStorage.getItem(SAVES_STORE_KEY);
    if (raw) {
      slots = JSON.parse(raw) || {};
    }
  } catch (_) {
    slots = {};
  }

  // Migrate legacy single save into Slot 1 if present and Slot 1 is empty
  if (!slots["1"]) {
    try {
      const legacyRaw = localStorage.getItem(LEGACY_SAVE_KEY);
      if (legacyRaw) {
        const legacyData = JSON.parse(legacyRaw);
        if (legacyData && legacyData.player && legacyData.scene_id) {
          slots["1"] = {
            slot: 1,
            saved_at: new Date().toLocaleString(),
            data: legacyData,
          };
          localStorage.setItem(SAVES_STORE_KEY, JSON.stringify(slots));
        }
      }
    } catch (_) {}
  }

  return slots;
}

function writeAllSlots(slots) {
  localStorage.setItem(SAVES_STORE_KEY, JSON.stringify(slots));
}

function showToast(msg) {
  const el = document.getElementById("status-toast");
  if (!el) return;
  el.textContent = msg;
  clearTimeout(el._timer);
  el._timer = setTimeout(() => {
    el.textContent = "";
  }, 2400);
}

function playTravelTransition(destinationLabel, callback) {
  if (isTraveling) return;
  isTraveling = true;

  const overlay = document.getElementById("travel-overlay");
  const label = document.getElementById("travel-label");
  const runner = document.getElementById("travel-runner");

  label.textContent = `Traveling to ${destinationLabel}...`;
  overlay.classList.remove("hidden");

  runner.classList.remove("running");
  void runner.offsetWidth;
  runner.classList.add("running");

  setTimeout(async () => {
    await callback();
    overlay.classList.add("hidden");
    runner.classList.remove("running");
    isTraveling = false;
  }, 1350);
}

function triggerPopup(popupId, cardId, text, cssClass, animClass) {
  const popup = document.getElementById(popupId);
  const card = document.getElementById(cardId);
  if (!popup || !card) return;

  popup.textContent = text;
  popup.className = `damage-popup ${cssClass}`;
  void popup.offsetWidth;
  popup.classList.add("show");

  if (animClass) {
    card.classList.remove(animClass);
    void card.offsetWidth;
    card.classList.add(animClass);
    setTimeout(() => card.classList.remove(animClass), 400);
  }
}

function animateCombatLogs(combatLog) {
  if (!Array.isArray(combatLog) || combatLog.length === 0) return;
  const sig = combatLog.join("|");
  if (sig === lastLoggedTurnSignature) return;
  lastLoggedTurnSignature = sig;

  for (const line of combatLog) {
    if (line.includes("missed")) {
      triggerPopup("enemy-popup", "enemy-card", "MISS", "popup-miss", null);
    } else if (line.includes("CRITICAL HIT")) {
      const m = line.match(/dealt (\d+) damage/);
      triggerPopup("enemy-popup", "enemy-card", `CRIT -${m ? m[1] : "?"}!`, "popup-crit", "hit-shake");
    } else if (line.includes(" hit ") && line.includes(" for ")) {
      const m = line.match(/for (\d+) damage/);
      triggerPopup("enemy-popup", "enemy-card", `-${m ? m[1] : "?"}`, "popup-dmg", "hit-shake");
    } else if (line.includes("Aether Bolt")) {
      const m = line.match(/for (\d+) bonus damage/);
      triggerPopup("enemy-popup", "enemy-card", `+${m ? m[1] : "2"} AETHER`, "popup-crit", "hit-shake");
    }

    if (line.includes(" hits you for ")) {
      const m = line.match(/for (\d+) damage/);
      triggerPopup("player-popup", "player-card", `-${m ? m[1] : "?"}`, "popup-dmg", "hit-shake");
    }

    if (line.includes("restores ") && line.includes(" HP")) {
      const m = line.match(/restores (\d+) HP/);
      triggerPopup("player-popup", "player-card", `+${m ? m[1] : "3"} HP`, "popup-heal", "heal-flash");
    }
  }
}

function syncCharacterSprite(imgId, fallbackId, player) {
  const img = document.getElementById(imgId);
  if (!img) return;
  const classKey = (player && player.class_key) || "vanguard";
  const spriteRel = (player && player.sprite) || `images/${classKey}.png`;

  let fallbackEl = fallbackId ? document.getElementById(fallbackId) : null;
  if (!fallbackEl && img.parentElement) {
    fallbackEl = img.parentElement.querySelector(".sprite-fallback");
  }

  img.classList.remove("hidden");
  if (fallbackEl) {
    fallbackEl.classList.add("hidden");
    fallbackEl.textContent = CLASS_FALLBACK_ICONS[classKey] || "🧙‍♂️";
  }

  img.onerror = () => {
    img.classList.add("hidden");
    if (fallbackEl) {
      fallbackEl.textContent = CLASS_FALLBACK_ICONS[classKey] || "🧙‍♂️";
      fallbackEl.classList.remove("hidden");
    }
  };
  img.src = `/static/${spriteRel}`;
  img.alt = (player && player.class_name) || "Character";
}

async function sendAction(payload) {
  const res = await apiFetch("/api/action", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  const state = await res.json();
  renderState(state);
}

async function selectClass(classKey) {
  await sendAction({ type: "set_class", class_key: classKey, heal_full: true });
}

function closeSlotsPanel() {
  slotPanelMode = null;
  const panel = document.getElementById("save-slots-panel");
  if (panel) panel.classList.add("hidden");
}

function renderSlotsPanel() {
  const panel = document.getElementById("save-slots-panel");
  const titleEl = document.getElementById("save-slots-title");
  const gridEl = document.getElementById("save-slots-grid");
  if (!panel || !titleEl || !gridEl || !slotPanelMode) return;

  const slots = loadAllSlots();
  titleEl.textContent = slotPanelMode === "save" ? "Choose a Save Slot" : "Choose a Slot to Load";
  gridEl.innerHTML = "";

  for (let i = 1; i <= SAVE_SLOT_COUNT; i += 1) {
    const key = String(i);
    const entry = slots[key];
    const card = document.createElement("div");
    card.className = "save-slot-card";

    if (entry && entry.data && entry.data.player) {
      const p = entry.data.player;
      card.innerHTML = `
        <div class="slot-title">Slot ${i}: ${p.name || "Traveler"}</div>
        <div class="slot-meta">Lv.${p.level || 1} ${p.class_name || ""} • ${p.gold ?? 0}g</div>
        <div class="slot-time">${entry.saved_at || ""}</div>
      `;
    } else {
      card.innerHTML = `
        <div class="slot-title">Slot ${i}: Empty</div>
        <div class="slot-meta">No saved run</div>
      `;
    }

    const actionBtn = document.createElement("button");
    actionBtn.type = "button";
    actionBtn.className = "btn-choice";

    if (slotPanelMode === "save") {
      actionBtn.textContent = entry ? `Overwrite Slot ${i}` : `Save to Slot ${i}`;
      actionBtn.onclick = () => saveToSlot(i);
    } else {
      actionBtn.textContent = `Load Slot ${i}`;
      actionBtn.disabled = !(entry && entry.data);
      actionBtn.onclick = () => loadFromSlot(i);
    }

    card.appendChild(actionBtn);
    gridEl.appendChild(card);
  }

  panel.classList.remove("hidden");
}

async function saveToSlot(slotNumber) {
  const res = await apiFetch("/api/state");
  const state = await res.json();
  const payload = {
    player: state.player,
    scene_id: state.scene_id,
    visited_on_enter: state.visited_on_enter || [],
    combat: state.combat,
    combat_log: state.combat_log,
  };

  const slots = loadAllSlots();
  slots[String(slotNumber)] = {
    slot: slotNumber,
    saved_at: new Date().toLocaleString(),
    data: payload,
  };
  writeAllSlots(slots);
  showToast(`Saved to Slot ${slotNumber}!`);
  renderSlotsPanel();
}

async function loadFromSlot(slotNumber) {
  const slots = loadAllSlots();
  const entry = slots[String(slotNumber)];
  if (!entry || !entry.data) {
    showToast(`Slot ${slotNumber} is empty.`);
    return;
  }

  const res = await apiFetch("/api/load", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(entry.data),
  });

  if (res.ok) {
    lastLoggedTurnSignature = "";
    const state = await res.json();
    renderState(state);
    closeSlotsPanel();
    showToast(`Loaded Slot ${slotNumber}!`);
  } else {
    showToast(`Slot ${slotNumber} save invalid.`);
  }
}

function openSlotsPanel(mode) {
  if (slotPanelMode === mode) {
    closeSlotsPanel();
    return;
  }
  slotPanelMode = mode;
  renderSlotsPanel();
}

async function initGame() {
  const res = await apiFetch("/api/state");
  const state = await res.json();
  renderState(state);
}

function renderState(state) {
  const {
    player,
    effective_strength,
    scene,
    map_hotspots,
    visited_on_enter = [],
    combat,
    combat_log,
    party_catalog,
    timestamp,
  } = state;

  // Update HUD
  document.getElementById("player-name-badge").textContent = player.name;
  const classBadge = document.getElementById("player-class-badge");
  if (classBadge && player.class_name) {
    classBadge.textContent = player.class_name;
  }
  document.getElementById("player-lv-badge").textContent = `Lv. ${player.level}`;

  document.getElementById("hp-text").textContent = `${player.hp} / ${player.max_hp}`;
  const hpPct = Math.max(0, Math.min(100, (player.hp / player.max_hp) * 100));
  document.getElementById("hp-bar").style.width = `${hpPct}%`;

  document.getElementById("xp-text").textContent = `${player.xp} / ${player.xp_to_next}`;
  const xpPct = Math.max(0, Math.min(100, (player.xp / player.xp_to_next) * 100));
  document.getElementById("xp-bar").style.width = `${xpPct}%`;

  document.getElementById("stat-str").textContent = effective_strength;
  document.getElementById("stat-def").textContent = player.defence;
  document.getElementById("stat-gold").textContent = player.gold;
  document.getElementById("stat-party").textContent = player.party_member || "None";
  document.getElementById("timestamp-display").textContent = timestamp;

  document.querySelectorAll("#class-selector button[data-class]").forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.class === player.class_key);
  });

  // Update Stage
  const stage = document.getElementById("scene-stage");
  stage.className = `scene-stage ${scene.theme}`;
  document.getElementById("scene-subtitle").textContent = scene.subtitle;
  document.getElementById("scene-title").textContent = scene.title;

  const storyVisual = document.getElementById("story-visual");
  const sceneArtFrame = document.getElementById("scene-art-frame");
  const mapContainer = document.getElementById("map-container");
  const mapHotspotsEl = document.getElementById("map-hotspots");
  const combatArena = document.getElementById("combat-arena");
  const dialogueText = document.getElementById("dialogue-text");
  const combatLogEl = document.getElementById("combat-log");
  const nameInputWrap = document.getElementById("name-input-wrap");
  const partyShopEl = document.getElementById("party-shop");
  const itemShopEl = document.getElementById("item-shop");
  const shopMsgEl = document.getElementById("shop-message");
  const choicesEl = document.getElementById("choices-container");

  choicesEl.innerHTML = "";
  partyShopEl.innerHTML = "";
  mapHotspotsEl.innerHTML = "";
  partyShopEl.classList.add("hidden");
  nameInputWrap.classList.add("hidden");
  if (itemShopEl) {
    itemShopEl.innerHTML = "";
    itemShopEl.classList.add("hidden");
  }
  if (shopMsgEl) {
    shopMsgEl.textContent = "";
    shopMsgEl.classList.add("hidden");
  }

  if (combat) {
    storyVisual.classList.add("hidden");
    combatArena.classList.remove("hidden");
    dialogueText.classList.add("hidden");
    combatLogEl.classList.remove("hidden");

    syncCharacterSprite("combat-player-sprite", "combat-player-fallback", player);
    document.getElementById("combat-player-name").textContent = `${player.name} (Lv.${player.level})`;
    document.getElementById("enemy-icon").textContent = combat.icon;
    document.getElementById("enemy-name").textContent = combat.name;
    document.getElementById("enemy-hp-text").textContent = `${combat.hp} / ${combat.max_hp}`;
    const enemyPct = Math.max(0, Math.min(100, (combat.hp / combat.max_hp) * 100));
    document.getElementById("enemy-hp-bar").style.width = `${enemyPct}%`;

    document.getElementById("skill1-badge").textContent = `${player.skill1_name} (${player.skdam1}x)`;
    const s2Badge = document.getElementById("skill2-badge");
    if (player.charge_ready) {
      s2Badge.textContent = `${player.skill2_name}: READY (${player.skdam2}x)`;
      s2Badge.className = "skill-pill charged-ready";
    } else {
      s2Badge.textContent = `${player.skill2_name}: RECHARGING`;
      s2Badge.className = "skill-pill charged-cooling";
    }

    combatLogEl.innerHTML = combat_log.map((line) => `<div>• ${line}</div>`).join("");
    animateCombatLogs(combat_log);

    if (combat.victory || combat.defeat) {
      const btn = document.createElement("button");
      btn.className = "btn-choice";
      btn.textContent = combat.victory ? "Continue →" : "Accept Fate →";
      btn.onclick = () => sendAction({ type: "end_combat" });
      choicesEl.appendChild(btn);
    } else {
      const btnBasic = document.createElement("button");
      btnBasic.className = "btn-choice";
      btnBasic.textContent = `⚔️ ${player.skill1_name} (${effective_strength * player.skdam1} DMG)`;
      btnBasic.onclick = () => sendAction({ type: "attack", skill: "skill1" });

      const btnCharged = document.createElement("button");
      btnCharged.className = "btn-choice btn-attack-charged";
      btnCharged.textContent = player.charge_ready
        ? `⚡ ${player.skill2_name} (${effective_strength * player.skdam2} DMG)`
        : `⏳ ${player.skill2_name} (Uncharged - ${Math.max(1, effective_strength)} DMG)`;
      btnCharged.onclick = () => sendAction({ type: "attack", skill: "skill2" });

      choicesEl.appendChild(btnBasic);
      choicesEl.appendChild(btnCharged);
    }
  } else {
    lastLoggedTurnSignature = "";
    storyVisual.classList.remove("hidden");
    combatArena.classList.add("hidden");
    dialogueText.classList.remove("hidden");
    combatLogEl.classList.add("hidden");

    syncCharacterSprite("player-sprite", "player-sprite-fallback", player);
    const sceneIconEl = document.getElementById("scene-icon");
    if (sceneIconEl) {
      sceneIconEl.textContent = scene.icon;
      sceneIconEl.classList.add("hidden");
    }
    dialogueText.textContent = scene.text;

    if (scene.show_map) {
      sceneArtFrame.classList.add("hidden");
      mapContainer.classList.remove("hidden");

      if (scene.interactive_map && Array.isArray(map_hotspots)) {
        map_hotspots.forEach((spot) => {
          const isCompleted = Boolean(
            spot.completed ||
              (spot.completion_scene && visited_on_enter.includes(spot.completion_scene))
          );
          const pinLabel =
            spot.display_label || (isCompleted ? `${spot.label} ✓` : spot.label);

          const pin = document.createElement("button");
          pin.className = isCompleted ? "map-pin completed" : "map-pin";
          pin.style.left = `${spot.x}%`;
          pin.style.top = `${spot.y}%`;
          pin.textContent = pinLabel;
          pin.onclick = () => {
            const cleanName = spot.label.replace(/^[^\w]+/, "");
            playTravelTransition(cleanName, () =>
              sendAction({ type: "travel_to", scene_id: spot.next_scene })
            );
          };
          mapHotspotsEl.appendChild(pin);
        });
      }
    } else {
      sceneArtFrame.classList.remove("hidden");
      mapContainer.classList.add("hidden");
    }

    if (scene.requires_name) {
      nameInputWrap.classList.remove("hidden");
    }

    if (scene.is_party_shop && party_catalog) {
      partyShopEl.classList.remove("hidden");
      const counts = player.party_counts || {};
      Object.entries(party_catalog).forEach(([member, info]) => {
        const card = document.createElement("div");
        card.className = "party-card";
        const ownedCount =
          typeof counts[member] === "number"
            ? counts[member]
            : (player.party_members || []).filter((m) => m === member).length;
        const canAfford = player.gold >= info.cost;
        const countBadge = ownedCount > 0 ? ` (Owned: x${ownedCount})` : "";

        card.innerHTML = `
          <div>
            <h3>${info.icon} ${member}${countBadge} (${info.cost}g)</h3>
            <p>${info.desc}</p>
          </div>
        `;

        const hireBtn = document.createElement("button");
        hireBtn.className = "btn-choice";
        hireBtn.textContent = ownedCount > 0 ? `Hire Another (${info.cost}g)` : `Hire (${info.cost}g)`;
        hireBtn.disabled = !canAfford;
        hireBtn.onclick = () => sendAction({ type: "hire_party", member });
        card.appendChild(hireBtn);
        partyShopEl.appendChild(card);
      });
    }

    if (scene.is_item_shop && itemShopEl) {
      itemShopEl.classList.remove("hidden");
      const shopItems = Array.isArray(scene.shop_items) ? scene.shop_items : [];
      shopItems.forEach((item) => {
        const card = document.createElement("div");
        card.className = "party-card";

        const isOneTime = item.repeatable === false;
        const purchasedList = Array.isArray(player.purchased_items) ? player.purchased_items : [];
        const alreadyOwned = Boolean(item.already_owned || (isOneTime && purchasedList.includes(item.id)));
        const canAfford = typeof item.can_afford === "boolean" ? item.can_afford : player.gold >= item.cost;

        card.innerHTML = `
          <div>
            <h3>${item.icon || "🛍️"} ${item.name} (${item.cost}g)</h3>
            <p>${item.desc}</p>
          </div>
        `;

        const buyBtn = document.createElement("button");
        buyBtn.className = "btn-choice";
        buyBtn.textContent = alreadyOwned ? "Purchased ✓" : `Buy (${item.cost}g)`;
        buyBtn.disabled = alreadyOwned || !canAfford;
        buyBtn.onclick = () => sendAction({ type: "buy_item", item_id: item.id });
        card.appendChild(buyBtn);
        itemShopEl.appendChild(card);
      });
    }

    if (shopMsgEl && scene.shop_message) {
      shopMsgEl.textContent = scene.shop_message;
      shopMsgEl.classList.remove("hidden");
    }

    scene.choices.forEach((choice, idx) => {
      const btn = document.createElement("button");
      btn.className = "btn-choice";
      btn.textContent = choice.label;
      btn.onclick = async () => {
        if (scene.requires_name) {
          const inputVal = document.getElementById("player-name-input").value;
          if (inputVal.trim()) {
            await sendAction({ type: "set_name", name: inputVal });
          }
        }
        if (choice.travel) {
          playTravelTransition(choice.label, () =>
            sendAction({ type: "choice", index: idx })
          );
        } else {
          sendAction({ type: "choice", index: idx });
        }
      };
      choicesEl.appendChild(btn);
    });
  }
}

document.getElementById("btn-save").onclick = () => openSlotsPanel("save");
document.getElementById("btn-load").onclick = () => openSlotsPanel("load");
document.getElementById("btn-close-slots").onclick = closeSlotsPanel;
document.getElementById("btn-reset").onclick = () => {
  lastLoggedTurnSignature = "";
  sendAction({ type: "reset" });
};

initGame();
