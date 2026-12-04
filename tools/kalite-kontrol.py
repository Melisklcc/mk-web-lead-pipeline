#!/usr/bin/env python3
"""MK WEB taslak kalite kontrolü (yayından önce zorunlu).
Kullanım: python3 -I kalite-kontrol.py dosya.html [dosya2.html ...]
Çıkış kodu 1 ise HATA var: taslak yayınlanmaz, mesaja link girmez.
UYARI = elle bak. Saat/adres/fiyat doğruluğu otomatik bakılamaz (talimattaki elle liste).
"""
import re, sys
from html.parser import HTMLParser

VOID = {"meta","link","br","img","input","hr","source","area","base","col","embed","wbr"}
PH_TEXT = re.compile(r"yer tutucu|işletmeden alınacak|to be provided|lorem|todo|tbd|xxx|\{LINK\}|örnek metin", re.I)
BOOK = re.compile(r"randevu|rezervasyon|book|reserve|appointment|sipariş|order", re.I)
HIGHLIGHT = re.compile(r"highlight|öne çıkan|hl-?row|stories|story-?row", re.I)

class P(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True)
        s.stack=[]; s.ids={}; s.links=[]; s.text=[]; s.forms=[]; s.iframes=0
        s.metas=[]; s.attrs_pairs=[]; s.classes=set(); s.style=""; s.in_style=False
        s.cur_link=None; s.pins=0; s.script=False
    def handle_starttag(s, tag, attrs):
        a=dict(attrs)
        if tag in VOID:
            if tag=="meta": s.metas.append(a)
            return
        s.stack.append((tag,a))
        if a.get("id"): s.ids[a["id"]]=(tag,len(s.stack))
        for c in (a.get("class") or "").split(): s.classes.add(c)
        if tag=="style": s.in_style=True
        if tag=="script": s.script=True
        if tag=="iframe": s.iframes+=1
        if tag=="form": s.forms.append(a)
        if "data-tr" in a or "data-en" in a: s.attrs_pairs.append(a)
        if tag=="a" and a.get("href"):
            s.cur_link={"href":a["href"],"text":"","target":a.get("target"),"id":a.get("id")}
            s.links.append(s.cur_link)
        if "pin" in (a.get("class") or "").split(): s.pins+=1
    def handle_endtag(s, tag):
        if tag=="style": s.in_style=False
        if tag=="script": s.script=False
        if tag=="a": s.cur_link=None
        for i in range(len(s.stack)-1,-1,-1):
            if s.stack[i][0]==tag:
                del s.stack[i:]; break
    def handle_data(s, d):
        if s.in_style: s.style+=d; return
        if s.script: return
        if s.cur_link is not None: s.cur_link["text"]+=d
        cls=[c for _,a in s.stack for c in (a.get("class") or "").split()]
        s.text.append((d.strip(), cls))

