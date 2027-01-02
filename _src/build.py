#!/usr/bin/env python3
"""Erzeugt /index.html (DE), /tr/index.html, /en/index.html aus template.html + content.py.
Aufruf: python3 _src/build.py"""
import json, os, re, sys
import seo
import assist_extra
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import content as C
import pages as PG
import i18n
import messaging
import kb
import facts
import iftar
import hero
import faq as FQ
NAV_PRICE = {"de": "Preise", "tr": "Fiyatlar", "en": "Pricing", "ar": "الأسعار", "it": "Prezzi", "el": "Τιμές", "pl": "Cennik", "ro": "Prețuri", "ru": "Цены", "uk": "Ціни"}
messaging.apply(C, PG)
PG.KB = kb.KB
i18n.install(C, PG)
PG.KB = PG.KB + facts.load(PG, C)

def kb_notes():
    """Hinweise aus dem Prüfbericht vom 01.01.2027, einmal für Preisseite und Assistent:
    A01 akilly ist keine Kasse, A02 automatische Zusatzpakete, A14 Mindestbetrag vor der Modulliste, A03 Demo-Link."""
    for e in PG.KB:
        for l in C.LANGS:
            d = e[l]
            d["a"] = d["a"].replace('https://app.akilly.de/demo/"', 'https://app.akilly.de/demo/gastro/"')
            if e["id"] in ("prices", "p_mod"):
                d["a"] += f'<p class="posn">{C.T["pr_pos_note"][l]}</p>'
            if e["id"] == "p_mod":
                ps = re.findall(r"<p>.*?</p>", d["a"], flags=re.S)
                if len(ps) >= 2:
                    d["a"] = d["a"].replace(ps[-1], "", 1).replace(ps[0], ps[0] + ps[-1], 1)
            if e["id"] == "p_ki":
                d["a"] += f'<p>{C.T["pr_ki_auto"][l]}</p>'
from urllib.parse import quote

DARK = """--bg:#0B1430;--card:#111D3D;--ink:#EEF2FF;--mut:#A3AECB;--line:#22325C;--soft:#16264D;--volt-d:#7CF2C6;--blue:#8FB0FF;
 --ok-bg:rgba(124,242,198,.12);--ok-bd:rgba(124,242,198,.3);--ok-tx:#7CF2C6;--wa-bg:rgba(255,200,87,.12);--wa-bd:rgba(255,200,87,.35);--wa-tx:#FFD27A;--msg:rgba(124,242,198,.12);--shadow:0 14px 34px -16px rgba(0,0,0,.7);--ic:#22325C"""
DARK_CSS = (":root[data-theme=dark]{color-scheme:dark;" + DARK + "}\n"
            "@media(prefers-color-scheme:dark){:root:not([data-theme=light]){color-scheme:dark;" + DARK + "}}\n"
            ":root[data-theme=light]{color-scheme:light}")

def js(o):
    return json.dumps(o, ensure_ascii=False).replace("</", "<\\/")

def branch_today(d):
    """Assistent: eine Liste mit allem, was die Branche bekommt, ohne Status-Etiketten."""
    items, seen = [], set()
    for x in d.get("today", []) + d.get("adapt", []) + d.get("dev", []):
        x = re.sub(r"\s*\([^()]*\)\s*$", "", x).strip()
        if x and x.lower() not in seen:
            seen.add(x.lower()); items.append(x)
    return dict(d, today=items, adapt=[], dev=[], note="")

def img(name, w, h, alt, sizes, small=480, lazy=True):
    return (f'<img src="/img/{name}.webp" srcset="/img/{name}-{small}.webp {small}w, /img/{name}.webp {w}w" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{alt}"' + (' loading="lazy" decoding="async"' if lazy else "") + ">")

