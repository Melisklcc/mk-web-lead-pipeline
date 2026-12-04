# MK WEB · Müşteri Bulma Ajan Hattı

**TR:** Yerel işletmeler için web sitesi satış sürecini (müşteri bulma → taslak site → teklif → mesaj taslağı → takip) yapay zekâ ajanlarıyla yarı otomatik yürüten bir proje. Tüm gerçek müşteri verisi çıkarılmış, örnek verilerle paylaşılmıştır.
**EN:** A semi-automated sales pipeline for a freelance web-design business, run by cooperating AI agents (lead finding → draft site → proposal → outreach draft → follow-up) with a human approving every step. All real client data has been removed.

**Tanıtım sayfası / Project page:** https://mkweb-portfolyo.meliskilic2828.workers.dev

![Örnek taslak site](docs/ornek-taslak.png)

## Ne yapar? / What it does
1. **Lead Generation** – İki ilde, kendi web sitesi olmayan işletmeleri bulur; sitesiz olduğunu birden fazla kaynakla doğrular.
2. **Web Designer** – İşletmenin Instagram görünümünden renk ve konsepti çıkarıp tek sayfalık, TR/EN taslak site üretir.
3. **Kalite kapısı** – `tools/kalite-kontrol.py` ve `tools/mobil-kontrol.js` taslağı otomatik denetler; HATA varsa yayın yok.
4. **Sales Executive** – Teklif ve sözleşme dosyalarını şablondan hazırlar.
5. **Outreach / Follow-up** – İlk mesajı ve 3. / 7. gün hatırlatmalarını **taslak** olarak yazar. Mesajı her zaman insan gönderir.
6. **Ofis paneli** – `dashboard/ofis.html`: aday hattını kanban ve 3D ofis görünümüyle gösterir; onay ve tetikleme buradan yapılır.

Ayrıntı: [docs/architecture.md](docs/architecture.md)

## Klasörler
| Yol | İçerik |
|---|---|
| `agents/` | Her ajanın Markdown sistem talimatı (kurallar, durum makinesi, yazım ilkeleri) |
| `tools/` | Taslak kalite kontrolü (Python, yalnızca standart kütüphane) ve mobil taşma testi (Node + Playwright) |
| `dashboard/` | Ofis paneli (tek dosya HTML + Three.js) |
| `examples/` | Kurgusal "Örnek Kafe" taslak sitesi, kalite kontrolünden geçer |

## Denemek
```bash
python3 -I tools/kalite-kontrol.py examples/ornek-kafe-taslak.html
npm i playwright && node tools/mobil-kontrol.js examples/ornek-kafe-taslak.html
```

## Tasarım ilkeleri
- Ajanlar mesaj **göndermez**, yalnızca taslak yazar; insan onayı her aşamada zorunlu.
- Kişisel veri (telefon, sahip adı) kaydedilmez; yalnızca herkese açık işletme bilgisi.
- Uydurma bilgi yok: bulunamayan alan `null` bırakılır ve nedeni yazılır.
- Yayın öncesi otomatik kalite kapısı (kırık bağlantı, yer tutucu, sahte form başarısı, TR/EN eşleşmesi, mobil taşma).

## Notlar / Notes
- `dashboard/ofis.html` özgün kurulumda Claude Artifact olarak, paylaşılan bir veritabanıyla çalışır; tek başına açıldığında veri göstermez. Bu depo mimariyi ve ajan tasarımını göstermek içindir.
- The agents are plain-Markdown system prompts; any LLM agent runtime with tool access to a shared datastore can run them.
- Fiyat ve iş kuralları (`agents/`) örnek niteliğindedir.

## Nasıl yapıldı? / How it was built
Kod ve ajan talimatları Claude (Anthropic) ile birlikte geliştirildi. Proje sahibi süreci tasarladı, iş kurallarını belirledi, çıktıları inceleyip onayladı. / Code and agent prompts were produced with Claude; the owner designed the workflow, set the business rules and reviewed every output.

## Lisans / License
MIT © Melis Kılıç
