#!/usr/bin/env python3
"""Erzeugt /index.html (DE), /tr/index.html, /en/index.html aus template.html + content.py.
Aufruf: python3 _src/build.py"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import content as C
import pages as PG
import i18n
i18n.install(C, PG)
from urllib.parse import quote

DARK = """--bg:#0B1430;--card:#111D3D;--ink:#EEF2FF;--mut:#A3AECB;--line:#22325C;--soft:#16264D;--volt-d:#7CF2C6;--blue:#8FB0FF;
 --ok-bg:rgba(124,242,198,.12);--ok-bd:rgba(124,242,198,.3);--ok-tx:#7CF2C6;--wa-bg:rgba(255,200,87,.12);--wa-bd:rgba(255,200,87,.35);--wa-tx:#FFD27A;--msg:rgba(124,242,198,.12);--shadow:0 14px 34px -16px rgba(0,0,0,.7);--ic:#22325C"""
DARK_CSS = (":root[data-theme=dark]{color-scheme:dark;" + DARK + "}\n"
            "@media(prefers-color-scheme:dark){:root:not([data-theme=light]){color-scheme:dark;" + DARK + "}}\n"
            ":root[data-theme=light]{color-scheme:light}")

def js(o):
    return json.dumps(o, ensure_ascii=False).replace("</", "<\\/")

