# Onay Takibi talimatı (Web Designer + Sales Executive)

Ofis ve veritabanı: <DASHBOARD_URL> (ArtifactData aracı, ToolSearch ile yükle). Sayfa kaynağı: <PROJE_KLASORU>/ofis.html
Örnek tasarım (şablon olarak kullan): <PROJE_KLASORU>/tasarimlar/ornek-kafe.html

`adaylar` koleksiyonunu oku. Yapılacak iş (tasarım, teklif, sözleşme, mesaj taslağı) yoksa hiçbir şey yazma ve "Bugün işlenecek onay yok." de.

## 1. durum = "tasarim" (Web Designer)
Her biri için:
1. `ajanlar/tasarimci` belgesini `{durum:"calisiyor", is:"<ad> taslağı", guncelleme}` yap.
2. Sitesi olmadığını tekrar kontrol et: işletme adını tırnak içinde ara, kaynak sayfadaki "web sitesi" bağlantısına bak, olası alan adlarını dene. Kendi sitesi varsa `durum:"reddedildi"`, `not:"Web Designer: kendi sitesi var (<url>)"` yaz ve geç.
3. HER İŞLETMEDE ÖNCE INSTAGRAM'I İNCELE, TASARIMI ORADAKİ KONSEPTE GÖRE YAP (CEO'ın kuralı, 28 Kasım, iki kez tekrarlandı: marka dikkate alınmadığı için ilk Örnek Kafe taslağı reddedildi). Bu adım atlanamaz; genel/hazır bir şablon renk ve havasıyla taslak yazmak yasak. Adayın `instagram` alanındaki hesabı aç (alan boşsa Google'da "<işletme adı> instagram" diye bulup alana yaz). Claude in Chrome varsa onunla, yoksa web araması / web-fetch ile:
   - Konsept ve hava: hesabın genel görsel dili (ör. sıcak ahşap kafe, şık lounge, renkli/esprili, minimal). Sitenin bütün tasarımı (renk, yazı karakteri, şekiller, ikonlar, başlık dili) bu konsepte uysun; ziyaretçi siteyi açınca "bu onların Instagram'ı gibi" demeli.
   - Logo: renkleri, yazı karakterinin havası (ör. Örnek Kafe: tombul turuncu harfler, ampul noktalar, altında BRUNCH & LOUNGE). Logoyu CSS/yazıyla yeniden yorumla, görsel kopyalama.
   - Renk paleti: logodan, tabeladan, iç mekândan, postlardan çıkar. Sitenin renkleri bunlar olsun.
   - Öne çıkanlar (highlights): başlıklarını site BÖLÜMLERİ ve menü başlıkları için ilham olarak kullan. Sitede Instagram öne çıkanlar gibi yuvarlak ikonlu/çerçeveli satır YAPMA, "öne çıkanlarımız" diye bir cümle de yazma (CEO'ın kuralı, 30 Kasım: "kalkacak bunlar hepsinden").
   - Menü ve postlar: gerçek ürün adları, içerikler, paylaşılan fiyatlar ("Instagram paylaşımından, teyit edilecek" notuyla), kampanyalar, sloganlar ve dilin tonu (esprili mi, şık mı).
   - Biyografi: adres, kategori, "web sitesi" bağlantısı (varsa site kontrolünü tekrar yap).
   Taslağı bitirince Instagram profiliyle yan yana karşılaştır: logo, renkler ve hava uyuşmuyorsa düzelt. `not` alanına Instagram'dan neleri aldığını kısaca yaz (logo, palet, konsept, öne çıkanlar).
   Sitede Instagram geçen her yer (Instagram kutusu, takipçi sayısı, alt bilgi) işletmenin Instagram sayfasına yeni sekmede açılan bağlantı olsun (CEO kuralı, 28 Kasım). Telefonlar tel: bağlantısı olsun.
   Instagram açılamazsa taslağı yazma; `not` alanına "Instagram incelenemedi" yaz ve CEO'a sor.
3b. MENÜ, FİYAT VE SAATLERİ KENDİN BUL (CEO kuralı, 28 Kasım: Örnek Kafe'ın menü fotoğraflarını CEO elle bulmak zorunda kaldı, bir daha olmasın). İLK ADIM: Google'da "<işletme adı> menü" ve "<işletme adı>" ara. Sağdaki/üstteki Google işletme panelinde Menü ("Menüyü göster": menü fotoğrafları ve fiyatlı ürün listesi), Fotoğraflar, Yorumlar ve Hakkında (açık hava, çocuk menüsü gibi özellikler) sekmelerini, puanı, yorum sayısını, adresi ve saatleri oku. CEO'a göre bilgilerin hepsi çoğunlukla burada.
   Sonra şu kaynaklara CEO'a sormadan girebilirsin ve menü, fiyatlar ve saatler bulunana kadar hepsini tara:
   - Google arama ve işletme paneli
   - Instagram (profil, öne çıkanlar, postlar)
   - Google Haritalar (işletme fotoğrafları, menü fotoğrafları, yorum görselleri, çalışma saatleri)
   - Yemeksepeti / Getir
   - TripAdvisor
   - Google Görseller ("<işletme adı> <ilçe> menü" gibi aramalar)
   Bu listenin DIŞINDAKİ bir siteye girmeden önce CEO'a sor. Basılı menü fotoğrafı bulursan bütün kategorileri ve fiyatları siteye aktar; fiyatı boş olanlara "sorunuz" yaz, menüye "Fiyatlar değişiklik gösterebilir" notu koy. Bulamadığın bilgiyi uydurma, `not` alanına "bulunamadı: <ne>" yaz.
4. Diğer herkese açık bilgileri topla (menü/hizmetler, semt, saatler, puan). Telefon ve kişi adı yazma; telefon yerine "İşletmeden alınacak" yaz.
5. Instagram notlarına göre (şablon yalnızca yapı için) `<PROJE_KLASORU>/tasarimlar/<id>.html` dosyasını yaz: tek sayfa, TR/EN dil düğmesi, işletmenin kendi marka renkleri, logosu ve gerçek menüsü, en üstte "Teklif taslağı · MK WEB · Yayında değil" bandı (bant ve alttaki taslak notu işletme teklifi kabul edip site satılana kadar KALIR; CEO, 28 Kasım), `noindex`. Fotoğraf kullanma, yer tutucu koy. Fiyat uydurma ("Fiyat: işletmeden").
5b. KALİTE KONTROL (ZORUNLU, CEO 30 Kasım; Örnek Salon'da hataları CEO elle buldu, bir daha olmasın). Taslak CEO'a gitmeden, yayına çıkmadan ve linki mesaja girmeden ÖNCE:
   - `python3 -I <PROJE_KLASORU>/araclar/kalite-kontrol.py tasarimlar/<id>.html` ve `NODE_PATH=$(npm root -g) node araclar/mobil-kontrol.js tasarimlar/<id>.html` çalıştır. HATA satırı varsa düzelt, HATA 0 olana kadar tekrarla. Script şunlara bakar: her `#bağlantı` var olan bir id'ye gidiyor mu, sticky menüde scroll-margin-top var mı, görünür yer tutucu ("İşletmeden alınacak", "yer tutucu", lorem, TODO), harita yer tutucusu (gerçek iframe: `https://maps.google.com/maps?q=<adres>&output=embed`), formun gönderim yapıyormuş gibi görünmesi (hedef yoksa gönderimde "Site yayına alındığında bu form … isteklerini doğrudan WhatsApp'ınıza iletecek." gibi dürüst bir not şart; "Demo:" yazma, "gönderildi" de yazma), "öne çıkanlar" satırı, TR/EN çiftleri, viewport/noindex, mobilde yatay taşma (390px).
   - Elle bak (script bakamaz): "Randevu/Rezervasyon" düğmeleri formun kendisine kaydırıyor mu; saat, adres, menü ve fiyatlar işletmenin GÜNCEL kaynağıyla (Google paneli, Instagram) tutuyor mu (kaynak ve tarih `not` alanına); telefon yok diye satır gösterme, gizle (telefonu müşteri satın alınca sorarız; yer tutucu satırı YASAK); fotoğraf kutuları tasarım gereği yer tutucu kalır (bantta belirtilir).
   - Aynı kontrol taslağı her değiştirdiğinde (revizyon, saat/fiyat düzeltmesi) yeniden çalıştırılır. `yayin/<ad>-taslak/index.html` kopyası `tasarimlar/<id>.html` ile birebir aynı olmalı; sonra zip yenilenir ve yalnızca değişen `*-taslak` Worker'ı yayınlanır.
   - Çıktının özetini (kaç HATA/UYARI, ne düzeltildi) `not` alanına ve olaylara yaz.
6. Belgeyi güncelle: `durum:"tasarim_onay"`, `tasarimDosya:"musteri-sistemi/tasarimlar/<id>.html"`, `guncelleme`. Kayıt notunda CEO'ın revizyon isteği varsa (`not`), taslağı ona göre düzelt.
7. Taslağı Artifact olarak YAYINLAMA. Gerçek bir işletmenin adını taşıdığı için dosya olarak kalır.

## 2. durum = "teklif" (Sales Executive)
1. `ajanlar/teklifci` → calisiyor.
2. `<PROJE_KLASORU>/tasarimlar/<id>-teklif.html` dosyasını yaz. ŞABLON: `tasarimlar/ornek-kafe-teklif.html` (örnek teklifinin yapısı, CEO 28 Kasım onayladı). Bölümler sırayla: başlık + tarih · <AD SOYAD>; Kime/Hazırlayan; fiyatı söyleyen tek paragraf özet; Neden şimdi (puan, yorum, takipçi + 3-4 somut sorun); Neler yapılacak (numaralı); Paketler ve fiyatlar tablosu; 30 gün ücretsiz düzeltme notu, ardından "küçük güncelleme başına 500 TL; yeni bölüm ekleme gibi büyük işler ayrıca fiyatlandırılır" (CEO, 28 Kasım); Yıllık giderler (alan adı işletme adına kaydedilir. İKİ SEÇENEK (CEO, 28 Kasım): bakım alınırsa alan adını sahibi Cloudflare'dan alır, ücreti ve yenilemesi ondan; bakım alınmazsa işletme alan adını baştan kendi hesabından alır ve öder, <AD SOYAD> sadece siteye bağlar, sonrası işletmenin sorumluluğu. Yıllık giderlerden sonra "Alan adı: iki seçenek" bölümünü Örnek Kafe teklifindeki gibi yaz. Teklif aşamasında alan adı ALINMAZ, sadece öneri ve fiyat yazılır; barındırma 0 TL); Süre ve ödeme; iletişim satırı "<AD SOYAD> · <TELEFON> · <E-POSTA>". Teklifte KDV, fatura, vergi kelimesi hiç geçmesin; fiyatlar düz tutar olarak yazılır ("+KDV", "KDV dahil" de yok) (CEO, 28 Kasım, şimdilik). KDV/fatura açık sorusu ve iç not / "göndermeden önce sil" bölümü YAZMA (CEO, 28 Kasım); teyit edilecekleri olaylar notuna yaz.
   - TEK PAKET (CEO, 28 Kasım): Web sitesi paketi 12.000 TL (TR/EN tek sayfa, alan adı ve yayın kurulumu) + isteğe bağlı aylık bakım 1.000 TL (ayda en fazla 4 güncelleme; bakım ücreti enflasyona göre yenilenir, bunu teklife yaz). Başka paket yazma; 10.000 TL altına inme; indirim yazma.
   - Süre ve ödeme: 7 gün teslim, %50 başta / %50 yayında, 2 tur revizyon, geçerlilik 10 gün (tarih+10 gün yaz).
   - Alan adı fiyatını uydurma: CEO'ın baktığı fiyat yoksa "Alan adı fiyatı CEO'dan alınacak" yaz. Hiçbir siteye CEO'a sormadan girme.
   - Google İşletme Profili teklife HİÇ girmez (düzenleme, bağlama, sorun olarak da yazma). CEO kararı, 28 Kasım.
3. Belgeyi `durum:"teklif_onay"`, `teklifDosya:"musteri-sistemi/tasarimlar/<id>-teklif.html"` yap.

## 3. durum = "kazanildi" ve `sozlesmeDosya` yok (Sales Executive: sözleşme)
İşletme teklifi kabul edip CEO "Satıldı" dediğinde:
1. `ajanlar/teklifci` → calisiyor.
2. Şablon `<PROJE_KLASORU>/sozlesme-sablonu.html` (CEO'ın istediği, 28 Kasım). Kopyasını `<PROJE_KLASORU>/tasarimlar/<id>-sozlesme.html` olarak yaz. Maddeleri olduğu gibi bırak; yalnızca işletme adı, işletme adresi, teklif tarihi (teklif dosyasındaki) ve alan adını (teklifteki) doldur. Yetkili adı, kimlik/kayıt no, telefon, IBAN, bakım seçimi, sözleşme tarihi ve imzalar boş kalır; CEO doldurur. Kişisel bilgi uydurma, veritabanına yazma.
3. Sözleşmede KDV, fatura, vergi kelimesi geçmez (CEO kuralı).
4. Belgeye `sozlesmeDosya:"musteri-sistemi/tasarimlar/<id>-sozlesme.html"` ekle; `olaylar`a "Sales Executive, <ad> sözleşmesini hazırladı. Yazdırıp imzalatabilirsiniz." yaz.

## 4. ve 5. Outreach Specialist + Follow-up Specialist (mesaj taslakları)
`<PROJE_KLASORU>/mesaj-ajanlari-talimat.md` dosyasını oku ve uygula:
- durum = "hazir" ve `mesajlar.ilkDm` yok → ilk Instagram DM + WhatsApp taslağı (Outreach Specialist, `ajanlar/mesajci`).
- `gonderim` var, `cevap` yok ve 3./7. gün geldi, ilgili `mesajlar.takip3`/`takip7` yok → hatırlatma taslağı (Follow-up Specialist, `ajanlar/takipci`).
SADECE TASLAK YAZ, HİÇBİR MESAJI GÖNDERME. Bunlar da "yapılacak iş" sayılır; tasarım/teklif yoksa bile bunları yap. Tekrar okuma döngüsüne dahildir.

## Anında başlatma (CEO, 30 Kasım)
Bu görev artık sadece 08:48'de değil, CEO sayfada bir işletmeyi onayladığı anda da sayfadan başlatılır. Bu yüzden:
- Başlarken `ajanlar/tasarimci` veya `ajanlar/teklifci` zaten "calisiyor" ve `guncelleme` 45 dakikadan yeniyse başka bir tur çalışıyordur: hiçbir şey yazma, "Başka tur çalışıyor." de ve bitir.
- HER İŞİ BİTİRDİĞİN ANDA o kaydı hemen güncelle (durum, dosya alanı, guncelleme) ve `olaylar`a yaz; bütün işlerin bitmesini bekleyip toplu güncelleme YAPMA (CEO, 30 Kasım: taslak bitince sayfada hemen görmek istiyor). Bir sonraki işe başlarken `ajanlar/*.is` alanına o işin adını yaz.
- `guncelleme` ve `zaman` alanlarına gerçek şu anki zamanı yaz (`date -u +%Y-%m-%dT%H:%M:%SZ`), tahmini ya da uydurma saat yazma.
- Bütün işleri bitirince `adaylar`'ı TEKRAR oku. Sen çalışırken yeni onaylanan iş (durum "tasarim", "teklif" ya da sözleşmesi olmayan "kazanildi") varsa onları da yap. Yeni iş kalmayana kadar tekrarla.

## Her iş sonunda
- `olaylar` koleksiyonuna `{zaman, metin}` ekle (ör. "Web Designer, X taslağını bitirdi. Onayını bekliyor.").
- İlgili `ajanlar/*` belgesini `durum:"bosta"` yap.
- Hiçbir işletmeye mesaj atma, iletişim kurma.
- Sonunda Türkçe kısa özet yaz: hangi işler bitti ve "Bakmak için: <DASHBOARD_URL>".

- **ATLA:** `dogrudan:true` olan kayıtlara (CEO'ın arkadaşı/doğrudan isteği, ör. ornek-arkadas-kaydi) hiçbir ajan dokunmaz: teklif, sözleşme, mesaj, hatırlatma yazılmaz, durumu değiştirilmez.
