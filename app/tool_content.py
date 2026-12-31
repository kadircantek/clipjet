from typing import Any

STUDIO_HOME_COPY: dict[str, dict[str, Any]] = {
    "en": {
        "title": "Bilwin Apps — Free 3D, Private PDF, Finance & AI Production Studio (100% Browser-Local)",
        "description": "Privacy-first 3D, PDF, Finance & AI Production Studio by Bilwin Inc. Open & repair .MESHY/GLB/3MF 3D models, auto-rig characters with 55+ CC0 animations, extract PDF bank statements to Excel locally, and calculate Stripe/Etsy fees & GPU VRAM.",
        "eyebrow": "Bilwin Inc. • Zero-Upload WebGL & WebAssembly Production Suite",
        "h1": "3D, Private PDF, Finance & AI Production Studio",
        "subtitle": "16 professional browser utilities engineered to execute 100% locally on your device. Decode & paint multi-color 3D models, auto-rig game characters, extract confidential PDF tables to Excel, and run exact B2B unit-economics & LLM hardware math with zero server uploads.",
        "primary_cta": "🧊 Launch 3D & .MESHY Studio",
        "secondary_cta": "📊 Private PDF → Excel",
        "tertiary_cta": "🦴 3D Character Auto-Rigger",
        "search_placeholder": "Filter 16 local studio tools (e.g. .meshy, 3MF, rig, PDF, Excel, Stripe, VRAM, loan, SRT)...",
        "trust_badges": [
            "🔒 100% Local Browser Execution",
            "⚡ Zero File Uploads or Queues",
            "💳 Free Forever • No Account Required",
            "📱 Mobile & Desktop WebGL / WASM",
        ],
        "categories": [
            {
                "id": "cat-3d",
                "badge": "WebGL2 & Web Workers",
                "title": "🧊 3D Graphics, 3D Printing & Game Rigging Studio",
                "intro": "Decode proprietary AI 3D containers, repair non-manifold geometry for slicers, paint multi-color 3MF filament zones, and bind Mixamo/glTF skeletons without uploading a single byte.",
                "tools": [
                    {
                        "key": "studio_3d",
                        "title": "Pro 3D & .MESHY Studio",
                        "tag": ".MESHY / GLB / STL / Color 3MF",
                        "desc": "Open .meshy, GLB, STL, 3MF, OBJ, FBX, PLY & DAE up to 256 MB. Repair open mesh holes, simplify triangles with meshoptimizer, inspect 45° print overhangs, and export Oklab multi-color Painted 3MF for Bambu Studio, OrcaSlicer & PrusaSlicer.",
                    },
                    {
                        "key": "rigger_3d",
                        "title": "3D Character Auto-Rigger & Animation Studio",
                        "tag": "No-Login Mixamo Alternative",
                        "desc": "Directly rig .meshy, GLB, FBX & OBJ characters in seconds. Includes Humanoid (66-bone or AI-friendly mitten hands), Quadruped, Winged Dragon & Bird templates plus 55+ CC0 mocap animations bundled into a single Unity/Unreal/Blender .GLB.",
                    },
                ],
            },
            {
                "id": "cat-pdf",
                "badge": "GDPR & Accounting Safe",
                "title": "📊 Private Local PDF & Spreadsheet Document Studio",
                "intro": "Process confidential bank statements, tax invoices, contracts, and scanned receipts inside browser memory using Mozilla PDF.js and pdf-lib — ideal for bookkeepers and GDPR/KVKK compliance.",
                "tools": [
                    {
                        "key": "pdf_to_excel",
                        "title": "Private PDF Table & Bank Statement → Excel (CSV)",
                        "tag": "Zero-Upload Coordinate Parser",
                        "desc": "Cluster selectable PDF invoices, bank exports, and price sheets into aligned X/Y rows and columns. Edit cells live and export UTF-8 BOM CSV (comma or EU/TR semicolon) or TSV spreadsheets.",
                    },
                    {
                        "key": "pdf_tools",
                        "title": "Local PDF Merger & Image (JPG/PNG) to PDF",
                        "tag": "Client-Side pdf-lib Engine",
                        "desc": "Combine multiple PDF contracts into a single document or assemble high-resolution JPG and PNG scans into clean multi-page PDFs locally with zero cloud retention.",
                    },
                ],
            },
            {
                "id": "cat-fin-ai",
                "badge": "B2B & Developer Math",
                "title": "💳 Finance, E-Commerce & AI Infrastructure Calculators",
                "intro": "Eliminate spreadsheet guesswork with verified reverse-fee formulas, weekly synced LLM API token rates, GPU VRAM sizing equations, and personal finance models.",
                "tools": [
                    {
                        "key": "fee_calc",
                        "title": "Global Seller Fee, Reverse Price & Profit Margin",
                        "tag": "Stripe • PayPal • Etsy • App Store",
                        "desc": "Compare net payouts and COGS profit margins across 9 payment & marketplace tiers side by side, or reverse-calculate the exact gross invoice price needed to net your target payout.",
                    },
                    {
                        "key": "ai_cost_calc",
                        "title": "AI / LLM API Cost Matrix & Local GPU VRAM Calculator",
                        "tag": "OpenAI • Claude • Gemini • VRAM",
                        "desc": "Estimate 30-day token bills with prompt-cache hit rates across 12 frontier models, or compute exact model weights + GQA KV-cache VRAM fit and tok/s bandwidth across RTX 4090/5090, Mac Unified & H100.",
                    },
                    {
                        "key": "loan_calc",
                        "title": "Amortized Loan / Mortgage & Rent Increase Calculator",
                        "tag": "Annuity & CPI Math",
                        "desc": "Compute exact monthly loan installments, cumulative interest cost, total repayment schedules, and annual CPI-indexed rent adjustments.",
                    },
                    {
                        "key": "overtime_calc",
                        "title": "Overtime Pay (1.5× / 2×) & Hourly Wage Calculator",
                        "tag": "Payroll & Shift Planning",
                        "desc": "Derive exact base hourly wage from monthly salary and standard work hours (160h / 173.3h / 225h), plus 1.5× weekday overtime and 2.0× holiday earnings.",
                    },
                    {
                        "key": "crypto_dca",
                        "title": "Crypto & Stock DCA Average Entry & ROI Calculator",
                        "tag": "Multi-Tranche Break-Even",
                        "desc": "Model staggered buy orders across market dips to determine true weighted average cost per unit, total position size, and net PnL / ROI at target exit.",
                    },
                    {
                        "key": "quick_calc",
                        "title": "Percentage, Inclusive/Exclusive VAT & CSPRNG Passwords",
                        "tag": "Daily Tax & Security",
                        "desc": "Run instant percentage markups/discounts, exact forward & reverse VAT/sales-tax extraction, and 16-character WebCrypto cryptographic password generation.",
                    },
                ],
            },
            {
                "id": "cat-creator",
                "badge": "100% Client-Side Canvas & Text",
                "title": "✨ Digital Media, Subtitle & Creator Production Tools",
                "intro": "Frame 9:16 vertical layouts, compress thumbnails under strict platform byte caps, repair subtitle timing drift, and format social copy locally.",
                "tools": [
                    {
                        "key": "safe_zone",
                        "title": "9:16 Vertical Video Safe Zone & 3-Second Hook Timer",
                        "tag": "TikTok • Reels • Shorts UI",
                        "desc": "Preview local 9:16 video drafts or covers beneath real platform button overlays so captions never get blocked, paired with a WPM speaking-duration and 3-second hook analyzer.",
                    },
                    {
                        "key": "image_resizer",
                        "title": "Social Image Resizer & <2MB Thumbnail Compressor",
                        "tag": "HTML5 Canvas JPG / WebP / PNG",
                        "desc": "Crop and compress high-res images to YouTube 1280×720 (<2 MB), 1080×1920 vertical, 1080×1350 portrait, or square WebP/JPEG presets locally.",
                    },
                    {
                        "key": "srt_fixer",
                        "title": "SRT Subtitle Timestamp Shifter & Sync Fixer",
                        "tag": "Millisecond .SRT Offset",
                        "desc": "Upload or paste out-of-sync SubRip (.SRT) caption files, shift all cue timestamps forward or backward by +/- seconds, and export clean UTF-8 subtitles.",
                    },
                    {
                        "key": "char_counter",
                        "title": "Multi-Platform Character, Word & Hashtag Limit Counter",
                        "tag": "8 Live Platform Bars",
                        "desc": "Track exact Unicode character, word, line, and hashtag counts against live progress bars for YouTube Titles, Instagram, X, Bluesky, Threads, LinkedIn & TikTok.",
                    },
                    {
                        "key": "wa_qr",
                        "title": "WhatsApp Direct Link (wa.me) & QR Code PNG Builder",
                        "tag": "Business Deep-Link & QR",
                        "desc": "Format E.164 click-to-chat WhatsApp URLs with pre-filled welcome text or encode any landing URL into a downloadable high-contrast QR code.",
                    },
                    {
                        "key": "fonts",
                        "title": "Unicode Bio Typography & Invisible Blank Space Studio",
                        "tag": "14 Unicode Math Styles",
                        "desc": "Transform plain headings into 14 copy-paste Unicode Mathematical Alphanumeric styles (Bold, Serif, Script, Monospace) and copy U+2800 blank spacers.",
                    },
                ],
            },
        ],
        "arch_h2": "Why Professionals Choose Browser-Local WebGL & WebAssembly Over Cloud Upload Tools",
        "arch_intro": "Conventional online file converters upload your proprietary 3D assets, client invoices, and bank statements to third-party servers — introducing queue delays, file-size paywalls, and serious GDPR/NDAs compliance exposure. Bilwin Apps shifts the compute engine directly into your browser.",
        "arch_cards": [
            {
                "icon": "🛡️",
                "title": "Zero Server File Retention",
                "desc": "Confidential PDFs, 3D character meshes, and high-resolution images are processed inside isolated browser ArrayBuffers, Web Workers, and HTML5 Canvas contexts. Once you close the tab, memory is released immediately.",
            },
            {
                "icon": "⚙️",
                "title": "Production-Grade Engineering Kernels",
                "desc": "Built on battle-tested client engines: Three.js WebGL2, WebCrypto AES-256-CTR container decoding, meshoptimizer simplification, Boykov-Kolmogorov multi-color 3MF min-cut, Mozilla PDF.js, and pdf-lib.",
            },
            {
                "icon": "📐",
                "title": "Transparent Formulas & Auditability",
                "desc": "Every financial, tax, amortization, marketplace commission, and GPU VRAM calculator publishes its exact mathematical equation and edge-case assumptions right below the workspace.",
            },
        ],
        "workflow_h2": "How the Bilwin Apps Production Studio Works",
        "workflow_steps": [
            {
                "title": "Pick a Specialized Studio Tool",
                "desc": "Open any of our 16 dedicated tools above — no registration wall, credit card prompt, or desktop installer required.",
            },
            {
                "title": "Process Files & Numbers Locally",
                "desc": "Drop your .meshy/GLB/PDF/SRT/image file or enter your financial & LLM parameters. Computation runs at native device speed inside your browser.",
            },
            {
                "title": "Export Clean Production Outputs",
                "desc": "Download slicer-ready Painted 3MF/STL, Unity/Blender rigged GLB bundles, UTF-8 BOM Excel CSVs, merged PDFs, or copy formatted reports in one click.",
            },
        ],
        "guides_h2": "Featured Engineering & Production Guides",
        "guides_cta": "Browse All Technical Guides →",
        "faq_h2": "Frequently Asked Questions About Bilwin Apps Studio",
        "faqs": [
            {
                "q": "Are my PDF bank statements, 3D models, or images ever uploaded to Bilwin Apps servers?",
                "a": "No. All 16 tools in the Bilwin Apps Production Studio execute 100% client-side inside your web browser using JavaScript, WebGL2, WebCrypto, and WebAssembly. Your files remain exclusively on your computer or phone, ensuring full GDPR, KVKK, and NDA confidentiality.",
            },
            {
                "q": "Is Bilwin Apps completely free for commercial B2B, 3D printing, and game development use?",
                "a": "Yes. You can convert and repair 3D meshes, export rigged characters with bundled CC0 animations for commercial Unity/Unreal/Godot games, extract PDF invoices to Excel, and run financial calculations completely free with no watermarks or daily quotas.",
            },
            {
                "q": "How does Bilwin Apps open proprietary .meshy files without official desktop plugins?",
                "a": "Our Pro 3D Studio & 3D Auto-Rigger decode container-v1 .meshy headers via standard browser WebCrypto and decompress meshopt geometry buffers locally in memory, outputting standard float GLB, STL, OBJ, USDZ, or multi-color 3MF files.",
            },
            {
                "q": "Who develops and maintains Bilwin Apps?",
                "a": "Bilwin Apps (bilwinapps.com) is engineered and operated by Bilwin Inc., an independent software studio headquartered in Bodrum, Muğla, Türkiye, and publisher of 10+ Android applications and 3D mobile games under the BilWin developer storefront on Google Play.",
            },
            {
                "q": "Do these browser studios work on iPhone, Android, macOS, Windows, and Linux?",
                "a": "Yes. Every tool is responsive and tested across mobile viewports (iOS Safari and Android Chrome) as well as desktop browsers (Chrome, Edge, Firefox, Safari) with sub-second initial load times.",
            },
            {
                "q": "How accurate are the marketplace fee, loan amortization, and GPU VRAM calculators?",
                "a": "Our calculators implement exact closed-form analytical equations (such as reverse gross fee division, standard annuity amortization, and parameter-bit + GQA KV-cache VRAM modeling) and sync LLM token rates weekly. Always confirm jurisdiction-specific tax filings with your accountant.",
            },
        ],
    },
    "tr": {
        "title": "Bilwin Apps — Ücretsiz 3D, Güvenli PDF, Finans & Yapay Zeka Üretim Stüdyosu (%100 Tarayıcı İçi)",
        "description": "Bilwin Inc. tarafından geliştirilen gizlilik odaklı 3D, PDF, Finans ve Yapay Zeka Üretim Stüdyosu: .MESHY/GLB/renkli 3MF dönüştürme, 55+ animasyonlu 3D karakter rigleme, sunucuya yüklemeden PDF fatura/ekstre → Excel çevirme ve komisyon/VRAM hesaplayıcılar.",
        "eyebrow": "Bilwin Inc. • Dosya Yüklemesiz WebGL & WebAssembly Dijital Üretim Paketi",
        "h1": "3D, Güvenli PDF, Finans & Yapay Zeka Üretim Stüdyosu",
        "subtitle": "Dosyalarınızı hiçbir uzak sunucuya göndermeden %100 kendi cihazınızın tarayıcısında çalışan 16 profesyonel mühendislik ve üretim aracı: .MESHY ve 3D modelleri onarın, çok renkli 3MF boyayın, 3D oyun karakterlerini otomatik rigleyin, gizli PDF ekstreleri Excel'e aktarın ve komisyon / GPU VRAM hesaplayın.",
        "primary_cta": "🧊 3D & .MESHY Stüdyoyu Aç",
        "secondary_cta": "📊 Güvenli PDF → Excel",
        "tertiary_cta": "🦴 3D Karakter Rigleme",
        "search_placeholder": "16 yerel stüdyo aracında ara (örn: .meshy, 3MF, rig, PDF, Excel, komisyon, VRAM, kredi, mesai, SRT)...",
        "trust_badges": [
            "🔒 %100 Tarayıcı İçi Yerel İşleme",
            "⚡ Sunucuya Dosya Yükleme & Sıra Yok",
            "💳 Tamamen Ücretsiz • Üyelik Yok",
            "📱 Mobil & Masaüstü Tam Uyumlu",
        ],
        "categories": [
            {
                "id": "cat-3d",
                "badge": "WebGL2 & Web Worker Mimarisi",
                "title": "🧊 3D Modelleme, 3D Yazıcı Baskı & Oyun Rigleme Stüdyosu",
                "intro": "Yapay zeka 3D model kapsayıcılarını (.meshy) tarayıcıda çözün, açık mesh deliklerini kapatın, çok renkli 3MF filament bölgeleri oluşturun ve karakterlerinize üyeliksiz otomatik iskelet bağlayın.",
                "tools": [
                    {
                        "key": "studio_3d",
                        "title": "Pro 3D & .MESHY Stüdyo",
                        "tag": ".MESHY / GLB / STL / Renkli 3MF",
                        "desc": "256 MB'a kadar .meshy, GLB, STL, 3MF, OBJ, FBX, PLY ve DAE dosyalarını açın. Mesh deliklerini onarın, dokuyu bozmadan poligon düşürün, 45° sarkma analizi yapın ve Bambu Studio, OrcaSlicer ile PrusaSlicer için çok renkli Boyalı 3MF üretin.",
                    },
                    {
                        "key": "rigger_3d",
                        "title": "3D Karakter Otomatik Rigleme & Animasyon Stüdyosu",
                        "tag": "Üyeliksiz Mixamo Alternatifi",
                        "desc": ".meshy, GLB, FBX ve OBJ karakterlere saniyeler içinde iskelet bağlayın. İnsan (Mixamo kemik uyumlu veya AI birleşik parmaklar için Basit El), 4 Ayaklı Hayvan, Ejderha ve Kuş şablonları + 55+ telifsiz CC0 animasyonu tek .GLB paketinde indirin.",
                    },
                ],
            },
            {
                "id": "cat-pdf",
                "badge": "KVKK & Muhasebe Güvenli",
                "title": "📊 Gizli Yerel PDF & Excel Belge İşleme Stüdyosu",
                "intro": "Banka hesap özetleri, e-faturalar, sözleşmeler ve taranmış makbuzları Mozilla PDF.js ve pdf-lib motorlarıyla cihazınızdan tek bir bayt dışarı çıkmadan işleyin.",
                "tools": [
                    {
                        "key": "pdf_to_excel",
                        "title": "Güvenli PDF Tablo, E-Fatura & Banka Ekstresi → Excel (CSV)",
                        "tag": "Yerel Koordinat Çözümleyici",
                        "desc": "Seçilebilir metinli PDF fatura ve banka ekstrelerindeki satır/sütunları X/Y koordinat kümelemesiyle ayrıştırın; hücreleri canlı düzenleyip Türkçe Excel uyumlu (UTF-8 BOM + noktalı virgül) .CSV olarak indirin.",
                    },
                    {
                        "key": "pdf_tools",
                        "title": "Yerel PDF Birleştirici & Fotoğraftan (JPG/PNG) PDF Oluşturucu",
                        "tag": "Tarayıcı İçi pdf-lib",
                        "desc": "Birden fazla PDF dosyasını sırasıyla tek belgede birleştirin veya JPG/PNG fotoğrafları kalite kaybı olmadan çok sayfalı tek bir PDF dosyasına dönüştürün.",
                    },
                ],
            },
            {
                "id": "cat-fin-ai",
                "badge": "B2B, E-Ticaret & Mühendislik",
                "title": "💳 Finans, E-Ticaret Komisyon & Yapay Zeka Hesaplayıcıları",
                "intro": "Ters komisyon denklemleri, haftalık güncellenen LLM API token tarifeleri, ekran kartı VRAM formülleri, kredi anüite ve bordro mesai hesaplamalarıyla hatasız planlama yapın.",
                "tools": [
                    {
                        "key": "fee_calc",
                        "title": "Global Satıcı Komisyonu, Ters Fiyat & Net Kâr Marjı",
                        "tag": "Stripe • PayPal • Etsy • Google Play",
                        "desc": "9 ödeme altyapısı ve uygulama mağazasının kesintilerini ürün maliyeti (COGS) sonrası yan yana kıyaslayın veya hedeflediğiniz net tahsilat için müşteriden istemeniz gereken brüt fiyatı tersinden hesaplayın.",
                    },
                    {
                        "key": "ai_cost_calc",
                        "title": "Yapay Zeka (LLM) API Maliyet & Lokal GPU VRAM Hesaplayıcı",
                        "tag": "OpenAI • Claude • Gemini • VRAM",
                        "desc": "Prompt önbellek oranına göre 12 büyük yapay zeka modelinin aylık API faturasını karşılaştırın veya 8B–671B lokal modeller için gereken ağırlık + KV Cache VRAM miktarını ve RTX 4090/5090, Mac, H100 üretim hızını görün.",
                    },
                    {
                        "key": "loan_calc",
                        "title": "Kredi Taksit (Anüite) & TÜFE Kira Artış Hesaplayıcı",
                        "tag": "Konut / İhtiyaç & Kira",
                        "desc": "Anapara, aylık faiz ve vadeye göre eşit taksit tutarını, toplam faiz yükünü ve 12 aylık TÜFE ortalamasına göre yeni kira bedelini saniyeler içinde hesaplayın.",
                    },
                    {
                        "key": "overtime_calc",
                        "title": "Fazla Mesai (%50 / %100) & Saatlik Ücret Hesaplayıcı",
                        "tag": "4857 İş Kanunu 225 Saat",
                        "desc": "Aylık maaş ve standart çalışma saatine (225 veya 160 saat) göre baz saatlik ücretinizi, 1,5× hafta içi mesai ve 2× resmi tatil/bayram kazancınızı hesaplayın.",
                    },
                    {
                        "key": "crypto_dca",
                        "title": "Kripto & Hisse Kademeli Alım (DCA) ve ROI Hesaplayıcı",
                        "tag": "Ortalama Maliyet & Başabaş",
                        "desc": "Farklı fiyat seviyelerinden yapılan parçalı alımlarda gerçek ağırlıklı ortalama maliyetinizi, toplam adet miktarını ve hedef fiyattaki net kâr/zarar yüzdesini görün.",
                    },
                    {
                        "key": "quick_calc",
                        "title": "Yüzde Değişim, KDV (Dahil/Hariç) & Kriptografik Şifre",
                        "tag": "%1 / %10 / %20 KDV & Güvenlik",
                        "desc": "Yüzde artış/indirim hesaplamalarını, KDV dahil tutardan iç KDV ayıklamayı ve WebCrypto donanım rastgeleliğiyle 16 karakterli güçlü şifre üretimini tek ekranda yapın.",
                    },
                ],
            },
            {
                "id": "cat-creator",
                "badge": "%100 Yerel Canvas & Metin İşleme",
                "title": "✨ Dijital Medya, Altyazı & İçerik Üretim Araçları",
                "intro": "9:16 dikey video güvenli alanlarını test edin, kapak görsellerini 2 MB altına sıkıştırın, kaymış .SRT altyazıları milisaniye hassasiyetinde düzeltin ve metin limitlerini denetleyin.",
                "tools": [
                    {
                        "key": "safe_zone",
                        "title": "9:16 Dikey Video Güvenli Alan (Safe Zone) & 3sn Hook Analizi",
                        "tag": "TikTok • Reels • Shorts Maskesi",
                        "desc": "Videonuzu yayınlamadan önce yazıların beğeni/yorum/açıklama butonlarının altında kalıp kalmadığını tarayıcıda canlı önizleyin ve senaryonuzun ilk 3 saniyelik girişini ölçün.",
                    },
                    {
                        "key": "image_resizer",
                        "title": "Sosyal Medya Görsel Boyutlandırıcı & <2MB Kapak Sıkıştırıcı",
                        "tag": "HTML5 Canvas JPG / WebP / PNG",
                        "desc": "Görsellerinizi YouTube Kapak (1280×720, <2 MB), 1080×1920 dikey veya 1080×1350 portre ölçülerine kırpıp JPG, WebP ya da PNG formatında yerel olarak optimize edin.",
                    },
                    {
                        "key": "srt_fixer",
                        "title": "SRT Altyazı Zaman Kaydırıcı & Milisaniye Senkron Düzeltici",
                        "tag": ".SRT +/- Saniye Kaydırma",
                        "desc": "Sesten erken veya geç gelen .SRT altyazı dosyalarındaki tüm zaman damgalarını tek tıkla +/- saniye kaydırarak anında senkronize edin.",
                    },
                    {
                        "key": "char_counter",
                        "title": "Çoklu Platform Karakter, Kelime & Hashtag Limit Sayacı",
                        "tag": "8 Canlı Platform Çubuğu",
                        "desc": "YouTube Başlık, Instagram Biyografi/Açıklama, X, Bluesky, Threads, LinkedIn ve TikTok karakter sınırlarını canlı doluluk çubuklarıyla gerçek zamanlı kontrol edin.",
                    },
                    {
                        "key": "wa_qr",
                        "title": "WhatsApp Hazır Mesaj Linki (wa.me) & PNG QR Kod Üretici",
                        "tag": "İşletme Linki & İndirilebilir QR",
                        "desc": "Karşılama mesajı eklenmiş tıklanabilir WhatsApp sipariş/iletişim bağlantıları ve baskıya uygun yüksek kontrastlı PNG QR kodları oluşturun.",
                    },
                    {
                        "key": "fonts",
                        "title": "Unicode Tipografi Stilleri & Görünmez Boşluk Üretici",
                        "tag": "14 Matematiksel Unicode Stil",
                        "desc": "Başlık ve profil metinlerini 14 farklı Unicode yazı stiline dönüştürün ve satır hizalama için kullanılan U+2800 görünmez boşluk karakterini kopyalayın.",
                    },
                ],
            },
        ],
        "arch_h2": "Neden Buluta Dosya Yükleyen Siteler Yerine Tarayıcı İçi WebGL & WebAssembly?",
        "arch_intro": "Klasik online dönüştürücü siteler özel 3D modellerinizi, müşteri faturalarınızı ve banka ekstrelerinizi kendi uzak sunucularına yükler; bu durum hem bekleme kuyruklarına ve dosya sınırı ücretlerine hem de ciddi KVKK/GDPR veri sızıntısı riskine yol açar. Bilwin Apps tüm işlem motorunu doğrudan tarayıcınıza taşır.",
        "arch_cards": [
            {
                "icon": "🛡️",
                "title": "Sıfır Sunucu Kaydı & Tam KVKK Gizliliği",
                "desc": "Finansal PDF'leriniz, 3D karakter dosyalarınız ve görselleriniz tarayıcı belleğindeki izole ArrayBuffer, Web Worker ve HTML5 Canvas katmanlarında işlenir; sekmeyi kapattığınız anda bellekten silinir.",
            },
            {
                "icon": "⚙️",
                "title": "Endüstri Standardı İstemci Motorları",
                "desc": "Three.js WebGL2, WebCrypto AES-256-CTR kapsayıcı çözücü, meshoptimizer poligon sadeleştirme, Boykov-Kolmogorov çok renkli 3MF kesim algoritması, Mozilla PDF.js ve pdf-lib çekirdekleriyle çalışır.",
            },
            {
                "icon": "📐",
                "title": "Şeffaf Matematiksel Formüller",
                "desc": "Her finans, vergi, kredi anüite, pazaryeri komisyonu ve ekran kartı VRAM aracının tam matematiksel denklemi ve mühendislik varsayımları çalışma alanının hemen altında açıkça paylaşılır.",
            },
        ],
        "workflow_h2": "Bilwin Apps Üretim Stüdyosu Nasıl Çalışır?",
        "workflow_steps": [
            {
                "title": "İhtiyacınız Olan Stüdyo Aracını Seçin",
                "desc": "Yukarıdaki 16 uzmanlaşmış araçtan istediğinizi açın — üyelik formu, kredi kartı veya masaüstü kurulum paketi gerekmez.",
            },
            {
                "title": "Dosya ve Verileri Cihazınızda İşleyin",
                "desc": ".meshy/GLB/PDF/SRT/görsel dosyanızı sürükleyin veya finans/LLM verilerinizi girin; tüm hesaplama kendi işlemcinizde anında tamamlanır.",
            },
            {
                "title": "Üretime Hazır Çıktıyı Tek Tıkla İndirin",
                "desc": "Dilimleyiciye hazır Boyalı 3MF/STL, Unity/Blender uyumlu rigli GLB, Türkçe Excel uyumlu UTF-8 BOM CSV veya birleştirilmiş PDF dosyanızı hemen kaydedin.",
            },
        ],
        "guides_h2": "Öne Çıkan Mühendislik & Dijital Üretim Rehberleri",
        "guides_cta": "Tüm Teknik Rehberleri İncele →",
        "faq_h2": "Bilwin Apps Üretim Stüdyosu Hakkında Sıkça Sorulan Sorular",
        "faqs": [
            {
                "q": "PDF banka ekstrelerim, faturalarım veya 3D modellerim Bilwin Apps sunucularına yükleniyor mu?",
                "a": "Hayır. Bilwin Apps Üretim Stüdyosu'ndaki 16 aracın tamamı JavaScript, WebGL2, WebCrypto ve WebAssembly kullanarak %100 kendi tarayıcınızın belleğinde çalışır. Dosyalarınız bilgisayarınızdan veya telefonunuzdan dışarı çıkmaz; KVKK, GDPR ve ticari gizlilik açısından tam koruma sağlar.",
            },
            {
                "q": "Araçları ticari 3D baskı, oyun geliştirme ve şirket muhasebesinde ücretsiz kullanabilir miyim?",
                "a": "Evet. 3D modellerinizi onarıp çok renkli 3MF alabilir, 55+ CC0 animasyonlu rigli karakterleri ticari Unity/Unreal/Godot oyunlarınızda kullanabilir, e-faturaları Excel'e aktarabilir ve tüm finansal hesaplayıcıları günlük kota veya filigran olmadan ücretsiz kullanabilirsiniz.",
            },
            {
                "q": "Bilwin Apps şifreli .meshy dosyalarını ek eklenti olmadan nasıl açabiliyor?",
                "a": "Pro 3D Stüdyo ve 3D Karakter Rigleme araçlarımız, container-v1 .meshy başlığını standart tarayıcı WebCrypto motoruyla yerel olarak çözer ve meshopt sıkıştırmalı geometriyi standart GLB, STL, OBJ, USDZ veya çok renkli 3MF formatına dönüştürür.",
            },
            {
                "q": "Bilwin Apps kim tarafından geliştiriliyor?",
                "a": "Bilwin Apps (bilwinapps.com), Muğla / Bodrum merkezli bağımsız yazılım stüdyosu Bilwin Inc. tarafından geliştirilmekte olup Google Play Store'da BilWin geliştirici kimliğiyle yayınlanan 10'dan fazla Android uygulaması ve 3D mobil oyunun resmi web üretim platformudur.",
            },
            {
                "q": "Mobil telefonlarda (iPhone / Android) ve masaüstünde sorunsuz çalışıyor mu?",
                "a": "Evet. Tüm araçlarımız iOS Safari ve Android Chrome mobil ekranlarının yanı sıra Windows, macOS ve Linux masaüstü tarayıcılarında saniyenin altında açılacak şekilde optimize edilmiştir.",
            },
            {
                "q": "Komisyon, kredi, mesai ve yapay zeka GPU VRAM hesaplamaları ne kadar doğrudur?",
                "a": "Hesaplayıcılarımız analitik kapalı form denklemleri (ters brüt komisyon bölümü, eşit taksitli anüite formülü ve parametre × bit + GQA KV Cache bellek modeli) kullanır ve LLM API tarifeleri haftalık güncellenir. Resmi vergi ve bordro beyanları için mali müşavirinizle teyit etmeniz önerilir.",
            },
        ],
    },
}


