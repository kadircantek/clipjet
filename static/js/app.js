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

  // 3. HTMX sonucu gelince SEO metinlerini gizle (hızlı indirme odağı)
  document.body.addEventListener("htmx:afterSwap", (evt) => {
    if (evt.detail.target && evt.detail.target.id === "result-area") {
      const hasResult = evt.detail.target.querySelector("[data-result-loaded]");
      const seo = document.getElementById("seo-content");
      if (seo && hasResult) {
        seo.classList.add("is-hidden");
      }
    }
  });
});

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
