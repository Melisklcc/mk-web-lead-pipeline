# Mimari

```
            ┌─────────────────────────────────────────────┐
            │  Ofis paneli (dashboard/ofis.html)          │
            │  Kanban + 3D ofis · onay düğmeleri · ETA    │
            └───────────────┬─────────────────────────────┘
                            │ okur/yazar            ▲ tetikler
                            ▼                       │
                  ┌──────────────────┐     ┌───────────────┐
                  │ Paylaşılan veri  │     │ Zamanlanmış   │
                  │ (adaylar, ajanlar│◄────┤ görev /       │
                  │  olaylar)        │     │ anlık tetik   │
                  └───▲──▲──▲──▲──▲──┘     └───────────────┘
                      │  │  │  │  │
   Lead Generation ───┘  │  │  │  └─── Follow-up (3. / 7. gün)
   Web Designer ─────────┘  │  └────── Outreach (ilk mesaj taslağı)
   Sales Executive ─────────┘
                      │
                      ▼
        tools/kalite-kontrol.py + mobil-kontrol.js  (yayın kapısı)
                      │ 0 HATA ise
                      ▼
          Edge'de statik yayın (Cloudflare Workers, *-taslak)
```

## Ajanlar
| Ajan | Girdi (durum) | Çıktı |
|---|---|---|
| Lead Generation | – | `aday` kayıtları (sitesi olmadığı doğrulanmış) |
| Web Designer | `tasarim` | tek sayfa TR/EN taslak site → `tasarim_onay` |
| Sales Executive | `teklif`, `kazanildi` | teklif ve sözleşme dosyası |
| Outreach | `hazir` | ilk mesaj taslakları (DM + WhatsApp) |
| Follow-up | mesaj gönderildi, cevap yok | 3. ve 7. gün hatırlatma taslağı |

Talimatlar `agents/` klasöründedir; her ajan bir Markdown "sistem talimatı"dır.

## Tasarım kararları
- **İnsan onayı her kapıda.** Ajanlar hiçbir işletmeye mesaj göndermez; sadece taslak yazar, gönderimi insan yapar.
- **Kalite kapısı.** `kalite-kontrol.py` kırık bağlantı, yer tutucu metin, sahte form başarısı, eksik TR/EN çifti, `noindex` ve sticky menü kaymasını yakalar; `mobil-kontrol.js` 390 px'te yatay taşmayı ölçer (Playwright).
- **Kişisel veri en aza.** Telefon, sahip adı vb. kaydedilmez (KVKK); sadece herkese açık işletme bilgisi.
- **Her ajanın tek sorumluluğu ve durum makinesi** (`aday → tasarim → tasarim_onay → teklif → teklif_onay → hazir → kazanildi` (ya da `reddedildi`)).

## Çalıştırma notu
`dashboard/ofis.html` özgün kurulumda Claude Artifact olarak çalışır ve veriyi Artifact veritabanından okur; bu depoda tek başına açıldığında "Veri açılamadı" der. Depo, mimariyi ve ajan tasarımını göstermek içindir; kendi altyapınıza uyarlamanız gerekir. Tetikleyici kimliği `YOUR_TRIGGER_ID` olarak boşaltılmıştır.
