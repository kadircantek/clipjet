import json
from functools import lru_cache
from pathlib import Path
from typing import Any

from app.config import SUPPORTED_LANGS, settings

LOCALES_DIR = Path(__file__).resolve().parent / "locales"

# Düşük rekabetli yükselen platformlar için 10 dilde doğal SEO şablonları
_EXTRA_PLATFORMS: dict[str, dict[str, str]] = {
    "bluesky": {"name": "Bluesky", "extra": "MP4 & GIF"},
    "threads": {"name": "Threads", "extra": "HD MP4"},
    "rednote": {"name": "RedNote (Xiaohongshu)", "extra": "HD MP4"},
    "kick": {"name": "Kick", "extra": "Clips & HD MP4"},
    "reddit": {"name": "Reddit", "extra": "MP4 + Audio"},
    "pinterest": {"name": "Pinterest", "extra": "HD MP4"},
}

_SPECIAL_TOOLS: dict[str, dict[str, dict[str, str]]] = {
    "transcript": {
        "en": {
            "nav": "Transcript",
            "title": "Free Video Transcript & Subtitle Extractor (TXT / SRT) | Bilwin Apps",
            "description": "Extract clean text transcripts and SRT subtitles from public TikTok, YouTube, and social media video links online for free.",
            "h1": "Video Transcript & Subtitle Extractor",
            "subtitle": "Paste a public video link to extract spoken text (.TXT) and timed subtitles (.SRT) in seconds.",
            "placeholder": "Paste a video link to extract transcript...",
            "cta": "Extract Text",
        },
        "tr": {
            "nav": "Altyazı / Metin",
            "title": "Ücretsiz Video Altyazı & Metin Çıkarıcı (TXT / SRT) | Bilwin Apps",
            "description": "Herkese açık TikTok, YouTube ve sosyal medya videolarından konuşma metnini (.TXT) ve altyazıyı (.SRT) tek tıkla ücretsiz çıkar.",
            "h1": "Video Altyazı & Metin Çıkarıcı",
            "subtitle": "Video bağlantısını yapıştır, konuşma metnini (.TXT) ve zaman kodlu altyazıyı (.SRT) saniyeler içinde al.",
            "placeholder": "Metnini çıkarmak istediğin video linkini yapıştır...",
            "cta": "Metni Çıkar",
        },
    },
    "safe_zone": {
        "en": {
            "nav": "Safe Zone",
            "title": "TikTok, Reels & Shorts Safe Zone Checker + Hook Timer | Bilwin Apps",
            "description": "Preview your vertical video or image with real TikTok, Instagram Reels, and YouTube Shorts UI overlays + 3-second hook timer. 100% free in your browser.",
            "h1": "TikTok, Reels & Shorts Safe Zone Checker",
            "subtitle": "Check if your captions or graphics get covered by app buttons before posting — 100% private in your browser.",
            "placeholder": "",
            "cta": "Preview",
        },
        "tr": {
            "nav": "Güvenli Alan",
            "title": "TikTok, Reels & Shorts Güvenli Alan (Safe Zone) Önizleyici | Bilwin Apps",
            "description": "Videonu paylaşmadan önce yazıların TikTok, Instagram Reels ve YouTube Shorts butonlarının altında kalıyor mu canlı test et + 3 saniye hook süre hesaplayıcı.",
            "h1": "TikTok, Reels & Shorts Güvenli Alan Önizleyici",
            "subtitle": "Paylaşmadan önce yazılarının ve kapaklarının uygulama butonlarına takılıp takılmadığını tarayıcıda anında gör.",
            "placeholder": "",
            "cta": "Önizle",
        },
    },
    "fonts": {
        "en": {
            "nav": "Fonts",
            "title": "Fancy Font Generator & Invisible Space Copy for TikTok / Instagram | Bilwin Apps",
            "description": "Create stylish Unicode bio fonts and copy invisible blank space characters for TikTok, Instagram, X, and YouTube profiles free online.",
            "h1": "Fancy Font & Invisible Space Generator",
            "subtitle": "Type your bio or username to generate 14+ copy-paste stylish fonts and invisible spaces instantly.",
            "placeholder": "Type your bio or nickname here...",
            "cta": "Copy",
        },
        "tr": {
            "nav": "Şık Yazı",
            "title": "Şık Yazı Tipi & Görünmez Boşluk Kopyalama (Instagram / TikTok) | Bilwin Apps",
            "description": "Instagram, TikTok ve YouTube biyografileri için 14+ şekilli yazı tipi oluştur ve görünmez boşluk karakterini tek tıkla kopyala.",
            "h1": "Şık Yazı Tipi & Görünmez Boşluk Üretici",
            "subtitle": "Metnini yaz, 14 farklı şekilli yazı stilini ve Instagram/TikTok görünmez boşluğunu tek tıkla kopyala.",
            "placeholder": "Biyografi veya kullanıcı adını buraya yaz...",
            "cta": "Kopyala",
        },
    },
    "char_counter": {
        "en": {
            "nav": "Char Counter",
            "title": "Social Media Character Counter (TikTok, YouTube, X, Instagram Limits) | Bilwin Apps",
            "description": "Live character, word, and hashtag counter with real-time limit bars for TikTok, Instagram, YouTube Titles, X (Twitter), and LinkedIn.",
            "h1": "Social Media Character & Limit Counter",
            "subtitle": "Check exact character limits for TikTok, YouTube Titles, Instagram, X, and LinkedIn in real time.",
            "placeholder": "Paste your caption, title, or bio here...",
            "cta": "Count",
        },
        "tr": {
            "nav": "Karakter Sayacı",
            "title": "Sosyal Medya Karakter & Limit Sayacı (TikTok, YouTube, X, Instagram) | Bilwin Apps",
            "description": "TikTok, Instagram, YouTube Başlık, X (Twitter) ve LinkedIn karakter limitlerini canlı çubuklarla anında kontrol et.",
            "h1": "Sosyal Medya Karakter & Limit Sayacı",
            "subtitle": "Başlık, açıklama veya biyografini yapıştır — tüm platformların karakter sınırlarını anında gör.",
            "placeholder": "Başlık, açıklama veya biyografini buraya yaz...",
            "cta": "Say",
        },
    },
    "image_resizer": {
        "en": {
            "nav": "Image Resizer",
            "title": "YouTube Thumbnail Compressor (<2MB) & Social Image Resizer | Bilwin Apps",
            "description": "Resize and compress images for YouTube Thumbnails (1280x720 under 2MB), Instagram Reels (1080x1920), and WebP/JPG 100% free in your browser.",
            "h1": "Social Image Resizer & <2MB Compressor",
            "subtitle": "Resize for YouTube, Instagram, or TikTok and compress under 2MB — 100% private in your browser.",
            "placeholder": "",
            "cta": "Compress",
        },
        "tr": {
            "nav": "Görsel Boyutla",
            "title": "YouTube 2 MB Altı Kapak & Sosyal Medya Görsel Sıkıştırıcı | Bilwin Apps",
            "description": "YouTube kapaklarını 1280x720 ve 2 MB altına düşür, Instagram Story/Post boyutuna kırp ve JPG/WebP sıkıştır — %100 tarayıcıda ücretsiz.",
            "h1": "Sosyal Medya Görsel Boyutlandırıcı & Sıkıştırıcı",
            "subtitle": "YouTube (<2 MB), Instagram Story/Post veya WebP/JPG sıkıştırma — dosyan sunucuya yüklenmez.",
            "placeholder": "",
            "cta": "Sıkıştır",
        },
    },
    "wa_qr": {
        "en": {
            "nav": "WhatsApp & QR",
            "title": "WhatsApp Direct Link (wa.me) & Free QR Code Generator | Bilwin Apps",
            "description": "Create clickable WhatsApp direct message links (wa.me) for Instagram/TikTok bios and download crisp QR codes in PNG format for free.",
            "h1": "WhatsApp Link (wa.me) & QR Code Generator",
            "subtitle": "Generate instant WhatsApp chat links with pre-filled messages and downloadable QR codes for your bio or business.",
            "placeholder": "",
            "cta": "Generate",
        },
        "tr": {
            "nav": "WhatsApp & QR",
            "title": "WhatsApp Hazır Mesaj Linki (wa.me) & Ücretsiz QR Kod Üretici | Bilwin Apps",
            "description": "Instagram ve TikTok biyografin için WhatsApp hazır mesajlı sipariş/iletişim linki (wa.me) ve indirilebilir QR kod oluştur.",
            "h1": "WhatsApp Linki (wa.me) & QR Kod Üretici",
            "subtitle": "Numaranı ve karşılama mesajını yaz — biyografin veya işletmen için anında WhatsApp linki ve QR kod üret.",
            "placeholder": "",
            "cta": "Oluştur",
        },
    },
    "srt_fixer": {
        "en": {
            "nav": "SRT Sync",
            "title": "Free Online SRT Subtitle Time Shifter & Sync Fixer | Bilwin Apps",
            "description": "Fix out-of-sync .SRT subtitle files online in seconds. Shift timestamps forward or backward (+/- seconds) 100% free in your browser.",
            "h1": "SRT Subtitle Time Shifter & Sync Fixer",
            "subtitle": "Upload or paste your .SRT file, shift timing by +/- seconds, and download the synced subtitle instantly.",
            "placeholder": "",
            "cta": "Shift SRT",
        },
        "tr": {
            "nav": "SRT Senkron",
            "title": "Ücretsiz Online SRT Altyazı Zaman Kaydırıcı & Senkron Düzeltici | Bilwin Apps",
            "description": "Önden veya geriden gelen .SRT altyazı dosyalarını saniyeler içinde +/- saniye kaydırarak senkronize et — %100 tarayıcıda ücretsiz.",
            "h1": "SRT Altyazı Zaman Kaydırıcı & Senkron Düzeltici",
            "subtitle": ".SRT dosyanı seç veya yapıştır, +/- saniye kaydır ve düzelmiş altyazıyı anında indir.",
            "placeholder": "",
            "cta": "Kaydır",
        },
    },
    "studio_3d": {
        "en": {
            "nav": "3D & .meshy Studio",
            "title": "Free .MESHY to GLB / STL Converter, 3D Mesh Repair & Multi-Color 3MF Studio | Bilwin Apps",
            "description": "Open .meshy, GLB, STL, 3MF, OBJ, FBX, PLY & DAE files in your browser. Repair AI 3D meshes, reduce triangles, paint multi-color 3MF for Bambu/Prusa/Orca, and export GLB/STL/USDZ 100% locally.",
            "h1": "Pro 3D & .MESHY Studio — Viewer, Mesh Repair & Color 3MF Converter",
            "subtitle": "Open .meshy & 3D files, fix holes, simplify polygons, generate multi-color 3MF for 3D printing, and export GLB, STL, OBJ, USDZ or PNG locally.",
            "placeholder": "",
            "cta": "Open 3D",
        },
        "tr": {
            "nav": "3D & .meshy Stüdyo",
            "title": "Ücretsiz .MESHY → GLB / STL Dönüştürücü, 3D Mesh Tamiri & Çok Renkli 3MF Stüdyo | Bilwin Apps",
            "description": ".meshy, GLB, STL, 3MF, OBJ, FBX, PLY ve DAE 3D modellerini tarayıcıda aç; mesh deliklerini onar, poligon düşür, Bambu/Prusa/Orca için çok renkli 3MF boya ve GLB/STL olarak %100 ücretsiz indir.",
            "h1": "Pro 3D & .MESHY Stüdyo — Dönüştürücü, Mesh Tamiri & Çok Renkli 3MF",
            "subtitle": ".meshy ve 3D dosyalarını aç; delikleri onar, poligon düşür, 3D yazıcılar için çok renkli 3MF boya ve GLB, STL, OBJ, USDZ veya şeffaf PNG indir.",
            "placeholder": "",
            "cta": "3D Aç",
        },
        "es": {
            "nav": "Estudio 3D & .meshy",
            "title": "Convertidor .MESHY a GLB / STL Gratis, Reparar Mesh 3D y 3MF Multicolor | Bilwin Apps",
            "description": "Abre archivos .meshy, GLB, STL, 3MF, OBJ y FBX en tu navegador. Repara modelos 3D, reduce polígonos y exporta GLB, STL o 3MF multicolor 100% local.",
            "h1": "Estudio 3D y .MESHY — Visor, Reparación Mesh y Convertidor GLB / STL / 3MF",
            "subtitle": "Abre archivos .meshy y 3D, repara mallas, simplifica triángulos y exporta GLB, STL o 3MF multicolor para Bambu/Prusa sin subir archivos.",
            "placeholder": "",
            "cta": "Abrir 3D",
        },
        "pt": {
            "nav": "Estúdio 3D & .meshy",
            "title": "Conversor .MESHY para GLB / STL Grátis, Reparo 3D e 3MF Multicor | Bilwin Apps",
            "description": "Abra arquivos .meshy, GLB, STL, 3MF, OBJ e FBX no navegador. Repare malhas 3D, reduza polígonos e exporte GLB, STL ou 3MF colorido 100% local.",
            "h1": "Estúdio 3D e .MESHY — Visualizador, Reparo e Conversor GLB / STL / 3MF",
            "subtitle": "Abra modelos .meshy e 3D, corrija furos, reduza triângulos e exporte GLB, STL ou 3MF multicor para impressão 3D.",
            "placeholder": "",
            "cta": "Abrir 3D",
        },
        "de": {
            "nav": "3D & .meshy Studio",
            "title": "Kostenloser .MESHY zu GLB / STL Konverter, 3D Mesh Reparatur & Farb-3MF | Bilwin Apps",
            "description": "Öffne .meshy, GLB, STL, 3MF, OBJ & FBX direkt im Browser. 3D-Modelle reparieren, Polygone reduzieren und als GLB, STL oder mehrfarbiges 3MF exportieren.",
            "h1": "Pro 3D & .MESHY Studio — Konverter, Mesh-Reparatur & Mehrfarb-3MF",
            "subtitle": ".meshy & 3D-Modelle lokal öffnen, Löcher reparieren, Polygone reduzieren und als GLB, STL oder Bambu/Prusa Farb-3MF speichern.",
            "placeholder": "",
            "cta": "3D Öffnen",
        },
        "fr": {
            "nav": "Studio 3D & .meshy",
            "title": "Convertisseur .MESHY en GLB / STL Gratuit, Réparation 3D & 3MF Couleur | Bilwin Apps",
            "description": "Ouvrez vos fichiers .meshy, GLB, STL, 3MF, OBJ et FBX dans le navigateur. Réparez le maillage 3D, réduisez les polygones et exportez en GLB, STL ou 3MF multicolore.",
            "h1": "Studio 3D & .MESHY — Visionneuse, Réparation Mesh & Export GLB / STL / 3MF",
            "subtitle": "Ouvrez des modèles .meshy et 3D, réparez les trous et exportez en GLB, STL ou 3MF multicolore 100% en local.",
            "placeholder": "",
            "cta": "Ouvrir 3D",
        },
    },
    "rigger_3d": {
        "en": {
            "nav": "3D Auto-Rig",
            "title": "Free Online 3D Auto-Rigger & Mixamo Alternative (.MESHY / GLB / FBX) | Bilwin Apps",
            "description": "Auto-rig .meshy, GLB, FBX & OBJ 3D characters in your browser with no sign-up! Supports Humanoid (Mixamo bones), Quadrupeds, Dragons & Birds + 55+ CC0 animations bundled into one GLB.",
            "h1": "Free 3D Character Auto-Rigger & Animation Studio",
            "subtitle": "Rig .meshy, GLB, FBX & OBJ characters (Humanoid, Wolf/Dog, Dragon, Bird), preview 55+ mocap animations, and export Unity/Unreal/Blender ready .GLB.",
            "placeholder": "",
            "cta": "Auto-Rig 3D",
        },
        "tr": {
            "nav": "3D Rigleme",
            "title": "Ücretsiz Online 3D Karakter Rigleme & Mixamo Alternatifi (.MESHY / GLB / FBX) | Bilwin Apps",
            "description": ".meshy, GLB, FBX ve OBJ 3D karakterlerinizi üyelik olmadan tarayıcıda otomatik rigleyin! İnsan (Mixamo uyumlu), 4 ayaklı hayvan, ejderha ve kuş iskeletleri + 55+ hazır animasyonla tek GLB indirin.",
            "h1": "Pro 3D Karakter Rigleme & Animasyon Stüdyosu",
            "subtitle": ".meshy, GLB, FBX ve OBJ karakterlere otomatik iskelet bağla; 55+ animasyonu canlı dene ve Unity, Unreal, Blender uyumlu Rigli .GLB indir.",
            "placeholder": "",
            "cta": "Karakter Rigle",
        },
        "es": {
            "nav": "Auto-Rig 3D",
            "title": "Auto-Rigger 3D Online Gratis — Alternativa a Mixamo para GLB y .MESHY | Bilwin Apps",
            "description": "Haz rigging automático de personajes 3D (.meshy, GLB, FBX, OBJ) gratis en tu navegador sin registro. Humanoides, cuadrúpedos y dragones con 55+ animaciones.",
            "h1": "Auto-Rigger 3D Online y Estudio de Animación",
            "subtitle": "Añade esqueleto y peso automático a modelos .meshy, GLB, FBX y OBJ y exporta GLB animado para Unity, Unreal y Blender.",
            "placeholder": "",
            "cta": "Riggear 3D",
        },
        "pt": {
            "nav": "Auto-Rig 3D",
            "title": "Auto-Rigger 3D Online Grátis — Alternativa ao Mixamo (.MESHY / GLB / FBX) | Bilwin Apps",
            "description": "Faça auto-rig de personagens 3D (.meshy, GLB, FBX, OBJ) grátis no navegador sem login. Humanoides, quadrúpedes e dragões com 55+ animações CC0.",
            "h1": "Auto-Rigger 3D Online & Estúdio de Animação",
            "subtitle": "Crie esqueleto automático em modelos .meshy, GLB e FBX e baixe GLB animado para Unity, Unreal, Godot e Blender.",
            "placeholder": "",
            "cta": "Riggar 3D",
        },
        "de": {
            "nav": "3D Auto-Rig",
            "title": "Kostenloser Online 3D Auto-Rigger — Mixamo Alternative für GLB & .MESHY | Bilwin Apps",
            "description": "3D-Charaktere (.meshy, GLB, FBX, OBJ) kostenlos ohne Anmeldung im Browser riggen und mit 55+ Animationen als GLB für Unity, Unreal & Blender exportieren.",
            "h1": "Kostenloser 3D Auto-Rigger & Animations-Studio",
            "subtitle": "Charaktere, Tiere & Drachen (.meshy, GLB, FBX) lokal im Browser riggen und animierte GLB-Dateien herunterladen.",
            "placeholder": "",
            "cta": "3D Riggen",
        },
        "fr": {
            "nav": "Auto-Rig 3D",
            "title": "Auto-Rigger 3D Gratuit en Ligne — Alternative Mixamo (.MESHY / GLB / FBX) | Bilwin Apps",
            "description": "Riguez automatiquement vos personnages 3D (.meshy, GLB, FBX, OBJ) gratuitement sans inscription avec plus de 55 animations CC0 exportables en GLB.",
            "h1": "Auto-Rigger 3D Gratuit & Studio d'Animation",
            "subtitle": "Ajoutez un squelette automatique à vos modèles .meshy, GLB et FBX et exportez en GLB animé pour Unity, Unreal et Blender.",
            "placeholder": "",
            "cta": "Rigger 3D",
        },
    },
    "pdf_tools": {
        "en": {
            "nav": "PDF Tools",
            "title": "Free Online PDF Merger & JPG to PDF Converter (No Upload) | Bilwin Apps",
            "description": "Merge multiple PDF files or convert JPG/PNG photos to PDF 100% locally in your browser — fast, free, and completely private.",
            "h1": "Online PDF Merger & Image to PDF",
            "subtitle": "Combine multiple PDFs or turn JPG/PNG images into a single PDF — 100% private, never uploaded to any server.",
            "placeholder": "",
            "cta": "Create PDF",
        },
        "tr": {
            "nav": "PDF Araçları",
            "title": "Ücretsiz Online PDF Birleştirme & Fotoğrafı PDF Yapma (JPG → PDF) | Bilwin Apps",
            "description": "Birden fazla PDF dosyasını birleştir veya JPG/PNG fotoğrafları tek PDF yap — %100 tarayıcıda, ücretsiz ve dosyan sunucuya yüklenmez.",
            "h1": "Online PDF Birleştirici & Fotoğrafı PDF Yapma",
            "subtitle": "PDF dosyalarını birleştir veya fotoğraflarını tek tıkla PDF'e çevir — %100 güvenli, cihazından dışarı çıkmaz.",
            "placeholder": "",
            "cta": "PDF Oluştur",
        },
    },
    "overtime_calc": {
        "en": {
            "nav": "Overtime Calc",
            "title": "Free Overtime Pay & Hourly Wage Calculator | Bilwin Apps",
            "description": "Calculate your hourly rate, 1.5x overtime pay, 2x holiday pay, and total monthly earnings instantly online.",
            "h1": "Overtime Pay & Hourly Wage Calculator",
            "subtitle": "Enter your monthly salary and overtime hours to calculate your exact extra pay in seconds.",
            "placeholder": "",
            "cta": "Calculate",
        },
        "tr": {
            "nav": "Mesai Hesapla",
            "title": "Fazla Mesai & Saatlik Ücret Hesaplama 2026 (1.5x / 2x) | Bilwin Apps",
            "description": "Aylık maaşına göre saatlik ücretini, %50 zamlı fazla mesai ve %100 resmi tatil mesai kazancını saniyeler içinde hesapla.",
            "h1": "Fazla Mesai & Saatlik Ücret Hesaplayıcı",
            "subtitle": "Aylık maaşını ve fazla mesai saatlerini gir — eline geçecek toplam mesai ücretini anında gör.",
            "placeholder": "",
            "cta": "Hesapla",
        },
    },
    "loan_calc": {
        "en": {
            "nav": "Loan & Rent",
            "title": "Free Mortgage / Loan Payment & Rent Increase Calculator | Bilwin Apps",
            "description": "Calculate monthly loan installments, total interest cost, and annual rent increase percentages instantly online.",
            "h1": "Loan Installment & Rent Increase Calculator",
            "subtitle": "Instantly compute monthly mortgage/loan payments, total interest, and new rent amounts.",
            "placeholder": "",
            "cta": "Calculate",
        },
        "tr": {
            "nav": "Kredi & Kira",
            "title": "Konut / İhtiyaç Kredisi Taksit & Kira Artış Hesaplama 2026 | Bilwin Apps",
            "description": "Aylık kredi taksitini, toplam geri ödemeyi ve TÜFE oranına göre yeni kira tutarını anında ücretsiz hesapla.",
            "h1": "Kredi Taksit & Kira Artış Hesaplayıcı",
            "subtitle": "Kredi tutarı, faiz ve vade ile aylık taksitini veya yeni kira tutarını saniyeler içinde hesapla.",
            "placeholder": "",
            "cta": "Hesapla",
        },
    },
    "crypto_dca": {
        "en": {
            "nav": "Crypto DCA",
            "title": "Free Crypto & Stock Average Cost (DCA) & Profit Calculator | Bilwin Apps",
            "description": "Calculate your true average entry price across multiple buys (DCA), target profit, and ROI percentage for crypto and stocks.",
            "h1": "Crypto & Stock DCA Average Cost & ROI Calculator",
            "subtitle": "Enter multiple buy orders to find your exact average entry price and profit/loss percentage.",
            "placeholder": "",
            "cta": "Calculate",
        },
        "tr": {
            "nav": "Kripto DCA",
            "title": "Kripto & Hisse Ortalama Maliyet (DCA) ve Kâr/Zarar Hesaplama | Bilwin Apps",
            "description": "Kademeli alımlarda (DCA) ortalama maliyetini, hedef satış fiyatına göre net kâr/zarar ve ROI yüzdesini anında hesapla.",
            "h1": "Kripto & Hisse Kademeli Alım (DCA) Hesaplayıcı",
            "subtitle": "Farklı fiyatlardan yaptığın alımları gir — gerçek ortalama maliyetini ve net kâr/zararını anında gör.",
            "placeholder": "",
            "cta": "Hesapla",
        },
    },
    "quick_calc": {
        "en": {
            "nav": "Quick Calc",
            "title": "Percentage Calculator, VAT/Tax & Secure Password Generator | Bilwin Apps",
            "description": "All-in-one daily utility: instant percentage calculator, VAT included/excluded calculator, and cryptographically strong password generator.",
            "h1": "Percentage, VAT & Strong Password Generator",
            "subtitle": "Fast daily math: calculate percentages, VAT/tax, and generate unbreakable passwords in one click.",
            "placeholder": "",
            "cta": "Calculate",
        },
        "tr": {
            "nav": "Yüzde & KDV",
            "title": "Yüzde Hesaplama, KDV (Dahil/Hariç) & Güçlü Şifre Oluşturucu | Bilwin Apps",
            "description": "Günlük en çok aranan 3 araç tek sayfada: Yüzde artış/indirim, KDV (%1/%10/%20) hesaplama ve kırılamaz güçlü şifre üretici.",
            "h1": "Yüzde, KDV Hesaplama & Güçlü Şifre Üretici",
            "subtitle": "Yüzde oranları, KDV dahil/hariç tutarlar ve tek tıkla kopyalanabilir güçlü şifreler tek sayfada.",
            "placeholder": "",
            "cta": "Hesapla",
        },
    },
}