def videos(v, lang, page):
    """Videokarten. Die Videos liegen zentral auf app.akilly.de und werden dort abgespielt, hier nur die Vorschaubilder."""
    names = PG.PAGE_VIDEOS.get(page, [])
    vl = lang if lang in PG.VIDEO_LANGS else "en"
    play = '<span class="pl" aria-hidden="true"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M6 3.5v17l15-8.5z"/></svg></span>'
    out = []
    for i, name in enumerate(names):
        key, w, h, secs = PG.VIDEOS[name]
        src = f"/img/video/{name}-{vl}"
        s = secs[vl] if isinstance(secs, dict) else secs
        pic = (f'<img src="{src}-1280.webp" srcset="{src}-640.webp 640w, {src}-1280.webp 1280w" sizes="(max-width:900px) 94vw, 740px" width="1280" height="720"' if i == 0
               else f'<img src="{src}-640.webp" width="640" height="360"')
        out.append(f'<a class="vd{" lead" if i == 0 else ""}" href="{PG.VIDEO_BASE}{name}-{vl}.mp4" data-ar="{w / h:.4f}">'
                   f'<span class="vth">{pic} alt="" loading="lazy" decoding="async">{play}<span class="du" dir="ltr">{s // 60}:{s % 60:02d}</span></span>'
                   f'<span class="vtx"><b>{v[key + "_h"]}</b><small>{v[key + "_p"]}</small></span></a>')
    note = f'<p class="vnote">{v["vd_en"]}</p>' if vl != lang else ""
    down = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11M7 10l5 5 5-5M5 20h14"/></svg>'
    en = ' <span dir="ltr">· EN</span>' if vl != lang else ""
    pdfs = "".join(f'<a class="btn o" href="{PG.PDF_BASE}{f}-{vl}.pdf" hreflang="{vl}" target="_blank" rel="noopener">{down}<span>{v[k]}{en}</span></a>' for f, k in PG.PDFS)
    return {"vd_cards": f'<div class="vds">{out[0]}<div class="vside">{"".join(out[1:])}</div></div>{note}<div class="pdfs">{pdfs}</div>' if out else ""}

