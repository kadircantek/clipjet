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
      const isTr = (document.documentElement.lang || "").startsWith("tr");
      btn.textContent = isTr ? "✓ Kopyalandı!" : "✓ Copied!";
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
      const isTr = (document.documentElement.lang || "").startsWith("tr");
      if (wordsEl) wordsEl.textContent = isTr ? `${count} kelime` : `${count} words`;
      if (normalEl) normalEl.textContent = `Normal: ${normalSec}s`;
      if (fastEl) fastEl.textContent = isTr ? `TikTok Hızlı: ${fastSec}s` : `Fast Pace: ${fastSec}s`;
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

    const isTr = (document.documentElement.lang || "").startsWith("tr");
    const renderFonts = () => {
      const val = fontInput.value.trim() || "Bilwin Apps";
      const copyLabel = isTr ? "Kopyala" : "Copy";
      fontResults.innerHTML = styles.map((s) => {
        const out = s.fn(val);
        const safeOut = out.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/"/g, "&quot;");
        return `<div class="font-card"><div><small>${s.name}</small><div class="font-preview">${safeOut}</div></div><button type="button" class="btn-mini-copy" data-copy-text="${safeOut}">${copyLabel}</button></div>`;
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

      const isTr = (document.documentElement.lang || "").startsWith("tr");
      if (charsEl) charsEl.textContent = isTr ? `${charCount} karakter` : `${charCount} ${charCount === 1 ? "char" : "chars"}`;
      if (wordsEl) wordsEl.textContent = isTr ? `${wordCount} kelime` : `${wordCount} ${wordCount === 1 ? "word" : "words"}`;
      if (linesEl) linesEl.textContent = isTr ? `${lineCount} satır` : `${lineCount} ${lineCount === 1 ? "line" : "lines"}`;
      if (tagsEl) tagsEl.textContent = `${tagCount} #hashtag`;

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

  // 9. Sosyal Medya Görsel Boyutlandırıcı & <2MB Sıkıştırıcı (100% Canvas)
  const irFile = document.getElementById("ir-file");
  if (irFile) {
    const irPreset = document.getElementById("ir-preset");
    const irFormat = document.getElementById("ir-format");
    const irQuality = document.getElementById("ir-quality");
    const irQVal = document.getElementById("ir-q-val");
    const irOutput = document.getElementById("ir-output");
    const irPreview = document.getElementById("ir-preview");
    const irDownload = document.getElementById("ir-download");
    const irOrigSize = document.getElementById("ir-orig-size");
    const irNewSize = document.getElementById("ir-new-size");
    const irDims = document.getElementById("ir-dims");

    let loadedImg = null;
    let origBytes = 0;

    const processImage = () => {
      if (!loadedImg) return;
      const preset = irPreset.value;
      const mime = irFormat.value;
      const q = parseInt(irQuality.value, 10) / 100;
      if (irQVal) irQVal.textContent = `${irQuality.value}%`;

      let tw = loadedImg.naturalWidth;
      let th = loadedImg.naturalHeight;
      if (preset !== "orig") {
        const [pw, ph] = preset.split("x").map(Number);
        tw = pw;
        th = ph;
      }

      const canvas = document.createElement("canvas");
      canvas.width = tw;
      canvas.height = th;
      const ctx = canvas.getContext("2d");
      if (mime === "image/jpeg") {
        ctx.fillStyle = "#ffffff";
        ctx.fillRect(0, 0, tw, th);
      }

      // Cover crop for preset dimensions
      const scale = Math.max(tw / loadedImg.naturalWidth, th / loadedImg.naturalHeight);
      const sw = loadedImg.naturalWidth * scale;
      const sh = loadedImg.naturalHeight * scale;
      ctx.drawImage(loadedImg, (tw - sw) / 2, (th - sh) / 2, sw, sh);

      canvas.toBlob((blob) => {
        if (!blob) return;
        const url = URL.createObjectURL(blob);
        const ext = mime === "image/webp" ? "webp" : (mime === "image/png" ? "png" : "jpg");
        const isTr = (document.documentElement.lang || "").startsWith("tr");
        irPreview.src = url;
        irDownload.href = url;
        irDownload.download = `bilwinapps_${tw}x${th}.${ext}`;
        irOrigSize.textContent = `${isTr ? "Orijinal" : "Original"}: ${(origBytes / 1024).toFixed(1)} KB`;
        irNewSize.textContent = `${isTr ? "Yeni" : "New"}: ${(blob.size / 1024).toFixed(1)} KB`;
        irDims.textContent = `${tw} × ${th} px`;
        irOutput.hidden = false;
      }, mime, q);
    };

    irFile.addEventListener("change", () => {
      const f = irFile.files && irFile.files[0];
      if (!f) return;
      origBytes = f.size;
      const img = new Image();
      img.onload = () => { loadedImg = img; processImage(); };
      img.src = URL.createObjectURL(f);
    });
    irPreset.addEventListener("change", processImage);
    irFormat.addEventListener("change", processImage);
    irQuality.addEventListener("input", processImage);
  }

  // 10. WhatsApp Link (wa.me) & QR Kod Üretici
  const waPhone = document.getElementById("wa-phone");
  const waCustom = document.getElementById("wa-custom-url");
  const waMsg = document.getElementById("wa-msg");
  if (waPhone && waCustom) {
    const waRes = document.getElementById("wa-result");
    const waLinkOut = document.getElementById("wa-link-out");
    const waQrImg = document.getElementById("wa-qr-img");
    const waOpen = document.getElementById("wa-open-link");
    const waQrDl = document.getElementById("wa-qr-dl");

    const buildWaQr = () => {
      const custom = waCustom.value.trim();
      const digits = waPhone.value.replace(/\D/g, "");
      let finalUrl = "";
      if (custom) {
        finalUrl = custom;
      } else if (digits.length >= 7) {
        const msg = waMsg.value.trim();
        finalUrl = `https://wa.me/${digits}` + (msg ? `?text=${encodeURIComponent(msg)}` : "");
      }
      if (!finalUrl) {
        waRes.hidden = true;
        return;
      }
      waLinkOut.value = finalUrl;
      waOpen.href = finalUrl;
      let qrSrc = "";
      if (typeof window.bilwinRenderQrDataUrl === "function") {
        qrSrc = window.bilwinRenderQrDataUrl(finalUrl, 600);
      }
      if (!qrSrc) {
        qrSrc = `https://api.qrserver.com/v1/create-qr-code/?size=300x300&margin=10&data=${encodeURIComponent(finalUrl)}`;
      }
      waQrImg.src = qrSrc;
      waQrDl.href = qrSrc;
      waRes.hidden = false;
    };
    waPhone.addEventListener("input", buildWaQr);
    waCustom.addEventListener("input", buildWaQr);
    waMsg.addEventListener("input", buildWaQr);
  }

  // 11. SRT Altyazı Zaman Kaydırıcı (100% Client-Side)
  const srtInput = document.getElementById("srt-input");
  const srtApply = document.getElementById("srt-apply-btn");
  if (srtInput && srtApply) {
    const srtFile = document.getElementById("srt-file");
    const srtOffset = document.getElementById("srt-offset");
    const srtOutWrap = document.getElementById("srt-out-wrap");
    const srtOutput = document.getElementById("srt-output");

    if (srtFile) {
      srtFile.addEventListener("change", async () => {
        const f = srtFile.files && srtFile.files[0];
        if (f) srtInput.value = await f.text();
      });
    }

    const toMs = (h, m, s, ms) => ((+h * 3600 + +m * 60 + +s) * 1000) + +ms;
    const fromMs = (total) => {
      const clamped = Math.max(0, Math.round(total));
      const ms = clamped % 1000;
      const secs = Math.floor(clamped / 1000);
      const h = Math.floor(secs / 3600);
      const m = Math.floor((secs % 3600) / 60);
      const s = secs % 60;
      return `${String(h).padStart(2, "0")}:${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")},${String(ms).padStart(3, "0")}`;
    };

    srtApply.addEventListener("click", () => {
      const shiftMs = (parseFloat(srtOffset.value) || 0) * 1000;
      const re = /(\d{2}):(\d{2}):(\d{2}),(\d{3})\s*-->\s*(\d{2}):(\d{2}):(\d{2}),(\d{3})/g;
      const shifted = srtInput.value.replace(re, (_, h1, m1, s1, ms1, h2, m2, s2, ms2) => {
        const a = fromMs(toMs(h1, m1, s1, ms1) + shiftMs);
        const b = fromMs(toMs(h2, m2, s2, ms2) + shiftMs);
        return `${a} --> ${b}`;
      });
      srtOutput.value = shifted;
      srtOutWrap.hidden = false;
    });
  }

  // 12. Local Browser .VTT / .SRT -> Clean Transcript (.TXT) Converter (100% Client-Side Fallback)
  const localVttIn = document.getElementById("local-vtt-input");
  const localVttBtn = document.getElementById("local-vtt-convert-btn");
  if (localVttIn && localVttBtn) {
    const localVttFile = document.getElementById("local-vtt-file");
    const localVttWrap = document.getElementById("local-vtt-out-wrap");
    const localVttOut = document.getElementById("local-vtt-output");
    const localVttStats = document.getElementById("local-vtt-stats");

    const cleanSubtitlesToPlain = (raw) => {
      const lines = (raw || "").replace(/\r\n/g, "\n").split("\n");
      const out = [];
      for (const rawLine of lines) {
        const line = rawLine.trim();
        if (!line) continue;
        if (/^WEBVTT/i.test(line) || /^KIND:/i.test(line) || /^LANGUAGE:/i.test(line) || /^NOTE\b/i.test(line)) continue;
        if (/^\d+$/.test(line)) continue;
        if (line.includes("-->")) continue;
        if (/^\d{1,2}:\d{2}(?::\d{2})?[.,]?\d*\s+/.test(line)) {
          const stripped = line.replace(/^\d{1,2}:\d{2}(?::\d{2})?[.,]?\d*\s+/, "").trim();
          if (stripped && out[out.length - 1] !== stripped) out.push(stripped);
          continue;
        }
        const noTags = line.replace(/<[^>]+>/g, "").replace(/\{[^}]+\}/g, "").trim();
        if (noTags && out[out.length - 1] !== noTags) out.push(noTags);
      }
      return out.join(" ").replace(/\s+/g, " ").trim();
    };

    const runClean = () => {
      const cleaned = cleanSubtitlesToPlain(localVttIn.value);
      if (!cleaned) return;
      localVttOut.value = cleaned;
      const wc = cleaned.split(/\s+/).filter(Boolean).length;
      const sec = Math.max(1, Math.round(wc / 2.4));
      const isTr = (document.documentElement.lang || "").startsWith("tr");
      if (localVttStats) {
        localVttStats.textContent = isTr ? `${wc} kelime • ~${sec} sn konuşma` : `${wc} words • ~${sec}s speaking`;
      }
      if (localVttWrap) localVttWrap.hidden = false;
    };

    if (localVttFile) {
      localVttFile.addEventListener("change", async () => {
        const f = localVttFile.files && localVttFile.files[0];
        if (f) {
          localVttIn.value = await f.text();
          runClean();
        }
      });
    }
    localVttBtn.addEventListener("click", runClean);
  }

  // 13. GDPR / KVKK Cookie Consent & Google Consent Mode v2 Controller
  const consentBanner = document.getElementById("cookie-consent-banner");
  const acceptBtn = document.getElementById("cookie-accept-btn");
  const essentialBtn = document.getElementById("cookie-essential-btn");
  const openCookieBtn = document.getElementById("open-cookie-settings");

  const applyConsentChoice = (choice) => {
    try { localStorage.setItem("bilwin_cookie_consent", choice); } catch {}
    const state = choice === "accepted" ? "granted" : "denied";
    if (typeof window.gtag === "function") {
      window.gtag("consent", "update", {
        ad_storage: state,
        ad_user_data: state,
        ad_personalization: state,
        analytics_storage: state,
      });
      window.gtag("set", "ads_data_redaction", state === "denied");
    }
    if (consentBanner) consentBanner.hidden = true;
  };

  window.bilwinOpenConsent = () => {
    if (consentBanner) consentBanner.hidden = false;
  };

  if (consentBanner) {
    let existing = null;
    try { existing = localStorage.getItem("bilwin_cookie_consent"); } catch {}
    if (!existing) {
      consentBanner.hidden = false;
    }
  }
  if (acceptBtn) acceptBtn.addEventListener("click", () => applyConsentChoice("accepted"));
  if (essentialBtn) essentialBtn.addEventListener("click", () => applyConsentChoice("essential"));
  if (openCookieBtn) openCookieBtn.addEventListener("click", () => window.bilwinOpenConsent());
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
