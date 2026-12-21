"""Book detail pages: one page per poetry collection, in English and Korean.

Data sources:
  content/book2_contents.json  contents of the 2026 book (parsed from the print PDF), with site anchors
  content/book2_note.json      the poet's note and epigraph from the print book
  build.COLLECTION / COLL_DETAIL  seven poems from the first collection with opening lines
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
CONTENTS = json.load(open(os.path.join(ROOT, "content/book2_contents.json"), encoding="utf-8"))
NOTE = json.load(open(os.path.join(ROOT, "content/book2_note.json"), encoding="utf-8"))

SITE = "https://www.flowsophia.com"
PAGE = {
    "light": "whose-life-the-light-reaches.html",
    "mountain": "the-lighthouse-that-fled-to-the-mountain.html",
}
AMZ = {
    "light_pb": "https://www.amazon.com/dp/B0HVXSY7TW",
    "mountain_pb": "https://www.amazon.com/dp/B0HGRY9318",
    "mountain_kindle": "https://www.amazon.com/dp/B0HH45WWZK",
}
COVER = {"light": "book2.jpg", "mountain": "book.jpg"}

# (song id, [(stanza index, first n lines or None)]) per language
EXCERPTS = [
    (1, "first-light", {"ko": [(0, None), (1, None)], "en": [(0, None), (1, None)]}),
    (26, "lighthouse-sunlight", {"ko": [(4, 4)], "en": [(4, 3)]}),
    (65, "sea-refuses-lines", {"ko": [(0, None), (1, None)], "en": [(0, None), (1, None)]}),
]
PART_EN = ["One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight"]

T = {
    "en": dict(
        home="Home", books="Books",
        light_eyebrow="New book · December 2026 · Korean–English edition",
        light_title="Whose Life the Light Reaches", light_alt="빛은 누구의 삶에 닿는가",
        light_sub="69 Songs That Became Poems",
        light_lede="In 2026 Yoo Hyeon turned his poems into songs, and the songs turned back into poems. "
                   "This book gathers all sixty-nine, Korean and English on facing pages, in eight parts "
                   "that run from The Lighthouse’s Choice to One Sea.",
        light_desc="Whose Life the Light Reaches: 69 Songs That Became Poems, by Yoo Hyeon (Flowsophia), the Lighthouse Poet. "
                   "A Korean–English poetry collection, paperback, 304 pages, December 2026. ISBN 9798151838832.",
        light_doc="Whose Life the Light Reaches — 69 Songs That Became Poems | Yoo Hyeon (Flowsophia)",
        mountain_eyebrow="First collection · August 2026 · Korean–English edition",
        mountain_title="The Lighthouse That Fled to the Mountain", mountain_alt="산으로 간 등대",
        mountain_sub="A Collection of Poetry",
        mountain_lede="Yoo Hyeon’s debut collection, in Korean and English. A lighthouse leaves the sea because it loves "
                      "the sea too much; another waits in the desert for a tide that may never come. These are poems about "
                      "love, waiting and the courage to keep shining.",
        mountain_desc="The Lighthouse That Fled to the Mountain, the debut poetry collection of Yoo Hyeon (Flowsophia), "
                      "the Lighthouse Poet. Korean and English, paperback and Kindle, August 2026. ISBN 9798193875598.",
        mountain_doc="The Lighthouse That Fled to the Mountain — Poems | Yoo Hyeon (Flowsophia)",
        buy_pb="Paperback on Amazon", buy_kindle="Kindle edition",
        read_light="Read the poems online", read_mountain="Opening lines online",
        details="Book details",
        k_author="Author", v_author="Yoo Hyeon (Flowsophia), the Lighthouse Poet",
        k_format="Format", k_lang="Language", v_lang="Korean and English, facing pages",
        k_date="Published", k_isbn="ISBN-13", k_asin="ASIN", k_pub="Publisher", v_pub="Independently published",
        light_format="Paperback, 304 pages, 5.5 × 8.5 in, cream paper",
        light_date="December 13, 2026",
        mountain_format="Paperback, 46 pages · Kindle eBook",
        mountain_date="Paperback August 25, 2026 · Kindle August 29, 2026",
        mountain_asin="Paperback B0HGRY9318 · Kindle B0HH45WWZK",
        mountain_lang="Korean and English",
        note="A Note from the Poet", note_other="한국어로 읽기",
        from_book="From the book", from_book_sub="Three openings, Korean and English as they face each other in the book.",
        contents="Contents", contents_sub="Sixty-nine works in eight parts. Each title opens the full poem on this site.",
        in_book="Poems in this book", in_book_sub="Seven of the poems, each with its opening lines. The complete poems are in the book.",
        other="Also by Yoo Hyeon", see_book="About this book →",
        poem_no="No.",
    ),
    "ko": dict(
        home="홈", books="시집",
        light_eyebrow="새 시집 · 2026년 12월 · 한·영 대역",
        light_title="빛은 누구의 삶에 닿는가", light_alt="Whose Life the Light Reaches",
        light_sub="시가 된 노래 69편",
        light_lede="2026년 한 해 동안 등대시인 유현은 시를 노래로 만들었고, 노래는 다시 시가 되었습니다. "
                   "그 왕복의 기록 69편을 한국어와 영어로 마주 보게 엮어, 「등대의 선택」에서 「하나의 바다」까지 "
                   "여덟 부로 나누었습니다.",
        light_desc="등대시인 유현(Flowsophia)의 한·영 대역 시집 『빛은 누구의 삶에 닿는가 — 시가 된 노래 69편』. "
                   "종이책 304쪽, 2026년 12월 출간. ISBN 9798151838832.",
        light_doc="빛은 누구의 삶에 닿는가 — 시가 된 노래 69편 | 등대시인 유현",
        mountain_eyebrow="첫 시집 · 2026년 8월 · 한·영 대역",
        mountain_title="산으로 간 등대", mountain_alt="The Lighthouse That Fled to the Mountain",
        mountain_sub="등대시인 유현 첫 시집",
        mountain_lede="등대시인 유현의 첫 시집입니다. 바다를 너무 사랑해서 바다를 떠난 등대, 오지 않을지도 모를 "
                      "물결을 기다리는 사막의 등대. 사랑과 기다림, 그리고 계속 빛나는 용기를 한국어와 영어로 노래했습니다.",
        mountain_desc="등대시인 유현(Flowsophia)의 첫 시집 『산으로 간 등대』. 한국어·영어, 종이책과 Kindle, "
                      "2026년 8월 출간. ISBN 9798193875598.",
        mountain_doc="산으로 간 등대 — 등대시인 유현 첫 시집 | Flowsophia",
        buy_pb="아마존 종이책 구매", buy_kindle="Kindle 전자책",
        read_light="시 69편 온라인으로 읽기", read_mountain="수록작 첫 구절 읽기",
        details="책 정보",
        k_author="저자", v_author="등대시인 유현 (Flowsophia)",
        k_format="형태", k_lang="언어", v_lang="한국어·영어 대역",
        k_date="출간일", k_isbn="ISBN-13", k_asin="ASIN", k_pub="출판", v_pub="Independently published",
        light_format="종이책(페이퍼백) 304쪽, 5.5 × 8.5인치, 크림지",
        light_date="2026년 12월 13일",
        mountain_format="종이책(페이퍼백) 46쪽 · Kindle 전자책",
        mountain_date="종이책 2026년 8월 25일 · Kindle 2026년 8월 29일",
        mountain_asin="종이책 B0HGRY9318 · Kindle B0HH45WWZK",
        mountain_lang="한국어·영어",
        note="시인의 말", note_other="Read in English",
        from_book="책 속에서", from_book_sub="세 편의 첫머리를, 책처럼 한국어와 영어를 마주 놓아 옮겼습니다.",
        contents="차례", contents_sub="여덟 부 69편. 제목을 누르면 이 사이트에서 전문을 읽을 수 있습니다.",
        in_book="수록작", in_book_sub="시집에 실린 일곱 편과 그 첫 구절입니다. 전문은 시집에서 읽으실 수 있습니다.",
        other="유현의 다른 시집", see_book="책 소개 보기 →",
        poem_no="",
    ),
}


def book_node(key, lang, full=False):
    """schema.org Book node. `full` adds the longer fields used on the book's own page."""
    t = T[lang]
    other = "ko" if lang == "en" else "en"
    url_page = SITE + "/" + ("ko/" if lang == "ko" else "") + PAGE[key]
    n = {
        "@context": "https://schema.org", "@type": "Book",
        "@id": SITE + "/" + PAGE[key] + "#book",
        "name": t[key + "_title"] + (": " + t[key + "_sub"] if lang == "en" else ""),
        "alternateName": T[other][key + "_title"],
        "author": {"@id": SITE + "/#person"},
        "bookFormat": "https://schema.org/Paperback",
        "inLanguage": ["ko", "en"],
        "publisher": {"@type": "Organization", "name": "Independently published"},
        "image": SITE + "/assets/img/" + COVER[key],
        "url": url_page,
    }
    if key == "light":
        n.update(isbn="9798151838832", numberOfPages=304, datePublished="2026-12-13", sameAs=[AMZ["light_pb"]])
    else:
        n.update(isbn="9798193875598", numberOfPages=46, datePublished="2026-08-25",
                 sameAs=[AMZ["mountain_pb"], AMZ["mountain_kindle"]],
                 workExample={"@type": "Book", "bookFormat": "https://schema.org/EBook",
                              "datePublished": "2026-08-29", "url": AMZ["mountain_kindle"]})
    if full:
        n["description"] = t[key + "_lede"]
        if key == "light":
            n["numberOfPages"] = 304
            n["hasPart"] = [{"@type": "CreativeWork", "name": f"Part {PART_EN[p['n'] - 1]} · {p['en']}" if lang == "en" else f"{p['n']}부 {p['ko']}"}
                            for p in CONTENTS]
    return n


