# MK WEB · Yapay Zekâ Ajanlarıyla Web Sitesi Satış Süreci

🇬🇧 [English version](README.en.md)

Yerel işletmeler için web sitesi satış sürecini uçtan uca, yapay zekâ ajanlarıyla yarı otomatik yürüten bir proje: müşteri bulma, taslak site, teklif, mesaj taslağı ve takip. Her adımda insan onayı vardır. Gerçek müşteri verisi çıkarılmış, depo örnek verilerle paylaşılmıştır.

**Tanıtım sayfası:** https://mkweb-portfolyo.meliskilic2828.workers.dev

![Örnek taslak site](docs/badem-evi.png)

## Ne yapar?
1. **Lead Generation:** İki ilde kendi web sitesi olmayan işletmeleri bulur ve sitesiz olduğunu birden fazla kaynakla doğrular.
2. **Web Designer:** İşletmenin Instagram görünümünden renk ve konsepti çıkarıp tek sayfalık, TR/EN taslak site hazırlar.
3. **Kalite kapısı:** `tools/kalite-kontrol.py` ve `tools/mobil-kontrol.js` taslağı otomatik denetler. Hata varsa taslak yayınlanmaz.
4. **Sales Executive:** Teklif ve sözleşme dosyalarını şablondan hazırlar.
5. **Outreach ve Follow-up:** İlk mesajı ve 3. ile 7. gün hatırlatmalarını yalnızca taslak olarak yazar. Mesajı her zaman insan gönderir.
6. **Ofis paneli:** `dashboard/ofis.html` aday hattını kanban ve 3D ofis görünümüyle gösterir. Onay ve tetikleme buradan yapılır.

Ayrıntı: [docs/architecture.md](docs/architecture.md)

## Klasörler
| Yol | İçerik |
|---|---|
| `agents/` | Her ajanın Markdown sistem talimatı (kurallar, durum makinesi, yazım ilkeleri) |
| `tools/` | Taslak kalite kontrolü (Python, yalnızca standart kütüphane) ve mobil taşma testi (Node ve Playwright) |
| `dashboard/` | Ofis paneli (tek dosya HTML ve Three.js) |
| `examples/` | Kurgusal "Badem Evi" taslak sitesi, kalite kontrolünden geçer |

## Denemek
```bash
python3 -I tools/kalite-kontrol.py examples/ornek-kafe-taslak.html
npm i playwright && node tools/mobil-kontrol.js examples/ornek-kafe-taslak.html
```

## Tasarım ilkeleri
- Ajanlar mesaj göndermez, yalnızca taslak yazar. Her aşamada insan onayı zorunludur.
- Kişisel veri (telefon, sahip adı) kaydedilmez, yalnızca herkese açık işletme bilgisi kullanılır.
- Bilgi uydurulmaz: bulunamayan alan boş bırakılır ve nedeni yazılır.
- Yayın öncesi otomatik kalite kapısı vardır: kırık bağlantı, yer tutucu metin, sahte form başarısı, TR/EN eşleşmesi ve mobil taşma kontrol edilir.

## Notlar
- `dashboard/ofis.html` özgün kurulumda Claude Artifact olarak, paylaşılan bir veritabanıyla çalışır. Tek başına açıldığında veri göstermez. Depo, mimariyi ve ajan tasarımını göstermek içindir.
- Ajan talimatları düz Markdown'dır. Ortak bir veri deposuna erişebilen herhangi bir yapay zekâ ajan ortamında çalıştırılabilir.
- `agents/` içindeki fiyat ve iş kuralları örnek niteliğindedir.

## Nasıl geliştirildi?
Kod ve ajan talimatları Claude (Anthropic) ile birlikte geliştirildi. Proje sahibi süreci tasarladı, iş kurallarını belirledi, çıktıları inceleyip onayladı.

## Lisans
MIT © Melis Kılıç
