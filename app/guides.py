from typing import Any

GUIDES: dict[str, list[dict[str, Any]]] = {
    "tr": [
        {
            "slug": "meshy-dosyasi-acma-glb-stl-renkli-3mf-donusturme",
            "en_slug": "open-meshy-files-convert-to-glb-stl-color-3mf",
            "adsense_safe": True,
            "title": ".MESHY Dosyası Nasıl Açılır? GLB, STL ve Çok Renkli 3MF Dönüştürme Rehberi",
            "description": ".meshy kapsayıcı dosyalarını programsız açma, yapay zeka 3D mesh deliklerini onarma ve Bambu Studio, OrcaSlicer ile PrusaSlicer için çok renkli 3MF veya GLB/STL üretme rehberi.",
            "badge": "3D Modelleme & Baskı",
            "cta_url": "/tr/3d-studio",
            "cta_label": "Pro 3D & .MESHY Stüdyoyu Aç →",
            "sections": [
                (
                    ".MESHY Dosyası Neden Blender, Unity veya Dilimleyicilerde Doğrudan Açılmaz?",
                    "Yapay zeka tabanlı 3D model üretim araçlarından indirilen .meshy uzantılı dosyalar klasik bir poligon ağı (mesh) dosyası değildir. Bu format; ilk 8 kilobaytlık başlık bölümü AES-256-CTR ile paketlenmiş ve içindeki üçgen geometrisi EXT_meshopt_compression uzantısıyla sıkıştırılmış özel bir kapsayıcıdır. Bu nedenle Blender, Cinema 4D, Unity, Unreal Engine veya Bambu Studio, OrcaSlicer, PrusaSlicer ve UltiMaker Cura gibi dilimleyiciler dosyayı doğrudan tanımaz ve içe aktarma hatası verir.",
                ),
                (
                    "Dosya Yüklemeden %100 Tarayıcı İçi .MESHY → GLB, STL, OBJ ve USDZ Çözümleme",
                    "Bilwin Apps Pro 3D & .MESHY Stüdyo (/tr/3d-studio), şifre çözme ve meshopt açma işlemlerini uzak bir sunucuya dosya göndermeden doğrudan tarayıcınızdaki WebCrypto ve WebAssembly katmanında yürütür. Tek veya birden fazla .meshy dosyasını sahneye sürükleyip bıraktığınız anda model PBR dokuları, normal haritaları ve varsa iskelet yapısıyla birlikte açılır. Üstteki Hızlı İndir şeridinden standart kayan noktalı (float) .GLB, sıkıştırılmış Web GLB, 3D baskı için ikili (binary) .STL, .OBJ+.MTL ZIP veya Apple AR uyumlu .USDZ formatında anında dışa aktarabilirsiniz.",
                ),
                (
                    "Yapay Zeka 3D Modellerinde Açık Kenar (Non-Manifold) Tamiri ve Düz Taban Kesimi",
                    "Metinden veya görselden üretilen yapay zeka 3D modellerinde en sık karşılaşılan baskı sorunu su geçirmez (watertight / manifold) olmayan geometridir: modelin altında açık delikler, iç içe geçmiş ters yüzeyler ve havada asılı kopuk mikro parçacıklar dilimleyicide boş katmanlara yol açar. Stüdyonun 'Onar' sekmesindeki Mesh Tamir Et motoru kopuk adacıkları temizler, açık sınır döngülerini üçgenleyerek kapatır ve yüzey normallerini hizalar. Ardından 'Oto Yönlendir' ile 45° üzerindeki destek (support) ihtiyacını minimize edebilir ve 'Düz Taban Kes' aracıyla modelin tablaya sıfır oturmasını sağlayabilirsiniz.",
                ),
                (
                    "Dokulu Modellerden Çok Renkli Filament 3MF Boyama (Bambu AMS, Orca & Prusa MMU)",
                    "AI modellerinin görsel detayı genellikle geometri yerine yüksek çözünürlüklü PNG/JPEG doku haritasında (UV texture) saklıdır; düz STL çıktısı aldığınızda bu renkler kaybolur. 'Boya' sekmesindeki çok renkli 3MF motorumuz, model yüzeyindeki UV dokusunu algısal Oklab renk uzayında 2 ila 16 filament bölgesine niceler, grafik-kesim (min-cut) algoritmasıyla pürüzlü piksel adacıklarını temizler ve alt-piksel sınır izleme ile keskin renk geçişleri üretir. Çıktıyı 'Boyalı Renkli 3MF' olarak indirdiğinizde Bambu Studio, OrcaSlicer ve PrusaSlicer her filament rengini otomatik tanır.",
                ),
                (
                    "Poligon Sadeleştirme (Decimation) ve Çoklu Dosya Toplu ZIP Dönüşümü",
                    "Oyun motorlarında veya web tabanlı Three.js vitrinlerinde 500.000 üçgenli ağır bir AI modelini kullanmak FPS düşüşüne yol açar. Stüdyodaki meshoptimizer tabanlı poligon düşürücü, UV doku koordinatlarını bozmadan üçgen sayısını %50–%90 oranında azaltır. Ayrıca klasör halinde birden fazla .meshy veya .fbx/.obj dosyası seçtiğinizde Toplu ZIP Dönüştürücü aktifleşerek tüm arşivinizi tek seferde hedef formata çevirir.",
                ),
            ],
        },
        {
            "slug": "ucretsiz-3d-karakter-rigleme-mixamo-alternatifi-glb",
            "en_slug": "free-3d-character-auto-rigger-mixamo-alternative-glb",
            "adsense_safe": True,
            "title": "Ücretsiz 3D Karakter Rigleme (Auto-Rig) — .MESHY & GLB Uyumlu Mixamo Alternatifi",
            "description": "Üyelik gerektirmeyen tarayıcı tabanlı 3D karakter rigleme stüdyosu ile .meshy, GLB, FBX ve OBJ modellere otomatik iskelet, ağırlık haritası ve 55+ oyun animasyonu ekleme rehberi.",
            "badge": "3D & Oyun Geliştirme",
            "cta_url": "/tr/3d-rigger",
            "cta_label": "3D Karakter Rigleme Stüdyosunu Aç →",
            "sections": [
                (
                    "Neden Klasik Rigleme Araçları Yerine Doğrudan .MESHY ve GLB Rigleme?",
                    "Bağımsız oyun geliştiricileri ve 3D sanatçılar yıllarca karakter iskeleti bağlamak için Adobe Mixamo'ya bağımlı kaldı. Ancak Mixamo hem zorunlu hesap girişi ister hem de modern yapay zeka 3D araçlarının (Meshy, Tripo3D, Rodin, Hunyuan3D) standart çıktısı olan .GLB ve .meshy dosyalarını kabul etmez; önce Blender'da açıp FBX'e çevirmeniz ve doku kayıplarıyla uğraşmanız gerekir. Bilwin Apps 3D Karakter Rigleme Stüdyosu (/tr/3d-rigger), .meshy, .GLB, .glTF, .FBX, .OBJ, .DAE ve .STL karakterleri hiçbir dönüşüm veya sunucu yüklemesi olmadan doğrudan tarayıcıda açar.",
                ),
                (
                    "En Temiz Otomatik Ağırlık (Skinning) İçin Doğru Karakter Duruşu ve Basit El Modu",
                    "Otomatik kemik ağırlığı çözücünün (geodezik + kategori tabanlı skin solver) koltuk altı ve bacak arasında birbirine yapışma yapmaması için karakterin kameraya (+Z yönüne) bakması, kollarının gövdeden ayrık (T-Pose veya A-Pose) ve bacaklarının hafif aralık olması altın kuraldır. Modeliniz yan veya yatık açılırsa 1. sekmedeki 90° Y / 90° X döndürme tuşlarıyla tek tıkla dikleştirebilirsiniz. Yapay zeka üretimli karakterlerde parmaklar sıklıkla birbirine yapışık çıktığı için 2. sekmedeki 'Basit El (Eldiven / Mitten)' seçeneği 5 ayrı parmak kemiği yerine temiz tek el deformasyonu uygulayarak yırtılmaları önler.",
                ),
                (
                    "3D Hacim Ortalama (Volume-Midpoint Snap) ve X-Simetri ile Eklem Hizalama",
                    "2. sekmede (Eklemler) iskelet karakter boyuna otomatik ölçeklenir. Bir eklem küresini fareyle sürüklediğinizde çift taraflı ışın izleme (double-sided raycast) kol veya bacağın ön ve arka yüzeyini aynı anda ölçerek eklemi uzvun tam 3D hacim merkezine yerleştirir. X-Simetri açıkken sol omuz veya dizde yaptığınız düzeltme sağ tarafa milimetrik yansır; 'Büyük Kafa / Saç Koruması' ise uzun saçların ve kaskların omuz kemiklerine yapışıp esnemesini engeller.",
                ),
                (
                    "İnsan Dışı Karakterler: 4 Ayaklı Hayvan, Kanatlı Ejderha ve Kuş İskeletleri",
                    "Klasik web oto-rig araçları yalnızca iki ayaklı insan (biped) desteklerken, Bilwin Apps dört farklı anatomik iskelet şablonu içerir: 66 kemikli İnsan (Humanoid), 53 kemikli 4 Ayaklı Hayvan (kurt, köpek, kedi, tilki), 99 kemikli Kanatlı Ejderha ve 55 kemikli Kuş/Kartal. Her şablon kendi anatomisine uygun yürüme, koşma, uçma, kükreme ve saldırı hareket kütüphanesiyle birlikte gelir.",
                ),
                (
                    "55+ CC0 Animasyonu Tek .GLB Dosyasında Unity, Unreal, Godot ve Blender'a Aktarma",
                    "Rigleme tamamlandığında 55'ten fazla telifsiz (CC0 1.0 kamu malı) hareket yakalama animasyonunu canlı oynatabilir, kol açıklığı (Arm Spread) sürgüsüyle zırhlı karakterlerde kolların gövdeye girmesini önleyebilir veya dışarıdan kendi Mixamo .FBX/.GLB animasyonlarınızı içe aktarabilirsiniz. İndirme panelinde birden fazla animasyonu işaretleyip 'Mixamo (mixamorigHips)' kemik isimlendirmesini seçerek Unity Humanoid ve Unreal Engine için, ya da 'Standart glTF' seçerek Godot, Blender ve Three.js için tüm animasyonları gömülü tek bir .GLB dosyası olarak indirebilirsiniz.",
                ),
            ],
        },
        {
            "slug": "pdf-banka-ekstresi-fatura-excel-csv-cevirme",
            "en_slug": "convert-pdf-bank-statement-invoice-to-excel-csv-locally",
            "adsense_safe": True,
            "title": "PDF Banka Ekstresi ve E-Fatura Tabloları Sunucuya Yüklemeden Excel'e (CSV) Nasıl Çevrilir?",
            "description": "Gizli finansal PDF dosyalarınızı hiçbir bulut sunucusuna göndermeden, %100 tarayıcı içinde X/Y koordinat kümelemesiyle düzenlenebilir Excel (.CSV / .TSV) tablosuna dönüştürme rehberi.",
            "badge": "Finans & Muhasebe",
            "cta_url": "/tr/pdf-to-excel",
            "cta_label": "PDF → Excel Çıkarıcıyı Aç →",
            "sections": [
                (
                    "Finansal PDF Belgelerini Bulut Dönüştürücülere Yüklemek Neden KVKK ve GDPR Riskidir?",
                    "Şirket banka hesap özetleri, kurumsal kredi kartı ekstreleri, GİB e-Arşiv / e-Fatura çıktıları, POS mutabakat listeleri ve maaş bordroları; IBAN, TCKN/VKN, müşteri unvanları ve ticari fiyat sırları içerir. Ücretsiz görünen pek çok bulut PDF→Excel sitesi dosyayı kendi uzak sunucusuna yükleyip işler. KVKK (6698 sayılı Kanun) ve Avrupa GDPR düzenlemeleri kapsamında finansal kayıtların üçüncü taraf sunuculara aktarılması ciddi veri güvenliği sorumluluğu doğurur.",
                ),
                (
                    "%100 Tarayıcı İçi X/Y Koordinat Kümeleme Algoritması Nasıl Çalışır?",
                    "PDF formatında Excel'deki gibi doğal bir `<table>` veya hücre yapısı yoktur; sayfadaki her kelime ve rakam `(X, Y)` milimetrik sayfa koordinatlarıyla bağımsız metin parçacıkları olarak saklanır. Bilwin Apps Güvenli PDF → Excel Çıkarıcı (/tr/pdf-to-excel), Mozilla PDF.js motorunu doğrudan kendi tarayıcınızın belleğinde çalıştırır. Algoritmamız önce dikey eksende `|Y_i - Y_satır| <= Y_Tolerans` koşulunu sağlayan tüm metinleri aynı satırda toplar, ardından yatay boşluğu `X_Boşluk` eşiğini aşan noktaları ayrı Excel sütunlarına böler.",
                ),
                (
                    "Karmaşık Banka Ekstrelerinde Sütun Kaymalarını Saniyeler İçinde İnce Ayarlama",
                    "Her bankanın ve ERP yazılımının PDF şablonu farklı yazı tipi aralığı kullanır. Eğer 'İşlem Açıklaması' içindeki kelimeler ayrı sütunlara bölünüyorsa üstteki 'Sütun Ayırma Boşluğu (px)' sürgüsünü 18 px değerinden 26–34 px aralığına çekerek cümlelerin tek hücrede birleşmesini sağlayabilirsiniz. Tersine, Borç/Alacak/Bakiye rakamları birbirine çok yakınsa değeri 10–14 px seviyesine indirerek sütunları net biçimde ayırabilirsiniz. Ayrıca 'Tek Hücreli Başlıkları Temizle' butonu banka logosu, adres ve sayfa alt bilgisi gibi tablo dışı satırları tek tıkla ayıklar.",
                ),
                (
                    "Türkçe Microsoft Excel'de Noktalı Virgül (;) ve UTF-8 BOM Kodlama Çözümü",
                    "Türkiye ve Kıta Avrupası bölgesel ayarlarıyla çalışan Microsoft Excel'de ondalık ayırıcı virgül (`,`) olduğu için, standart Amerikan virgüllü CSV dosyaları açıldığında tüm veriler A sütununa tek hücre olarak yığılır ve Türkçe harfler (`ğ, ş, ı, İ, ö, ç`) bozuk sembollere dönüşür. Aracımız Türkiye/Avrupa için varsayılan olarak Noktalı Virgül (`;`) ayırıcısını seçer ve dosyanın ilk 3 baytına `EF BB BF` (UTF-8 BOM) imzasını ekler; böylece indirdiğiniz dosyaya çift tıkladığınızda Excel tüm sütunları ve Türkçe karakterleri kusursuz açar.",
                ),
                (
                    "Dijital PDF ile Taranmış (Resim) PDF Arasındaki Fark",
                    "Koordinat tabanlı yerel tablo çıkarma teknolojisi; internet bankacılığından, e-fatura portallarından, muhasebe yazılımlarından veya Word/Excel'den 'PDF Olarak Kaydet' ile üretilmiş tüm metin-seçilebilir dijital PDF'lerde %100 doğrulukla çalışır. Kağıt belgenin telefon kamerasıyla veya tarayıcıyla fotoğraf olarak çekildiği salt-resim PDF'lerde ise metin katmanı bulunmadığından önce optik karakter tanıma (OCR) uygulanması gerekir.",
                ),
            ],
        },
        {
            "slug": "stripe-paypal-etsy-shopify-komisyon-kar-hesaplama",
            "en_slug": "stripe-paypal-etsy-shopify-fee-and-profit-margin-guide",
            "adsense_safe": True,
            "title": "Stripe, PayPal, Etsy, Shopify ve Uygulama Mağazası Komisyon & Ters Fiyat Hesaplama Rehberi",
            "description": "Global e-ticaret, SaaS ve mobil uygulama satışlarında ödeme kesintilerini karşılama, COGS sonrası net kâr marjını koruma ve hedef tahsilat için doğru ters satış fiyatı belirleme formülü.",
            "badge": "E-Ticaret & SaaS",
            "cta_url": "/tr/fee-calculator",
            "cta_label": "Komisyon & Kâr Hesaplayıcıyı Aç →",
            "sections": [
                (
                    "Ters Komisyon Hatası: Faturaya Sadece Yüzde Eklemek Neden Eksik Tahsilat Yaratır?",
                    "Yurt dışına yazılım, tasarım veya dijital ürün satan pek çok girişimci, hesabına net 1.000$ geçmesini istediğinde Stripe'ın %2,9 + 0,30$ komisyonunu fiyata düz ekleyerek müşteriye 1.029,30$ fatura keser. Oysa ödeme kuruluşu %2,9 komisyonu 1.000$ üzerinden değil, yeni büyümüş toplam olan 1.029,30$ üzerinden keser (29,85$ + 0,30$ = 30,15$ kesinti) ve hesabınıza 999,15$ yatar. Yüzlerce işlemde bu fark ciddi gelir kaybına dönüşür.",
                ),
                (
                    "Kuruşu Kuruşuna Doğru Ters Brüt Satış Fiyatı Formülü",
                    "Kesintiler düşüldükten sonra bankanıza tam olarak hedeflediğiniz `Net_Tutar` geçmesini sağlayan kapalı form denklem şudur: `Brüt_Fiyat = (Hedef_Net + Sabit_İşlem_Ücreti) ÷ (1 − Komisyon_Yüzdesi)`. Yukarıdaki 1.000$ örneğinde `(1000 + 0,30) ÷ (1 − 0,029) = 1000,30 ÷ 0,971 = 1.030,18$` fatura kestiğinizde, %2,9 (29,88$) + 0,30$ kesinti sonrası hesabınıza tam 1.000,00$ geçer. Bilwin Apps Komisyon Hesaplayıcıdaki 'Hedef Net → İstenmesi Gereken Fiyat' modu bu hesabı tüm platformlar için anında yapar.",
                ),
                (
                    "Katmanlı Pazaryeri Kesintileri: Etsy, Shopify, Amazon ve MoR (LemonSqueezy)",
                    "Pazaryerlerinde tek bir komisyon oranı yoktur; katmanlar üst üste biner. Örneğin Etsy'de toplam satış tutarı (kargo dahil) üzerinden %6,5 işlem komisyonu, ülke bazlı yaklaşık %3 + sabit ödeme işleme (Etsy Payments) kesintisi ve ürün başına 0,20$ listeleme ücreti birleşerek efektif kesintiyi ~%9,5 + 0,45$ bandına taşır. Uluslararası Stripe ödemelerinde ise temel %2,9 orana +%1,5 sınır ötesi kart ve +%1 kur dönüşüm farkı eklenerek %4,4–%5,4 bandına çıkabilir; LemonSqueezy / Paddle gibi Merchant of Record (MoR) altyapıları ise global KDV/satış vergisi beyanını üstlenerek %5 + 0,50$ kesinti uygular.",
                ),
                (
                    "Google Play ve Apple App Store: %15 Küçük İşletme Dilimi vs %30 Standart Kesinti",
                    "Mobil uygulama ve oyun geliştiricileri için hem Google Play hem de Apple App Store, yıllık ilk 1 milyon ABD doları net gelire kadar olan bağımsız stüdyolara %15 indirimli komisyon uygular (otomatik yenilenen aboneliklerde de %15 geçerlidir). Yıllık 1 milyon dolar eşiği aşıldığında oran %30'a çıkar. Fiyatlandırma yaparken mikro uygulama içi satın almalarda ($0.99–$4.99) vergi sonrası mağaza kesintisini simüle etmek hayati önem taşır.",
                ),
                (
                    "Ürün Maliyeti (COGS) Sonrası Gerçek Net Kâr Marjını Korumak",
                    "Ciro üzerinden %10 komisyon küçük görünse de, ürün tedarik/üretim ve kargo maliyetiniz (COGS) satış fiyatının %65'i ise %10'luk pazaryeri kesintisi kalan brüt kârınızın neredeyse üçte birini eritir. Hesaplayıcımıza COGS maliyetinizi girerek 8 büyük platformda elinize kalan gerçek net kârı ve net kâr marjı yüzdesini (`Net_Kâr ÷ Brüt_Satış`) tek tabloda yan yana kıyaslayabilirsiniz.",
                ),
            ],
        },
        {
            "slug": "yapay-zeka-api-maliyeti-ve-lokal-llm-ekran-karti-vram-rehberi",
            "en_slug": "llm-api-pricing-vs-local-gpu-vram-sizing-guide-2026",
            "adsense_safe": True,
            "title": "Yapay Zeka (LLM) API Maliyet Hesaplama vs Lokal Model İçin Ekran Kartı VRAM Formülü (2026)",
            "description": "OpenAI, Claude, Gemini ve DeepSeek aylık token faturasını düşürme yöntemleri, Prompt Caching tasarrufu ve 8B–671B lokal yapay zeka modelleri için net GPU VRAM hesaplama rehberi.",
            "badge": "Yapay Zeka & Mühendislik",
            "cta_url": "/tr/ai-cost-calculator",
            "cta_label": "AI Maliyet & VRAM Hesaplayıcıyı Aç →",
            "sections": [
                (
                    "Bulut LLM API Ekonomisi: Girdi, Çıktı ve Prompt Caching Maliyet Çarpanları",
                    "Ticari büyük dil modeli (LLM) API'lerinde fiyatlandırma 1 milyon token üzerinden yapılır ancak girdi (input/prompt) ile çıktı (output/completion) tokenları asimetrik ücretlendirilir. Otoregresif üretim sırasında her yeni çıktı tokenı tüm KV belleğini GPU HBM üzerinden tekrar okuduğu için çıktı tokenları girdiden 3 ila 8 kat daha pahalıdır. Sabit sistem talimatları, RAG dokümanları veya çok turlu kod ajanlarında Prompt Caching aktif edildiğinde tekrarlanan önek (prefix) tokenlarında %50 ila %90 arasında doğrudan fatura indirimi sağlanır.",
                ),
                (
                    "Lokal LLM Çalıştırmak İçin Tam GPU VRAM Denklemi (Ağırlık + KV Cache + Çalışma Payı)",
                    "Açık ağırlıklı bir modeli (Llama 3.3, Qwen 2.5, DeepSeek, Mistral, Phi-4) Ollama, vLLM veya llama.cpp ile kendi ekran kartınızda çalıştırırken sadece parametre sayısına bakmak yanıltıcıdır. Gerçek VRAM gereksinimi üç bileşenin toplamıdır: `Toplam_VRAM (GB) = (Parametre_Milyar × Bit_Ağırlığı ÷ 8) + KV_Cache(Bağlam_Token, Katman_Yapısı) + 1,2 GB (CUDA/Metal Çekirdek Tamponu)`. Örneğin 32B parametreli bir model önerilen `Q4_K_M` (~4,85 bit/ağırlık) kuantizasyonda `19,4 GB` ağırlık + 8K bağlamda `~1,9 GB` KV Cache + `1,2 GB` sistem payı ile toplam `~22,5 GB` VRAM tüketir ve 24 GB RTX 3090/4090 karta sınırda sığar; ancak bağlamı 64K'ya çıkarırsanız KV Cache büyüdüğü için 32 GB RTX 5090 veya 36 GB+ Mac Unified Memory gerekir.",
                ),
                (
                    "Kuantizasyon Seçimi: FP16, Q8_0, Q6_K ve Q4_K_M Arasındaki Kalite-Bellek Dengesi",
                    "Tam 16-bit (`FP16 / BF16`) ağırlıklar parametre başına 2 bayt yer kaplar (70B model için salt ağırlık 140 GB!). Modern K-quants (`Q4_K_M`, ~4,85 bpw) ve `AWQ` 4-bit formatları dikkat (attention) ve çıkış katmanlarını daha yüksek hassasiyette koruyarak bellek ihtiyacını %70 küçültürken doğruluk (perplexity) kaybını %1–%2'nin altında tutar. Pratik mühendislik kuralı olarak; aynı 24 GB VRAM bütçesinde 32B `Q4_K_M` bir model, 14B `FP16` modelden neredeyse her zaman daha yüksek muhakeme başarısı gösterir.",
                ),
                (
                    "Token Üretim Hızı (tok/sn) Neden İşlemciden Çok Bellek Bant Genişliğine Bağlıdır?",
                    "Tek kullanıcılı (`batch=1`) lokal LLM çıkarımı hesaplama (FLOPS) değil, tamamen bellek bant genişliği (Memory Bandwidth GB/s) darboğazına takılır; çünkü üretilen her tek kelimede aktif model ağırlıklarının tamamı VRAM'den çipe taşınır. Yaklaşık hız formülü: `tok/sn ≈ (Bellek_Bant_Genişliği_GB/s ÷ Aktif_Model_Ağırlığı_GB) × 0,72`. Örneğin 1.008 GB/s bant genişliğine sahip RTX 4090, 19,4 GB'lık bir 32B Q4 modelde saniyede ~37 token üretirken; 1.792 GB/s bant genişlikli RTX 5090 ~66 tok/sn hıza ulaşır.",
                ),
                (
                    "Başabaş Analizi: Ne Zaman Bulut API, Ne Zaman Kendi GPU Sunucunuz?",
                    "Günde 5.000–10.000 isteğin altındaki dalgalı SaaS trafiğinde Gemini Flash, GPT-4.1 mini veya DeepSeek V3 API'leri ayda yalnızca $15–$90 tuttuğu için kiralık GPU sunucusundan çok daha ekonomiktir. Buna karşılık 7/24 kesintisiz toplu veri işleme boru hatlarında veya hasta/finans verisinin kurum dışına çıkmasının yasak olduğu on-premise senaryolarda doğru boyutlandırılmış lokal GPU yatırımı birkaç ay içinde kendini amorti eder.",
                ),
            ],
        },
        {
            "slug": "tiktok-reels-shorts-guvenli-alan-olculeri-2026",
            "en_slug": "tiktok-reels-shorts-safe-zone-dimensions-2026",
            "adsense_safe": True,
            "title": "TikTok, Reels & Shorts Güvenli Alan (Safe Zone) Piksel Ölçüleri ve Hook Rehberi 2026",
            "description": "1080×1920 (9:16) dikey videolarda altyazı ve grafiklerin uygulama butonlarının altında kalmaması için 2026 güncel piksel cetveli ve ilk 3 saniye kurgu standartları.",
            "badge": "Video Kurgu & Tasarım",
            "cta_url": "/tr/safe-zone",
            "cta_label": "Canlı Safe Zone Önizleyiciyi Aç →",
            "sections": [
                (
                    "9:16 Dikey Videolarda Güvenli Alan (Safe Zone) Neden İzlenme Süresini Belirler?",
                    "Masaüstü yatay (16:9) video oynatıcılarda kontrol çubukları video karesinin dışında veya birkaç saniye sonra kaybolacak şekilde tasarlanır. Oysa 1080×1920 piksel (9:16) mobil tam ekran akışlarda (TikTok, Instagram Reels, YouTube Shorts) üst sekme çubuğu, sağdaki etkileşim ikonları ve alttaki hesap adı/açıklama katmanı videonun üzerinde kalıcı olarak durur. Altyazılarınız veya ürün fiyat etiketleriniz bu katmanlarla çakıştığında izleyici mesajı okuyamaz ve ilk saniyelerde videoyu kaydırıp geçer.",
                ),
                (
                    "2026 Evrensel 1080×1920 Piksel Boşluk Cetveli (Tek Kurguyla 3 Platform)",
                    "Aynı dikey kurguyu ayrı ayrı yeniden boyutlandırmadan hem TikTok hem Reels hem de Shorts'ta yayınlamak için Premiere Pro, After Effects, DaVinci Resolve veya CapCut sekansınızda şu birleşik güvenli kenar boşluklarını bırakın: Üstten en az `250 px` (%13), alttan en az `480 px` (%25 — özellikle Reels açıklama çekmecesi ve ses şeridi için), sağ kenardan `180–220 px` (%20 — beğeni/yorum/kaydet sütunu için) ve sol kenardan `60 px` (modern kıvrımlı telefon ekranı kesmeleri için). Sonuçta kalan `840 × 1190 px` merkezi pencere tüm telefonlarda %100 temiz görünür.",
                ),
                (
                    "Altyazı Tipografisi ve Kontrast Kuralları",
                    "Mobil ekranlarda güneş ışığı altında okunabilirlik için gömülü altyazılarda en az 52–68 pt kalın (Bold/ExtraBold) sans-serif font tercih edin ve harflerin arkasına koyu yarı saydam kapsül veya 4–6 px dış kontur (stroke + hafif gölge) ekleyin. Satır başına 3 ila 5 kelimeyi geçmemek göz takibini hızlandırır ve sağdaki tehlike bölgesine taşmayı önler.",
                ),
                (
                    "İlk 3 Saniye (Hook) Konuşma Hızı ve Senaryo Matematiği",
                    "Kısa video analizlerinde toplam izlenme süresinin en güçlü öncülü ilk 3 saniyedeki tutundurma (retention) oranıdır. Doğal konuşma temposunda dakikada ~130 kelime (saniyede ~2,2 kelime), enerjik kısa video temposunda ise dakikada ~180 kelime (saniyede 3,0 kelime) okunur. Bu da ilk 3 saniyede izleyiciye yalnızca 7 ila 9 kelimelik tek bir vurucu vaat cümlesi ulaştırabileceğiniz anlamına gelir; 'Merhaba arkadaşlar kanalıma hoş geldiniz' gibi girişler bu pencereyi boşa harcar.",
                ),
                (
                    "Dışa Aktarmadan ve Yayınlamadan Önce Tarayıcıda Sıfır Yüklemeli Kontrol",
                    "Bilwin Apps Güvenli Alan Önizleyici (/tr/safe-zone) içerisine MP4 taslağınızı veya kapak görselinizi bıraktığınızda dosya hiçbir sunucuya yüklenmeden doğrudan cihazınızda oynatılır; TikTok, Reels ve Shorts maskeleri arasında tek tıkla geçiş yaparak piksel taşmalarını yayından önce sıfır hatayla yakalayabilirsiniz.",
                ),
            ],
        },
        {
            "slug": "tiktok-instagram-etkilesim-orani-hesaplama",
            "en_slug": "tiktok-instagram-engagement-rate-guide",
            "adsense_safe": True,
            "title": "Kısa Video ve Sosyal Medya Etkileşim Oranı (Engagement Rate) Formülü & 2026 Kriterleri",
            "description": "İzlenme ve takipçi bazlı Etkileşim Oranı (ER %) matematiksel formülleri, 2026 sektör kıyaslama tabloları ve içerik tutundurma optimizasyonu rehberi.",
            "badge": "Dijital Analitik & Büyüme",
            "cta_url": "/tr/char-counter",
            "cta_label": "Başlık & Karakter Limit Aracını Aç →",
            "sections": [
                (
                    "İzlenme Bazlı (ER by Views) vs Takipçi Bazlı (ER by Reach/Followers) Formül Farkı",
                    "Algoritmik keşfet akışlarının (For You / Reels / Shorts) baskın olduğu 2026 medya ekosisteminde eski 'Takipçi Sayısına Göre Etkileşim' formülü yanıltıcıdır; çünkü 2.000 takipçili bir hesabın videosu 250.000 kişiye önerilebilir. Bu nedenle video performansını ölçen birincil standart İzlenme Bazlı Etkileşim Oranıdır: `ER_İzlenme (%) = ((Beğeni + Yorum + Kaydetme + Paylaşım) ÷ Toplam_İzlenme) × 100`. Açık veri kıyaslamalarında kaydetme/paylaşım gizliyse temel formül `((Beğeni + Yorum) ÷ İzlenme) × 100` olarak uygulanır.",
                ),
                (
                    "2026 Kısa Video Etkileşim Oranı (ER %) Kıyaslama Aralıkları",
                    "Organik keşfet akışlarında 10.000 izlenmeyi aşan içerikler için genel kıyaslama eşikleri şöyledir: `%2'nin altı` zayıf kanca veya hedef kitle uyumsuzluğu; `%3 – %5,5 arası` sağlıklı ve sürdürülebilir kanal ortalaması; `%6 – %9,5 arası` algoritma tarafından yeni kitlelere genişletilen güçlü içerik; `%10 ve üzeri` ise yüksek kaydetme/paylaşım tetikleyen viral ivme göstergesidir.",
                ),
                (
                    "Algoritmik Ağırlık Sıralaması: Neden Kaydetme ve Paylaşım Beğeniden Değerlidir?",
                    "Öneri motorları tüm etkileşim türlerine eşit puan vermez. Çift dokunarak beğeni bırakmak düşük eforlu bir tepkiyken; eğitici bir rehberi 'Kaydetmek', DM üzerinden bir arkadaşına 'Paylaşmak' ve videoyu %85+ oranında sonuna kadar izlemek (Completion Rate) içerik kalitesinin en yüksek sinyalleridir. Tasarım ipuçları, formül özetleri ve adım adım kontrol listeleri kaydetme oranını 3 katına çıkarır.",
                ),
                (
                    "Başlık Kesilmesi ve Görsel Taşmanın Etkileşim Oranına Doğrudan Etkisi",
                    "Etkileşimi düşüren iki gizli teknik hata; videodaki harekete geçirici yazının uygulama butonlarının arkasında kalması ve açıklama metnindeki ana çağrının mobil 'devamını gör' sınırından (ilk 125 karakter) sonraya bırakılmasıdır. Yayın öncesinde görsel yerleşimi Güvenli Alan (Safe Zone) aracımızda, açıklama uzunluğunu ise Karakter & Limit Sayacımızda doğrulayarak etkileşim kayıplarını önleyebilirsiniz.",
                ),
                (
                    "Sponsorluk ve Marka İşbirliği Fiyatlamasında Efektif Etkileşim Kullanımı",
                    "Markalar ve ajanslar içerik üreticisi seçerken ham takipçi sayısı yerine son 15 videonun medyan izlenmesine ve medyan ER yüzdesine bakar. Aşırı uçtaki tek bir viral videonun ortalamayı şişirmesini önlemek için aritmetik ortalama yerine ortanca (medyan) izlenme ve etkileşim değerini raporlamak çok daha güvenilir B2B teklif dosyaları oluşturmanızı sağlar.",
                ),
            ],
        },
        # Legacy direct-link compatibility guides (kept HTTP 200 for existing YouTube links, isolated via adsense_safe=False)
        {
            "slug": "tiktok-filigransiz-video-indirme-2026",
            "en_slug": "how-to-download-tiktok-without-watermark-2026",
            "adsense_safe": False,
            "title": "Kendi Kısa Videolarınızı Platformlar Arası Yeniden Paylaşma Rehberi (2026)",
            "description": "İçerik üreticileri için kısa video yedekleme, güvenli alan ve çapraz platform yayınlama ipuçları.",
            "badge": "İçerik Üretici",
            "cta_url": "/tr/safe-zone",
            "cta_label": "Safe Zone Önizleyiciyi Aç →",
            "sections": [
                ("Çapraz Platform Yayınlama İpucu", "Kendi ürettiğiniz dikey videoları farklı platformlarda paylaşırken kurgu yazılımınızdan aldığınız temiz ana MP4 çıktısını arşivlemeniz görüntü kalitesini ve algoritma erişimini korur."),
                ("Güvenli Alan Kontrolü", "Yayınlamadan önce Bilwin Apps Safe Zone aracıyla yazıların buton altında kalmadığını tarayıcınızda ücretsiz test edebilirsiniz."),
            ],
        },
        {
            "slug": "bluesky-threads-rednote-video-indirme",
            "en_slug": "download-bluesky-threads-rednote-videos",
            "adsense_safe": False,
            "title": "Yeni Nesil Sosyal Platformlarda Video Formatları ve Karakter Limitleri (2026)",
            "description": "Bluesky, Threads ve kısa video platformlarında MP4 kodlama ve karakter sınırı rehberi.",
            "badge": "Yeni Platformlar",
            "cta_url": "/tr/char-counter",
            "cta_label": "Karakter Limit Sayacını Aç →",
            "sections": [
                ("Platform Karakter ve Format Standartları", "Bluesky 300 karakter, Threads 500 karakter sınırına sahiptir ve H.264 AAC MP4 formatı tüm mobil/masaüstü tarayıcılarda en yüksek oynatma uyumluluğunu sunar."),
            ],
        },
        {
            "slug": "videodan-altyazi-metin-cikarma-srt-txt",
            "en_slug": "extract-video-transcript-subtitles-srt-txt",
            "adsense_safe": False,
            "title": "Video Altyazı Dosyaları (.SRT / .VTT) Düzenleme ve Zaman Senkronizasyonu Rehberi",
            "description": ".SRT ve .VTT altyazı dosyalarını düz metne çevirme ve milisaniye kaymalarını tarayıcıda düzeltme rehberi.",
            "badge": "Altyazı & Kurgu",
            "cta_url": "/tr/srt-fixer",
            "cta_label": "SRT Senkron Düzelticiyi Aç →",
            "sections": [
                ("SRT ve VTT Altyazı İş Akışı", "Video kurgu yazılımlarında oluşturulan .SRT altyazı dosyalarındaki zaman kaymalarını Bilwin Apps SRT Senkron Düzeltici ile sunucuya yüklemeden milisaniye hassasiyetinde düzeltebilirsiniz."),
            ],
        },
    ],
    "en": [
        {
            "slug": "open-meshy-files-convert-to-glb-stl-color-3mf",
            "tr_slug": "meshy-dosyasi-acma-glb-stl-renkli-3mf-donusturme",
            "adsense_safe": True,
            "title": "How to Open .MESHY Files & Convert to GLB, STL or Multi-Color 3MF Locally",
            "description": "Complete technical guide to decoding .meshy containers locally in your browser, repairing non-manifold AI 3D meshes, and exporting GLB, STL, or painted multi-color 3MF for Bambu & Prusa.",
            "badge": "3D Engineering & Printing",
            "cta_url": "/3d-studio",
            "cta_label": "Open Pro 3D & .MESHY Studio →",
            "sections": [
                (
                    "Why .MESHY Files Fail to Import Directly in Blender, Unity, or 3D Slicers",
                    "Files exported with the .meshy extension are not plain triangle meshes. A container-v1 .meshy archive wraps an EXT_meshopt_compression binary glTF payload behind an encrypted 8 KB container header. Because mainstream 3D DCC suites (Blender, Maya, Cinema 4D), game engines (Unity, Unreal, Godot), and FDM/resin slicers (Bambu Studio, OrcaSlicer, PrusaSlicer, Cura) expect standard uncompressed float geometry or standard glTF headers, importing a raw .meshy file produces an unrecognized format error.",
                ),
                (
                    "100% Client-Side .MESHY to GLB, STL, OBJ & USDZ Decoding via WebCrypto",
                    "Bilwin Apps Pro 3D & .MESHY Studio (/3d-studio) performs container decryption via the browser's native WebCrypto API and decompresses meshopt vertex/index buffers inside local Web Workers — meaning zero bytes of your proprietary 3D asset ever leave your machine. Once dropped onto the viewport, your model renders immediately with PBR albedo, normal, roughness, and metallic textures intact. From the 1-Click Quick Strip, you can export standard uncompressed .GLB, compact Web GLB, binary 3D-print .STL, textured .OBJ + .MTL (.ZIP), .PLY, or Apple Vision/iOS .USDZ.",
                ),
                (
                    "Repairing Non-Manifold AI 3D Geometry, Holes & Floating Debris for Slicers",
                    "Text-to-3D and image-to-3D neural generators frequently emit non-manifold shells containing boundary holes on the underside, inverted face normals, and disconnected floating micro-islands that cause slicer layer gaps or spaghetti failures. Switching to the Studio's 'Fix' tab runs an exact topological edge audit: one click prunes disconnected debris, triangulates open boundary loops (up to 1.5M triangles), reconciles winding order, runs BVH raycast 45° overhang & minimum wall-thickness diagnostics, auto-orients the part, and cuts a flat Z=0 base for rock-solid bed adhesion.",
                ),
                (
                    "Texture-to-Paint Multi-Color 3MF Generation for Bambu AMS, OrcaSlicer & Prusa MMU",
                    "Exporting a textured AI model to plain STL discards all color information because STL stores only raw facet coordinates. Our 'Paint' tab solves multi-color FDM printing by sampling UV surface textures in perceptual Oklab color space, quantizing into 2–16 discrete filament slots, cleaning noisy speckle islands via Boykov-Kolmogorov min-cut / alpha-expansion optimization, and reconstructing crisp sub-pixel color boundaries. Exporting as 'Painted Multi-Color 3MF' embeds slicer-native paint metadata recognized immediately by Bambu Studio, OrcaSlicer, and PrusaSlicer.",
                ),
                (
                    "UV-Preserving Polygon Simplification & Multi-File Batch ZIP Conversion",
                    "Dense 400K-triangle AI meshes can bog down mobile WebGL scenes and VR headsets. Using the built-in meshoptimizer simplifier reduces triangle counts by 50%–90% while locking UV seam boundaries so baked textures stay distortion-free. Need to convert an entire project folder? Select multiple .meshy, .fbx, or .obj files simultaneously to unlock Batch ZIP Conversion in a single pass.",
                ),
            ],
        },
        {
            "slug": "free-3d-character-auto-rigger-mixamo-alternative-glb",
            "tr_slug": "ucretsiz-3d-karakter-rigleme-mixamo-alternatifi-glb",
            "adsense_safe": True,
            "title": "Free Online 3D Character Auto-Rigger — No-Login Mixamo Alternative for GLB & .MESHY",
            "description": "Step-by-step technical pipeline to auto-rig .meshy, GLB, FBX, and OBJ 3D characters in your browser with Humanoid, Quadruped, Dragon, and Bird skeletons plus 55+ CC0 animations.",
            "badge": "3D Rigging & Game Dev",
            "cta_url": "/3d-rigger",
            "cta_label": "Open 3D Auto-Rigger Studio →",
            "sections": [
                (
                    "Why Game Developers Need a Direct Browser Auto-Rigger for .GLB and .MESHY",
                    "For years, indie developers relied on Adobe Mixamo for rapid character prototyping — but Mixamo mandates account authentication, uploads assets to remote servers, only supports bipedal humanoids, and rejects modern .GLB and .meshy files outright (forcing awkward FBX round-trips in Blender that often break PBR materials). Bilwin Apps 3D Auto-Rigger (/3d-rigger) loads .meshy, .GLB, .glTF, .FBX, .OBJ, .DAE, .STL, and .PLY characters 100% locally in WebGL2 with zero login and preserves original PBR textures.",
                ),
                (
                    "Preparing AI Meshes: T-Pose / A-Pose Alignment & Simplified Mitten Hands",
                    "Clean automatic skinning starts with clean rest posture: a forward-facing (+Z) mesh in a T-Pose or 45° A-Pose with arms separated from the ribs and legs slightly apart prevents cross-limb weight bleeding. If an imported scan faces sideways or lies flat along Z-up, use the 90° Y / 90° X rotation buttons in Step 1 before binding. Because AI 3D generators often fuse fingers together into a solid palm, selecting the 'Simplified Hand (Mitten)' preset in Step 2 binds a clean 28-bone hierarchy instead of 66 individual finger phalanges — eliminating spiky finger tearing.",
                ),
                (
                    "Double-Sided Raycast Volume-Midpoint Joint Snapping & X-Mirror Symmetry",
                    "In Step 2 (Joints), the template skeleton auto-fits to your mesh's bounding height. When you drag any joint sphere across the viewport, double-sided raycasting measures both the front entry hit and rear exit hit through the limb, snapping the bone pivot directly to the true 3D volumetric midpoint of the arm, thigh, or torso. X-Mirror Symmetry keeps `_L` and `_R` chains balanced automatically, while Head/Hair Weight Protection prevents oversized helmets, ears, or long hair from stretching toward the clavicles.",
                ),
                (
                    "Beyond Bipeds: Quadrupeds, Winged Dragons & Avian Rig Templates",
                    "Unlike human-only auto-riggers, Bilwin Apps ships four production rig topologies out of the box: Humanoid (Mixamo-compatible), Quadruped (53-bone wolf, dog, cat, fox, horse proportions), Winged Dragon (99-bone quadruped + articulated wing membranes and tail), and Bird / Eagle (55-bone avian rig) — each paired with species-specific procedural and motion-captured animations plus a live rainbow skin-weight heatmap inspector.",
                ),
                (
                    "Bundling 55+ CC0 Animations into a Single Unity, Unreal, Godot & Blender .GLB",
                    "Once bound, audition 55+ royalty-free CC0 1.0 animations (Idle, Walk, Sprint, Combat Sword Combo, Backflip, Dance, Fly), adjust live Arm Spread (-45° to +45°) so bulky armor clears the torso, mirror animations L↔R, or import external Mixamo .FBX/.GLB clips. Check every clip you need for your state machine, choose 'Mixamo (mixamorigHips)' bone naming for Unity Humanoid & Unreal Engine retargeting or 'Standard glTF' for Godot, Blender & Three.js, and download one self-contained multi-clip .GLB.",
                ),
            ],
        },
        {
            "slug": "convert-pdf-bank-statement-invoice-to-excel-csv-locally",
            "tr_slug": "pdf-banka-ekstresi-fatura-excel-csv-cevirme",
            "adsense_safe": True,
            "title": "How to Convert PDF Bank Statements & Invoices to Excel (CSV) Without Uploading Files",
            "description": "Technical guide to extracting financial tables, invoices, and bank statements from PDF to Excel (.CSV / .TSV) 100% locally in your browser for strict GDPR & accounting privacy.",
            "badge": "Finance & Bookkeeping",
            "cta_url": "/pdf-to-excel",
            "cta_label": "Open Private PDF to Excel Extractor →",
            "sections": [
                (
                    "The Compliance Problem with Cloud PDF-to-Excel Converters",
                    "Monthly bank statements, corporate credit-card ledgers, payroll registers, and supplier invoices contain account numbers, tax IDs, counterparties, and personally identifiable information regulated under GDPR, KVKK, CCPA, and SOC-2 client confidentiality clauses. Uploading financial PDFs to free remote web servers creates an unverified data-retention footprint outside your organization's custody.",
                ),
                (
                    "How In-Browser PDF.js X/Y Coordinate Clustering Reconstructs Spreadsheet Rows",
                    "Internally, the PDF specification stores no native spreadsheet grid — every text token is positioned independently via an affine transformation matrix `[a, b, c, d, tx, ty]`. Bilwin Apps Private PDF to Excel (/pdf-to-excel) executes Mozilla PDF.js inside local browser memory to read every text run's exact `(tx, ty)` coordinates and bounding width. Items whose vertical baselines fall within `|Y_a - Y_b| <= Row_Tolerance` are grouped into horizontal lines, and horizontal gaps exceeding `Column_Gap_Threshold` split tokens into discrete spreadsheet columns.",
                ),
                (
                    "Dialing In Row Tolerance & Column Gap Thresholds on Complex Bank Layouts",
                    "Multi-bank statements vary widely in typography. If long transaction descriptions ('STRIPE MERCHANT PAYOUT #4821') split across multiple columns, nudge the Column Gap slider upward (e.g., from 18 px to 28 px) so normal word spaces merge cleanly while wider column gutters still split. Conversely, if tightly packed Debit / Credit / Running Balance columns merge together, lower the threshold toward 10–14 px. Clicking 'Filter Non-Table Lines' strips single-cell letterhead addresses and page footers in one click, and every cell in the live table is `contenteditable` before export.",
                ),
                (
                    "Preventing Garbled Characters & Single-Column Dumping in Regional Microsoft Excel",
                    "Two classic bugs plague CSV imports in Microsoft Excel: 1) non-ASCII currency symbols (`€, £, ₺`) and accented names turn into mojibake when Excel assumes legacy ANSI encoding, and 2) European/Turkish Windows locales expect semicolon (`;`) delimiters because comma (`,`) is reserved as the decimal separator. Our exporter prepends a standard UTF-8 Byte Order Mark (`\\uFEFF`) and lets you pick Comma CSV (US/UK/Google Sheets), Semicolon CSV (EU/TR Excel), or Tab-Separated `.TSV` for instant clipboard paste.",
                ),
                (
                    "Digital Selectable-Text PDFs vs Scanned Image-Only PDFs",
                    "Coordinate clustering operates at 100% character accuracy on digitally generated PDFs exported from online banking portals, Stripe/PayPal/ERP billing systems, QuickBooks, Xero, SAP, or Word/Excel. If a PDF is a flat smartphone photograph or flatbed image scan with zero selectable text layer, run local desktop OCR first so text coordinates exist inside the PDF stream.",
                ),
            ],
        },
        {
            "slug": "stripe-paypal-etsy-shopify-fee-and-profit-margin-guide",
            "tr_slug": "stripe-paypal-etsy-shopify-komisyon-kar-hesaplama",
            "adsense_safe": True,
            "title": "Stripe, PayPal, Etsy, Shopify & App Store Fees Explained (+ Exact Reverse Price Formula)",
            "description": "Compare 2026 payment processing and marketplace fees side by side and master the closed-form reverse gross-pricing equation to protect unit economics.",
            "badge": "E-Commerce & SaaS",
            "cta_url": "/fee-calculator",
            "cta_label": "Open Global Fee & Margin Calculator →",
            "sections": [
                (
                    "Why Adding 2.9% + $0.30 Naively to an Invoice Always Leaves You Short",
                    "Suppose a freelancer or SaaS vendor wants to net exactly $1,000.00 via Stripe Standard (2.9% + $0.30) and invoices the client for $1,029.30. Stripe applies its 2.9% rate to the new gross total of $1,029.30 ($29.85 + $0.30 = $30.15 fee), leaving a net payout of $999.15 — short on every single invoice. On high-commission marketplaces like Amazon or Etsy (9.5%–15%), naive markup errors erase several percentage points of net margin.",
                ),
                (
                    "The Closed-Form Reverse Gross-Price Equation",
                    "Because the processor deducts `Gross × r + Fixed_Fee`, setting `Gross − (Gross × r + Fixed_Fee) = Target_Net` and solving for `Gross` yields the exact analytical formula: `Gross_Charge = (Target_Net + Fixed_Fee) ÷ (1 − r)`, where `r` is the decimal fee rate (`pct ÷ 100`). For a $1,000 target net on Stripe (`r = 0.029`, `Fixed = $0.30`), `(1000 + 0.30) ÷ 0.971 = $1,030.18`, which nets $1,000.00 down to the cent. Bilwin Apps Seller Fee Calculator (/fee-calculator) toggles seamlessly between Forward and Reverse modes.",
                ),
                (
                    "Fee Stacking Across Stripe International, PayPal, Etsy, Shopify & MoR Platforms",
                    "Headline domestic rates rarely tell the full story. Cross-border Stripe cards add +1.5% international card + 1.0% currency conversion (~4.4%–5.4% + $0.30). Etsy stacks a 6.5% transaction fee (applied to item price + shipping + gift wrap), Etsy Payments processing (~3% + $0.25 in the US), and a $0.20 per-item listing fee (~9.5% + $0.45 effective). Merchant-of-Record platforms like LemonSqueezy or Paddle charge ~5.0% + $0.50 while absorbing global VAT/GST remittance compliance.",
                ),
                (
                    "Google Play & Apple App Store: 15% Small Business Program vs 30% Standard Tier",
                    "Both Google Play and the Apple App Store offer a 15% reduced commission tier for independent developers earning under $1M USD in annual net proceeds (and 15% on auto-renewing subscriptions after 12 months, or immediately under eligible programs), compared to the legacy 30% standard tier above $1M. Comparing digital web checkout (Stripe/MoR at 3%–5%) against in-app billing (15%–30%) clarifies multi-platform pricing strategy.",
                ),
                (
                    "Protecting True Unit Economics After Cost of Goods Sold (COGS)",
                    "Micro-transactions ($3–$12) suffer disproportionately from fixed per-order fees ($0.30–$0.49 can represent 6%–12% effective fee drag!), while physical e-commerce margins depend on subtracting landed COGS + packaging from net payout. Entering your unit COGS in our 8-platform comparison matrix reveals both net cash profit per order and true Net Profit Margin (`Net_Profit ÷ Gross_Sale`) across every channel simultaneously.",
                ),
            ],
        },
        {
            "slug": "llm-api-pricing-vs-local-gpu-vram-sizing-guide-2026",
            "tr_slug": "yapay-zeka-api-maliyeti-ve-lokal-llm-ekran-karti-vram-rehberi",
            "adsense_safe": True,
            "title": "LLM API Cost Calculator vs Local GPU VRAM Sizing Formula (2026 Engineering Guide)",
            "description": "How to model monthly token bills across OpenAI, Claude, Gemini & DeepSeek with prompt caching, and calculate exact GPU VRAM (weights + KV cache) and tok/s for local quantized LLMs.",
            "badge": "AI & Systems Engineering",
            "cta_url": "/ai-cost-calculator",
            "cta_label": "Open AI Cost & GPU VRAM Calculator →",
            "sections": [
                (
                    "Asymmetric Token Economics: Input vs Output Tokens & Prompt Cache Hit Rates",
                    "Commercial LLM APIs bill separately per 1 million input tokens and 1 million output tokens. Because prefilling input prompts executes in parallel matrix-matrix multiplications while decoding output tokens runs sequentially step-by-step over memory bandwidth, providers price output tokens 3× to 8× higher than input tokens. Enabling Prompt Caching on long system instructions, RAG codebases, or multi-turn agent histories slashes repeated input prefix costs by 50%–90%.",
                ),
                (
                    "The Exact Local LLM GPU VRAM Formula (Weights + GQA KV Cache + Runtime Buffer)",
                    "Sizing a workstation or cloud GPU for Ollama, vLLM, SGLang, or llama.cpp requires accounting for three memory consumers: `Total_VRAM (GB) = (Params_Billions × Bits_per_Weight ÷ 8) + KV_Cache(Context_Tokens, Layers, GQA_Heads) + 1.2 GB (CUDA/Metal Kernel Overhead)`. For example, a 32B model quantized to `Q4_K_M` (~4.85 bpw) consumes `19.4 GB` for weights + `~1.9 GB` KV cache at 8K context + `1.2 GB` runtime overhead = `22.5 GB` total — fitting tightly inside a 24 GB RTX 3090/4090. Expanding context to 64K pushes VRAM past 28 GB, requiring a 32 GB RTX 5090, 36 GB+ Apple Unified Memory Mac, or dual 24 GB GPUs.",
                ),
                (
                    "Quantization Trade-Offs: FP16 vs Q8_0 vs Q6_K vs Q4_K_M / AWQ 4-Bit",
                    "Uncompressed 16-bit (`FP16/BF16`) weights demand 2 GB per billion parameters (~140 GB just for weights on a 70B model). Modern importance-matrix `Q4_K_M` (~4.85 bpw) and `AWQ` 4-bit formats preserve higher precision on sensitive attention/output projections, cutting memory footprint by ~70% with negligible perplexity degradation. In practice, a larger 32B `Q4_K_M` model consistently outperforms a smaller 14B `FP16` model inside the exact same 24 GB GPU budget.",
                ),
                (
                    "Why Local Token Generation Speed (tok/s) Is Governed by Memory Bandwidth",
                    "Single-stream (`batch=1`) autoregressive decoding reads every active weight byte from VRAM once per generated token, making inference strictly memory-bandwidth bound rather than compute bound. Estimated throughput follows `tok/s ≈ (GPU_Memory_Bandwidth_GB/s ÷ Active_Weights_GB) × 0.72` (for Mixture-of-Experts models like DeepSeek 671B, only ~37B active expert parameters are read per token even though all 671B must reside in RAM/VRAM!). That is why an RTX 5090 (1,792 GB/s) nearly doubles single-user tok/s compared to a 64 GB M4 Max (546 GB/s), even when the Mac holds larger models.",
                ),
                (
                    "Cloud API vs Self-Hosted GPU Break-Even Architecture",
                    "For bursty SaaS workloads under 10,000 requests/day, prompt-cached frontier APIs (Gemini 2.5 Flash-Lite, GPT-4.1 mini, DeepSeek V3) often cost $15–$120/month — far cheaper than renting idle $500+/month cloud GPUs. Self-hosted GPUs win decisively when you run sustained 24/7 batch extraction pipelines, high-frequency local coding agents, or zero-egress healthcare/legal/financial inference.",
                ),
            ],
        },
        {
            "slug": "tiktok-reels-shorts-safe-zone-dimensions-2026",
            "tr_slug": "tiktok-reels-shorts-guvenli-alan-olculeri-2026",
            "adsense_safe": True,
            "title": "TikTok, Instagram Reels & YouTube Shorts Safe Zone Dimensions & Hook Timing (2026)",
            "description": "Master 1080×1920 vertical video safe-zone pixel margins for 2026 so burned-in subtitles and CTAs never collide with platform UI overlays.",
            "badge": "Video Editing & UI Design",
            "cta_url": "/safe-zone",
            "cta_label": "Open Live Safe Zone Checker →",
            "sections": [
                (
                    "Why 9:16 UI Overlays Silently Destroy Short-Form Retention & Ad Conversions",
                    "Unlike 16:9 widescreen players where transport controls fade away, 9:16 mobile feeds (1080×1920) render persistent HUD chrome directly on top of your video pixels: top feed navigation tabs, a right-side column of avatar/like/comment/bookmark/share buttons, and a bottom drawer of handle, multi-line caption, Hashtags, and scrolling audio marquee. When burned-in captions or product prices land inside these red zones, readability collapses and swipe-away rates spike.",
                ),
                (
                    "The 2026 Universal 1080×1920 Master Safe Zone Pixel Spec",
                    "To export a single master 1080×1920 MP4 that plays cleanly across TikTok, Instagram Reels, and YouTube Shorts without re-editing three versions, set guides in Premiere Pro, DaVinci Resolve, After Effects, or CapCut to leave: `250 px` from the Top (~13%), `480 px` from the Bottom (~25% — clearing Reels' taller caption/audio drawer), `180–220 px` from the Right edge (~20% — clearing engagement icons), and `60 px` from the Left edge (preventing curved OLED bezel clipping). Keep all critical typography inside the central `840 × 1190 px` safe box.",
                ),
                (
                    "High-Contrast Mobile Subtitle Typography Best Practices",
                    "Outdoor mobile viewing demands strong luminance separation. Set burned-in subtitles to a bold geometric sans-serif at 52–68 pt (on a 1080p canvas) with either a 75%-opacity rounded dark pill backdrop or a 5 px dark outer stroke plus subtle drop shadow, capping lines at 3–5 words per cue for effortless eye tracking.",
                ),
                (
                    "The Mathematics of the 3-Second Hook Window (130 vs 180 WPM)",
                    "Feed analytics consistently show that 3-second hold rate (>65%–75% of viewers staying past 0:03) determines algorithmic distribution. Spoken narration averages ~2.2 words/second at conversational pace (132 WPM) and ~3.0 words/second at energetic short-form pace (180 WPM) — giving you just 7 to 9 words in the first 3 seconds. Cut throat-clearing intros and front-load the concrete outcome or visual tension in sentence one.",
                ),
                (
                    "Zero-Upload Pre-Flight Verification in Your Browser",
                    "Drop your rendered MP4 draft or 9:16 cover PNG into Bilwin Apps Safe Zone Checker (/safe-zone) before publishing. Playback uses an instant local browser Blob URL (zero upload, even on large files), letting you toggle TikTok, Reels, and Shorts UI masks and audit your script's 3-second hook in one place.",
                ),
            ],
        },
        {
            "slug": "tiktok-instagram-engagement-rate-guide",
            "tr_slug": "tiktok-instagram-etkilesim-orani-hesaplama",
            "adsense_safe": True,
            "title": "Short-Form Video Engagement Rate Formula & 2026 Analytics Benchmarks",
            "description": "Master view-based vs follower-based Engagement Rate (ER %) equations, 2026 performance tiers, and retention signals for short-form creator analytics.",
            "badge": "Creator Analytics & Growth",
            "cta_url": "/char-counter",
            "cta_label": "Open Social Character & Limit Counter →",
            "sections": [
                (
                    "View-Based ER vs Follower-Based ER: Choosing the Right 2026 Metric",
                    "In interest-graph feeds (TikTok For You, Instagram Reels, YouTube Shorts), reach is decoupled from follower count — an account with 1,500 followers can generate 400,000 views on a breakout tutorial, making legacy follower-divided engagement rates meaningless (e.g., 1,200%). Analysts evaluate short-form posts using View-Based Engagement Rate: `ER_Views (%) = ((Likes + Comments + Saves + Shares) ÷ Total_Views) × 100` (or `((Likes + Comments) ÷ Views) × 100` when benchmarking public metrics).",
                ),
                (
                    "2026 Engagement Rate Benchmark Tiers (10K+ View Sample Size)",
                    "Once a video exits its initial small test batch (reaching 10,000+ impressions, where ER stabilizes naturally), typical public `(Likes + Comments) ÷ Views` tiers fall into four bands: `< 2.5%` indicates weak hook/audience fit; `3.0% – 5.5%` reflects healthy, sustainable baseline performance; `6.0% – 9.5%` signals strong audience resonance triggering broader distribution cohorts; and `10.0%+` denotes high-velocity viral sharing.",
                ),
                (
                    "Weighted Algorithmic Signals: Completion Rate, Rewatches, Saves & Shares",
                    "Recommendation models weight passive likes lowest and high-intent actions highest. Average Percentage Viewed (>80%–100%+ on sub-35s clips), DM Shares per 1,000 views, and Bookmarks/Saves act as primary expansion multipliers. Structuring content around concrete checklists, mathematical formulas, or before/after visual demonstrations consistently lifts save-to-view ratios.",
                ),
                (
                    "Preventing Technical Friction That Suppresses Comments & Clicks",
                    "Two avoidable layout mistakes quietly depress engagement: burned-in questions hidden behind right-hand app icons, and caption prompts buried below the 125-character mobile truncation fold. Always verify your visual framing in our 9:16 Safe Zone Checker and keep your primary discussion question inside the opening 115 characters using our Multi-Platform Character Counter.",
                ),
                (
                    "Using Median ER Over Mean ER for Brand Sponsorship Media Kits",
                    "When pitching B2B sponsors, a single 2M-view outlier skews arithmetic mean views upward while diluting mean percentage ER. Reporting your **median** views and **median** view-based ER across your last 15 consecutive posts demonstrates predictable, trustworthy baseline delivery to media buyers.",
                ),
            ],
        },
        # Legacy direct-link compatibility guides (HTTP 200 preserved for YouTube links, isolated via adsense_safe=False)
        {
            "slug": "how-to-download-tiktok-without-watermark-2026",
            "tr_slug": "tiktok-filigransiz-video-indirme-2026",
            "adsense_safe": False,
            "title": "Cross-Platform Short-Form Video Archiving & Repurposing Workflow (2026)",
            "description": "Best practices for archiving master vertical MP4 edits and verifying safe zones before cross-posting.",
            "badge": "Creator Workflow",
            "cta_url": "/safe-zone",
            "cta_label": "Open Safe Zone Checker →",
            "sections": [
                ("Keep Master NLE Exports Clean", "Exporting and archiving a clean H.264 1080×1920 master MP4 from your editing timeline before uploading preserves full bitrate and avoids burned-in platform overlays when cross-posting your own content."),
                ("Verify Universal Safe Zones", "Preview your master MP4 locally inside Bilwin Apps Safe Zone Checker so captions remain readable across TikTok, Reels, and Shorts."),
            ],
        },
        {
            "slug": "download-bluesky-threads-rednote-videos",
            "tr_slug": "bluesky-threads-rednote-video-indirme",
            "adsense_safe": False,
            "title": "Emerging Social Video Specifications & Character Limits (Bluesky & Threads 2026)",
            "description": "Encoding specs and post character limits across Bluesky, Meta Threads, and modern short-form feeds.",
            "badge": "Platform Specs",
            "cta_url": "/char-counter",
            "cta_label": "Open Character Limit Counter →",
            "sections": [
                ("Cross-Network Encoding & Copy Limits", "Bluesky enforces a 300-character post limit while Meta Threads allows up to 500 characters; H.264 MP4 with AAC stereo audio guarantees universal browser playback."),
            ],
        },
        {
            "slug": "extract-video-transcript-subtitles-srt-txt",
            "tr_slug": "videodan-altyazi-metin-cikarma-srt-txt",
            "adsense_safe": False,
            "title": "SubRip (.SRT) & WebVTT Subtitle Formatting and Sync Correction Guide",
            "description": "How to clean .VTT/.SRT caption files into plain text scripts and fix millisecond timestamp offsets locally.",
            "badge": "Subtitles & Captions",
            "cta_url": "/srt-fixer",
            "cta_label": "Open SRT Subtitle Time Shifter →",
            "sections": [
                ("Local Subtitle Cleanup & Sync", "Use Bilwin Apps SRT Subtitle Time Shifter to advance or delay out-of-sync .SRT caption tracks locally in your browser with millisecond precision."),
            ],
        },
    ],
}


def get_guide(lang: str, slug: str) -> dict[str, Any] | None:
    for item in GUIDES.get(lang, []):
        if item["slug"] == slug:
            return item
    return None


def get_public_guides(lang: str, safe_only: bool = True) -> list[dict[str, Any]]:
    items = GUIDES.get(lang, [])
    if not safe_only:
        return items
    return [g for g in items if g.get("adsense_safe", True)]