def breadcrumb(key, lang):
    t = T[lang]
    base = SITE + "/" + ("ko/" if lang == "ko" else "")
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": t["home"], "item": base},
        {"@type": "ListItem", "position": 2, "name": t[key + "_title"], "item": base + PAGE[key]},
    ]}


def _stanza_lines(text, picks):
    blocks = [b.strip("\n") for b in re.split(r"\n\s*\n", text.strip()) if b.strip()]
    out = []
    for idx, n in picks:
        lines = blocks[idx].splitlines()
        out.append("\n".join(lines[:n] if n else lines))
    return "\n\n".join(out)


def page_book(key, L, prefix, h):
    """h: helpers and data from build.py (head, foot, img, e, stanzas, FULL, COLLECTION, COLL_DETAIL, base_title)."""
    lg = L["lang"]
    ot = "ko" if lg == "en" else "en"
    t = T[lg]
    e, img, stanzas = h["e"], h["img"], h["stanzas"]
    other_key = "mountain" if key == "light" else "light"

    o = h["head"](L, t[key + "_doc"], t[key + "_desc"], PAGE[key], prefix, og_img=COVER[key])

    # hero
    btns = f'<a class="btn" href="{AMZ[key + "_pb"]}">{e(t["buy_pb"])}</a>'
    if key == "mountain":
        btns += f'<a class="btn ghost" href="{AMZ["mountain_kindle"]}">{e(t["buy_kindle"])}</a>'
    read_href = "poems.html#poems2026" if key == "light" else "poems.html#collection"
    btns += f'<a class="btn ghost" href="{read_href}">{e(t["read_" + key])}</a>'
    quote = L["nb_quote"] if key == "light" else L["book_quote"]
    o += f"""<section class="book-hero"><div class="wrap">
<nav class="crumbs" aria-label="breadcrumb"><a href="index.html">{e(t['home'])}</a><span aria-hidden="true">›</span><span aria-current="page">{e(t[key + '_title'])}</span></nav>
<div class="book">
<figure><a href="{AMZ[key + '_pb']}">{img(prefix, COVER[key], ('Book cover: ' if lg == 'en' else '표지: ') + t[key + '_title'], loading='eager')}</a></figure>
<div><p class="eyebrow">{e(t[key + '_eyebrow'])}</p>
<h1 style="font-size:var(--s4);line-height:1.15">{e(t[key + '_title'])}</h1>
<span class="alt-title" lang="{ot}" style="font-size:var(--s0);margin-top:6px">{e(t[key + '_alt'])}</span>
<p class="book-sub">{e(t[key + '_sub'])}</p>
<p class="quote" style="font-size:var(--s2);margin:22px 0 18px">{e(quote)}</p>
<p class="lede">{e(t[key + '_lede'])}</p>
<div class="btns">{btns}</div></div>
</div></div></section>
"""

    # details
    if key == "light":
        rows = [(t["k_author"], t["v_author"]), (t["k_format"], t["light_format"]), (t["k_lang"], t["v_lang"]),
                (t["k_date"], t["light_date"]), (t["k_isbn"], "9798151838832"), (t["k_asin"], "B0HVXSY7TW"),
                (t["k_pub"], t["v_pub"])]
    else:
        rows = [(t["k_author"], t["v_author"]), (t["k_format"], t["mountain_format"]), (t["k_lang"], t["mountain_lang"]),
                (t["k_date"], t["mountain_date"]), (t["k_isbn"], "9798193875598 " + ("(paperback)" if lg == "en" else "(종이책)")),
                (t["k_asin"], t["mountain_asin"]), (t["k_pub"], t["v_pub"])]
    specs = "".join(f"<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in rows)

    if key == "light":
        note_main = "".join(f"<p>{e(p)}</p>" for p in NOTE[lg])
        note_other = "".join(f"<p>{e(p)}</p>" for p in NOTE[ot])
        sign = "— 등대시인 유현 (Flowsophia)" if lg == "ko" else "— Yoo Hyeon, the Lighthouse Poet (Flowsophia)"
        sign_o = "— Yoo Hyeon, the Lighthouse Poet (Flowsophia)" if lg == "ko" else "— 등대시인 유현 (Flowsophia)"
        o += f"""<section class="alt"><div class="wrap book-cols">
<div class="book-note"><h2>{e(t['note'])}</h2>
<blockquote class="epigraph"><div class="poem">{stanzas(NOTE['epigraph_' + lg])}</div><cite>{e(NOTE['epigraph_src_' + lg])}</cite></blockquote>
<div class="note-body">{note_main}<p class="sign">{e(sign)}</p></div>
<details><summary>{e(t['note_other'])}</summary><div class="note-body" lang="{ot}">{note_other}<p class="sign">{e(sign_o)}</p></div></details></div>
<aside class="specs"><h2>{e(t['details'])}</h2><dl>{specs}</dl></aside>
</div></section>
"""
        # excerpts
        ex = ""
        for n, sid, picks in EXCERPTS:
            s = h["FULL"][sid]
            first, second = (lg, ot)
            ex += (f'<article class="excerpt-pair"><h3><span class="n">{n}.</span> {e(h["base_title"](s, lg))} '
                   f'<span class="alt-title" lang="{ot}">{e(h["base_title"](s, ot))}</span></h3>'
                   f'<div class="pair"><div class="poem" lang="{first}">{stanzas(_stanza_lines(s[first + "_poem"], picks[first]))}</div>'
                   f'<div class="poem" lang="{second}">{stanzas(_stanza_lines(s[second + "_poem"], picks[second]))}</div></div>'
                   f'<a class="more" href="poems.html#{sid}">{"전문 읽기 →" if lg == "ko" else "Read the whole poem →"}</a></article>')
        o += f"""<section><div class="wrap">
<div class="sec-head"><h2>{e(t['from_book'])}</h2><p>{e(t['from_book_sub'])}</p></div>
<div class="excerpts">{ex}</div></div></section>
"""
        # contents
        parts = ""
        for p in CONTENTS:
            head_main = f"Part {PART_EN[p['n'] - 1]} · {p['en']}" if lg == "en" else f"{p['n']}부 {p['ko']}"
            head_alt = f"{p['n']}부 {p['ko']}" if lg == "en" else f"Part {PART_EN[p['n'] - 1]} · {p['en']}"
            items = "".join(f'<li><a href="poems.html#{it["sid"]}"><span class="n">{it["n"]}</span><span>{e(it[lg])}'
                            f'<small lang="{ot}">{e(it[ot])}</small></span></a></li>' for it in p["items"])
            parts += f'<div class="part"><h3>{e(head_main)}<small lang="{ot}">{e(head_alt)}</small></h3><ol>{items}</ol></div>'
        o += f"""<section class="alt" id="contents"><div class="wrap">
<div class="sec-head"><h2>{e(t['contents'])}</h2><p>{e(t['contents_sub'])}</p></div>
<div class="contents">{parts}</div></div></section>
"""
    else:
        o += f"""<section class="alt"><div class="wrap book-cols">
<div class="book-note"><h2>{e(t['in_book'])}</h2><p class="muted">{e(t['in_book_sub'])}</p></div>
<aside class="specs"><h2>{e(t['details'])}</h2><dl>{specs}</dl></aside>
</div>
<div class="wrap"><div class="collection" style="margin-top:28px">"""
        for i, (ko_t, en_t, ko_d, en_d) in enumerate(h["COLLECTION"], 1):
            main_t, sub_t = (en_t, ko_t) if lg == "en" else (ko_t, en_t)
            dd = h["COLL_DETAIL"][i - 1]
            o += (f'<article class="col-item"><span class="n">{i:02d}</span><h3>{e(main_t)}</h3><span class="alt-title" lang="{ot}">{e(sub_t)}</span>'
                  f'<p>{e(dd["intro_" + lg])}</p><div class="poem excerpt">{stanzas(dd["open_" + lg].replace("...", "…"))}</div>'
                  f'<details><summary>{e(L["other_poem"])}</summary><div class="poem" lang="{ot}">{stanzas(dd["open_" + ot].replace("...", "…"))}</div></details></article>')
        o += "</div></div></section>\n"

    # the other book
    oq = L["book_quote"] if other_key == "mountain" else L["nb_quote"]
    o += f"""<section><div class="wrap"><div class="other-book">
<a class="cover" href="{PAGE[other_key]}">{img(prefix, COVER[other_key], ('Book cover: ' if lg == 'en' else '표지: ') + t[other_key + '_title'])}</a>
<div><p class="eyebrow">{e(t['other'])}</p><h2><a href="{PAGE[other_key]}">{e(t[other_key + '_title'])}</a></h2>
<span class="alt-title" lang="{ot}">{e(t[other_key + '_alt'])}</span>
<p class="quote" style="font-size:var(--s1);margin-top:14px">{e(oq)}</p>
<div class="btns" style="margin-top:18px"><a class="btn ghost" href="{PAGE[other_key]}">{e(t['see_book'])}</a></div></div>
</div></div></section>
"""
    return o + h["foot"](L, prefix)
