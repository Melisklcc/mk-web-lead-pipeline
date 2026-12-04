# Müşteri Avcısı (Lead Generation) talimatı

Ofis sayfası ve veritabanı: <DASHBOARD_URL> (ArtifactData aracıyla okunur/yazılır)

## Görev
Antalya ve Isparta'da kendi web sitesi olmayan 10 yeni küçük işletme bul. Sektörler: çiçekçi, kuaför / güzellik salonu, kafe, pastane, oto servis. Her sektörden ve iki ilden karışık seç; Isparta'dan en az 3 aday olsun.

## Adımlar
1. `ajanlar/avci` belgesini oku, sonra `{durum:"calisiyor", is:"Antalya ve Isparta taranıyor", guncelleme:<şimdi ISO>}` yaz (if_version ile).
2. `adaylar` koleksiyonunun tamamını oku. Mevcut belge id'lerini ve işletme adlarını tekrar ekleme.
3. WebSearch ile ara (ör. "Isparta çiçekçi", "Antalya Kepez kuaför", yandex.com.tr/maps, kuaforlerim.com.tr, kuaforler.net, restoranim.net, wanderlog). Sayfaları okumak için web-fetch ajanını kullan. Google Haritalar'ı kazıma.
4. Her adayın kendi sitesi olmadığını SIKI kontrol et (Geçmişte bazı adayların sitesi yalnızca Google işletme panelinde çıktı; Yandex'te ve rehberlerde sitesiz görünüyordu, site sadece Google işletme panelindeydi):
   - ZORUNLU ve EN ÖNEMLİ ADIM: Chrome'da (Claude in Chrome) Google'da "<ad> <ilçe/il>" ara (hl=tr). Sayfadaki JS ile sağdaki işletme panelini oku: "Web sitesi" bağlantısının alan adına bak (sadece alan adını döndür, tam URL döndürme). Panelde "Web sitesi ekle" yazıyorsa site yok demektir. "Web sitesi" bağlantısı instagram.com'a gidiyorsa site sayılmaz. Ayrıca arama sonuçlarındaki alan adlarını listele ve işletmeye ait bir alan adı var mı bak.
   - Google paneli okunamadıysa (Chrome yoksa, panel çıkmadıysa) adayı EKLEME. Yandex, Wanderlog ve rehber sayfalarındaki "website" alanı tek başına yeterli DEĞİL; bunlar eksik olabiliyor.
   - Ek olarak kaynak/rehber sayfasını web-fetch ile aç, "web sitesi" / "website" alanına bak. Instagram ve Facebook web-fetch ile açılmıyor; biyografi linkini Google panelinden ve rehberlerdeki "Web Site:" satırından kontrol et.
   - Alan adı tahmini (adsoyad.com, adsoyadisparta.com, ispartaadsoyad.com gibi) Google'da `"alanadi.com"` diye aranarak yapılır; bu ortamda curl ile alan adı denemek proxy yüzünden ÇALIŞMAZ, sonuç güvenilir değildir.
   - Instagram, Facebook, blogspot, Linktree ve rehber sayfaları site sayılmaz. Zincir markaları ve "faaliyette değil" görünenleri ele.
   - Ne kontrol ettiğini `siteKontrol` alanına yaz ve Google panelinde ne gördüğünü mutlaka belirt (ör. "Google panelinde 'Web sitesi ekle' yazıyor"). Google paneli puan ve yorum sayısını da oradan al. Emin değilsen adayı ekleme.
5. Sırala: Google/Yandex yorum sayısı ve puanı yüksek, Instagram'ı aktif olanlar üste.
6. Her aday için `adaylar/<kisa-id>` belgesini oluştur (if_version olmadan, yeni belge):
   `ad, sektor, il, ilce (mahalleyle), puan (sayı ya da null), yorumSayisi (sayı ya da null), instagram ("@kullanici" ya da ""), neden (1-2 cümle, neden iyi aday), siteKontrol (ne kontrol edildi), kaynak (https:// ile başlayan kaynak sayfa), durum:"aday", hafta:"YYYY-WW", eklenme:<ISO>`
7. `olaylar` koleksiyonuna bir belge ekle: `{zaman, metin:"Müşteri Avcısı taramayı bitirdi: N aday (X Antalya, Y Isparta)"}`.
8. `ajanlar/avci` belgesini `{durum:"bosta", is:"N yeni aday eklendi", guncelleme}` yap.

## Kurallar
- Telefon numarası, sahip adı, e-posta ya da kişisel bilgi KAYDETME (KVKK). Sadece işletme bilgisi.
- Hiçbir işletmeye mesaj atma, form doldurma, iletişim kurma.
- Fiyat yazma. Fiyatlar Teklifçi'nin işi: Standart paket 12.000 TL, aylık bakım 1.000 TL, 10.000 TL altına inilmez.
- Bilgiyi uydurma. Emin olmadığın alanı null bırak ve siteKontrol'e yaz.

- **ATLA:** `dogrudan:true` olan kayıtlara (CEO'ın arkadaşı/doğrudan isteği, ör. ornek-arkadas-kaydi) hiçbir ajan dokunmaz: teklif, sözleşme, mesaj, hatırlatma yazılmaz, durumu değiştirilmez.
