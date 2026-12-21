# ClipJet — 0 Maliyetli, Çok Dilli Online Video & Medya İndirici

**FastAPI + Jinja2 + HTMX + `yt-dlp`** ile kurulmuş, **60+ SEO iniş sayfasına** (10 dil × 6 araç) sahip, filigransız TikTok/Reels/X indiren ultra hızlı platform.

## Neler Hazır?
- **6 Ayrı SEO Araç Sayfası:** Genel Video (`/`), TikTok Filigransız (`/tiktok-downloader`), Instagram Reels (`/instagram-downloader`), X/Twitter (`/twitter-downloader`), Ses/MP3 (`/mp3`), HD Kapak (`/thumbnail`).
- **10 Dil + RTL Desteği:** İngilizce, Türkçe, İspanyolca, Portekizce, Endonezyaca, Almanca, Fransızca, Rusça, Arapça (`dir="rtl"`), İtalyanca → **60 benzersiz SEO sayfası**.
- **Tam Teknik SEO:** Otomatik `hreflang`, `canonical`, OpenGraph, Twitter Cards, `favicon.svg`, `robots.txt`, dinamik `/sitemap.xml` ve JSON-LD (`Organization`, `WebSite`, `WebApplication`, `FAQPage`).
- **Diske Yazmayan Canlı Akış:** İndirmeler doğrudan `yt-dlp` üzerinden canlı akıtılır (`403` ve Türkçe karakter sorunları çözüldü).
- **AdSense & Yasal Sayfalar:** `/privacy`, `/terms`, `/dmca`, `/contact` ve `.env` ile aktif olan reklam slotları.

---

## 0 TL (\$0) ile Canlıya Alma Rehberi (GitHub + Render)

### 1. Kodu GitHub'a Yükle
1. [github.com](https://github.com) üzerinde ücretsiz yeni bir repo oluştur (ör. `clipjet`).
2. Bu klasörde şu komutları çalıştır:
   ```powershell
   git remote add origin https://github.com/KULLANICI_ADIN/clipjet.git
   git branch -M main
   git push -u origin main
   ```

### 2. Render.com'da Ücretsiz Yayına Al (\$0)
1. [render.com](https://render.com) adresine GitHub hesabınla ücretsiz giriş yap.
2. **New + → Blueprint** (veya **Web Service**) seçip `clipjet` reponu bağla.
3. `render.yaml` ve `Dockerfile` otomatik tanınır → **Apply / Create** de.
4. 2–3 dakika içinde sana ücretsiz HTTPS linkini verir: `https://clipjet.onrender.com`
5. Render panelinde **Environment** sekmesine girip `BASE_URL` değerini kendi canlı adresinle (`https://clipjet.onrender.com`) güncelle.

### 3. Google Search Console'a Ekle (\$0)
1. [search.google.com/search-console](https://search.google.com/search-console) aç.
2. URL Ön Eki olarak canlı adresini ekle, doğrula.
3. **Site Haritaları (Sitemaps)** bölümüne `sitemap.xml` yazıp gönder — 60 sayfanın tamamı Google'a iletilir!

### 4. İleride Kendi Domainini ve AdSense'i Takmak
- Domain aldığında Render'da **Custom Domains** kısmına ekle, Cloudflare DNS'ten CNAME yönlendir ve `BASE_URL` değerini yeni domainin yap.
- AdSense onayı gelince Render'da `ADSENSE_CLIENT_ID`, `ADSENSE_SLOT_HERO`, `ADSENSE_SLOT_INCONTENT`, `ADSENSE_SLOT_FOOTER` değişkenlerini girmen yeterli.

---

## Yerelde Çalıştırma
```powershell
.\.venv\Scripts\uvicorn.exe app.main:app --reload --port 8000
```
Tarayıcıdan aç: `http://localhost:8000/tr`
