(function () {
  "use strict";

  // Yaw multipliers (degrees per mouse count at sens = 1.0)
  const GAMES = {
    valorant: { name: "Valorant", yaw: 0.07, proRange: "200 – 360", defaultSens: 0.35 },
    cs2:      { name: "Counter-Strike 2 (CS2)", yaw: 0.022, proRange: "680 – 1,100", defaultSens: 1.1 },
    apex:     { name: "Apex Legends", yaw: 0.022, proRange: "800 – 1,400", defaultSens: 1.4 },
    ow2:      { name: "Overwatch 2", yaw: 0.0066, proRange: "3,200 – 5,600", defaultSens: 4.5 },
    fortnite: { name: "Fortnite (%)", yaw: 0.005555, proRange: "4,000 – 8,000", defaultSens: 6.5 },
    r6:       { name: "Rainbow Six Siege", yaw: 0.005729578, proRange: "4,800 – 9,600", defaultSens: 8.0 }
  };

  function calc() {
    const fromGame = document.getElementById("from-game").value;
    const toGame = document.getElementById("to-game").value;
    const fromDpi = parseFloat(document.getElementById("from-dpi").value) || 800;
    const fromSens = parseFloat(document.getElementById("from-sens").value) || 0;
    const toDpi = parseFloat(document.getElementById("to-dpi").value) || 800;

    const edpi = fromDpi * fromSens;
    // True cm/360: 360 / (DPI * sens * yaw) * 2.54
    const gFrom = GAMES[fromGame];
    const gTo = GAMES[toGame];
    const countsPer360 = edpi > 0 ? 360 / (edpi * gFrom.yaw) : 0;
    const cmPer360 = countsPer360 * 2.54;
    const inPer360 = countsPer360;

    // Target sensitivity for identical cm/360 at toDpi
    const toSens = (edpi * gFrom.yaw) / (toDpi * gTo.yaw);
    const toEdpi = toDpi * toSens;

    document.getElementById("out-edpi").textContent = Math.round(edpi * 100) / 100;
    document.getElementById("out-cm360").textContent = cmPer360 > 0 ? cmPer360.toFixed(2) + " cm" : "—";
    document.getElementById("out-in360").textContent = inPer360 > 0 ? inPer360.toFixed(2) + " in" : "—";
    document.getElementById("out-to-sens").textContent = toSens > 0 ? toSens.toFixed(4) : "0";
    document.getElementById("out-to-edpi").textContent = Math.round(toEdpi * 100) / 100;
    document.getElementById("out-pro-range").textContent = `${gFrom.name} Pro Range: ${gFrom.proRange} eDPI`;
  }

  document.addEventListener("DOMContentLoaded", () => {
    const p = new URLSearchParams(window.location.search);
    if (p.has("from") && GAMES[p.get("from")]) document.getElementById("from-game").value = p.get("from");
    if (p.has("to") && GAMES[p.get("to")]) document.getElementById("to-game").value = p.get("to");
    if (p.has("dpi")) {
      const d = parseFloat(p.get("dpi"));
      if (d >= 50 && d <= 30000) {
        document.getElementById("from-dpi").value = d;
        document.getElementById("to-dpi").value = d;
      }
    }
    if (p.has("sens")) {
      const s = parseFloat(p.get("sens"));
      if (s > 0 && s <= 100) document.getElementById("from-sens").value = s;
    }

    ["from-game", "to-game", "from-dpi", "from-sens", "to-dpi"].forEach((id) => {
      const el = document.getElementById(id);
      if (el) {
        el.addEventListener("input", calc);
        el.addEventListener("change", calc);
      }
    });
    document.getElementById("btn-swap")?.addEventListener("click", () => {
      const fg = document.getElementById("from-game");
      const tg = document.getElementById("to-game");
      const tmp = fg.value;
      fg.value = tg.value;
      tg.value = tmp;
      const newSens = parseFloat(document.getElementById("out-to-sens").textContent);
      if (!isNaN(newSens) && newSens > 0) {
        document.getElementById("from-sens").value = newSens.toFixed(3);
      }
      calc();
    });
    document.getElementById("btn-copy")?.addEventListener("click", () => {
      const fg = GAMES[document.getElementById("from-game").value].name;
      const tg = GAMES[document.getElementById("to-game").value].name;
      const txt = `${fg} eDPI: ${document.getElementById("out-edpi").textContent} (${document.getElementById("out-cm360").textContent}/360) -> ${tg} Sens: ${document.getElementById("out-to-sens").textContent} @ ${document.getElementById("to-dpi").value} DPI`;
      navigator.clipboard?.writeText(txt);
      const btn = document.getElementById("btn-copy");
      btn.textContent = "Copied!";
      setTimeout(() => { btn.textContent = "Copy Result"; }, 1400);
    });
    calc();
  });
})();