def extra(v, lang, home, meta, page):
    """Platzhalter für Einblick, Wer wir sind, Einführung, Sicherheit, E-Rechnung, Referenzen und Footer."""
    arrow = "←" if meta[lang][2] == "rtl" else "→"
    cards = C.KI_CARDS[lang]
    eb = [f'<figure class="eb-w">{img("cfg-3d", 1200, 629, v["ref_tm_c1"], "(max-width:760px) 86vw, 520px")}<figcaption><small>{v["cfg_h"]}</small><b>{v["ref_tm_c1"]}</b></figcaption></figure>']
    for i in PG.EINBLICK:
        name, alt, kind, h, _ = cards[i]
        eb.append(f'<figure><img src="/img/{name}-400.webp" srcset="/img/{name}-400.webp 400w, /img/{name}.webp 780w" sizes="(max-width:760px) 60vw, 260px" width="780" height="910" alt="{alt}" loading="lazy" decoding="async"><figcaption><small>{kind}</small><b>{h}</b></figcaption></figure>')
    v["eb_cards"] = "".join(eb)
    v.update(videos(v, lang, page))
    v["ab_stats"] = "".join(f'<div><b>{n}</b><span>{v[k]}</span></div>' for n, k in [("5", "ab_s1"), ("10", "ab_s2"), ("AA", "ab_s4")])
    v["ef_steps"] = "".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h, p in PG.EF_STEPS[lang])
    v["er_timeline"] = "".join(f"<li><b>{d}</b><p>{t}</p></li>" for d, t in PG.ER_TL[lang])
    v["er_check"] = "".join(f"<li>{x}</li>" for x in PG.ER_CHECK[lang])
    v["er_sources"] = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for t, u in PG.ER_SOURCES)
    v["bk_link"] = home + PG.PAGES["buchhaltung"]["slug"]
    v["ref_link"] = home + PG.PAGES["referenzen"]["slug"]
    cust = {n: (b, d, u) for n, b, d, u, _ in C.CUST[lang]}
    tb, td, tu = cust["Terrasmarkt"]
    pb, pd, pu = cust["Premlux"]
    shots = "".join(f'<figure>{img(n, w, h, c, "(max-width:760px) 86vw, 360px")}<figcaption>{c}</figcaption></figure>'
                    for n, w, h, c in [("cfg-desk", 1200, 750, v["ref_tm_c1"]), ("cfg-ki", 1200, 521, v["ref_tm_c2"]), ("cfg-angebot", 900, 816, v["ref_tm_c3"])])
    phones = "".join(f'<img src="/img/{n}.webp" srcset="/img/{n}-240.webp 240w, /img/{n}.webp 480w" sizes="(max-width:760px) 42vw, 170px" width="480" height="821" alt="{v["ref_tm_c4"]}" loading="lazy" decoding="async">' for n in ("cfg-handy1", "cfg-handy2"))
    shots += f'<figure class="ph"><div>{phones}</div><figcaption>{v["ref_tm_c4"]}</figcaption></figure>'
    v["ref_cards"] = (
        f'<article class="rc" id="terrasmarkt"><div class="rc-hd"><div class="lg"><img src="/img/logo-terrasmarkt.svg" width="153" height="115" alt="Terrasmarkt"></div>'
        f'<div><span class="eyebrow">{tb}</span><h2>Terrasmarkt</h2></div></div>'
        f'<div class="rc-bd"><div><p>{td}</p><div class="met"><div><b>68</b><span>{v["ref_tm_m1"]}</span></div><div><b>7</b><span>{v["ref_tm_m2"]}</span></div></div>'
        f'<blockquote><p>{v["ref_tm_quote"]}</p><footer>Terrasmarkt Team</footer></blockquote>'
        f'<p class="lk"><a href="{tu}" target="_blank" rel="noopener">{v["ref_visit"]} {arrow}</a><a href="https://terrasmarkt.de/planen/konfigurator/" target="_blank" rel="noopener">{v["ref_cfg_live"]} {arrow}</a></p></div>'
        f'<div class="shots">{shots}</div></div></article>'
        f'<article class="rc" id="premlux"><div class="rc-hd"><div class="lg"><img src="/img/logo-premlux.png" width="600" height="164" alt="Premlux"></div>'
        f'<div><span class="eyebrow">{pb}</span><h2>Premlux</h2></div></div>'
        f'<div class="rc-bd"><div><p>{pd}</p><blockquote><p>{v["ref_pl_quote"]}</p><footer>Premlux Team</footer></blockquote>'
        f'<p class="lk"><a href="{pu}" target="_blank" rel="noopener">{v["ref_visit"]} {arrow}</a></p></div>'
        f'<div class="shots one"><figure>{img("ref-premlux", 1200, 645, v["ref_pl_c"], "(max-width:760px) 86vw, 560px")}<figcaption>{v["ref_pl_c"]}</figcaption></figure></div></div></article>'
        f'<article class="rc small" id="restaurant"><div class="rc-hd"><div><span class="eyebrow">{v["ref_r_b"]}</span><h2>{v["ref_r_h"]}</h2></div></div>'
        f'<div class="rc-bd"><div><p>{v["ref_r_p"]}</p><p class="lk"><a href="https://app.akilly.de/demo/gastro/">{v["ref_demo"]} {arrow}</a></p></div></div></article>')
    v["ref_teaser"] = (
        f'<div class="rt"><div class="logos"><a href="{v["ref_link"]}#terrasmarkt"><img src="/img/logo-terrasmarkt.svg" width="153" height="115" alt="Terrasmarkt" loading="lazy"></a>'
        f'<a href="{v["ref_link"]}#premlux"><img src="/img/logo-premlux.png" width="600" height="164" alt="Premlux" loading="lazy"></a></div>'
        f'<blockquote><p>{v["ref_tm_quote"]}</p><footer>Terrasmarkt Team</footer></blockquote></div>'
        f'<p class="more"><a href="{v["ref_link"]}">{v["ref_more"]} {arrow}</a></p>')
    sol = [("gastro", v["nav_gastro"]), ("handel", v["nav_handel"]), ("buchhaltung", v["nav_bk2"]), ("erechnung", v["ft_erech"])]
    comp = [("home", v["ft_about"], "#ueberuns"), ("referenzen", v["nav_refs"], "")]
    col = lambda h, links: f'<div><h2>{h}</h2><ul>' + "".join(f"<li>{x}</li>" for x in links) + "</ul></div>"
    v["footer_cols"] = (
        col(v["ft_solutions"], [f'<a href="{home}{PG.PAGES[k]["slug"]}">{t}</a>' for k, t in sol])
        + col(v["ft_company"], [f'<a href="{home}{PG.PAGES[k]["slug"]}{a}">{t}</a>' for k, t, a in comp])
        + col(v["ft_contact"], ['<a href="mailto:info@akilly.de">info@akilly.de</a>', '<a href="tel:+4920644571335">02064 4571335</a>', "Dieselstraße 25<br>46539 Dinslaken"])
        + col(v["ft_legal"], ['<a href="/impressum.html">Impressum</a>', f'<a href="/datenschutz.html">{v["footer_privacy"]}</a>', '<a href="/agb.html">AGB</a>', '<a href="/avv.html">AVV</a>']
              + ([f'<small>{v["ft_legal_note"]}</small>'] if lang != "de" else [])))
    y, m, d = PG.UPDATED.split("-")
    v["updated"] = f'<time datetime="{PG.UPDATED}">{d}.{m}.{y}</time>'

