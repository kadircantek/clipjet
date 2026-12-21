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