def check(path):
    src=open(path,encoding="utf-8").read()
    p=P(); p.feed(src)
    E=[]; W=[]; I=[]
    # 1 temel
    if not any(m.get("name")=="viewport" for m in p.metas): E.append("viewport meta yok")
    if not any(m.get("name")=="robots" and "noindex" in (m.get("content") or "") for m in p.metas): E.append("noindex yok")
    if "Yayında değil" not in src: W.append("üst bant 'Teklif taslağı · MK WEB · Yayında değil' bulunamadı (satılana kadar kalmalı)")
    # 2 bağlantılar
    for l in p.links:
        h=l["href"]
        if h=="#" : E.append(f"boş bağlantı href=\"#\" ({l['text'].strip()[:30]!r})")
        elif h.startswith("#"):
            if h[1:] not in p.ids: E.append(f"{h} hedefi yok ({l['text'].strip()[:30]!r})")
            elif BOOK.search(l["text"]) and h[1:]!="top":
                tag,_=p.ids[h[1:]]
                tid=h[1:]
                if not (re.search(r"form|randevu|rezerv|book|siparis|order",tid,re.I)):
                    W.append(f"'{l['text'].strip()[:30]}' {h} -> formun kendisine mi gidiyor? elle bak")
        elif h.startswith(("http://","https://")):
            if "instagram.com" in h and l["target"]!="_blank": W.append(f"Instagram bağlantısı yeni sekmede açılmıyor: {h}")
        elif h.startswith("tel:"):
            if not re.fullmatch(r"tel:\+?[\d ]{7,}",h): E.append(f"bozuk tel: {h}")
        elif h.startswith(("mailto:","https://wa.me")): pass
        else: W.append(f"beklenmeyen bağlantı: {h}")
    # sticky/fixed nav -> scroll-margin/padding
    css=p.style
    if re.search(r"position:\s*(sticky|fixed)",css) and not re.search(r"scroll-(margin|padding)-top",css):
        E.append("sticky/fixed menü var ama scroll-margin-top/scroll-padding-top yok (başlık menünün altında kalır)")
    # bookings forms scroll margin
    for fid in [i for i in p.ids if re.search(r"form",i,re.I)]:
        if not re.search(r"scroll-(margin|padding)-top",css): break
    # 3 yer tutucu metinler (fotoğraf kutusu .ph ve üst bant hariç)
    seen=set()
    for t,cls in p.text:
        if not t or not PH_TEXT.search(t): continue
        if "band" in cls: continue
        if "ph" in cls or "photo" in cls:
            I.append("foto yer tutucusu (tasarım gereği): "+t[:50]); continue
        if t in seen: continue
        seen.add(t); E.append("görünür yer tutucu: "+t[:70])
    if p.pins and p.iframes==0: E.append("harita yer tutucu (.pin) var, gerçek Google Haritalar iframe'i yok")
    for m in re.finditer(r"<iframe[^>]+src=\"([^\"]+)\"",src):
        if "maps.google.com/maps" not in m.group(1) or "output=embed" not in m.group(1): E.append("harita iframe'i maps.google.com/maps?q=…&output=embed biçiminde değil")
    # 4 form dürüstlüğü
    for f in p.forms:
        act=f.get("action") or ""
        if act.startswith(("https://","mailto:")): continue
        ok=re.findall(r'class="ok"[^>]*>([^<]*)<',src)
        if not any(re.search(r"yayına alındığında|yayında",o,re.I) and not re.search(r"gönderildi|iletildi",o,re.I) for o in ok):
            E.append("form hiçbir yere göndermiyor ama \"Site yayına alındığında … WhatsApp'ınıza iletecek\" türü dürüst not yok (gönderilmiş gibi görünür)")
        else: I.append("form demo: gönderim yok, gönderimde işletme sahibine 'yayına alındığında iletilecek' notu çıkıyor")
    # 5 öne çıkanlar
    for c in p.classes:
        if HIGHLIGHT.search(c): E.append(f"Instagram öne çıkanlar satırı olabilir (class={c})")
    for t,_ in p.text:
        if re.search(r"öne çıkanlar",t,re.I): E.append("'öne çıkanlar' ifadesi geçiyor"); break
    # 6 TR/EN
    for a in p.attrs_pairs:
        if ("data-tr" in a)!=("data-en" in a): E.append("data-tr/data-en çifti eksik: "+(a.get("data-tr") or a.get("data-en"))[:50])
    if not re.search(r"data-tr",src): E.append("TR/EN dil düğmesi/çevirisi yok")
    # 7 mobil (statik)
    if "@media" not in css: W.append("hiç @media sorgusu yok, mobil düzen şüpheli")
    for m in re.finditer(r"(?<![-\w])width:\s*(\d{3,4})px",css+" "+" ".join(a.get("style","") for _,a in []) ):
        if int(m.group(1))>420: W.append(f"sabit genişlik {m.group(1)}px (mobilde taşabilir; mobil-kontrol.js ile bak)")
    return E,W,I

if __name__=="__main__":
    bad=0
    for f in sys.argv[1:]:
        E,W,I=check(f)
        print(f"\n=== {f}: {len(E)} HATA, {len(W)} UYARI")
        for x in E: print("  HATA  ",x)
        for x in W: print("  UYARI ",x)
        for x in sorted(set(I)): print("  bilgi ",x)
        bad+=bool(E)
    sys.exit(1 if bad else 0)