def price_html(lang, v, nav, home):
    """Preisseite: ein Abschnitt je Bereich aus PG.PRICE_AREAS. Zahlen kommen aus den geprüften Texten des Assistenten (kb.py)."""
    kbd = {e["id"]: e[lang] for e in PG.KB}
    names = dict(nav)
    arrow = "←" if i18n.LANG_META[lang][2] == "rtl" else "→"
    out = '<nav class="hnav pjump" aria-label="' + v["price_word"] + '"><ul>' + "".join(f'<li><a href="#preise-{a["id"]}">{names[a["page"]]}</a></li>' for a in PG.PRICE_AREAS) + "</ul></nav>"
    for a in PG.PRICE_AREAS:
        more = f'<a href="{home}{PG.PAGES[a["page"]]["slug"]}">{names[a["page"]]}: {v["zg_more"]} {arrow}</a>'
        out += f'<section class="pa" id="preise-{a["id"]}" aria-labelledby="pa-{a["id"]}"><h2 id="pa-{a["id"]}">{names[a["page"]]}</h2>'
        if a["kind"] == "list":
            body = kbd[a["kb"][0]]["a"]
            cards = []
            for li in re.findall(r"<li>(.*?)</li>", body, flags=re.S):
                m = re.match(r"\s*<b>(.*?)</b>[,.:،\u200f]*\s*(.*)", li, flags=re.S)
                name, _, price = m.group(1).partition(":")
                rest = m.group(2).strip()
                cards.append(f'<article class="pk"><h3>{name.strip()}</h3><p class="pp">{price.strip()}</p><p>{rest[:1].upper() + rest[1:]}</p></article>')
            ps = re.findall(r"<p>(.*?)</p>", body, flags=re.S)
            out += f'<div class="pks">{"".join(cards)}</div><p class="pk-note posn">{C.T["pr_pos_note"][lang]}</p><p class="pk-note">{ps[-1]}</p>'
            for k in a["kb"][1:]:
                out += f'<div class="pb"><h3>{kbd[k]["l"]}</h3>{kbd[k]["a"]}</div>'
            out += f'<p class="ctas"><a class="btn p" href="#kontakt" data-branch="{a["branch"]}">{v["cta_demo"]}</a><a class="btn o" href="https://app.akilly.de/demo/gastro/">Demo</a>{more}</p>'
        else:
            out += f'<p class="pq">{v[a["text"]]}</p><p class="ctas"><a class="btn p" href="#kontakt" data-branch="{a["branch"]}">{v["pr_quote_btn"]}</a>{more}</p>'
        out += "</section>"
    return out