TOOL_EDITORIAL: dict[str, dict[str, dict[str, Any]]] = {
    "pdf_tools": {
        "en": {
            "app_category": "BusinessApplication",
            "overview_h2": "100% Client-Side PDF Merging & Lossless Image-to-PDF Assembly",
            "overview_paragraphs": [
                "Legal contracts, tax filings, real-estate closing packets, and academic submissions frequently arrive split across multiple PDF attachments and smartphone camera scans. Uploading sensitive identity documents or signed agreements to ad-supported cloud PDF servers exposes confidential records to remote storage logs. Bilwin Apps PDF Tools eliminates that risk by running the open-source pdf-lib document manipulation kernel entirely inside your browser's local memory.",
                "Whether you are combining multi-part vendor invoices into one chronological audit file or packaging high-resolution JPEG and PNG receipts into a clean multi-page PDF report, page-tree copying and XObject image stream embedding happen directly on your CPU in milliseconds — with zero file-size paywalls, zero watermarks, and zero network uploads.",
            ],
            "steps_h3": "Step-by-Step Guide: How to Merge PDFs or Convert Photos to PDF Locally",
            "steps": [
                "To merge existing PDFs, click 'Select PDF Files (Multiple)' in Panel 1 and highlight two or more .pdf documents from your computer or phone (hold Ctrl/Cmd or Shift to pick multiple files in your desired order).",
                "Verify the selected file count and filenames displayed in the live status line, then click 'Merge & Download PDF' to copy every vector page tree into a unified 'bilwinapps_merged.pdf' file.",
                "To convert photos or scanned receipts into a PDF, click 'Select Images (Multiple)' in Panel 2 and select any number of standard .JPG or .PNG images.",
                "Click 'Create & Download PDF' — each image is embedded at its native pixel dimensions onto a dedicated PDF page without blurry re-encoding.",
            ],
            "spec_h3": "Technical Architecture & Page-Tree Specification",
            "spec_formula": "PDF_Out = CopyPageTrees(Doc_1..Doc_N)  |  Image_Page(w, h) = EmbedXObject(JPEG_DCTDecode | PNG_FlateDecode)",
            "spec_notes": [
                "Vector & Font Preservation: Merging PDFs copies raw internal PDF page dictionaries and embedded font subsets directly without rasterizing text, keeping selectable text crisp at any zoom level.",
                "Direct DCTDecode Embedding: JPEG images are wrapped directly into PDF DCTDecode streams without re-compressing pixels, preventing generation loss and keeping output file sizes compact.",
                "Encrypted PDF Handling: Password-locked PDFs with owner/user encryption flags must be unlocked locally before page-tree merging; standard unencrypted e-invoices and bank statements merge instantaneously.",
            ],
            "faq_h2": "PDF Merger & Image-to-PDF Frequently Asked Questions",
            "faqs": [
                {
                    "q": "Are my confidential PDF contracts or ID scans uploaded to any server?",
                    "a": "Never. Both the PDF Merger and Image-to-PDF engines run 100% locally in your browser using client-side JavaScript (pdf-lib). Even if you turn off your internet connection after loading this page, merging and PDF creation continue working offline.",
                },
                {
                    "q": "Does merging PDFs degrade text sharpness or searchable text layers?",
                    "a": "No. Unlike screenshot-based converters, our engine copies the original vector text, form annotations, and vector graphics streams intact, so every merged page remains 100% searchable and printable at full DPI.",
                },
                {
                    "q": "How many PDF files or JPG/PNG images can I combine at once?",
                    "a": "There is no artificial server quota or page limit. Practical capacity depends only on your device's available browser RAM — typical laptops and smartphones easily merge dozens of multi-megabyte PDFs or 50+ high-resolution photos in a single batch.",
                },
                {
                    "q": "How can I extract tables from a PDF into Microsoft Excel instead of merging?",
                    "a": "If you need editable rows and columns from a PDF bank statement or invoice, open our companion Private PDF to Excel (CSV) Extractor, which parses X/Y text coordinates locally.",
                },
            ],
            "related": ["pdf_to_excel", "image_resizer", "fee_calc", "quick_calc"],
        },
        "tr": {
            "app_category": "BusinessApplication",
            "overview_h2": "Dosya Yüklemeden %100 Tarayıcı İçi PDF Birleştirme & Fotoğraftan PDF Üretimi",
            "overview_paragraphs": [
                "Resmi başvurular, kira ve iş sözleşmeleri, muhasebe mutabakat ekleri ve e-arşiv faturalar çoğu zaman ayrı ayrı PDF dosyaları veya telefonla çekilmiş JPG/PNG görseller halinde bulunur. Kimlik fotokopisi, tapu, bordro veya imzalı sözleşme gibi hassas belgeleri uzak bulut sunucularına yüklemek KVKK ve kurumsal bilgi güvenliği açısından ciddi risk taşır. Bilwin Apps PDF Araçları, açık kaynaklı pdf-lib belge işleme çekirdeğini doğrudan tarayıcınızın yerel belleğinde çalıştırarak bu riski tamamen ortadan kaldırır.",
                "İster birden fazla PDF raporu tek bir dosyada birleştirin, ister telefonunuzla çektiğiniz fiş ve belge fotoğraflarını çok sayfalı tek bir PDF haline getirin; tüm sayfa ağacı birleştirme ve görsel gömme işlemleri cihazınızın işlemcisinde milisaniyeler içinde, filigransız ve günlük kota sınırı olmadan tamamlanır.",
            ],
            "steps_h3": "Adım Adım Kullanım Rehberi: PDF Birleştirme ve JPG/PNG → PDF Dönüştürme",
            "steps": [
                "Mevcut PDF belgelerini birleştirmek için 1. kutudaki 'PDF Dosyalarını Seç (Çoklu)' butonuna tıklayın ve bilgisayarınızdan veya telefonunuzdan en az 2 adet PDF dosyasını istediğiniz sırayla seçin.",
                "Durum satırında seçilen dosya sayısını ve isimlerini doğruladıktan sonra 'PDF'leri Birleştir & İndir' butonuna basarak tüm sayfaları tek bir 'bilwinapps_merged.pdf' dosyası olarak kaydedin.",
                "Fotoğrafları tek bir PDF belgesine dönüştürmek için 2. kutudaki 'Fotoğrafları Seç (Çoklu)' butonuna dokunup dilediğiniz sayıda JPG veya PNG görselini seçin.",
                "'PDF Oluştur & İndir' butonuna tıkladığınızda her fotoğraf orijinal çözünürlüğü bozulmadan ayrı birer PDF sayfası olarak tek dosyada birleştirilir ve cihazınıza indirilir.",
            ],
            "spec_h3": "Teknik Mimari & Vektörel Sayfa Birleştirme Özelliği",
            "spec_formula": "Birleşik_PDF = SayfaAğacıKopyala(Belge_1..Belge_N)  |  Görsel_Sayfa(w, h) = XObjectGöm(JPEG_DCT | PNG_Flate)",
            "spec_notes": [
                "Vektörel Metin ve Kalite Koruması: PDF birleştirme işlemi sayfaları resme çevirmez; orijinal vektörel yazı katmanlarını ve fontları birebir kopyalar. Böylece metinler seçilebilir ve yüksek baskı kalitesinde kalır.",
                "Kayıpsız JPEG/PNG Akışı: JPG fotoğraflar yeniden sıkıştırılmadan doğrudan PDF DCTDecode akışı olarak gömülür; bu sayede hem görüntü netliği korunur hem de dosya boyutu şişmez.",
                "Şifreli Belge Uyarısı: Açılış şifresiyle kilitlenmiş PDF dosyalarının birleştirilmeden önce şifresinin kaldırılmış olması gerekir; standart e-fatura ve banka dekontları anında birleştirilir.",
            ],
            "faq_h2": "PDF Birleştirme & Fotoğrafı PDF Yapma Hakkında Sıkça Sorulan Sorular",
            "faqs": [
                {
                    "q": "PDF sözleşmelerim veya kimlik/fatura fotoğraflarım sunucuya yükleniyor mu?",
                    "a": "Kesinlikle hayır. Tüm birleştirme ve PDF oluşturma işlemleri %100 kendi tarayıcınızın belleğinde (pdf-lib ile) gerçekleştirilir. Sayfa açıldıktan sonra internetinizi kapatsanız bile araç çevrimdışı çalışmaya devam eder.",
                },
                {
                    "q": "Birleştirilen PDF dosyalarına filigran (logo) ekleniyor mu veya sayfa sınırı var mı?",
                    "a": "Hayır. Oluşturulan PDF belgelerine hiçbir reklam veya filigran eklenmez; üyelik şartı veya günlük dosya/sayfa kısıtlaması yoktur.",
                },
                {
                    "q": "Fotoğrafları PDF yaptığında dosya boyutu çok büyürse nasıl küçültebilirim?",
                    "a": "Çok yüksek megapikselli telefon fotoğraflarını PDF yapmadan önce Görsel Boyutlandırıcı & <2MB Sıkıştırıcı aracımızla optimize edip ardından tek PDF'te birleştirerek çok hafif belgeler elde edebilirsiniz.",
                },
                {
                    "q": "PDF içindeki tabloyu Excel'e aktarmak için hangi aracı kullanmalıyım?",
                    "a": "PDF fatura veya banka ekstresindeki satır ve sütunları düzenlenebilir tabloya çevirmek için yine %100 yerel çalışan Güvenli PDF → Excel (CSV) Çıkarıcı aracımızı kullanabilirsiniz.",
                },
            ],
            "related": ["pdf_to_excel", "image_resizer", "fee_calc", "quick_calc"],
        },
    },
    "overtime_calc": {
        "en": {
            "app_category": "FinanceApplication",
            "overview_h2": "Accurate Overtime Pay (1.5× & 2×) and Base Hourly Wage Modeling",
            "overview_paragraphs": [
                "Whether you are verifying a monthly payslip, budgeting shift labor costs for a retail or engineering team, or comparing salaried compensation against hourly overtime entitlements, small errors in the monthly standard-hour divisor significantly distort final pay. Different labor jurisdictions mandate distinct standard monthly divisors — such as 160 hours (40h × 4 weeks), 173.33 hours (40h × 52 weeks ÷ 12 months under US/EU payroll conventions), or 225 hours (45h weekly legal standard including paid weekly rest days under Turkish Labor Law No. 4857).",
                "Bilwin Apps Overtime Pay Calculator gives employees, freelancers, and HR coordinators instant transparency by letting you configure your exact monthly salary, contractual monthly divisor, 1.5× regular overtime hours, and 2.0× public-holiday or weekend double-time hours in real time.",
            ],
            "steps_h3": "How to Calculate Your Hourly Rate & Monthly Overtime Earnings",
            "steps": [
                "Enter your base Monthly Salary (net or gross — keep your choice consistent, as output figures match the same net/gross basis you enter).",
                "Set your Monthly Standard Hours divisor: use 173.33 (or 160) for standard 40-hour workweeks, 195 for 45-hour net weeks, or 225 for statutory 30-day × 7.5-hour payroll contracts.",
                "Input your Regular Overtime Hours worked above the weekly threshold (paid at the standard 1.5× time-and-a-half multiplier).",
                "Input any Holiday / Weekend Double-Time Hours (paid at 2.0×) to view your exact Base Hourly Rate, Total Overtime Bonus, and Total Monthly Compensation.",
            ],
            "spec_h3": "Exact Payroll Overtime Equations",
            "spec_formula": "Hourly_Rate = Salary ÷ Standard_Hours  |  Overtime_Pay = (Hours_1.5x × Hourly_Rate × 1.5) + (Hours_2x × Hourly_Rate × 2.0)",
            "spec_notes": [
                "Consistent Net vs Gross Basis: Entering net take-home salary estimates net overtime pay before progressive tax-bracket shifts; entering gross salary computes exact gross statutory overtime.",
                "Half-Hour Precision: Supports 0.5-hour increments (e.g., 12.5 hours) so partial shift extensions are accounted for accurately.",
                "Annual Statutory Caps: Many labor codes cap mandatory overtime at 270 hours per calendar year and require written employee consent.",
            ],
            "faq_h2": "Overtime & Hourly Wage Frequently Asked Questions",
            "faqs": [
                {
                    "q": "Why do some payroll systems divide monthly salary by 173.33 or 225 instead of 160?",
                    "a": "Because most months have 30 or 31 days rather than exactly 4 weeks. A 40-hour week across 52 weeks equals 2,080 annual hours ÷ 12 = 173.33 hours/month, while statutory 45-hour codes that include paid Sunday rest calculate 30 days × 7.5 hours = 225 hours/month.",
                },
                {
                    "q": "Should I enter my gross salary or net salary?",
                    "a": "Official payroll software calculates overtime on gross base wages and then deducts income tax and social security. However, entering your current net salary gives a very fast, practical approximation of your net extra take-home cash.",
                },
                {
                    "q": "How is public holiday work compensated compared to regular weekday overtime?",
                    "a": "Regular overtime beyond standard weekly hours is typically paid at 1.5× (50% premium). Working on a statutory public holiday normally adds an extra full day/hour of pay on top of base holiday pay, modeled here at the 2.0× multiplier.",
                },
                {
                    "q": "Can I log my daily overtime shifts on Android throughout the month?",
                    "a": "Yes! Bilwin Inc. publishes the free 'Mesailerim: Overtime Tracker' Android app on Google Play so you can record daily shift hours on your phone and verify monthly totals automatically.",
                },
            ],
            "related": ["loan_calc", "fee_calc", "quick_calc", "pdf_to_excel"],
        },
        "tr": {
            "app_category": "FinanceApplication",
            "overview_h2": "4857 Sayılı İş Kanunu Uyumlu Fazla Mesai (%50 / %100) ve Saatlik Ücret Hesaplama",
            "overview_paragraphs": [
                "Ay sonunda bordronuzdaki fazla mesai tutarını doğrulamak veya işletmenizde vardiya maliyetlerini planlamak için en kritik adım aylık maaşın doğru standart çalışma saatine bölünmesidir. Türkiye'de 4857 sayılı İş Kanunu uygulamalarında haftalık 45 saatlik çalışma süresi, hafta tatili dahil aylık 30 gün × 7,5 saat = 225 saat üzerinden baz saatlik ücrete dönüştürülür.",
                "Bilwin Apps Fazla Mesai Hesaplayıcı; aylık maaşınızı, standart aylık saat bölenini (Türkiye için varsayılan 225 saat, uluslararası 40 saatlik sözleşmeler için 160/173 saat), %50 zamlı normal fazla mesai sürenizi ve %100 zamlı resmi tatil / bayram çalışmalarınızı saniyeler içinde şeffaf biçimde hesaplar.",
            ],
            "steps_h3": "Adım Adım Fazla Mesai ve Saatlik Kazanç Hesaplama Rehberi",
            "steps": [
                "Aylık Maaş kutusuna mevcut maaşınızı girin (net ele geçen tahmini görmek için net maaşınızı, brüt bordro tahakkuku için brüt çıplak maaşınızı yazabilirsiniz).",
                "Aylık Standart Çalışma Saati kutusunu Türkiye İş Kanunu standartları için 225 olarak bırakın (özel kısmi süreli veya yurt dışı sözleşmelerde kendi saat böleninizi girebilirsiniz).",
                "Haftalık 45 saati aşan çalışmalarınız için Normal Fazla Mesai Saati (1,5×) alanına toplam saatinizi (buçuklu saatler için örn. 12.5) girin.",
                "Ulusal bayram ve genel tatil günlerindeki çalışmalarınızı Resmi Tatil Mesaisi (2×) kutusuna ekleyerek Saatlik Ücret, Toplam Mesai Kazancı ve Toplam Aylık Gelir kartlarını anında inceleyin.",
            ],
            "spec_h3": "Resmi Fazla Mesai Matematiksel Formülü",
            "spec_formula": "Saatlik_Ücret = Aylık_Maaş ÷ 225  |  Mesai_Kazancı = (Normal_Saat × Saatlik × 1,5) + (Tatil_Saati × Saatlik × 2,0)",
            "spec_notes": [
                "Çıplak Ücret Kuralı: Fazla mesai hesabında yol, yemek, prim gibi yan haklar hariç tutularak temel (çıplak) aylık ücret 225'e bölünür.",
                "Vergi Dilimi Etkisi: Yılın ilerleyen aylarında kümülatif gelir vergisi matrahınız %15'ten %20 veya %27 dilimine geçerse net ele geçen mesai tutarında ufak vergi farkları oluşabilir.",
                "Yıllık 270 Saat Sınırı: İş Kanunu uyarınca bir işçiye yılda en fazla 270 saat fazla çalışma yaptırılabilir.",
            ],
            "faq_h2": "Fazla Mesai ve Saatlik Ücret Hakkında Sıkça Sorulan Sorular",
            "faqs": [
                {
                    "q": "Türkiye'de aylık maaş neden 180 yerine 225 saate bölünür?",
                    "a": "Haftalık yasal çalışma süresi 45 saattir (günlük 7,5 saat × 6 iş günü). İş Kanunu'na göre çalışılmayan 1 günlük hafta tatili ücreti de aylık maktu maaşın içinde ödendiğinden aylık bölen 30 gün × 7,5 saat = 225 saat olarak kabul edilir.",
                },
                {
                    "q": "Haftalık 45 saatin altındaki sözleşmelerde fazla sürelerle çalışma farkı nedir?",
                    "a": "İş sözleşmesinde haftalık çalışma 40 saat belirlenmişse 40 ile 45 saat arasındaki süre 'fazla sürelerle çalışma' sayılır ve 1,25× (%25 zamlı) ödenir; 45 saati aşan kısım ise 1,5× (%50 zamlı) hesaplanır.",
                },
                {
                    "q": "Resmi tatil ve bayram mesaisi nasıl ödenir?",
                    "a": "Ulusal bayram ve genel tatil günlerinde çalışmayan işçiye o günün ücreti tam ödenir; tatilde çalışılması halinde çalışılan her gün/saat için ayrıca bir kat daha ücret ödendiğinden toplam karşılığı 2× katına ulaşır.",
                },
                {
                    "q": "Günlük mesailerimi telefondan düzenli kaydedebileceğim bir uygulama var mı?",
                    "a": "Evet. Bilwin Inc. tarafından Google Play'de ücretsiz sunulan 'Mesailerim: Fazla Mesai Takip' Android uygulamasıyla günlük vardiyalarınızı takvime işleyip aylık hakedişinizi otomatik takip edebilirsiniz.",
                },
            ],
            "related": ["loan_calc", "fee_calc", "quick_calc", "pdf_to_excel"],
        },
    },
    "loan_calc": {
        "en": {
            "app_category": "FinanceApplication",
            "overview_h2": "Amortized Loan / Mortgage Installment & Annual Rent Escalation Analysis",
            "overview_paragraphs": [
                "Evaluating whether to sign a fixed-rate mortgage, auto loan, personal credit line, or lease renewal requires seeing beyond the headline principal amount. Because consumer and housing loans amortize via compound monthly interest, extending a loan term lowers the monthly installment slightly while dramatically increasing cumulative interest paid to the lender.",
                "Bilwin Apps Loan & Rent Calculator combines a precise equal-installment (annuity) loan amortization engine with an instant percentage rent-escalation calculator on one screen — allowing homebuyers, tenants, and property investors to compare monthly mortgage servicing against projected rental obligations in seconds.",
            ],
            "steps_h3": "Step-by-Step Guide: Modeling Loan Payments & Rent Adjustments",
            "steps": [
                "Enter your total financed principal in 'Loan Amount' (after subtracting any down payment).",
                "Enter the effective 'Monthly Interest Rate (%)' — note that if your bank quotes an annual APR (e.g., 7.2% per year), divide by 12 to enter 0.60% monthly; in markets like Türkiye where banks quote monthly rates directly (e.g., 3.05%/month), enter that figure as quoted.",
                "Set the repayment 'Term (Months)' (from 1 to 360 months / 30 years) to compute your exact Monthly Payment, Total Interest Cost, and Total Repayment.",
                "In Panel 2, enter your Current Monthly Rent and the annual CPI/contract Increase Rate (%) to view both the monthly cash difference and your new total rent.",
            ],
            "spec_h3": "Closed-Form Annuity Amortization & Rent Formulas",
            "spec_formula": "M = P × [ r(1 + r)^n ] ÷ [ (1 + r)^n − 1 ]   (for r > 0; M = P ÷ n for r = 0)  |  New_Rent = Rent_0 × (1 + Pct ÷ 100)",
            "spec_notes": [
                "Variables: P = Principal loan amount, r = periodic monthly interest rate (percentage ÷ 100), n = total number of monthly installments, and M = fixed monthly payment.",
                "Zero-Interest Edge Case: Setting monthly interest rate to 0% cleanly switches to straight-line principal division (P ÷ n) for 0% installment promotions.",
                "Taxes & Ancillary Fees: Certain consumer loans carry statutory surcharges on top of nominal bank interest (such as KKDF/BSMV in Türkiye or origination fees); include your effective all-in monthly rate for exact parity.",
            ],
            "faq_h2": "Loan Installment & Rent Increase Frequently Asked Questions",
            "faqs": [
                {
                    "q": "Why does early loan repayment mostly pay interest rather than principal?",
                    "a": "Under standard annuity amortization, interest each month is charged on the remaining principal balance (Balance × r). In month 1, the balance is at its peak so interest consumes most of the payment; over time, as principal shrinks, the principal share accelerates.",
                },
                {
                    "q": "My bank quoted an annual interest rate (APR). How do I enter it here?",
                    "a": "Divide the nominal annual rate by 12 to obtain the monthly periodic rate. For example, a 6.60% annual mortgage rate corresponds to 0.55% per month over 360 months.",
                },
                {
                    "q": "How is the legal rent increase ceiling determined?",
                    "a": "Depending on local tenancy law, annual lease renewals are either negotiated by contract or capped by official inflation indices — for example, Türkiye caps residential and commercial renewals at the 12-month average CPI (TÜFE) published monthly by TÜİK.",
                },
                {
                    "q": "How can I compare buying a home with a mortgage versus continuing to rent?",
                    "a": "Compare the Monthly Interest portion of your loan (unrecoverable financing cost) against your projected New Monthly Rent in Panel 2, factoring in down-payment opportunity cost and property maintenance.",
                },
            ],
            "related": ["overtime_calc", "crypto_dca", "fee_calc", "quick_calc"],
        },
        "tr": {
            "app_category": "FinanceApplication",
            "overview_h2": "Eşit Taksitli (Anüite) Kredi Hesaplama & TÜFE Kira Artış Analizi",
            "overview_paragraphs": [
                "Konut kredisi, taşıt kredisi veya ihtiyaç kredisi kullanırken yalnızca aylık taksit tutarına odaklanmak toplam geri ödeme yükünü gözden kaçırmanıza neden olabilir. Bileşik aylık faizle çalışan anüite kredi sisteminde vade uzadıkça aylık taksit bir miktar düşse de bankaya ödenen toplam faiz maliyeti katlanarak artar.",
                "Bilwin Apps Kredi & Kira Hesaplayıcı; bankaların aylık faiz oranlarına göre kuruşu kuruşuna aylık taksit ve toplam faiz hesaplamasını, 12 aylık TÜFE ortalamasına dayalı kira artış hesaplayıcısıyla tek ekranda birleştirerek ev sahipleri, kiracılar ve yatırımcılar için hızlı karar desteği sunar.",
            ],
            "steps_h3": "Adım Adım Kredi Taksiti ve Yeni Kira Tutarı Hesaplama",
            "steps": [
                "Kredi Tutarı alanına peşinat düşüldükten sonra bankadan kullanacağınız net anapara tutarını girin.",
                "Aylık Faiz Oranı (%) kutusuna bankanın sunduğu aylık akdi faiz oranını yazın (örneğin %3,05). Sıfır faizli taksit kampanyaları için 0 girebilirsiniz.",
                "Vade (Ay) kutusuna 1 ile 360 ay (30 yıl) arasındaki geri ödeme süresini girerek Aylık Taksit, Toplam Faiz ve Toplam Geri Ödeme sonuçlarını anında görün.",
                "Kira Artış bölümünde mevcut aylık kiranızı ve sözleşme yenileme dönemindeki 12 aylık TÜFE ortalamasını (veya anlaşılan artış yüzdesini) girerek artış farkını ve yeni kiranızı hesaplayın.",
            ],
            "spec_h3": "Anüite Kredi Taksit ve Kira Artış Formülü",
            "spec_formula": "Taksit = P × [ r(1 + r)^n ] ÷ [ (1 + r)^n − 1 ]  |  Yeni_Kira = Mevcut_Kira × (1 + Artış_Yüzdesi ÷ 100)",
            "spec_notes": [
                "Formül Değişkenleri: P = Anapara kredi tutarı, r = aylık ondalık faiz oranı (Yüzde ÷ 100), n = toplam taksit (ay) sayısıdır.",
                "KKDF ve BSMV Notu: Konut kredileri KKDF ve BSMV'den muaftır (yalnızca girilen faiz çalışır). İhtiyaç kredilerinde ise faiz tutarı üzerinden ayrıca vergi kesintisi uygulandığından bankanın efektif aylık maliyet oranını girmeniz tam eşleşme sağlar.",
                "Yasal Kira Tavanı: Türk Borçlar Kanunu md. 344 uyarınca konut ve çatılı işyeri kiralarında yıllık artış oranı TÜİK'in açıkladığı on iki aylık ortalamalara göre TÜFE değişim oranını aşamaz.",
            ],
            "faq_h2": "Kredi Taksit ve Kira Artışı Hakkında Sıkça Sorulan Sorular",
            "faqs": [
                {
                    "q": "Kredi vadesini 36 aydan 60 aya veya 120 aya uzatmak neden toplam ödemeyi çok artırır?",
                    "a": "Her ay kalan anapara üzerinden yeniden aylık faiz işlediği için vade uzadığında anapara çok daha yavaş erir. Vade seçerken bütçenizi zorlamayan en kısa vadeyi tercih etmek toplam faiz yükünü ciddi oranda düşürür.",
                },
                {
                    "q": "Faiz oranı olarak yıllık değil aylık oranı mı girmeliyim?",
                    "a": "Evet. Türkiye'de bankalar konut ve ihtiyaç kredisi tekliflerini aylık faiz yüzdesi (örn. %2,89 veya %3,49) olarak açıklar; bu değeri doğrudan Aylık Faiz Oranı kutusuna yazabilirsiniz.",
                },
                {
                    "q": "Kira artışında hangi enflasyon verisi yasal üst sınırdır?",
                    "a": "Yıllık manşet TÜFE değil, TÜİK bülteninde her ayın 3'ünde açıklanan 'On İki Aylık Ortalamalara Göre Değişim (%)' verisi konut ve işyeri kira zamlarında yasal üst tavanı belirler.",
                },
                {
                    "q": "Türkiye genelinde satılık ve kiralık konut ilanlarını mobilde nasıl inceleyebilirim?",
                    "a": "Bilwin Inc. tarafından geliştirilen ücretsiz 'EvimCep: Satılık & Kiralık Ev' Android uygulamasını Google Play'den indirerek güncel konut ilanlarına hızlıca göz atabilirsiniz.",
                },
            ],
            "related": ["overtime_calc", "crypto_dca", "fee_calc", "quick_calc"],
        },
    },
    "crypto_dca": {
        "en": {
            "app_category": "FinanceApplication",
            "overview_h2": "Multi-Tranche Dollar-Cost Averaging (DCA), Break-Even & ROI Mathematics",
            "overview_paragraphs": [
                "Scaling into volatile equities, ETFs, or digital assets across multiple price levels (Dollar-Cost Averaging or tranche-based limit orders) protects portfolios against single-entry timing risk. Yet many traders mistakenly average their entry prices using a simple arithmetic mean — forgetting that fixed-capital buys at lower prices acquire proportionally more units and pull the true break-even price lower than a naive average.",
                "Bilwin Apps Crypto & Stock DCA Calculator models staggered buy tranches with exact unit-weighted math, instantly revealing your true average entry price, cumulative position size, total invested capital, and net profit/loss (ROI %) at any current or target exit price.",
            ],
            "steps_h3": "How to Calculate Weighted Average Entry Price & Target Profit",
            "steps": [
                "Enter the execution price and total capital spent (in USD, EUR, or local currency) for Buy #1 and Buy #2.",
                "Optionally add a third dip-buying tranche in Buy #3 (or set Buy #3 amount to 0 if comparing just two orders).",
                "Enter your Current Market Price or Target Take-Profit Sell Price in the target field.",
                "Review your exact Unit-Weighted Average Entry Price (your true break-even level), Total Units Acquired / Total Cost, and Net PnL in both cash and ROI percentage.",
            ],
            "spec_h3": "Weighted Harmonic / Position-Cost DCA Formula",
            "spec_formula": "Units_i = Capital_i ÷ Price_i  |  Avg_Entry = (∑ Capital_i) ÷ (∑ Units_i)  |  ROI_% = [ (∑ Units_i × Target_Price − ∑ Capital_i) ÷ ∑ Capital_i ] × 100",
            "spec_notes": [
                "Harmonic Mean Advantage: Investing $500 at $100 (5.00 units) and $500 at $60 (8.333 units) yields 13.333 units for $1,000 — a true break-even of $75.00, significantly better than the arithmetic midpoint of $80.00!",
                "Asset-Agnostic Precision: Displays 4-decimal entry precision and 3-decimal unit quantities, working cleanly for fractional Bitcoin/crypto, US stocks, gold ounces, or forex lots.",
                "Exchange Maker/Taker Fees: For high-precision trading, add your 0.1% spot exchange fee into the capital spent per tranche.",
            ],
            "faq_h2": "DCA Average Cost & ROI Frequently Asked Questions",
            "faqs": [
                {
                    "q": "Why is my true DCA average entry lower than `(Price 1 + Price 2) ÷ 2`?",
                    "a": "When you allocate equal dollar amounts at each level, the lower price buys more shares or coins. Because your final average is weighted by quantity acquired, lower-priced tranches carry heavier weight — producing the harmonic mean.",
                },
                {
                    "q": "How can I simulate more than 3 buy tranches?",
                    "a": "Combine your existing historical position into Buy #1 (enter your current average cost as Buy #1 Price and your total invested cost basis as Buy #1 Amount), then use Buy #2 and Buy #3 to model two upcoming limit orders!",
                },
                {
                    "q": "Does this calculator work for traditional stocks, ETFs, and gold as well as crypto?",
                    "a": "Yes. The unit-weighted cost basis and ROI equations are universal across equities, index ETFs, commodities, and digital currencies in any currency denomination.",
                },
                {
                    "q": "Does this tool provide investment or trading recommendations?",
                    "a": "No. Bilwin Apps DCA Calculator is strictly a deterministic portfolio mathematics tool for educational and planning use, not financial advice.",
                },
            ],
            "related": ["fee_calc", "loan_calc", "quick_calc", "overtime_calc"],
        },
        "tr": {
            "app_category": "FinanceApplication",
            "overview_h2": "Kademeli Alım (DCA) Ağırlıklı Ortalama Maliyet, Başabaş Noktası ve ROI Analizi",
            "overview_paragraphs": [
                "Hisse senedi, yatırım fonu, altın veya kripto varlıklarda tüm sermayeyi tek fiyattan girmek yerine düşüşlerde parçalı (kademeli / DCA) alım yapmak, zamanlama riskini düşürmenin en disiplinli yoludur. Ancak yatırımcıların sık yaptığı bir hata, alım fiyatlarını düz aritmetik ortalamayla toplamaktır; oysa düşük fiyattan ayrılan aynı tutar daha fazla adet satın aldığı için gerçek başabaş maliyeti aritmetik ortalamadan daha aşağı çekilir.",
                "Bilwin Apps Kripto & Hisse DCA Hesaplayıcı, farklı kademelerden yaptığınız alımları adet ağırlıklı gerçek formülle birleştirerek net ortalama giriş fiyatınızı, biriken toplam lot/coin adedini ve hedef satış fiyatındaki net kâr/zarar (ROI %) oranınızı saniyeler içinde gösterir.",
            ],
            "steps_h3": "Adım Adım Kademeli Alım Ortalama Maliyet ve Kâr Hesaplama",
            "steps": [
                "1. Alım ve 2. Alım satırlarına işlem yaptığınız birim fiyatı ve o kademede harcadığınız toplam tutarı ($ veya ₺) girin.",
                "Üçüncü bir destek kademesi planlıyorsanız 3. Alım Fiyatı ve Tutarı alanlarını doldurun (yalnızca iki alım hesaplamak için 3. alım tutarını 0 bırakabilirsiniz).",
                "Güncel piyasa fiyatını veya satmayı planladığınız hedef fiyatı 'Güncel / Hedef Satış Fiyatı' kutusuna yazın.",
                "Ortalama Maliyet (başabaş fiyatınız), Toplam Adet / Yatırım ve Net Kâr/Zarar (ROI %) kartlarından pozisyonunuzun tam durumunu inceleyin.",
            ],
            "spec_h3": "Adet Ağırlıklı DCA ve ROI Matematiksel Denklemi",
            "spec_formula": "Adet_i = Tutar_i ÷ Fiyat_i  |  Ort_Maliyet = (∑ Tutar_i) ÷ (∑ Adet_i)  |  ROI_% = [ (∑ Adet_i × Hedef_Fiyat − ∑ Tutar_i) ÷ ∑ Tutar_i ] × 100",
            "spec_notes": [
                "Harmonik Ortalama Avantajı: 100$'dan 500$ (5 adet) ve 60$'dan 500$ (8,333 adet) alım yaptığınızda 1.000$ karşılığında 13,333 adet birikir; gerçek başabaş maliyetiniz 80$ değil tam 75,00$ olur!",
                "Mevcut Portföye Ek Alım Simülasyonu: Portföyünüzde daha önce birikmiş pozisyonunuz varsa 1. Alım kısmına mevcut ortalama maliyetinizi ve toplam yatırım tutarınızı yazıp 2. ve 3. kutularda yeni ekleme senaryolarını test edebilirsiniz.",
                "Evrensel Varlık Uyumu: BIST hisse senetleri, ABD ETF'leri, gram altın veya kripto paralar için para biriminden bağımsız 4 ondalık hassasiyetle çalışır.",
            ],
            "faq_h2": "Kademeli Alım (DCA) Hakkında Sıkça Sorulan Sorular",
            "faqs": [
                {
                    "q": "Gerçek ortalama maliyet neden iki fiyatın toplamının yarısından düşük çıkıyor?",
                    "a": "Eşit nakit tutarlarla alım yapıldığında fiyat düştükçe aynı parayla daha fazla adet (lot/coin) alınır. Maliyet toplam harcanan paranın toplam adede bölümü olduğu için alt kademeler ortalamayı daha güçlü aşağı çeker.",
                },
                {
                    "q": "3'ten fazla kademeli alımı bu araçta nasıl hesaplayabilirim?",
                    "a": "İlk 3 alımın sonucunda çıkan 'Ortalama Maliyet' ve 'Toplam Yatırım' değerlerini 1. Alım satırına taşıyarak üzerine yeni kademeler eklemeye sınırsız şekilde devam edebilirsiniz.",
                },
                {
                    "q": "Hem hisse senedi hem kripto para hesaplamalarında kullanılabilir mi?",
                    "a": "Evet. Kesirli kripto adetlerinden tam lotlu hisse senetlerine ve emtialara kadar tüm piyasalarda aynı matematiksel maliyet formülü geçerlidir.",
                },
                {
                    "q": "Bu hesaplayıcı yatırım tavsiyesi sunar mı?",
                    "a": "Hayır. Araç tamamen matematiksel ortalama maliyet, başabaş noktası ve getiri yüzdesi hesaplamak amacıyla tasarlanmıştır; herhangi bir finansal veya yatırım tavsiyesi içermez.",
                },
            ],
            "related": ["fee_calc", "loan_calc", "quick_calc", "overtime_calc"],
        },
    },
    "quick_calc": {
        "en": {
            "app_category": "UtilitiesApplication",
            "overview_h2": "Daily Percentage Math, Exact Forward/Reverse VAT & Cryptographic Passwords",
            "overview_paragraphs": [
                "In everyday invoicing, retail pricing, and system administration, three micro-tasks recur dozens of times a week: computing percentage markups or discounts, extracting net pre-tax prices from VAT-inclusive totals, and generating high-entropy credentials for new SaaS or database accounts. Opening separate bloated sites for each wastes focus and often exposes a classic accounting error on reverse VAT extraction.",
                "Bilwin Apps Quick Calc unifies all three utilities into a single zero-latency workspace — pairing instant percentage delta math and exact inclusive/exclusive VAT decomposition with a hardware-backed WebCrypto CSPRNG password generator.",
            ],
            "steps_h3": "How to Use the Percentage, VAT & Secure Password Modules",
            "steps": [
                "In Panel 1 (Percentage), enter any base number and percentage rate to see three simultaneous answers: X% of the number, the number increased by +X%, and the number discounted by −X%.",
                "In Panel 2 (VAT / Sales Tax), enter the invoice amount and choose the tax tier (1%, 10%, 18%, or 20%) to view both VAT-Added (+Tax) and VAT-Excluded (reverse pre-tax net + extracted tax portion) figures.",
                "In Panel 3 (Strong Password Generator), a fresh 16-character password is generated locally via `window.crypto.getRandomValues` on load.",
                "Click 'New' to roll a fresh cryptographic string or 'Copy' to place it on your clipboard — no password is ever transmitted over the network.",
            ],
            "spec_h3": "Reverse VAT Extraction & CSPRNG Entropy Formulas",
            "spec_formula": "VAT_Incl = Net × (1 + r)  |  Net_From_Gross = Gross ÷ (1 + r)  |  Entropy H = 16 × log2(66) ≈ 96.7 bits",
            "spec_notes": [
                "Why Subtracting 20% Fails on Reverse VAT: If a VAT-inclusive receipt is $1,000 at 20% VAT, subtracting 20% gives $800 (wrong, because $800 × 1.20 = $960!). Dividing by 1.20 yields the exact $833.33 pre-tax net plus $166.67 VAT.",
                "Unambiguous Character Alphabet: Our CSPRNG password alphabet omits visually confusing glyphs (`0/O`, `1/l/I`) while retaining uppercase, lowercase, digits, and symbols (`!@#$%&*?`) for ~96.7 bits of brute-force resistance.",
                "100% Ephemeral Memory: Generated passwords exist solely inside the read-only input element in your tab and are never logged or stored.",
            ],
            "faq_h2": "Percentage, VAT & Password Generator FAQ",
            "faqs": [
                {
                    "q": "How do you accurately remove 20% VAT from a VAT-inclusive total?",
                    "a": "Divide the gross VAT-inclusive amount by `1.20` (more generally, `1 + rate/100`). For a 1,200 gross invoice at 20% VAT, `1,200 ÷ 1.20 = 1,000` net pre-tax and `200` VAT.",
                },
                {
                    "q": "Are passwords generated by this page truly random and safe to use?",
                    "a": "Yes. Unlike `Math.random()`, our generator calls the browser's operating-system cryptographic entropy source (`crypto.getRandomValues` over a `Uint32Array`), and zero network requests occur when generating or copying.",
                },
                {
                    "q": "Which VAT rates are included in the selector?",
                    "a": "The preset selector covers standard international and Turkish e-invoice tiers (20% standard, 10% reduced food/hospitality, 1% staple goods, and legacy 18% archival invoices).",
                },
                {
                    "q": "Where can I calculate Stripe, PayPal, or Etsy payment processing fees?",
                    "a": "For payment gateway percentages combined with fixed per-order fees and COGS profit margins, use our dedicated Global Seller Fee & Margin Calculator.",
                },
            ],
            "related": ["fee_calc", "loan_calc", "overtime_calc", "pdf_to_excel"],
        },
        "tr": {
            "app_category": "UtilitiesApplication",
            "overview_h2": "Pratik Yüzde Değişim, KDV Dahil/Hariç Ayıklama ve Kriptografik Şifre Üretimi",
            "overview_paragraphs": [
                "Fatura keserken, e-ticaret indirim kampanyası kurgularken veya yeni bir kurumsal hesap açarken gün içinde en sık ihtiyaç duyulan üç işlem; yüzde artış/indirim hesabı, KDV dahil toplam tutardan KDV hariç net matrahı ayıklama ve tahmin edilemez güçlü şifre üretimidir. Özellikle KDV dahil fiyattan KDV düşerken tutarın doğrudan %20'sini çıkarmak muhasebede en sık yapılan hatalardan biridir.",
                "Bilwin Apps Hızlı Hesaplayıcı; üçlü yüzde motorunu, doğru iç-yüzde KDV ayıklama formülünü ve işletim sistemi donanım entropisiyle (`crypto.getRandomValues`) çalışan 16 karakterli şifre üreticisini tek bir hafif sayfada birleştirir.",
            ],
            "steps_h3": "Adım Adım Yüzde, KDV ve Güçlü Şifre Aracı Kullanımı",
            "steps": [
                "1. Kartta (Yüzde Hesaplama) ana sayıyı ve yüzde oranını girerek sayının %X karşılığını, +%X zamlı halini ve −%X indirimli halini aynı anda görün.",
                "2. Kartta (KDV Hesaplama) fatura tutarını yazıp güncel KDV dilimini (%20, %10, %1 veya eski fatura kontrolü için %18) seçerek hem KDV Eklenmiş (+KDV) hem de KDV Hariç net matrah sonuçlarını okuyun.",
                "3. Kartta (Güçlü Şifre Oluşturucu) sayfa açıldığı anda cihazınızda kriptografik olarak üretilen 16 haneli şifre hazır gelir.",
                "'Yeni' butonuyla anında farklı bir şifre üretebilir, 'Kopyala' ile panonuza alabilirsiniz; üretilen hiçbir şifre sunucuya gönderilmez.",
            ],
            "spec_h3": "KDV İç Yüzde Ayıklama ve Şifre Entropi Formülü",
            "spec_formula": "KDV_Dahil = Matrah × (1 + r)  |  KDV_Hariç_Matrah = Toplam ÷ (1 + r)  |  Entropi H = 16 × log2(66) ≈ 96,7 bit",
            "spec_notes": [
                "KDV Dahil Tutardan Neden Doğrudan %20 Çıkarılmaz? 1.000 TL KDV dahil (%20) bir faturadan düz %20 çıkarırsanız 800 TL bulursunuz ki 800 TL + %20 KDV = 960 TL eder (hatalı!). Doğrusu `1.000 ÷ 1,20 = 833,33 TL` net matrah ve `166,67 TL` KDV'dir.",
                "Okunaklı Kriptografik Karakter Kümesi: Şifre üretici birbirine karışan karakterleri (`0/O`, `1/l/I`) dışlayarak büyük/küçük harf, rakam ve özel sembollerle ~96,7 bit kaba kuvvet (brute-force) direnci sağlar.",
                "2026 Güncel KDV Oranları: Genel mal ve hizmetlerde %20, gıda/konaklama/tekstil gibi indirimli kalemlerde %10 ve temel gıda ürünlerinde %1 oranı hazır tanımlıdır.",
            ],
            "faq_h2": "Yüzde, KDV ve Şifre Üretici Hakkında Sıkça Sorulan Sorular",
            "faqs": [
                {
                    "q": "KDV dahil fiyattan KDV hariç net tutar nasıl hesaplanır?",
                    "a": "KDV dahil toplam tutarı `1 + (Oran / 100)` değerine bölmeniz gerekir. Örneğin %20 KDV için toplamı `1,20`'ye, %10 KDV için `1,10`'a, %1 KDV için `1,01`'e böldüğünüzde kuruşu kuruşuna doğru KDV hariç matrah bulunur.",
                },
                {
                    "q": "Üretilen şifreler güvenli mi, bir yerde kaydediliyor mu?",
                    "a": "Şifreler tarayıcınızın WebCrypto güvenlik modülüyle çevrimdışı olarak yalnızca kendi ekranınızda üretilir; hiçbir ağ isteği yapılmaz ve hiçbir yerde saklanmaz.",
                },
                {
                    "q": "Neden listede %20 ve %10 dışında %18 oranı da bulunuyor?",
                    "a": "Güncel faturalarda %20 ve %10 uygulanmakla birlikte, geçmiş dönem muhasebe ve sözleşme mutabakatlarını kontrol eden kullanıcılarımız için %18 seçeneği de korunmuştur.",
                },
                {
                    "q": "Sanal POS ve pazaryeri komisyon kesintilerini nereden hesaplayabilirim?",
                    "a": "Yüzdesel komisyona ek olarak sabit işlem ücreti ve ürün maliyeti içeren e-ticaret hesaplamaları için Komisyon & Kâr Marjı Hesaplayıcı aracımızı kullanabilirsiniz.",
                },
            ],
            "related": ["fee_calc", "loan_calc", "overtime_calc", "pdf_to_excel"],
        },
    },
    "safe_zone": {
        "en": {
            "app_category": "DesignApplication",
            "overview_h2": "9:16 Vertical Video UI Safe Zone Framing & 3-Second Hook Timing",
            "overview_paragraphs": [
                "On 9:16 vertical short-form feeds (TikTok, Instagram Reels, and YouTube Shorts), burned-in subtitles, product callouts, and lower-third graphics routinely collide with right-hand engagement icons, top search headers, or bottom username/caption drawers. Once a video is rendered and published, obscured call-to-action text tanks viewer retention and ad click-through performance.",
                "Bilwin Apps Safe Zone Checker lets editors and motion designers load draft MP4 videos or 9:16 PNG/JPG covers directly into an interactive phone viewport locally in the browser — toggling accurate platform danger masks alongside a WPM script timer that isolates the exact words spoken during the critical first 3 seconds.",
            ],
            "steps_h3": "Step-by-Step Guide: Testing Vertical Overlays & Script Hooks Locally",
            "steps": [
                "Click 'Upload Video / Image (9:16)' and pick your rendered vertical MP4 draft or thumbnail image (processed via a local Blob URL with zero upload).",
                "Switch between the 'TikTok', 'Reels', and 'Shorts' overlay tabs to verify how each app's bottom caption height and right-hand icon column interact with your subtitles.",
                "Toggle 'Show Red Danger Zones' on and off to confirm all key faces, price tags, and captions sit cleanly inside the central emerald 'SAFE ZONE ✓' boundary.",
                "Paste your voiceover script into Panel 2 to check total speaking duration (conversational vs fast short-form pace) and preview the exact 8–9 words heard in the first 3 seconds.",
            ],
            "spec_h3": "2026 Master 1080×1920 Safe Zone Pixel Specifications",
            "spec_formula": "Safe_Canvas(1080×1920) = X:[60px .. 900px] × Y:[250px .. 1440px]  |  3s_Hook_Window ≈ 7–9 words (@150–180 WPM)",
            "spec_notes": [
                "Top Margin (250 px / ~13%): Protects titles from status bars, 'Following / For You' feed tabs, and camera/search icons.",
                "Right Gutter (180–230 px / ~22%): Clears the vertical stack of profile avatar, like, comment, bookmark, share, and spinning audio disc buttons.",
                "Bottom Margin (420–490 px / ~22–26%): Instagram Reels expands higher than TikTok when multi-line captions and audio tickers render; keeping burned-in subtitles above Y = 1420 px guarantees universal visibility across all three platforms.",
            ],
            "faq_h2": "Vertical Safe Zone & Hook Timer Frequently Asked Questions",
            "faqs": [
                {
                    "q": "Is my unreleased draft video uploaded to Bilwin Apps when I preview it?",
                    "a": "No. Selecting a video or image creates an in-memory browser `URL.createObjectURL` reference directly from your local disk. Zero bytes are transmitted over the internet, making even 200 MB ProRes/MP4 drafts preview instantaneously.",
                },
                {
                    "q": "What single safe zone margin works across TikTok, Reels, and Shorts simultaneously?",
                    "a": "On a standard 1080×1920 timeline in Premiere Pro, DaVinci Resolve, After Effects, or CapCut, keep all essential text inside a 840×1190 box positioned 60 px from the left, 180 px from the right, 250 px from the top, and 480 px from the bottom.",
                },
                {
                    "q": "How is the speaking duration and 3-second hook preview calculated?",
                    "a": "Conversational narration averages ~132 words per minute (2.2 words/sec), while energetic short-form pacing averages ~180 words per minute (3.0 words/sec). The hook preview extracts the first 9 words so you can verify your opening promise lands before viewers swipe.",
                },
                {
                    "q": "How do I compress my cover image or check caption character limits before posting?",
                    "a": "Pair this tool with our Local <2MB Image Compressor for crisp thumbnails and our Social Character & Limit Counter to prevent caption truncation.",
                },
            ],
            "related": ["image_resizer", "srt_fixer", "char_counter", "studio_3d"],
        },
        "tr": {
            "app_category": "DesignApplication",
            "overview_h2": "1080×1920 Dikey Video Güvenli Alan (Safe Zone) ve İlk 3 Saniye Hook Mühendisliği",
            "overview_paragraphs": [
                "TikTok, Instagram Reels ve YouTube Shorts için hazırlanan 9:16 dikey videolarda en sık yapılan kurgu hatası; videoya gömülü altyazıların, fiyat etiketlerinin veya başlıkların sağ kenardaki beğeni/yorum butonlarının ya da alttaki açıklama metninin arkasında kalmasıdır. Videoyu dışa aktarıp paylaştıktan sonra fark edilen bu taşmalar izlenme süresini ve reklam dönüşümünü doğrudan düşürür.",
                "Bilwin Apps Güvenli Alan Önizleyici, kurguladığınız MP4 taslağını veya 9:16 kapak görselini hiçbir sunucuya yüklemeden doğrudan tarayıcınızdaki telefon çerçevesinde açar; üç büyük platformun tehlike bölgelerini canlı katman olarak bindirir ve seslendirme metninizin kritik ilk 3 saniyelik girişini (hook) analiz eder.",
            ],
            "steps_h3": "Adım Adım Dikey Video Güvenli Alan ve Senaryo Testi",
            "steps": [
                "'Video / Görsel Yükle (9:16)' butonuna tıklayarak bilgisayarınızdaki veya telefonunuzdaki dikey MP4 videoyu ya da kapak tasarımını seçin (dosya sunucuya gönderilmez, anında açılır).",
                "'TikTok', 'Reels' ve 'Shorts' sekmeleri arasında geçiş yaparak altyazılarınızın her üç uygulamanın buton ve açıklama katmanlarıyla çakışıp çakışmadığını kontrol edin.",
                "Tüm kritik yazı ve grafiklerin ortadaki yeşil kesikli 'SAFE ZONE ✓' kutusunun içinde kaldığından emin olun.",
                "Sol alttaki Senaryo kutusuna video konuşma metninizi yapıştırarak normal ve hızlı okuma süresini, ayrıca izleyicinin ilk 3 saniyede duyacağı açılış cümlesini doğrulayın.",
            ],
            "spec_h3": "2026 Evrensel 1080×1920 Güvenli Alan Piksel Ölçüleri",
            "spec_formula": "Güvenli_Kutu(1080×1920) = X:[60px .. 900px] × Y:[250px .. 1420px]  |  3sn_Hook ≈ İlk 8–9 kelime (@150–180 kelime/dk)",
            "spec_notes": [
                "Üst Boşluk (250 px / ~%13): Arama ikonu, durum çubuğu ve akış sekmelerinin başlıkları kapatmasını engeller.",
                "Sağ Boşluk (180–230 px / ~%22): Profil fotoğrafı, beğeni, yorum, kaydetme, paylaşma ve müzik ikonu sütununu temiz bırakır.",
                "Alt Boşluk (420–490 px / ~%22–26): Instagram Reels alt açıklama alanı TikTok'tan biraz daha yukarı uzanır; gömülü altyazıları alttan 480 px yukarıda konumlandırmak tek kurguyla üç platformda da kusursuz görünüm sağlar.",
            ],
            "faq_h2": "Safe Zone Önizleyici Hakkında Sıkça Sorulan Sorular",
            "faqs": [
                {
                    "q": "Yüklediğim taslak video veya görsel herhangi bir sunucuya kaydediliyor mu?",
                    "a": "Hayır. Seçtiğiniz medya dosyası tarayıcının yerel `URL.createObjectURL` özelliğiyle doğrudan cihaz belleğinizden oynatılır; internete tek bir bayt gönderilmediği için yüksek boyutlu MP4 videolar bile beklemeden açılır.",
                },
                {
                    "q": "CapCut, Premiere Pro veya DaVinci Resolve'da tek şablonla üç platforma nasıl uyum sağlarım?",
                    "a": "1080×1920 sekansınızda üstten 250 px, alttan 480 px, sağdan 180 px ve soldan 60 px içeride kalan merkezi alanı kılavuz çizgisi olarak belirlerseniz aynı videoyu TikTok, Reels ve Shorts'ta güvenle paylaşabilirsiniz.",
                },
                {
                    "q": "İlk 3 saniye (Hook) hesaplaması neye göre çalışır?",
                    "a": "Kısa video akışlarında izleyicilerin kaydırma kararı ilk 3 saniyede verilir. Akıcı konuşma hızında saniyede ortalama 2,2 ila 3,0 kelime okunduğu için araç metninizin ilk 9 kelimesini ayırarak ana vaadinizi ilk cümlede verip vermediğinizi gösterir.",
                },
                {
                    "q": "Harici .SRT altyazı dosyamda kayma varsa nasıl düzeltebilirim?",
                    "a": "Zamanlaması kaymış altyazılar için yine tarayıcıda çalışan SRT Altyazı Zaman Kaydırıcı aracımızı kullanarak milisaniye hassasiyetinde senkron yapabilirsiniz.",
                },
            ],
            "related": ["image_resizer", "srt_fixer", "char_counter", "studio_3d"],
        },
    },
    "fonts": {
        "en": {
            "app_category": "UtilitiesApplication",
            "overview_h2": "Unicode Mathematical Alphanumeric Typography & Braille Spacer Engineering",
            "overview_paragraphs": [
                "Social profile bios, plain-text newsletters, and messaging apps strip HTML/CSS styling tags (`<b>`, `<i>`, custom web fonts), leaving creators and brands with uniform unformatted text. What people call 'copy-paste fancy fonts' are not actual font files — they are standardized code points inside the Unicode Mathematical Alphanumeric Symbols block (`U+1D400–U+1D7FF`) and Fullwidth Latin block (`U+FF01–U+FF5E`), originally introduced so mathematicians could distinguish vector, matrix, script, and Fraktur variables in plain text.",
                "Bilwin Apps Typography Studio maps ASCII letters and digits to 14 clean, cross-platform Unicode glyph sets in real time inside your browser, paired with a 1-click `U+2800` Braille Pattern Blank spacer that preserves multi-line paragraph breaks on apps that collapse ordinary whitespace.",
            ],
            "steps_h3": "How to Generate Styled Unicode Headings & Line-Break Spacers",
            "steps": [
                "Type or paste a short headline, brand tagline, or profile nickname into the text box at the top.",
                "Compare all 14 live Unicode variants rendered below — from Bold Sans and Bold Serif to Monospace, Double-Struck, Script, and Framed badges.",
                "Click 'Copy' next to your preferred style and paste directly into your Instagram, TikTok, X, YouTube, Discord, or LinkedIn profile.",
                "Need clean empty lines in an Instagram or TikTok bio without visible dots? Click 'Copy Invisible Space' and paste the blank character on an empty line.",
            ],
            "spec_h3": "Unicode Code-Point Mapping & Accessibility Guidelines",
            "spec_formula": "CodePoint_Out(c) = Base_Offset + (ASCII(c) − 65)   [U+1D400..U+1D7FF]  |  Invisible_Spacer = U+2800 (Braille Blank)",
            "spec_notes": [
                "Screen-Reader & SEO Best Practice: Assistive screen readers announce mathematical symbols letter-by-letter (e.g., 'mathematical bold capital B'). Use styled Unicode sparingly for 2–4 word visual headers or bio dividers, while keeping core searchable keywords and sentences in standard text!",
                "UTF-16 Surrogate Pair Counting: Astral-plane characters (`U+1D400+`) occupy 2 UTF-16 code units (4 bytes in UTF-8) per letter, which some legacy character counters count twice — verify exact limits in our Character Counter tool.",
                "Diacritic Preservation: Non-ASCII accented characters (such as `ğ, ş, ü, é, ñ`, CJK, or Arabic) pass through untouched so mixed-language text never corrupts into tofu boxes.",
            ],
            "faq_h2": "Unicode Bio Fonts & Invisible Space Frequently Asked Questions",
            "faqs": [
                {
                    "q": "Why do these styled letters paste into apps that don't support custom fonts?",
                    "a": "Because every output character is a valid universal Unicode symbol rather than rich-text CSS formatting. Any modern iOS, Android, Windows, or macOS system font renders these code points natively.",
                },
                {
                    "q": "How does the Invisible Blank Space (U+2800) prevent collapsed line breaks?",
                    "a": "Many social bio editors trim regular ASCII spaces (`U+0020`) and empty newlines on save. Because `U+2800` (Braille Pattern Blank) is classified as a non-whitespace graphic symbol with zero visible dots, line breaks stay intact.",
                },
                {
                    "q": "Should I write my entire post caption in styled Unicode characters?",
                    "a": "No — best practice is using Unicode styling only for short hooks, bullet headers, or display nicknames. Keeping your main paragraph in normal text ensures full search-engine indexing and smooth accessibility for screen-reader users.",
                },
                {
                    "q": "Do styled Unicode characters count differently toward bio character limits?",
                    "a": "Most modern platforms count grapheme clusters (1 visible letter = 1 character), though X/Twitter and certain UTF-16 fields weigh supplementary Unicode symbols as 2 units. Test your final bio in our Social Character Counter.",
                },
            ],
            "related": ["char_counter", "wa_qr", "safe_zone", "image_resizer"],
        },
        "tr": {
            "app_category": "UtilitiesApplication",
            "overview_h2": "Unicode Matematiksel Tipografi Stilleri ve Görünmez Boşluk (U+2800) Teknolojisi",
            "overview_paragraphs": [
                "Sosyal medya biyografileri, mesajlaşma uygulamaları ve düz metin açıklamalar HTML veya CSS yazı tipi biçimlendirmelerini kabul etmez. 'Şekilli yazı' olarak bilinen karakterler aslında harici bir font dosyası değil; Unicode standardının Matematiksel Alfanümerik Semboller (`U+1D400–U+1D7FF`) ve Tam Genişlikli Latin (`U+FF01–U+FF5E`) bloklarında yer alan evrensel metin kod noktalarıdır.",
                "Bilwin Apps Tipografi Stüdyosu, yazdığınız başlıkları tarayıcınızda anında 14 farklı çapraz platform uyumlu Unicode stiline dönüştürür ve satır sonlarındaki boşlukları silen uygulamalarda temiz paragraf aralığı bırakmanızı sağlayan `U+2800` görünmez boşluk karakterini tek tıkla sunar.",
            ],
            "steps_h3": "Adım Adım Unicode Başlık ve Görünmez Boşluk Kullanımı",
            "steps": [
                "Üstteki metin kutusuna vurgulamak istediğiniz kısa başlığı, marka sloganını veya profil ismini yazın.",
                "Aşağıda canlı üretilen Kalın Sans, Kalın Serif, El Yazısı (Script), Daktilo (Monospace) ve Çerçeveli 14 farklı stili karşılaştırın.",
                "Beğendiğiniz karttaki 'Kopyala' butonuna tıklayıp doğrudan Instagram, TikTok, X, YouTube veya LinkedIn profilinize yapıştırın.",
                "Biyografinizde nokta veya tire koymadan temiz boş satır bırakmak için 'Görünmez Boşluğu Kopyala' butonuna basıp boş bırakmak istediğiniz satıra yapıştırın.",
            ],
            "spec_h3": "Unicode Kod Haritalama ve Erişilebilirlik Kuralları",
            "spec_formula": "KodNoktası(c) = Başlangıç_Ofseti + (ASCII(c) − 65)   [U+1D400..U+1D7FF]  |  Görünmez_Boşluk = U+2800",
            "spec_notes": [
                "SEO ve Ekran Okuyucu İpucu: Görme engelli ekran okuyucular ve arama motorları matematiksel sembolleri normal kelime yerine tek tek sembol olarak okur. Bu nedenle şekilli stilleri yalnızca 2–4 kelimelik kısa başlıklarda kullanın; aranabilir anahtar kelimelerinizi standart yazıyla bırakın!",
                "Türkçe Karakter Koruması: Unicode matematik blokları yalnızca temel A–Z ve 0–9 karakterlerini içerdiğinden Türkçe özel harfler (`ğ, ş, ı, İ, ö, ç, ü`) bozuk kutucuğa dönüşmemesi için otomatik korunur.",
                "Karakter Limiti Hesabı: Bazı platformlar `U+1D400` üstü sembolleri UTF-16 çift birim (2 karakter) olarak sayabilir; biyografinizi kaydetmeden önce Karakter Sayacı aracımızda limit kontrolü yapabilirsiniz.",
            ],
            "faq_h2": "Şık Yazı Tipi ve Görünmez Boşluk Hakkında Sıkça Sorulan Sorular",
            "faqs": [
                {
                    "q": "Bu yazılar karşı tarafın telefonunda veya bilgisayarında bozuk görünür mü?",
                    "a": "Hayır. Üretilen karakterler uluslararası Unicode standardının parçası olduğu için güncel iOS (iPhone), Android, Windows ve macOS cihazların tamamında ek uygulama gerektirmeden aynı şekilde görüntülenir.",
                },
                {
                    "q": "Görünmez boşluk karakteri (U+2800) normal boşluk tuşundan neden farklıdır?",
                    "a": "Instagram ve TikTok gibi uygulamalar profil kaydedilirken art arda basılan standart boşlukları (`U+0020`) ve boş satırları otomatik siler. `U+2800` Braille boş sembolü ise boşluk değil görünmez bir grafik karakter sayıldığı için satır aralıklarınız silinmez.",
                },
                {
                    "q": "Uzun bir açıklamanın tamamını şekilli yazıyla yazmak doğru mu?",
                    "a": "Önerilmez. Hem okunabilirlik hem de algoritma/SEO aramalarında bulunabilirlik için yalnızca vitrin başlığını veya madde işaretlerini stilize edip ana cümleleri normal karakterlerle yazmak en profesyonel yöntemdir.",
                },
                {
                    "q": "Biyografime tıklanabilir WhatsApp sipariş linkini nasıl ekleyebilirim?",
                    "a": "Profil açıklamanızı düzenledikten sonra WhatsApp Linki (wa.me) & QR Kod Üretici aracımızla hazır mesajlı doğrudan iletişim bağlantınızı ücretsiz oluşturabilirsiniz.",
                },
            ],
            "related": ["char_counter", "wa_qr", "safe_zone", "image_resizer"],
        },
    },
    "char_counter": {
        "en": {
            "app_category": "UtilitiesApplication",
            "overview_h2": "Real-Time Multi-Platform Character, Word & Hashtag Limit Diagnostics",
            "overview_paragraphs": [
                "Publishing copy across YouTube, X (Twitter), Instagram, LinkedIn, Bluesky, Threads, and TikTok means navigating eight incompatible character caps and mobile truncation cutoffs. Exceeding YouTube's 100-character title ceiling blocks upload saving altogether, while drifting past 125 characters on an Instagram caption or 210 characters on LinkedIn hides your primary call-to-action behind a '...more' fold.",
                "Bilwin Apps Social Media Character Counter evaluates Unicode code points (`Array.from` grapheme-aware counting), word tokens, line breaks, and `#hashtag` density instantaneously inside your browser — updating color-coded threshold bars (green safe, amber >85% warning, red over-limit) as you type.",
            ],
            "steps_h3": "How to Audit Copy Length & Hashtag Density Across 8 Networks",
            "steps": [
                "Paste or draft your video title, social post, ad headline, or profile bio inside the live editor.",
                "Check the top diagnostic pills for exact Unicode Character Count, Word Count, Line Count, and `#hashtag` count.",
                "Scan the 8 live platform progress bars below — cards turn amber as you approach 85% capacity and highlight red the instant a limit is exceeded.",
                "Trim filler words until your hook and primary CTA fit safely inside both the hard character cap and the mobile above-the-fold preview window.",
            ],
            "spec_h3": "2026 Platform Character Caps & Above-the-Fold Cutoffs",
            "spec_formula": "CodePoints = Array.from(Text).length  |  Words = Split(/\\s+/).length  |  Fill_% = (CodePoints ÷ Platform_Max) × 100",
            "spec_notes": [
                "YouTube Titles (100 max / ~65–70 visible): Keep high-intent keywords inside the first 65 characters so mobile search cards never truncate your hook with an ellipsis.",
                "Short-Post Networks: X Standard = 280 chars, Bluesky = 300 chars, Meta Threads = 500 chars, and Instagram Bio = 150 chars.",
                "Long-Form Captions: Instagram Caption = 2,200 chars (first ~125 visible before 'more'), LinkedIn Post = 3,000 chars (~210 visible before 'see more'), TikTok Caption = 4,000 chars.",
            ],
            "faq_h2": "Character & Platform Limit Counter FAQ",
            "faqs": [
                {
                    "q": "Is the text I paste into the Character Counter saved or sent to any server?",
                    "a": "No. Counting runs 100% locally via browser JavaScript on every keystroke. Confidential ad copy, unreleased product announcements, and client drafts never leave your tab.",
                },
                {
                    "q": "How are emojis and international accents counted?",
                    "a": "Our counter iterates over Unicode code points (`Array.from(text)`), preventing common UTF-16 surrogate bugs where standard emojis like 🚀 would otherwise falsely register as 2 characters on modern platforms like Bluesky or Instagram.",
                },
                {
                    "q": "How many hashtags should I include in 2026 captions?",
                    "a": "Instagram allows up to 30 hashtags, but platform search guidance favors 3–5 highly specific topical hashtags paired with natural keywords in the opening two sentences.",
                },
                {
                    "q": "Can I also measure how many seconds my script takes to read aloud?",
                    "a": "Yes! Open our Safe Zone & 3-Second Hook Checker to calculate exact conversational (132 WPM) and fast short-form (180 WPM) speaking duration for any script.",
                },
            ],
            "related": ["safe_zone", "fonts", "wa_qr", "srt_fixer"],
        },
        "tr": {
            "app_category": "UtilitiesApplication",
            "overview_h2": "8 Platform İçin Gerçek Zamanlı Karakter, Kelime, Satır ve Hashtag Limit Analizi",
            "overview_paragraphs": [
                "Aynı içeriği YouTube, Instagram, X (Twitter), LinkedIn, Bluesky, Threads ve TikTok'ta yayınlarken her platformun farklı karakter tavanına ve mobil 'devamını gör' kesme sınırına dikkat etmek gerekir. YouTube'da 100 karakteri aşan başlıklar kaydedilemezken, Instagram'da ilk 125 karakterden veya LinkedIn'de ilk 210 karakterden sonraya kalan harekete geçirici mesajlar katlama çizgisinin altında gizlenir.",
                "Bilwin Apps Sosyal Medya Karakter ve Limit Sayacı; yazdığınız metnin Unicode karakter sayısını, kelime adedini, satır sayısını ve `#hashtag` yoğunluğunu her tuş vuruşunda %100 tarayıcı içinde hesaplar ve 8 platformun doluluk çubuklarını renk kodlarıyla (yeşil güvenli, sarı %85 uyarı, kırmızı limit aşımı) canlı günceller.",
            ],
            "steps_h3": "Adım Adım Başlık, Biyografi ve Açıklama Limiti Kontrolü",
            "steps": [
                "Video başlığınızı, reklam metninizi, biyografinizi veya gönderi açıklamanızı üstteki metin alanına yazın ya da yapıştırın.",
                "Hemen altındaki istatistik rozetlerinden anlık Karakter, Kelime, Satır ve `#hashtag` adetlerini kontrol edin.",
                "8 platform kartındaki canlı ilerleme çubuklarını inceleyin; sınırın %85'ine yaklaşan platformlar turuncuya, limiti aşanlar kırmızıya döner.",
                "Özellikle anahtar kelimenizin ve tıklama çağrınızın mobil ekranlarda kesilmemesi için giriş cümlenizi en kritik ilk 70–125 karakter içinde tutun.",
            ],
            "spec_h3": "2026 Güncel Platform Karakter Tavanları ve Görünürlük Eşikleri",
            "spec_formula": "Karakter = Array.from(Metin).length  |  Kelime = BoşlukAyır(Metin).length  |  Doluluk_% = (Karakter ÷ Limit) × 100",
            "spec_notes": [
                "YouTube Başlık (100 sınır / ~65 görünür): Mobil arama sonuçlarında başlığın '...' ile kesilmemesi için en güçlü ifadeyi ilk 65 karakterde kullanın.",
                "Kısa Akış Platformları: Instagram Biyografi = 150, X (Standart) = 280, Bluesky = 300 ve Meta Threads = 500 karakter sınırına sahiptir.",
                "Uzun Açıklama Alanları: Instagram Gönderi/Reels = 2.200, LinkedIn = 3.000 ve TikTok Açıklama = 4.000 karaktere kadar izin verir.",
            ],
            "faq_h2": "Karakter ve Limit Sayacı Hakkında Sıkça Sorulan Sorular",
            "faqs": [
                {
                    "q": "Sayaca yapıştırdığım taslak metinler sunucuya gönderiliyor mu?",
                    "a": "Hayır. Tüm sayım işlemi doğrudan tarayıcınızdaki JavaScript motoruyla çevrimdışı çalışır; müşteri metinleriniz veya yayınlanmamış kampanya başlıklarınız cihazınızdan dışarı çıkmaz.",
                },
                {
                    "q": "Boşluklar ve emojiler karakter sınırına dahil edilir mi?",
                    "a": "Evet, tüm sosyal medya platformları kelimeler arasındaki boşlukları ve satır sonlarını karakter hesabına dahil eder. Aracımız Unicode kod noktası sayımı yaptığı için Türkçe karakterleri ve standart emojileri doğru hesaplar.",
                },
                {
                    "q": "Gönderilerde kaç adet hashtag kullanmak en verimlisidir?",
                    "a": "Teknik olarak çok sayıda etikete izin verilse de güncel arama algoritmaları konuyu tam anlatan 3 ila 5 adet odaklı hashtag ile doğal anahtar kelime içeren açıklama cümlelerini öne çıkarmaktadır.",
                },
                {
                    "q": "Metnimin sesli okunduğunda kaç saniye süreceğini nereden görebilirim?",
                    "a": "Video senaryolarınızın okuma süresini ve ilk 3 saniyelik girişini ölçmek için Güvenli Alan (Safe Zone) & Hook Analizi aracımızı kullanabilirsiniz.",
                },
            ],
            "related": ["safe_zone", "fonts", "wa_qr", "srt_fixer"],
        },
    },
    "image_resizer": {
        "en": {
            "app_category": "DesignApplication",
            "overview_h2": "Local HTML5 Canvas Image Resizing & Sub-2MB Thumbnail Compression",
            "overview_paragraphs": [
                "YouTube Studio enforces a strict 2.00 MB (`2,097,152 bytes`) upload ceiling on custom `1280×720` video thumbnails, while Core Web Vitals (Largest Contentful Paint / LCP) penalize websites serving unoptimized multi-megabyte PNGs. Exporting a high-detail 16:9 thumbnail from Photoshop, Blender, or Canva in lossless PNG routinely hits 3.5–6 MB — blocking upload right at publishing time.",
                "Bilwin Apps Image Resizer & Compressor utilizes your browser's hardware-accelerated HTML5 2D Canvas encoder to center-crop, resize, and transcode images between JPEG, WebP, and PNG in real time — displaying exact before-and-after kilobyte metrics with zero server upload.",
            ],
            "steps_h3": "Step-by-Step Guide: Compressing Thumbnails Under 2 MB Locally",
            "steps": [
                "Click 'Select Image (JPG / PNG / WebP)' and load your source graphic or photo from your device.",
                "Choose a target dimension from 'Preset Size' — Keep Original Size (compression only), YouTube Thumbnail (1280×720), Vertical 9:16 (1080×1920), Instagram Portrait 4:5 (1080×1350), or Square 1:1 (1080×1080).",
                "Select your 'Output Format': choose JPG for guaranteed YouTube <2 MB compatibility, WebP for modern ultra-light web assets, or PNG for lossless UI graphics.",
                "Drag the 'Quality' slider (82% is the perceptual sweet spot where file size drops 70%–85% with virtually zero visible artifacts) and click 'Download Optimized Image'.",
            ],
            "spec_h3": "Center-Cover Scaling & Compression Mathematics",
            "spec_formula": "Scale = max(Target_W ÷ Src_W, Target_H ÷ Src_H)  |  Offset = ((Target_W − Src_W×Scale)÷2, (Target_H − Src_H×Scale)÷2)",
            "spec_notes": [
                "Aspect-Preserving Cover Crop: When resizing to a preset ratio (e.g., 16:9 or 4:5), the canvas computes a uniform cover scale factor and centers the frame — never stretching or squashing faces!",
                "Automatic White Matte for Transparent PNG → JPEG: Converting a transparent PNG to JPEG automatically composites a clean `#FFFFFF` white background instead of turning alpha channels pitch black.",
                "YouTube <2 MB Guarantee: A 1280×720 JPEG at 82%–90% quality typically weighs just 140 KB–420 KB — well below YouTube's 2,048 KB limit while retaining razor-sharp typography.",
            ],
            "faq_h2": "Image Resizer & <2MB Compressor Frequently Asked Questions",
            "faqs": [
                {
                    "q": "Are my personal photos or client graphics uploaded to a server during compression?",
                    "a": "No. Decoding, resizing, and `canvas.toBlob()` encoding run 100% inside your browser's local GPU/CPU canvas pipeline. Your original and compressed images never touch any external server.",
                },
                {
                    "q": "Why does adjusting the Quality slider not shrink PNG output size?",
                    "a": "PNG is a strictly lossless DEFLATE format, so browser encoders ignore lossy quality percentages for `image/png`. To reduce file size dramatically (e.g., under 500 KB or 2 MB), select `JPG` or `WebP`.",
                },
                {
                    "q": "Should I pick JPG or WebP for website speed and Core Web Vitals?",
                    "a": "Choose WebP for websites, e-commerce product cards, and blog articles — WebP typically achieves 25%–35% smaller byte sizes than JPEG at equivalent SSIM visual quality. Choose JPG when a platform specifically requires `.jpg/.png` (such as YouTube Studio thumbnails).",
                },
                {
                    "q": "How can I combine multiple compressed images into a single PDF file?",
                    "a": "After resizing or compressing your scans, open our Local PDF Merger & Image-to-PDF tool to package multiple JPG/PNG files into a clean multi-page PDF locally.",
                },
            ],
            "related": ["pdf_tools", "safe_zone", "studio_3d", "wa_qr"],
        },
        "tr": {
            "app_category": "DesignApplication",
            "overview_h2": "%100 Tarayıcı İçi Görsel Boyutlandırma, WebP Dönüştürme ve 2 MB Altı Kapak Sıkıştırma",
            "overview_paragraphs": [
                "YouTube Studio özel video kapaklarında (1280×720) kesin bir 2,00 MB (`2.097.152 bayt`) üst sınırı uygular; benzer şekilde e-ticaret siteleri ve kurumsal web sayfalarında sıkıştırılmamış çok megabaytlık görseller sayfa açılış hızını (LCP / Core Web Vitals) ciddi biçimde yavaşlatır. Canva, Photoshop veya 3D render araçlarından PNG olarak alınan kapaklar genellikle 3–6 MB tuttuğu için yükleme ekranında hata verir.",
                "Bilwin Apps Görsel Boyutlandırıcı & Sıkıştırıcı, tarayıcınızın donanım hızlandırmalı HTML5 Canvas motorunu kullanarak fotoğraflarınızı sunucuya yüklemeden saniyeler içinde merkezleyerek kırpar, yeniden boyutlandırır ve JPG, WebP veya PNG formatına dönüştürerek önceki/sonraki dosya boyutunu canlı gösterir.",
            ],
            "steps_h3": "Adım Adım 2 MB Altı Kapak ve Sosyal Medya Görseli Hazırlama",
            "steps": [
                "'Görsel Seç (JPG / PNG / WebP)' butonuna tıklayarak cihazınızdaki fotoğrafı veya kapak tasarımını açın.",
                "'Hazır Boyut' menüsünden Orijinal Boyut (yalnızca sıkıştırma), YouTube Kapak (1280×720), Dikey 9:16 (1080×1920), Instagram Portre 4:5 (1080×1350) veya Kare (1080×1080) şablonunu seçin.",
                "'Çıktı Formatı' kısmından YouTube <2 MB uyumu için JPG'yi, modern web sitesi hızlandırması için WebP'yi veya kayıpsız çıktı için PNG'yi işaretleyin.",
                "'Kalite' sürgüsünü ayarlayıp (%82 kalite gözle görülür kayıp olmadan %75+ boyut tasarrufu sağlar) 'Hazır Görseli İndir' butonuna tıklayın.",
            ],
            "spec_h3": "Oran Korumalı Merkezleme (Cover Crop) ve Sıkıştırma Tekniği",
            "spec_formula": "Ölçek = max(Hedef_En ÷ Kaynak_En, Hedef_Boy ÷ Kaynak_Boy)  |  Merkez_Ofset = (Hedef − Kaynak × Ölçek) ÷ 2",
            "spec_notes": [
                "Sündürmesiz Otomatik Kadraj: Farklı en-boy oranına sahip bir görseli hazır şablona çevirirken görüntü asla basıklaştırılmaz veya sündürülmez; orantılı büyütülüp tam merkezden kadrajlanır.",
                "Şeffaf PNG → JPG Beyaz Zemin Koruması: Arka planı şeffaf bir PNG logosunu JPG'ye çevirdiğinizde arka planın siyaha dönmemesi için otomatik temiz beyaz (`#FFFFFF`) katman uygulanır.",
                "Garantili <2 MB YouTube Kapakları: 1280×720 çözünürlükte %82–%90 kalitede üretilen JPG kapaklar ortalama 150 KB – 420 KB aralığında çıkarak 2 MB sınırının çok altında keskin netlik sunar.",
            ],
            "faq_h2": "Görsel Boyutlandırıcı ve Sıkıştırıcı Hakkında Sıkça Sorulan Sorular",
            "faqs": [
                {
                    "q": "Sıkıştırdığım fotoğraflar Bilwin Apps sunucusuna yükleniyor mu?",
                    "a": "Hayır. Görsel okuma, yeniden boyutlandırma ve sıkıştırma işlemlerinin tamamı HTML5 Canvas üzerinden %100 kendi tarayıcınızda gerçekleşir; özel fotoğraflarınız cihazınızdan dışarı çıkmaz.",
                },
                {
                    "q": "PNG formatı seçiliyken kalite çubuğu neden dosya boyutunu değiştirmiyor?",
                    "a": "PNG kayıpsız (lossless) bir format olduğu için tarayıcı kodlayıcıları kalite düşürme yüzdesini yalnızca kayıplı sıkıştırma destekleyen JPG ve WebP formatlarında uygular. Boyut küçültmek için JPG veya WebP seçmelisiniz.",
                },
                {
                    "q": "Web sitemdeki ürün ve blog görselleri için JPG mi yoksa WebP mi seçmeliyim?",
                    "a": "Web siteleri için WebP önerilir; aynı görsel netlikte JPG'ye kıyasla ortalama %25–%35 daha küçük dosya boyutu üreterek Google PageSpeed puanınızı yükseltir.",
                },
                {
                    "q": "Küçülttüğüm birden fazla belge fotoğrafını nasıl tek PDF yapabilirim?",
                    "a": "Görsellerinizi optimize ettikten sonra PDF Araçları sayfamızdaki 'Fotoğrafları PDF Yap' modülüyle hepsini tek bir PDF dosyasında birleştirebilirsiniz.",
                },
            ],
            "related": ["pdf_tools", "safe_zone", "studio_3d", "wa_qr"],
        },
    },
    "wa_qr": {
        "en": {
            "app_category": "BusinessApplication",
            "overview_h2": "E.164 WhatsApp Direct Deep-Link (`wa.me`) & Printable PNG QR Code Generator",
            "overview_paragraphs": [
                "Asking prospective customers to manually save a phone number into their address book before starting a WhatsApp inquiry causes massive conversion drop-off on landing pages, social bios, restaurant tables, and retail packaging. WhatsApp's official `https://wa.me/` universal link standard bypasses contact creation — opening an immediate chat thread pre-populated with your custom inquiry message on iOS, Android, and WhatsApp Web.",
                "Bilwin Apps WhatsApp & QR Builder automatically sanitizes international phone numbers to strict E.164 digits, percent-encodes multi-line UTF-8 welcome messages, and renders a crisp, downloadable 300×300 PNG QR code for any `wa.me` link or custom website URL.",
            ],
            "steps_h3": "How to Build a Pre-Filled WhatsApp Link & Downloadable QR Code",
            "steps": [
                "Enter your full business phone number in international format including country code, without leading `+` or `00` (for example, `14155550199` for US or `905335823201` for Türkiye — our parser automatically strips spaces, dashes, and parentheses).",
                "Type an optional Pre-filled Welcome Message (e.g., 'Hello, I would like a quote for...') so leads can send their first message in one tap.",
                "Alternatively, paste any HTTPS webpage, digital menu, or Google Play URL into the 'Custom URL' box to generate a universal web QR code.",
                "Click 'Copy Link' for your social bio/website CTA, 'Test Link' to verify chat launch, or 'Download QR (PNG)' for print menus, flyers, and business cards.",
            ],
            "spec_h3": "E.164 Number Normalization & RFC 3986 URI Encoding",
            "spec_formula": "URL = 'https://wa.me/' + StripNonDigits(CountryCode + Subscriber) + '?text=' + encodeURIComponent(Message_UTF8)",
            "spec_notes": [
                "Avoid Leading Zeroes: If a domestic Turkish mobile number is `0533 582 32 01`, drop the leading `0` and prepend country code `90` -> `905335823201`. Including `+`, `00`, or hyphens in raw manual links causes WhatsApp redirect errors.",
                "Print QR Sizing Rule: Maintain at least a 10:1 viewing-distance-to-QR-width ratio (e.g., minimum 2.5 cm × 2.5 cm on table menus or business cards, and 15 cm+ on storefront posters) with quiet white margin intact.",
                "Zero Link Expiration: Generated `wa.me` URLs and static QR codes point directly to your destination without third-party URL shorteners, meaning they never expire or hit scan quotas.",
            ],
            "faq_h2": "WhatsApp Link & QR Generator Frequently Asked Questions",
            "faqs": [
                {
                    "q": "Do QR codes created here ever expire or have a monthly scan limit?",
                    "a": "Never. Unlike subscription 'dynamic QR' traps that route through a paywalled redirect domain, our QR codes encode your exact `https://wa.me/...` or website URL directly inside the QR matrix — working forever with unlimited scans.",
                },
                {
                    "q": "Why did my manual WhatsApp link fail with 'Phone number shared via url is invalid'?",
                    "a": "That error almost always comes from leaving a domestic trunk `0` after the country code (such as `900533...` instead of `90533...`) or leaving `+` / spaces in the path. Our builder strips non-digit symbols automatically.",
                },
                {
                    "q": "Can I generate a QR code for a regular website, Wi-Fi landing page, or digital menu?",
                    "a": "Yes. Simply paste any `https://...` address into the 'Or Any Custom URL' box — it takes priority over the phone input and encodes your exact link.",
                },
                {
                    "q": "Does `wa.me` work with both regular WhatsApp Messenger and WhatsApp Business?",
                    "a": "Yes. Clicking or scanning a `wa.me` link opens whichever WhatsApp client the visitor has installed on iPhone, Android, macOS, or Windows.",
                },
            ],
            "related": ["char_counter", "fonts", "image_resizer", "fee_calc"],
        },
        "tr": {
            "app_category": "BusinessApplication",
            "overview_h2": "Uluslararası E.164 WhatsApp Sipariş Linki (`wa.me`) ve Süresiz PNG QR Kod Üretimi",
            "overview_paragraphs": [
                "Müşterilerinizden size ulaşmak için önce telefon numaranızı rehbere kaydetmelerini beklemek; web sitelerinde, Instagram/TikTok biyografilerinde, emlak afişlerinde ve restoran masalarında potansiyel taleplerin büyük kısmının kaybolmasına yol açar. Resmi `https://wa.me/` doğrudan mesaj standardı, rehbere kayıt adımını atlayarak iPhone, Android ve WhatsApp Web üzerinde hazır karşılama mesajıyla sohbet penceresini tek dokunuşta açar.",
                "Bilwin Apps WhatsApp & QR Kod Üretici; telefon numaranızdaki boşluk, parantez ve `+` işaretlerini otomatik temizleyerek hatasız E.164 formatına çevirir, Türkçe karakterli karşılama mesajınızı RFC 3986 standardında kodlar ve hem doğrudan linki hem de baskıya uygun PNG QR kodunu ücretsiz üretir.",
            ],
            "steps_h3": "Adım Adım Hazır Mesajlı WhatsApp Linki ve QR Kod Oluşturma",
            "steps": [
                "Telefon Numarası kutusuna numaranızı başında `+` veya `00` olmadan ülke koduyla birlikte yazın (Türkiye için baştaki 0'ı atarak `905335823201` şeklinde girin).",
                "Hazır Karşılama Mesajı alanına müşterinin sohbeti açtığında mesaj kutusunda hazır göreceği metni yazın (örn. 'Merhaba, ürün/hizmet hakkında fiyat teklifi almak istiyorum.').",
                "WhatsApp yerine bir web sitesi, dijital menü veya Google Play sayfası için QR kod üretmek istiyorsanız bağlantıyı sağdaki 'Herhangi Bir Web Linki' kutusuna yapıştırın.",
                "'Linki Kopyala' ile bağlantıyı profilinize ekleyin, 'Linki Test Et' ile kontrol edin ve 'QR Kodu İndir (PNG)' butonuyla görseli kaydedin.",
            ],
            "spec_h3": "E.164 Numara Standardı ve Süresiz Statik QR Yapısı",
            "spec_formula": "Link = 'https://wa.me/' + SadeceRakam(ÜlkeKodu + Numara) + '?text=' + encodeURIComponent(Mesaj_UTF8)",
            "spec_notes": [
                "Ülke Kodundan Sonra Sıfır Koymayın: En sık yapılan hata `900532...` şeklinde ülke kodundan sonra 0 bırakmaktır. Doğru Türkiye formatı her zaman 12 haneli `905XXXXXXXXX` dizilimidir.",
                "Süresiz & Kotasız Statik QR: Üretilen QR kodlar araya ücretli yönlendirme (shortener) servisi koymaz; doğrudan hedef linkinizi QR matrisine işlediği için ömür boyu kapanmaz ve tarama sınırı yoktur.",
                "Baskı Boyutu İpucu: Kartvizit ve masaüstü menülerde QR kodun en az 2,5 × 2,5 cm boyutunda ve kenarındaki beyaz çerçeve boşluğu kırpılmadan basılması tüm telefon kameralarında anında okuma sağlar.",
            ],
            "faq_h2": "WhatsApp Linki ve QR Kod Hakkında Sıkça Sorulan Sorular",
            "faqs": [
                {
                    "q": "Burada ürettiğim QR kodun kullanım süresi biter mi veya tarama sınırı var mı?",
                    "a": "Hayır, asla bitmez. Ücretli abonelik satan dinamik QR sitelerinin aksine aracımız hedef `wa.me` veya web adresinizi doğrudan QR kodun içine statik olarak kodlar; yıllar sonra bile sınırsız kez okutulabilir.",
                },
                {
                    "q": "Hem normal WhatsApp hem de WhatsApp Business numaralarıyla çalışır mı?",
                    "a": "Evet. `wa.me` bağlantıları hem bireysel WhatsApp hem de kurumsal WhatsApp Business hatlarıyla %100 uyumludur.",
                },
                {
                    "q": "Sadece web sitem veya dijital restoran menüm için QR kod alabilir miyim?",
                    "a": "Evet. Telefon alanını boş bırakıp sağdaki 'Veya Herhangi Bir Web Linki' kutusuna `https://...` adresinizi yazdığınızda doğrudan o sayfanın PNG QR kodu oluşturulur.",
                },
                {
                    "q": "QR kodu indirmeden önce çalıştığından nasıl emin olabilirim?",
                    "a": "Ekrandaki QR kodu telefonunuzun kamerasıyla doğrudan okutarak veya 'Linki Test Et' butonuna tıklayarak baskıya göndermeden önce canlı test yapabilirsiniz.",
                },
            ],
            "related": ["char_counter", "fonts", "image_resizer", "fee_calc"],
        },
    },
    "srt_fixer": {
        "en": {
            "app_category": "UtilitiesApplication",
            "overview_h2": "Millisecond-Accurate SubRip (`.SRT`) Subtitle Timestamp Shifting",
            "overview_paragraphs": [
                "Nothing ruins viewer immersion faster than captions appearing two seconds after an actor speaks — a frequent headache when video intros are trimmed, commercial bumpers are removed, or subtitle tracks come from a slightly different broadcast cut. Manually editing hundreds of `HH:MM:SS,mmm --> HH:MM:SS,mmm` lines in Notepad is tedious and prone to syntax corruption that breaks media players.",
                "Bilwin Apps SRT Time Shifter parses every SubRip timestamp cue locally inside your browser, applies positive (delay) or negative (advance) millisecond offsets across the entire file in under 5 milliseconds, clamps negative underflows safely at `00:00:00,000`, and exports a clean UTF-8 `.srt` file compatible with VLC, Premiere Pro, DaVinci Resolve, CapCut, and YouTube Studio.",
            ],
            "steps_h3": "Step-by-Step Guide: Fixing Out-of-Sync `.SRT` Subtitles",
            "steps": [
                "Click 'Upload .SRT File' to load a `.srt` or `.txt` caption file from your device, or paste raw SubRip text directly into the editor.",
                "Determine whether subtitles appear too early or too late: enter a **positive** value (e.g., `1.5`) if captions appear 1.5 seconds BEFORE speech (delays subtitles), or a **negative** value (e.g., `-2.2`) if captions lag 2.2 seconds BEHIND speech (brings subtitles earlier).",
                "Click 'Apply Shift' to recompute every start and end timestamp instantly with 1-millisecond precision.",
                "Verify the updated cues in the preview pane, then click 'Copy' or 'Download Synced .SRT' to save your UTF-8 subtitle track.",
            ],
            "spec_h3": "SubRip Timestamp Arithmetic & Zero-Floor Clamping",
            "spec_formula": "t_ms = (3600×H + 60×M + S)×1000 + ms  |  t'_ms = max(0, round(t_ms + Δ_sec × 1000))",
            "spec_notes": [
                "Positive vs Negative Offset Rule: `+Δ` pushes timestamps forward (later in the video — fixes subtitles showing up too early); `−Δ` pulls timestamps backward (earlier in the video — fixes delayed subtitles).",
                "Zero-Floor Protection: If you shift backward by `-3.0s` and cue #1 started at `00:00:01,200`, timestamps clamp cleanly to `00:00:00,000` rather than outputting invalid negative timecodes that crash NLE importers.",
                "UTF-8 Character Integrity: Preserves all Turkish (`ğ, ş, ı, İ`), European accents, Arabic, Cyrillic, CJK characters, and `<i>...</i>` italic styling tags untouched.",
            ],
            "faq_h2": "SRT Subtitle Sync Fixer Frequently Asked Questions",
            "faqs": [
                {
                    "q": "Subtitles show up AFTER the person speaks. Should I enter a positive or negative number?",
                    "a": "Enter a **negative** offset (for example, `-1.8`). Because the captions are arriving late, subtracting 1.8 seconds pulls every timestamp earlier to match the audio.",
                },
                {
                    "q": "Are my subtitle scripts uploaded to a remote server?",
                    "a": "No. File reading (`File.text()`), regex timestamp parsing, and `.srt` Blob generation run 100% client-side in your browser memory — completely private for unreleased films, courses, and client edits.",
                },
                {
                    "q": "Can I enter sub-second decimal offsets like `0.35` or `-0.75`?",
                    "a": "Yes! You can type any decimal value down to `0.001` seconds (1 millisecond), such as `0.4` (400 ms) or `-1.25` (-1,250 ms), for frame-accurate lip-sync alignment.",
                },
                {
                    "q": "What if my subtitles start in sync at minute 1 but drift further off by minute 40?",
                    "a": "Progressive drift means the subtitle file was authored for a different frame rate (e.g., 23.976 fps vs 25 fps PAL speedup) rather than a constant intro trim. Constant offset shifting fixes uniform delays across the whole video.",
                },
            ],
            "related": ["safe_zone", "char_counter", "pdf_to_excel", "studio_3d"],
        },
        "tr": {
            "app_category": "UtilitiesApplication",
            "overview_h2": "Milisaniye Hassasiyetinde `.SRT` Altyazı Zaman Kaydırma ve Senkron Düzeltme",
            "overview_paragraphs": [
                "Video kurgusunda girişteki birkaç saniyelik boşluğu kestiğinizde veya farklı bir versiyona ait altyazı kullandığınızda tüm konuşma metinleri sesten erken ya da geç gelmeye başlar. Yüzlerce satırlık `SS:DD:SN,ms --> SS:DD:SN,ms` zaman kodunu metin editöründe tek tek elle değiştirmek hem saatler sürer hem de tek bir virgül hatasında video oynatıcıların altyazıyı reddetmesine yol açar.",
                "Bilwin Apps SRT Altyazı Zaman Kaydırıcı, yüklediğiniz `.SRT` dosyasındaki tüm başlangıç ve bitiş zaman damgalarını %100 tarayıcınızda milisaniye hassasiyetinde ileri (+) veya geri (−) kaydırır; negatif taşmaları `00:00:00,000` tabanında koruyarak VLC, Premiere Pro, DaVinci Resolve, CapCut ve YouTube Studio uyumlu UTF-8 `.srt` çıktısı üretir.",
            ],
            "steps_h3": "Adım Adım Kaymış `.SRT` Altyazı Dosyası Senkronize Etme",
            "steps": [
                "'.SRT Dosyası Yükle' butonuyla cihazınızdaki `.srt` veya `.txt` altyazı dosyasını seçin ya da içeriği doğrudan metin kutusuna yapıştırın.",
                "Kayma yönüne göre saniye değerini girin: Altyazı konuşmadan **erken** çıkıyorsa geciktirmek için **pozitif** sayı (örn. `1.5`), konuşmadan **geç** geliyorsa öne çekmek için **negatif** sayı (örn. `-2.0`) yazın.",
                "'Uygula' butonuna tıklayarak tüm satırların milisaniye bazında güncellenmiş halini alt kutuda anında oluşturun.",
                "'Kopyala' veya 'Düzeltilmiş .SRT İndir' butonuyla Türkçe karakterleri bozulmamış UTF-8 altyazı dosyanızı kaydedin.",
            ],
            "spec_h3": "SubRip Zaman Kodu Aritmetiği ve Sıfır Taban Koruması",
            "spec_formula": "t_ms = (3600×Saat + 60×Dk + Sn)×1000 + ms  |  t'_ms = max(0, yuvarla(t_ms + Δ_saniye × 1000))",
            "spec_notes": [
                "Artı (+) ve Eksi (−) Kuralı: `+1.5` tüm altyazıları 1,5 saniye ileri iter (erken çıkan yazıyı sese oturtur); `-1.5` tüm altyazıları 1,5 saniye geri çeker (geç kalan yazıyı öne alır).",
                "Sıfır Altı Taşma Koruması: İlk satır `00:00:01,000`'da başlıyorken `-2.5` saniye geri çekerseniz zaman kodu eksiye düşüp dosyayı bozmaz; güvenli biçimde `00:00:00,000` değerine sabitlenir.",
                "UTF-8 Türkçe Karakter Uyumu: Dosya UTF-8 kodlamasıyla indirildiği için `ğ, ş, ı, İ, ö, ç, ü` harfleri video oynatıcılarda ve kurgu programlarında bozulmadan açılır.",
            ],
            "faq_h2": "SRT Altyazı Senkron Düzeltici Hakkında Sıkça Sorulan Sorular",
            "faqs": [
                {
                    "q": "Altyazılar konuşmadan SONRA (geç) ekrana geliyor; artı mı eksi mi girmeliyim?",
                    "a": "**Eksi (negatif)** değer girmelisiniz (örneğin `-1.8`). Yazı sesten geç geldiği için zaman damgalarından 1,8 saniye çıkarmak altyazıyı öne çekerek konuşmayla eşleştirir.",
                },
                {
                    "q": "Yüklediğim altyazı metinleri sunucuya gönderiliyor mu?",
                    "a": "Hayır. Dosya okuma ve zaman kaydırma işlemlerinin tamamı tarayıcınızın yerel belleğinde çalışır; yayınlanmamış eğitim, film veya müşteri projeleriniz cihazınızdan dışarı çıkmaz.",
                },
                {
                    "q": " Yarım saniye veya milisaniye gibi küsuratlı kaydırma yapabilir miyim?",
                    "a": "Evet. `0.35` (350 milisaniye) veya `-0.75` (-750 milisaniye) gibi ondalıklı değerler girerek dudak senkronunu kare hassasiyetinde ayarlayabilirsiniz.",
                },
                {
                    "q": "Dikey videomda altyazıların butonların altında kalıp kalmadığını nasıl kontrol ederim?",
                    "a": "Videonuzu dışa aktardıktan sonra Güvenli Alan (Safe Zone) Önizleyici aracımıza yükleyerek TikTok, Reels ve Shorts arayüz katmanlarıyla canlı test edebilirsiniz.",
                },
            ],
            "related": ["safe_zone", "char_counter", "pdf_to_excel", "studio_3d"],
        },
    },
}


def get_tool_editorial(tool: str, lang: str) -> dict[str, Any] | None:
    entry = TOOL_EDITORIAL.get(tool)
    if not entry:
        return None
    return entry.get("tr" if lang == "tr" else "en")


def get_studio_home_copy(lang: str) -> dict[str, Any]:
    return STUDIO_HOME_COPY["tr" if lang == "tr" else "en"]