_PLATFORM_TEMPLATES: dict[str, dict[str, str]] = {
    "en": {
        "title": "{name} Video Downloader - Save {name} Videos Online Free ({extra})",
        "description": "Fast, free {name} video downloader online. Save public {name} videos in {extra} directly on iPhone, Android, and PC with no app required.",
        "h1": "{name} Video Downloader",
        "subtitle": "Save public {name} videos in {extra} — fast, free, and directly in your browser.",
        "placeholder": "Paste a public {name} link here...",
        "cta": "Download {short}",
        "section_h2": "Supported Platforms & Free Tools",
    },
    "tr": {
        "title": "{name} Video İndir - Ücretsiz HD {name} Video İndirici ({extra})",
        "description": "En hızlı ücretsiz {name} video indirici! Herkese açık {name} videolarını programsız, saniyeler içinde {extra} kalitesinde indir.",
        "h1": "{name} Video İndirici",
        "subtitle": "Herkese açık {name} videolarını {extra} kalitesinde ücretsiz ve programsız anında indir.",
        "placeholder": "{name} video bağlantısını buraya yapıştır...",
        "cta": "{short} İndir",
        "section_h2": "Desteklenen Platformlar ve Araçlar",
    },
    "es": {
        "title": "Descargar Videos de {name} Gratis Online ({extra})",
        "description": "Descarga videos públicos de {name} en {extra} gratis y rápido en móvil o PC sin instalar aplicaciones.",
        "h1": "Descargar Videos de {name}",
        "subtitle": "Guarda videos públicos de {name} en {extra} gratis y al instante.",
        "placeholder": "Pega el enlace de {name} aquí...",
        "cta": "Descargar {short}",
        "section_h2": "Plataformas Compatibles y Herramientas",
    },
    "pt": {
        "title": "Baixar Vídeos do {name} Grátis Online ({extra})",
        "description": "Baixe vídeos públicos do {name} em {extra} grátis e rápido no celular ou PC sem aplicativos.",
        "h1": "Baixar Vídeos do {name}",
        "subtitle": "Salve vídeos públicos do {name} em {extra} grátis na hora.",
        "placeholder": "Cole o link do {name} aqui...",
        "cta": "Baixar {short}",
        "section_h2": "Plataformas Suportadas e Ferramentas",
    },
    "id": {
        "title": "Download Video {name} Gratis Online ({extra})",
        "description": "Download video publik {name} dalam format {extra} gratis dan cepat di HP atau PC tanpa aplikasi.",
        "h1": "Download Video {name}",
        "subtitle": "Simpan video publik {name} kualitas {extra} gratis langsung dari browser.",
        "placeholder": "Tempel tautan {name} di sini...",
        "cta": "Unduh {short}",
        "section_h2": "Platform yang Didukung & Alat Gratis",
    },
    "de": {
        "title": "{name} Video Downloader - Kostenlos Online Laden ({extra})",
        "description": "Lade öffentliche {name} Videos schnell und kostenlos als {extra} direkt im Browser herunter.",
        "h1": "{name} Video Downloader",
        "subtitle": "Speichere öffentliche {name} Videos kostenlos in {extra} ohne App.",
        "placeholder": "{name}-Link hier einfügen...",
        "cta": "{short} Laden",
        "section_h2": "Unterstützte Plattformen & Tools",
    },
    "fr": {
        "title": "Télécharger Vidéo {name} Gratuit en Ligne ({extra})",
        "description": "Téléchargez des vidéos publiques {name} en {extra} gratuitement et sans application sur mobile et PC.",
        "h1": "Télécharger Vidéos {name}",
        "subtitle": "Enregistrez des vidéos publiques {name} en {extra} gratuitement.",
        "placeholder": "Collez un lien {name} ici...",
        "cta": "Télécharger {short}",
        "section_h2": "Plateformes Prises en Charge",
    },
    "ru": {
        "title": "Скачать Видео с {name} Бесплатно Онлайн ({extra})",
        "description": "Быстро и бесплатно скачивайте публичные видео {name} в качестве {extra} на телефон и ПК без программ.",
        "h1": "Скачать Видео с {name}",
        "subtitle": "Сохраняйте публичные видео {name} в {extra} за пару секунд.",
        "placeholder": "Вставьте ссылку на {name}...",
        "cta": "Скачать {short}",
        "section_h2": "Поддерживаемые Платформы и Инструменты",
    },
    "ar": {
        "title": "تحميل فيديو {name} مجاناً أونلاين ({extra})",
        "description": "حمّل فيديوهات {name} العامة بجودة {extra} مجاناً وبسرعة على الهاتف والكمبيوتر بدون تطبيقات.",
        "h1": "تحميل فيديوهات {name}",
        "subtitle": "احفظ فيديوهات {name} العامة بجودة {extra} مجاناً في ثوانٍ.",
        "placeholder": "الصق رابط {name} هنا...",
        "cta": "تحميل {short}",
        "section_h2": "المنصات والأدوات المدعومة",
    },
    "it": {
        "title": "Scarica Video {name} Gratis Online ({extra})",
        "description": "Scarica video pubblici da {name} in {extra} gratis e velocemente su smartphone e PC senza app.",
        "h1": "Scarica Video {name}",
        "subtitle": "Salva video pubblici da {name} in {extra} gratis dal browser.",
        "placeholder": "Incolla il link di {name} qui...",
        "cta": "Scarica {short}",
        "section_h2": "Piattaforme Supportate e Strumenti",
    },
    "ja": {
        "title": "{name} 動画保存 - 無料オンラインダウンローダー ({extra})",
        "description": "公開{name}動画をアプリ不要で{extra}形式で高速・無料保存。",
        "h1": "{name} 動画ダウンローダー",
        "subtitle": "公開{name}動画を{extra}でブラウザから無料保存。",
        "placeholder": "{name}のURLを貼り付け...",
        "cta": "{short}を保存",
        "section_h2": "対応プラットフォーム＆無料ツール",
    },
    "ko": {
        "title": "{name} 동영상 저장 - 무료 온라인 다운로더 ({extra})",
        "description": "공개 {name} 동영상을 앱 없이 {extra} 화질로 무료 저장하세요.",
        "h1": "{name} 동영상 다운로더",
        "subtitle": "공개 {name} 동영상을 {extra}로 빠르게 저장하세요.",
        "placeholder": "{name} 링크를 붙여넣으세요...",
        "cta": "{short} 저장",
        "section_h2": "지원 플랫폼 및 무료 도구",
    },
    "th": {
        "title": "ดาวน์โหลดวิดีโอ {name} ฟรีออนไลน์ ({extra})",
        "description": "ดาวน์โหลดวิดีโอสาธารณะจาก {name} แบบ {extra} ฟรี ไม่ต้องลงแอป",
        "h1": "ดาวน์โหลดวิดีโอ {name}",
        "subtitle": "บันทึกวิดีโอสาธารณะจาก {name} คมชัดระดับ {extra} ฟรี",
        "placeholder": "วางลิงก์ {name} ที่นี่...",
        "cta": "โหลด {short}",
        "section_h2": "แพลตฟอร์มและเครื่องมือฟรีทั้งหมด",
    },
    "vi": {
        "title": "Tải Video {name} Miễn Phí Online ({extra})",
        "description": "Tải video công khai từ {name} chất lượng {extra} miễn phí không cần ứng dụng.",
        "h1": "Tải Video {name}",
        "subtitle": "Lưu video công khai {name} chuẩn {extra} trực tiếp trên trình duyệt.",
        "placeholder": "Dán liên kết {name} vào đây...",
        "cta": "Tải {short}",
        "section_h2": "Nền Tảng Hỗ Trợ & Công Cụ Miễn Phí",
    },
    "pl": {
        "title": "Pobierz Wideo z {name} Za Darmo Online ({extra})",
        "description": "Pobieraj publiczne filmy {name} w jakości {extra} za darmo bez aplikacji.",
        "h1": "Pobierz Wideo {name}",
        "subtitle": "Zapisuj publiczne filmy {name} w {extra} prosto w przeglądarce.",
        "placeholder": "Wklej link z {name} tutaj...",
        "cta": "Pobierz {short}",
        "section_h2": "Obsługiwane Platformy i Narzędzia",
    },
}