def build(lang, page="home"):
    pg = PG.PAGES[page]
    meta = i18n.LANG_META
    v = {k: d[lang] for k, d in C.T.items()}
    v.update({k: d[lang] for k, d in PG.X.items()})
    v.update(PG.P[page][lang])
    v["page_path"] = C.PATHS[lang] + pg["slug"]
    v["page_slug"] = pg["slug"]
    home = C.PATHS[lang]
    v["hreflang"] = "".join(f'<link rel="alternate" hreflang="{l}" href="https://akilly.de{C.PATHS[l]}{pg["slug"]}">' for l in C.LANGS) + f'<link rel="alternate" hreflang="x-default" href="https://akilly.de/{pg["slug"]}">'
    nav = [("gastro", v["nav_gastro"]), ("handel", v["nav_handel"]), ("buchhaltung", v["nav_bk2"])]
    v["nav_links"] = "".join(f'<a href="{home}{PG.PAGES[k]["slug"]}"' + (' aria-current="page"' if k == page else "") + f'>{t}</a>' for k, t in nav) + f'<a href="#assistent">{v["nav_chat"]}</a>'
    v["hero_eyebrow_html"] = f'<span class="eb">{v["hero_eyebrow"]}</span>' if v.get("hero_eyebrow") else ""
    v["zg_cards"] = "".join(f'<a href="{home}{PG.PAGES[k]["slug"]}"><h3>{t}</h3><p>{v[d]}</p><span class="go">{v["zg_more"]} {"←" if meta[lang][2] == "rtl" else "→"}</span></a>' for (k, t), d in zip(nav, ["zg_gastro", "zg_handel", "zg_bk"]))
    sel = pg.get("branch", "")
    v["branch_options"] = "".join(f'<option value="{b}"' + (" selected" if b == sel else "") + f'>{v["f_b_" + b]}</option>' for b in ["gastro", "trade", "accounting", "other"])
    v["wa_number"] = PG.WA_NUMBER
    v["wa_text_url"] = quote(v["wa_text"])
    v["form_json"] = js({"url": PG.SUPABASE_URL, "key": PG.SUPABASE_KEY, **{k[2:]: v[k] for k in PG.X if k.startswith("f_") and k[2:] in ("sending", "ok", "err", "e_name", "e_contact", "e_consent", "e_rate")}})
    v["lang"] = lang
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
        f'<li><h3>{h}</h3><p>{p}</p><span class="st{" ok" if "läuft" in st or "çalışıyor" in st or "live" in st else ""}">{st}</span></li>'
        for h, p, st in C.BK_STEPS[lang])
    v["bk_facts"] = "".join(f'<div><h3>{h}</h3><p>{p}</p></div>' for h, p in C.BK_FACTS[lang])
    v["cfg_list"] = "".join(f"<li>{x}</li>" for x in C.CFG_LIST[lang])
    a, b, c, rows = C.CFG_CUT[lang]
    v["cfg_cut"] = f"<b>{a}</b><b>{b}</b><b>{c}</b>" + "".join(f"<span>{x}</span><span>{y}</span><span>{z}</span>" for x, y, z in rows)
    mods = []
    for h, p, kind, st, season in C.MODS[lang]:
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
    k["branches"] = [dict(id=b["id"], kw=b["kw"], **b[lang]) for b in C.BRANCHES]
    k["topics"] = [({"kw": t["kw"], "id": t["id"]} if "id" in t else {"kw": t["kw"], "a": t[lang]}) for t in C.TOPICS]
    v["chat_json"] = js(k)
    v["chat_groups"] = "".join(f"<span>{b[lang]['l']}</span>" for b in C.BRANCHES if b["id"] != "other")
    feed = PG.FEED_BK[lang] if page == "buchhaltung" else C.FEED[lang] if not pg["feed"] else [f for f in C.FEED[lang] if pg["feed"] in (C.FEED["de"][C.FEED[lang].index(f)][3] + C.FEED["de"][C.FEED[lang].index(f)][0])]
    v["feed_json"] = js(feed)
    v["steps_json"] = js(C.STEPS[lang])
    v["ui_json"] = js(C.UI[lang])
    v["jsonld"] = js({"@context": "https://schema.org", "@graph": [
        {"@type": "Organization", "@id": "https://akilly.de/#org", "name": "akilly", "legalName": "Terras Vertriebs- und Marketing GmbH",
         "url": "https://akilly.de/", "logo": "https://akilly.de/img/logo.png", "email": "info@akilly.de", "telephone": "+49 2064 4571335",
         "address": {"@type": "PostalAddress", "streetAddress": "Dieselstraße 25", "postalCode": "46539", "addressLocality": "Dinslaken", "addressCountry": "DE"}},
        {"@type": "WebSite", "@id": "https://akilly.de/#site", "url": "https://akilly.de/", "name": "akilly", "inLanguage": list(C.LANGS), "publisher": {"@id": "https://akilly.de/#org"}},
        {"@type": "WebPage", "url": "https://akilly.de" + v["page_path"], "name": v["meta_title"], "description": v["meta_desc"], "inLanguage": lang, "isPartOf": {"@id": "https://akilly.de/#site"}}]})

    tpl = open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
    def sub(m):
        key = m.group(1)
        if key not in v:
            raise KeyError(f"[{lang}] fehlender Schlüssel: {key}")
        return v[key]
    tpl = re.sub(r"<!--@(\w+)-->(.*?)<!--/@\1-->\n?", lambda m: m.group(2) + "\n" if m.group(1) in pg["sections"] else "", tpl, flags=re.S)
    out = re.sub(r"\{\{(\w+)\}\}", sub, tpl)
    if v["dir"] == "rtl":
        out = out.replace('<span class=\\"chip', '<span dir=\\"auto\\" class=\\"chip')
    ids = set(re.findall(r'id="([\w-]+)"', out))
    out = re.sub(r'href=(\\?)"#([\w-]+)', lambda m: m.group(0) if m.group(2) in ids else f'href={m.group(1)}"{home}{PG.ANCHOR_PAGE.get(m.group(2), "")}#{m.group(2)}', out)
    dest = os.path.join(ROOT, v["page_path"].strip("/"), "index.html")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, "w", encoding="utf-8").write(out)
    print("✓", os.path.relpath(dest, ROOT), len(out), "Bytes")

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
    for p in PG.PAGES:
        for l in C.LANGS:
            build(l, p)
    sitemap()