def build(lang, page="home"):
    pg = PG.PAGES[page]
    meta = i18n.LANG_META
    v = {k: d[lang] for k, d in C.T.items()}
    v.update({k: d[lang] for k, d in PG.X.items()})
    v.update(PG.P[page][lang])
    v.update(iftar.values(lang))
    hero.apply(v, lang, page)
    seo.apply(v, lang, page)
    v["page_path"] = C.PATHS[lang] + pg["slug"]
    v["page_slug"] = pg["slug"]
    home = C.PATHS[lang]
    v["hreflang"] = "".join(f'<link rel="alternate" hreflang="{l}" href="https://akilly.de{C.PATHS[l]}{pg["slug"]}">' for l in C.LANGS) + f'<link rel="alternate" hreflang="x-default" href="https://akilly.de/{pg["slug"]}">'
    nav = [("gastro", v["nav_gastro"]), ("handel", v["nav_handel"]), ("buchhaltung", v["nav_bk2"])]
    v["nav_links"] = "".join(f'<li><a href="{home}{PG.PAGES[k]["slug"]}"' + (' aria-current="page"' if k == page else "") + f'>{t}</a></li>' for k, t in nav + [("referenzen", v["nav_refs"]), ("preise", NAV_PRICE[lang])])
    # Startseite, Handy: Hauptmenü ist eingeklappt, deshalb die drei Bereiche direkt im ersten Bildschirm
    v["hero_nav"] = (f'<nav class="hnav" aria-label="{v["nav_label"]}"><ul>' + "".join(f'<li><a href="{home}{PG.PAGES[k]["slug"]}">{t}</a></li>' for k, t in nav) + '</ul></nav>') if page == "home" else ""
    v["price_link"] = home + PG.PAGES["preise"]["slug"]
    v["price_word"] = NAV_PRICE[lang]
    v["pr_html"] = price_html(lang, v, nav, home) if page == "preise" else ""
    v["hero_eyebrow_html"] = f'<span class="eb">{v["hero_eyebrow"]}</span>' if v.get("hero_eyebrow") else ""
    v["zg_cards"] = "".join(f'<a href="{home}{PG.PAGES[k]["slug"]}"><h3>{t}</h3><p>{v[d]}</p><span class="go">{v["zg_more"]} {"←" if meta[lang][2] == "rtl" else "→"}</span></a>' for (k, t), d in zip(nav, ["zg_gastro", "zg_handel", "zg_bk"]))
    sel = pg.get("branch", "")
    v["branch_options"] = "".join(f'<option value="{b}"' + (" selected" if b == sel else "") + f'>{v["f_b_" + b]}</option>' for b in ["gastro", "trade", "accounting", "other"])
    v["wa_number"] = PG.WA_NUMBER
    v["wa_text_url"] = quote(v["wa_text"])
    v["form_json"] = js({"url": PG.SUPABASE_URL, "key": PG.SUPABASE_KEY, **{k[2:]: v[k] for k in PG.X if k.startswith("f_") and k[2:] in ("sending", "ok", "err", "e_name", "e_contact", "e_consent", "e_rate")}})
    v["lang"] = lang
    # Arabisch: die Überschrift nutzt Kufi; vorab laden, damit sie beim Schriftwechsel nicht springt
    v["font_preload"] = ('<link rel="preload" href="/fonts/kufi-arabic-900.woff2" as="font" type="font/woff2" crossorigin>' if lang == "ar"
                         else '<link rel="preload" href="/fonts/archivo.woff" as="font" type="font/woff" crossorigin>')
    v["path"] = C.PATHS[lang]
    v["og_locale"] = C.OG[lang]
    v["dark_vars"] = DARK_CSS
    meta = i18n.LANG_META
    v["dir"] = meta[lang][2]
    v["lang_code"] = lang.upper()
    v["lang_name"] = meta[lang][0]
    v["paths_json"] = js(C.PATHS)
    v["lang_links"] = "".join(
        f'<li><a href="{C.PATHS[l]}{pg["slug"]}{"?lang=de" if l=="de" and page=="home" else ""}" hreflang="{l}"' + (' aria-current="true"' if l == lang else "") + f'><span lang="{l}" dir="{meta[l][2]}">{meta[l][0]}</span><small>{l.upper()}</small></a></li>'
        for l in C.LANGS)
    v["ai_note"] = f'<span class="ainote">{i18n.AI_NOTE.get(lang, "Translated with AI.")}</span>' if meta[lang][3] == "ki" else ""
    v["flow_tabs"] = "".join(
        f'<li role="presentation"><button role="tab" aria-selected="{"true" if i==0 else "false"}" data-s="{i}"><i>{i+1}</i><span>{t}<small>{s}</small></span></button></li>'
        for i, (t, s) in enumerate(C.FLOW_TABS[lang]))
    v["ki_cards"] = "".join(
        f'<article class="ai"><div class="shot"><img src="/img/{img}.webp" srcset="/img/{img}-400.webp 400w, /img/{img}.webp 780w" sizes="(max-width:620px) 66vw, 340px" width="780" height="910" alt="{alt}" loading="lazy"></div><div class="tx"><div class="kind">{kind}</div><h3>{h}</h3><p>{p}</p></div></article>'
        for img, alt, kind, h, p in C.KI_CARDS[lang])
    v["t3_feats"] = "".join(f'<li><span class="ic" aria-hidden="true">{icon}</span><div><b>{b}</b><span>{s}</span></div></li>' for icon, b, s in C.T3_FEATS[lang])
    v["t3_legend"] = "".join(f'<span><i style="background:{c}"></i>{t}</span>' for c, t in C.T3_LEGEND[lang])
    v["bk_steps"] = "".join(
        f'<li><h3>{h}</h3><p>{p}</p><span class="st ok">{st}</span></li>'
        for h, p, st in C.BK_STEPS[lang])
    v["bk_facts"] = "".join(f'<div><h3>{h}</h3><p>{p}</p></div>' for h, p in C.BK_FACTS[lang])
    v["cfg_list"] = "".join(f"<li>{x}</li>" for x in C.CFG_LIST[lang])
    a, b, c, rows = C.CFG_CUT[lang]
    v["cfg_cut"] = f"<b>{a}</b><b>{b}</b><b>{c}</b>" + "".join(f"<span>{x}</span><span>{y}</span><span>{z}</span>" for x, y, z in rows)
    mods = []
    for h, p, kind, st, season in C.MODS[lang]:
        m = re.search(r'\s*<a href="([^"]+)">[^<]*</a>\s*$', p)
        if m:
            p, h = p[:m.start()], f'<a href="{m.group(1)}">{h}</a>'
        mods.append(f'<article class="mo"><h3>{h}</h3><p>{p}</p><span class="badge {kind}">{st}</span>{C.SEASON[lang] if season else ""}</article>')
    oh, op, octa = C.MOD_OWN[lang]
    mods.append(f'<article class="mo own"><div><h3>{oh}</h3><p>{op}</p></div><a class="btn o" href="#kontakt">{octa}</a></article>')
    v["mods_cards"] = "".join(mods)
    v["cust_rows"] = "".join(f'<tr><th scope="row">{n}</th><td>{b}</td><td>{w}</td><td><a href="{u}" target="_blank" rel="noopener">{l}</a></td></tr>' for n, b, w, u, l in C.CUST[lang])
    v["jtl_cards"] = "".join(
        f'<article><span class="badge live">{C.JTL_STATUS[lang]}</span><h3>{h}</h3><p>{p}</p><div class="via wi"><small>{v["jtl_with"]}</small>{wi}</div><div class="via wo"><small>{v["jtl_without"]}</small>{wo}</div></article>'
        for h, p, wi, wo in C.JTL_MODS[lang])
    v["prin_items"] = "".join(f"<div><h3>{h}</h3><p>{p}</p></div>" for h, p in C.PRIN[lang])
    # Assistent
    k = dict(C.CHAT[lang])
    k["a"] = {x: y for x, y in k["a"].items() if x != "dev"}
    k["lbl"] = {"today": k["lbl"]["today"]}
    k["branches"] = [dict(id=b["id"], kw=b["kw"], **branch_today(b[lang])) for b in C.BRANCHES]
    k["topics"] = [({"kw": t["kw"], "id": "today" if t["id"] == "dev" else t["id"]} if "id" in t else {"kw": t["kw"], "a": t[lang]}) for i, t in enumerate(C.TOPICS) if i != 4]
    lbl = {e["id"]: e[lang]["l"] for e in PG.KB}
    lbl["contact"] = next(c["l"] for c in C.CHAT[lang]["start"] if c["id"] == "contact")
    lbl["home"] = next(c["l"] for c in C.CHAT[lang]["after"] if c["id"] == "home")
    k["kb"] = [{"id": e["id"], "kw": e["kw"] + C.TOPICS[4]["kw"] * (e["id"] == "prices"), "a": e[lang]["a"], "next": [{"id": x, "l": lbl[x]} for x in e["next"] + ["home"]]} for e in PG.KB]
    k["kb"] += assist_extra.entries(lang, v, home, lbl)
    k["pk"] = {"trade": assist_extra.TRADE, "acc": assist_extra.ACC}
    st = [c for c in k["start"] if c["id"] != "dev"]
    k["start"] = st[:-1] + [{"id": x, "l": lbl[x]} for x in kb.START] + st[-1:]
    v["chat_json"] = js(k)
    v["chat_groups"] = "".join(f"<span>{b[lang]['l']}</span>" for b in C.BRANCHES if b["id"] != "other")
    feed = PG.FEED_BK[lang] if page == "buchhaltung" else C.FEED[lang] if not pg["feed"] else [f for f in C.FEED[lang] if pg["feed"] in (C.FEED["de"][C.FEED[lang].index(f)][3] + C.FEED["de"][C.FEED[lang].index(f)][0])]
    if page != "buchhaltung":
        first = C.FEED[lang][1]
        feed = [f for f in ([C.FEED[lang][i] for i in hero.FEED_ORDER]) if f in feed]
        feed = [["WhatsApp · " + f[0].split(" · ", 1)[1], *f[1:]] if f is first else f for f in feed]
    v["feed_json"] = js(feed)
    faq = [(q, PG.KB[0][lang]["a"] if i == 4 else C.TOPICS[i][lang]) for q, i in zip(PG.FAQ[lang], PG.FAQ_TOPICS)]
    price_q = next((q for q, i in zip(PG.FAQ[lang], PG.FAQ_TOPICS) if i == 4), None)
    fg = FQ.groups(lang, faq, home)
    faq = [x for _, items in fg for x in items]
    # Assistent: jede Frage aus den „Häufigen Fragen“ findet ihre eigene Antwort (Wortvergleich, in jeder Sprache)
    k["fq"] = [{"q": re.sub(r"<[^>]+>", "", q), "a": x} for q, x in faq]
    v["chat_json"] = js(k)
    v["faq_items"] = "".join(f'<div class="fg"><h3>{h}</h3>' + "".join(f'<details><summary>{q}</summary><div>{a}</div></details>' for q, a in items) + '</div>' for h, items in fg)
    if price_q:
        v["faq_items"] = v["faq_items"].replace(f'<details><summary>{price_q}</summary>', f'<details id="preise"><summary>{price_q}</summary>', 1)
        v["faq_items"] = v["faq_items"].replace('<details id="preise">', '<details id="preise" data-more="1">', 1)
    extra(v, lang, home, meta, page)
    v["steps_json"] = js(C.STEPS[lang])
    v["ui_json"] = js(C.UI[lang])
    v["jsonld"] = js({"@context": "https://schema.org", "@graph": [
        {"@type": "Organization", "@id": "https://akilly.de/#org", "name": "akilly", "legalName": "Terras Vertriebs- und Marketing GmbH",
         "url": "https://akilly.de/", "logo": "https://akilly.de/img/logo.png", "email": "info@akilly.de", "telephone": "+49 2064 4571335",
         "address": {"@type": "PostalAddress", "streetAddress": "Dieselstraße 25", "postalCode": "46539", "addressLocality": "Dinslaken", "addressCountry": "DE"}},
        {"@type": "WebSite", "@id": "https://akilly.de/#site", "url": "https://akilly.de/", "name": "akilly", "inLanguage": list(C.LANGS), "publisher": {"@id": "https://akilly.de/#org"}},
        {"@type": "WebPage", "url": "https://akilly.de" + v["page_path"], "name": v["meta_title"], "description": v["meta_desc"], "inLanguage": lang, "isPartOf": {"@id": "https://akilly.de/#site"}}]
        + ([{"@type": "SoftwareApplication", "name": "akilly", "applicationCategory": "BusinessApplication", "operatingSystem": "Web, iOS, Android (Browser)",
             "description": v["meta_desc"], "url": "https://akilly.de" + v["page_path"], "inLanguage": list(C.LANGS), "publisher": {"@id": "https://akilly.de/#org"}},
            {"@type": "FAQPage", "inLanguage": lang, "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a).strip()}} for q, a in faq]}]
           if "faq" in pg["sections"] else [])})

    sections = list(pg["sections"]) + ([] if pg.get("plain") else ["feed"])
    v["hero_cls"] = " plain" if pg.get("plain") else ""
    tpl = open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
    def sub(m):
        key = m.group(1)
        if key not in v:
            raise KeyError(f"[{lang}] fehlender Schlüssel: {key}")
        return v[key]
    tpl = re.sub(r"<!--@(\w+)-->(.*?)<!--/@\1-->\n?", lambda m: m.group(2) + "\n" if m.group(1) in sections else "", tpl, flags=re.S)
    out = re.sub(r"\{\{(\w+)\}\}", sub, tpl)
    if v["dir"] == "rtl":
        out = out.replace('<span class=\\"chip', '<span dir=\\"auto\\" class=\\"chip')
    out = hero.no_phone(out, lang)
    ids = set(re.findall(r'id="([\w-]+)"', out))
    out = re.sub(r'href=(\\?)"#([\w-]+)', lambda m: m.group(0) if m.group(2) in ids else f'href={m.group(1)}"{home}{PG.ANCHOR_PAGE.get(m.group(2), "")}#{m.group(2)}', out)
    dest = os.path.join(ROOT, v["page_path"].strip("/"), "index.html")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, "w", encoding="utf-8").write(out)
    print("✓", os.path.relpath(dest, ROOT), len(out), "Bytes")

def redirect(path, to):
    dest = os.path.join(ROOT, path.strip("/"), "index.html")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, "w", encoding="utf-8").write(
        f'<!DOCTYPE html>\n<html lang="de"><head><meta charset="utf-8"><meta name="robots" content="noindex"><title>akilly</title>'
        f'<link rel="canonical" href="https://akilly.de{to}"><meta http-equiv="refresh" content="0;url={to}"></head>'
        f'<body><p><a href="{to}">Datenschutzerklärung</a></p></body></html>\n')

