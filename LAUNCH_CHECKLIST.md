# Bilwin Apps (`bilwinapps.com`) — Launch, GSC & Dağıtım Kontrol Listesi

## 1. Google Search Console (`bilwinapps.com` Alan Mülkü)

### Site Haritası (Sitemaps → Gönder)
```text
https://bilwinapps.com/sitemap.xml
```

### Öncelikli 6 URL (URL Denetimi → "Dizine eklenmesini iste")
```text
https://bilwinapps.com/tr
https://bilwinapps.com/tr/pdf-tools
https://bilwinapps.com/tr/overtime-calculator
https://bilwinapps.com/tr/loan-calculator
https://bilwinapps.com/tr/crypto-dca
https://bilwinapps.com/tr/hakkimizda
```

---

## 2. Kopyala-Yapıştır Tanıtım & Backlink Metinleri (UTM Hazır)

### `@bilwin_inc` TikTok Biyografi
```text
🚀 Ücretsiz Video İndir, Altyazı Çıkar, PDF & 3D Araçlar 👇
https://bilwinapps.com/tr?utm_source=tiktok&utm_medium=bio&utm_campaign=bilwin
```

### `@bilwin_inc` TikTok / Reels Video Açıklaması
```text
Filigransız video indirme, konuşma metni (.TXT/.SRT) çıkarma, Safe Zone önizleyici ve PDF araçlarının hepsi ücretsiz tek sitede! 👇
🔗 https://bilwinapps.com/tr?utm_source=tiktok&utm_medium=video&utm_campaign=launch
#bilwinapps #tiktokaraclari #icerikuretici #ucretsizweb
```

### YouTube Video Açıklaması
```text
⚡ Bilwin Apps — Ücretsiz Online Araçlar (Video İndirici, Altyazı Çıkarıcı, PDF Birleştirici, 3D Stüdyo & Hesaplayıcılar):
👉 https://bilwinapps.com/tr?utm_source=youtube&utm_medium=desc&utm_campaign=bilwin
```

### Google Play Geliştirici Web Sitesi (`BilWin`)
```text
https://bilwinapps.com
```

### Google Play Uygulama Açıklamaları (İlgili Araca Doğrudan Köprü)
* **Mesailerim:**
  ```text
  Web üzerinden hızlı fazla mesai hesabı: https://bilwinapps.com/tr/overtime-calculator?utm_source=googleplay&utm_medium=app&utm_campaign=mesailerim
  ```
* **EvimCep:**
  ```text
  Online kredi taksit ve kira artış hesaplayıcı: https://bilwinapps.com/tr/loan-calculator?utm_source=googleplay&utm_medium=app&utm_campaign=evimcep
  ```
* **ChartNova / TrancheX:**
  ```text
  Ücretsiz kripto & hisse ortalama maliyet (DCA) hesaplayıcı: https://bilwinapps.com/tr/crypto-dca?utm_source=googleplay&utm_medium=app&utm_campaign=chartnova
  ```

---

## 3. 14. Gün Crawl-Bütçesi Kuralı
Search Console → **Sayfalar** ekranında 13 özel aracın EN/TR dışındaki 169 yan-dil URL'si *"Tarandı - şu anda dizine eklenmiş değil"* biriktirirse:
```powershell
python scripts/day14_prune_169.py          # Önizleme (dry-run)
python scripts/day14_prune_169.py --apply  # Sitemap'i 224 URL'ye daralt & 169 sayfayı noindex yap
```
