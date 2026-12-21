document.addEventListener("DOMContentLoaded", () => {
  // 1. Yapıştır (Paste) butonu
  const pasteBtn = document.getElementById("paste-btn");
  const urlInput = document.getElementById("media-url");
  if (pasteBtn && urlInput) {
    pasteBtn.addEventListener("click", async () => {
      try {
        const text = await navigator.clipboard.readText();
        if (text) {
          urlInput.value = text.trim();
          urlInput.focus();
        }
      } catch {
        urlInput.focus();
      }
    });
  }

  // 2. Dil seçici menüsü
  const langToggle = document.getElementById("langToggle");
  const langMenu = document.getElementById("langMenu");
  if (langToggle && langMenu) {
    langToggle.addEventListener("click", (e) => {
      e.stopPropagation();
      const isOpen = !langMenu.hidden;
      langMenu.hidden = isOpen;
      langToggle.setAttribute("aria-expanded", String(!isOpen));
    });
    document.addEventListener("click", () => {
      langMenu.hidden = true;
      langToggle.setAttribute("aria-expanded", "false");
    });
  }

  // 3. HTMX sonucu gelince SEO metinlerini gizle
  document.body.addEventListener("htmx:afterSwap", (evt) => {
    if (evt.detail.target && evt.detail.target.id === "result-area") {
      const hasResult = evt.detail.target.querySelector("[data-result-loaded]");
      const seo = document.getElementById("seo-content");
      if (seo && hasResult) {
        seo.classList.add("is-hidden");
      }
    }
  });

  // 4. Tek tıkla kopyalama (Caption, Hashtag, Transcript)
  document.body.addEventListener("click", async (evt) => {
    const btn = evt.target.closest("[data-copy-target], [data-copy-text]");
    if (!btn) return;
    let text = btn.getAttribute("data-copy-text") || "";
    const targetId = btn.getAttribute("data-copy-target");
    if (targetId) {
      const el = document.getElementById(targetId);
      if (el) text = el.value !== undefined ? el.value : el.textContent;
    }
    if (!text) return;
    try {
      await navigator.clipboard.writeText(text.trim());
      const orig = btn.innerHTML;
      btn.textContent = "✓ Copied!";
      setTimeout(() => { btn.innerHTML = orig; }, 1600);
    } catch {
      /* fallback ignored */
    }
  });

  // 5. Safe Zone Önizleyici (100% client-side)
  const szInput = document.getElementById("sz-file-input");
  const szImg = document.getElementById("sz-img");
  const szVideo = document.getElementById("sz-video");
  const szPlaceholder = document.getElementById("phone-placeholder");
  if (szInput && szImg && szVideo) {
    szInput.addEventListener("change", () => {
      const file = szInput.files && szInput.files[0];
      if (!file) return;
      const blobUrl = URL.createObjectURL(file);
      if (szPlaceholder) szPlaceholder.hidden = true;
      if (file.type.startsWith("video/")) {
        szImg.hidden = true;
        szVideo.src = blobUrl;
        szVideo.hidden = false;
        szVideo.play().catch(() => {});
      } else {
        szVideo.pause();
        szVideo.hidden = true;
        szImg.src = blobUrl;
        szImg.hidden = false;
      }
    });
  }

  const szTabs = document.getElementById("sz-platform-tabs");
  const phoneFrame = document.getElementById("phone-frame");
  if (szTabs && phoneFrame) {
    szTabs.addEventListener("click", (evt) => {
      const tab = evt.target.closest(".sz-tab");
      if (!tab) return;
      szTabs.querySelectorAll(".sz-tab").forEach((b) => b.classList.remove("active"));
      tab.classList.add("active");
      phoneFrame.setAttribute("data-platform", tab.getAttribute("data-platform") || "tiktok");
    });
  }

  const szToggle = document.getElementById("sz-danger-toggle");
  const szOverlay = document.getElementById("sz-overlay");
  if (szToggle && szOverlay) {
    szToggle.addEventListener("change", () => {
      szOverlay.classList.toggle("hide-danger", !szToggle.checked);
    });
  }

  // 6. Senaryo Okuma Süresi & İlk 3 Saniye (Hook) Hesaplayıcı
  const hookInput = document.getElementById("hook-script-input");
  if (hookInput) {
    const wordsEl = document.getElementById("hook-words");
    const normalEl = document.getElementById("hook-normal");
    const fastEl = document.getElementById("hook-fast");
    const hookBox = document.getElementById("hook-preview-box");
    const hookFirst3 = document.getElementById("hook-first3");

    hookInput.addEventListener("input", () => {
      const raw = hookInput.value.trim();
      const words = raw ? raw.split(/\s+/).filter(Boolean) : [];
      const count = words.length;
      const normalSec = Math.round(count / 2.2);
      const fastSec = Math.round(count / 3.0);
      if (wordsEl) wordsEl.textContent = `${count} words`;
      if (normalEl) normalEl.textContent = `Normal: ${normalSec}s`;
      if (fastEl) fastEl.textContent = `TikTok Fast: ${fastSec}s`;
      if (hookBox && hookFirst3) {
        if (count > 0) {
          hookBox.hidden = false;
          hookFirst3.textContent = `"${words.slice(0, 9).join(" ")}${count > 9 ? "..." : ""}"`;
        } else {
          hookBox.hidden = true;
        }
      }
    });
  }

  // 7. Şık Yazı Tipi (Fancy Font Generator - 100% Client-Side)
  const fontInput = document.getElementById("font-input");
  const fontResults = document.getElementById("font-results");
  if (fontInput && fontResults) {
    const mapOffset = (text, upperStart, lowerStart, digitStart) =>
      Array.from(text).map((ch) => {
        const code = ch.codePointAt(0);
        if (code >= 65 && code <= 90 && upperStart) return String.fromCodePoint(upperStart + (code - 65));
        if (code >= 97 && code <= 122 && lowerStart) return String.fromCodePoint(lowerStart + (code - 97));
        if (code >= 48 && code <= 57 && digitStart) return String.fromCodePoint(digitStart + (code - 48));
        return ch;
      }).join("");

    const styles = [
      { name: "Bold Serif", fn: (t) => mapOffset(t, 0x1D400, 0x1D41A, 0x1D7CE) },
      { name: "Bold Sans", fn: (t) => mapOffset(t, 0x1D5D4, 0x1D5EE, 0x1D7EC) },
      { name: "Italic Sans", fn: (t) => mapOffset(t, 0x1D608, 0x1D622, 0) },
      { name: "Bold Italic", fn: (t) => mapOffset(t, 0x1D63C, 0x1D656, 0) },
      { name: "Script / Cursive", fn: (t) => mapOffset(t, 0x1D4D0, 0x1D4EA, 0) },
      { name: "Gothic / Fraktur", fn: (t) => mapOffset(t, 0x1D56C, 0x1D586, 0) },
      { name: "Double-Struck", fn: (t) => mapOffset(t, 0x1D538, 0x1D552, 0x1D7D8) },
      { name: "Monospace", fn: (t) => mapOffset(t, 0x1D670, 0x1D68A, 0x1D7F6) },
      { name: "Bubble / Circled", fn: (t) => mapOffset(t, 0x24B6, 0x24D0, 0) },
      { name: "Fullwidth Aesthetic", fn: (t) => mapOffset(t, 0xFF21, 0xFF41, 0xFF10) },
      { name: "Sparkle Frame", fn: (t) => `✨ ${t} ✨` },
      { name: "Crown Frame", fn: (t) => `♛ ${mapOffset(t, 0x1D5D4, 0x1D5EE, 0x1D7EC)} ♛` },
      { name: "Brackets", fn: (t) => `【 ${t} 】` },
      { name: "Spaced Out", fn: (t) => Array.from(t).join(" ") },
    ];

    const renderFonts = () => {
      const val = fontInput.value.trim() || "Bilwin Apps";
      fontResults.innerHTML = styles.map((s) => {
        const out = s.fn(val);
        const safeOut = out.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/"/g, "&quot;");
        return `<div class="font-card"><div><small>${s.name}</small><div class="font-preview">${safeOut}</div></div><button type="button" class="btn-mini-copy" data-copy-text="${safeOut}">Copy</button></div>`;
      }).join("");
    };
    renderFonts();
    fontInput.addEventListener("input", renderFonts);
  }

  // 8. Sosyal Medya Karakter & Limit Sayacı (100% Client-Side)
  const ccInput = document.getElementById("cc-input");
  if (ccInput) {
    const charsEl = document.getElementById("cc-chars");
    const wordsEl = document.getElementById("cc-words");
    const linesEl = document.getElementById("cc-lines");
    const tagsEl = document.getElementById("cc-tags");
    const cards = document.querySelectorAll("#cc-limits .limit-card");

    const updateCounts = () => {
      const val = ccInput.value;
      const charCount = Array.from(val).length;
      const wordCount = val.trim() ? val.trim().split(/\s+/).length : 0;
      const lineCount = val ? val.split(/\r?\n/).length : 0;
      const tagCount = (val.match(/#[\w\u00C0-\u024F]+/g) || []).length;

      if (charsEl) charsEl.textContent = `${charCount} chars`;
      if (wordsEl) wordsEl.textContent = `${wordCount} words`;
      if (linesEl) linesEl.textContent = `${lineCount} lines`;
      if (tagsEl) tagsEl.textContent = `${tagCount} #hashtags`;

      cards.forEach((card) => {
        const max = parseInt(card.getAttribute("data-limit") || "100", 10);
        const pct = Math.min(100, Math.round((charCount / max) * 100));
        const valSpan = card.querySelector(".limit-val");
        const fill = card.querySelector(".limit-fill");
        if (valSpan) valSpan.textContent = `${charCount} / ${max}`;
        if (fill) {
          fill.style.width = `${pct}%`;
          fill.style.background = charCount > max ? "#ef4444" : (pct > 85 ? "#f59e0b" : "#10b981");
        }
        card.classList.toggle("over-limit", charCount > max);
      });
    };
    updateCounts();
    ccInput.addEventListener("input", updateCounts);
  }
});

function downloadTextFile(elementId, filename) {
  const el = document.getElementById(elementId);
  if (!el) return;
  const content = el.value !== undefined ? el.value : el.textContent;
  const blob = new Blob([content], { type: "text/plain;charset=utf-8" });
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = filename;
  a.click();
  URL.revokeObjectURL(a.href);
}

function resetClipJet() {
  const result = document.getElementById("result-area");
  const seo = document.getElementById("seo-content");
  const input = document.getElementById("media-url");
  if (result) result.innerHTML = "";
  if (seo) seo.classList.remove("is-hidden");
  if (input) {
    input.value = "";
    input.focus();
  }
}