LEGAL = ["impressum.html", "datenschutz.html", "agb.html", "avv.html"]
LEGAL_CSS = ('/*nav*/.brand{gap:14px}.brand nav{margin-inline-start:auto}.brand ul{list-style:none;margin:0;padding:0;display:flex;gap:18px}.brand nav a{color:#9DA9C8;font-size:15px;text-decoration:none}.brand nav a:hover{color:#fff}'
             '.brand details{display:none;position:relative;margin-inline-start:auto}.brand summary{list-style:none;cursor:pointer;display:flex;align-items:center;min-height:44px;padding:0 14px;border:1px solid #22325C;border-radius:10px;font-weight:600;font-size:15px}.brand summary::-webkit-details-marker{display:none}'
             '.brand details ul{position:absolute;inset-inline-end:0;top:calc(100% + 8px);flex-direction:column;gap:0;min-width:220px;padding:6px;background:#0A1530;border:1px solid #22325C;border-radius:14px;z-index:5}.brand details a{display:flex;align-items:center;min-height:46px;padding:0 12px;color:#E3E9F8;font-size:16px}'
             '@media(max-width:860px){.brand>nav{display:none}.brand details{display:block}}@media print{.brand nav,.brand details{display:none}}/*/nav*/')

def legal_nav():
    """Rechtsseiten (von Hand gepflegt, nur Deutsch): gleiches Hauptmenü wie auf den anderen Seiten."""
    t = {k: d["de"] for k, d in C.T.items()}
    t.update({k: d["de"] for k, d in PG.X.items()})
    items = [("", "Startseite"), ("gastro/", t["nav_gastro"]), ("handel/", t["nav_handel"]), ("buchhaltung/", t["nav_bk2"]), ("referenzen/", t["nav_refs"]), ("preise/", NAV_PRICE["de"])]
    lis = "".join(f'<li><a href="/{sl}">{tx}</a></li>' for sl, tx in items)
    for f in LEGAL:
        path = os.path.join(ROOT, f)
        s = open(path, encoding="utf-8").read()
        m = re.search(r'<header class="brand( noprint)?">.*?</header>', s, flags=re.S)
        head = (f'<header class="brand{m.group(1) or ""}"><a class="logo" href="/" aria-label="akilly">a<span>ki</span>lly</a>'
                f'<nav aria-label="{t["nav_label"]}"><ul>{lis.split("</li>", 1)[1]}</ul></nav>'
                f'<details><summary>{t["menu_word"]}</summary><nav aria-label="{t["nav_label"]}"><ul>{lis}</ul></nav></details></header>')
        s = s.replace(m.group(0), head)
        s = s.replace('</header><div class="w">', '</header><main class="w">', 1)
        if '<main class="w">' in s:
            s = re.sub(r"</div>\s*</body>", "</main></body>", s, count=1)
        s = re.sub(r"/\*nav\*/.*?/\*/nav\*/", "", s, flags=re.S)
        s = s.replace("</style>", LEGAL_CSS + "</style>", 1)
        open(path, "w", encoding="utf-8").write(s)
        print("✓", f, "Menü")

def sitemap():
    rows = []
    for p in PG.PAGES.values():
        alts = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="https://akilly.de{C.PATHS[l]}{p["slug"]}"/>' for l in C.LANGS)
        alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="https://akilly.de/{p["slug"]}"/>'
        rows += [f'<url><loc>https://akilly.de{C.PATHS[l]}{p["slug"]}</loc>\n {alts}</url>' for l in C.LANGS]
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(rows) + "\n</urlset>\n"
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(xml)
    print("✓ sitemap.xml", len(rows), "URLs")

if __name__ == "__main__":
    kb_notes()
    for p in PG.PAGES:
        for l in C.LANGS:
            build(l, p)
    sitemap()
    legal_nav()
    # /sicherheit/ entfernt (28.12.2026): Angaben zur Datenspeicherung stehen nur noch in Datenschutzerklärung und AVV
    for l in C.LANGS:
        redirect(C.PATHS[l] + "sicherheit/", "/datenschutz.html")