@lru_cache(maxsize=32)
def get_translations(lang: str) -> dict[str, Any]:
    if lang not in SUPPORTED_LANGS:
        lang = settings.default_lang
    locale_file = LOCALES_DIR / f"{lang}.json"
    if not locale_file.exists():
        locale_file = LOCALES_DIR / f"{settings.default_lang}.json"
    with locale_file.open("r", encoding="utf-8") as f:
        data = json.load(f)

    tpl = _PLATFORM_TEMPLATES.get(lang, _PLATFORM_TEMPLATES["en"])
    data.setdefault("platforms_h2", tpl["section_h2"])
    nav = data.setdefault("nav", {})
    tools = data.setdefault("tools", {})

    for key, meta in _EXTRA_PLATFORMS.items():
        short_name = meta["name"].split(" ")[0]
        nav.setdefault(key, short_name)
        if key not in tools:
            tools[key] = {
                "title": tpl["title"].format(name=meta["name"], extra=meta["extra"]),
                "description": tpl["description"].format(name=meta["name"], extra=meta["extra"]),
                "h1": tpl["h1"].format(name=meta["name"]),
                "subtitle": tpl["subtitle"].format(name=meta["name"], extra=meta["extra"]),
                "placeholder": tpl["placeholder"].format(name=meta["name"]),
                "cta": tpl["cta"].format(short=short_name),
            }

    for sp_key, sp_langs in _SPECIAL_TOOLS.items():
        if lang in sp_langs:
            sp = sp_langs[lang]
            title_val = sp["title"]
            desc_val = sp["description"]
        else:
            sp = sp_langs["en"]
            lang_label = SUPPORTED_LANGS.get(lang, lang.upper())
            # Her dilde benzersiz SEO title & description üret (duplicate title engelle)
            title_val = sp["title"].replace(" | Bilwin Apps", f" ({lang_label}) | Bilwin Apps")
            desc_val = f"[{lang_label}] {sp['description']}"
        nav.setdefault(sp_key, sp["nav"])
        tools.setdefault(
            sp_key,
            {
                "title": title_val,
                "description": desc_val,
                "h1": sp["h1"],
                "subtitle": sp["subtitle"],
                "placeholder": sp["placeholder"],
                "cta": sp["cta"],
            },
        )

    return data


def build_lang_url(lang: str, tool_slug: str = "") -> str:
    prefix = "" if lang == settings.default_lang else f"/{lang}"
    suffix = f"/{tool_slug}" if tool_slug else ""
    path = f"{prefix}{suffix}"
    return path or "/"


def build_hreflang_links(base_url: str, tool_slug: str = "") -> list[dict[str, str]]:
    links = []
    for code in SUPPORTED_LANGS:
        path = build_lang_url(code, tool_slug)
        links.append({"lang": code, "href": f"{base_url}{path}"})
    default_path = build_lang_url(settings.default_lang, tool_slug)
    links.append({"lang": "x-default", "href": f"{base_url}{default_path}"})
    return links
