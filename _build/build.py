#!/usr/bin/env python3
"""Builds the bilingual Flowsophia site (English at /, Korean at /ko/).
Songs and poems live in content/songs/*.txt. Add a file there and run: python3 build.py"""
import html, json, os, re, glob, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import speaking

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(ROOT)  # repository root = website root
SITE = "https://www.flowsophia.com"
YT_CHANNEL = "https://www.youtube.com/@flowsophia"
BLOG = "https://blog.naver.com/flowsophia"
AMAZON = "https://a.co/d/0fh54EFk"
AMAZON_AUTHOR = "https://www.amazon.com/stores/author/B0HH9SD52Q"
AMAZON2 = "https://www.amazon.com/dp/B0HVXSY7TW"   # Whose Life the Light Reaches (paperback, 2026)
EMAIL = "asiafield@msn.com"
WHATSAPP = "+82 10-2703-0217"
WA_LINK = "https://wa.me/821027030217"
e = html.escape

# ---------------------------------------------------------------- content
def parse_song(path):
    raw = open(path, encoding="utf-8").read()
    parts = re.split(r"^=== (\w+)\s*$", raw, flags=re.M)
    d = {}
    for i in range(1, len(parts), 2):
        d[parts[i]] = parts[i + 1].strip("\n")
    meta = {}
    for line in d.get("meta", "").splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    meta.update({k: v for k, v in d.items() if k != "meta"})
    meta["full"] = True
    m = re.match(r"(\d+)", os.path.basename(path))
    meta["order"] = int(m.group(1)) if m else 999
    meta.setdefault("origin", "lyrics")
    return meta

FULL = {s["id"]: s for s in (parse_song(p) for p in sorted(glob.glob(os.path.join(ROOT, "content/songs/*.txt"))))}

# songs published on YouTube whose lyrics are not yet in content/songs
LINK_ONLY = {}
for k, v in LINK_ONLY.items():
    v.update(id=k, full=False)

SERIES_DEF = [
    ("choice", "The Lighthouse's Choice — a trilogy", "《등대의 선택》 3부작"),
    ("lighthouse", "Lighthouse Series", "등대 연작"),
    ("love", "Love", "사랑"),
    ("seasons", "Seasons", "계절"),
    ("questions", "Questions", "질문"),
    ("hope", "Hope", "희망"),
    ("world", "One Sea, Many Shores", "하나의 바다"),
    ("life", "Life and Learning", "삶과 배움"),
]
ALL = {**LINK_ONLY, **FULL}
SERIES = []
for key, en, ko in SERIES_DEF:
    ids = [s["id"] for s in sorted(ALL.values(), key=lambda s: s.get("order", 999)) if s.get("series") == key]
    if ids:
        SERIES.append((key, en, ko, ids))
POEM_ORDER = [sid for _, _, _, ids in SERIES for sid in ids if ALL[sid].get("full")]
LATEST = ["sea-refuses-lines", "beyond-scars", "light-within-light", "starlight-letter"]

COLLECTION = [
    ("산으로 간 등대", "The Lighthouse That Fled to the Mountain", "바다를 너무 사랑해서 바다를 떠난 등대.", "A lighthouse leaves the sea because it loves the sea too much."),
    ("사막의 등대", "The Lighthouse in the Desert", "오지 않을지도 모를 물결을 기다리며, 스스로 모래가 되어 가는 사막의 등대.", "In a barren desert a lighthouse waits for a tide that may never come, and gives itself to become the sand."),
    ("등대의 사랑의 서약", "The Lighthouse's Vow of Love", "어떤 고난 속에서도 빛을 꺼뜨리지 않겠다는 약속.", "A promise to keep the light burning through every hardship."),
    ("등대의 갈망", "The Lighthouse's Yearning", "자신을 움직일 만큼 큰 파도 같은 사랑을 갈망하는 등대.", "A lighthouse longs for a love strong enough, like a wave, to move it."),
    ("등대, 빛과 선율의 고백", "The Lighthouse: A Confession of Light and Melody", "물리학자의 눈으로 읽은 파동과 빛, 그리고 사랑의 노래.", "Waves and light, read through a physicist's eye, become a love song."),
    ("등대, 멈추지 않는 기다림", "The Lighthouse: Unceasing Waiting", "미움도 두려움도 꾸짖지 않고, 화해와 용기의 길을 스스로 찾도록 비추는 등대.", "It does not scold hatred or fear; it shines so people can find their own way to reconciliation and courage."),
    ("일깨우는 바람, 견고한 등대의 빛", "Awakening Wind, the Steady Light of the Lighthouse", "안주하던 등대를 흔들어 깨우는 바람, 그리고 다시 새기는 빛의 서약.", "A wind shakes the lighthouse out of ease, and it renews its vow to shine."),
]

FACES = [
    ("face-leader.jpg", "Business Leader", "비즈니스 리더",
     "Thirty years of bringing the world's extrusion and coating technology to Korean factories. CEO of Pactive Korea, exclusive Korean agent for Cloeren extrusion dies and feedblocks, and founder of ePactive and NEIPCLOVA.",
     "30여 년간 세계의 압출·코팅 기술을 한국 산업 현장에 이어 왔습니다. 클로렌(Cloeren) 압출 다이·피드블록 한국 독점 에이전트 팩티브코리아의 대표이며, ePactive와 NEIPCLOVA를 세우고 있습니다."),
    ("face-scientist.jpg", "Physicist", "물리학자",
     "A physics graduate who still reads the world in flows. Molten polymer becoming film as it passes through a die, and a life becoming poetry as it passes through time, follow for him the same quiet laws.",
     "물리학을 공부한 그는 지금도 세상을 흐름으로 읽습니다. 다이를 지나 얇은 필름이 되는 용융 수지와, 시간을 지나 시가 되는 삶은 그에게 같은 원리를 따릅니다."),
    ("philosopher.jpg", "Philosopher", "철학자",
     "Flowsophia means wisdom that flows. It offers a direction, never a finished answer: to leave is to go, to shine is to keep, and a life is two roads lived at once.",
     "Flowsophia는 흐르는 지혜입니다. 완성된 정답 대신 방향을 건넵니다. 떠나는 것은 가는 것이고 비추는 것은 지키는 것이며, 인생은 두 길을 함께 사는 일입니다."),
    ("face-poet.jpg", "Poet", "시인",
     "The Lighthouse Poet. His debut bilingual collection, The Lighthouse That Fled to the Mountain, begins with a lighthouse that leaves the sea because it loves the sea too much. His second, Whose Life the Light Reaches (2026), gathers sixty-nine songs that became poems.",
     "등대시인. 한·영 대역 첫 시집 『산으로 간 등대』는 바다를 너무 사랑해 바다를 떠난 등대에서 시작합니다. 2026년 두 번째 시집 『빛은 누구의 삶에 닿는가』에는 시가 된 노래 69편을 담았습니다."),
    ("songwriter.jpg", "Songwriter", "노래 작가",
     "Since 2026 his poems have become songs on YouTube: cinematic ballads, crossover and popera. He writes every word; the music is produced with AI tools, and each credit says so.",
     "2026년부터 그의 시는 유튜브의 노래가 되었습니다. 시네마틱 발라드, 크로스오버, 팝페라. 노랫말은 모두 그가 쓰고, 음악은 AI 도구로 만들며, 크레딧에 이를 밝힙니다."),
    ("futurist.jpg", "Futurist", "미래학자",
     "He imagines human craft and machine intelligence walking side by side. Aquila Sophia, his silver eagle, was born where human technology meets the wisdom of nature.",
     "사람의 손과 기계의 지능이 나란히 걷는 내일을 그립니다. 그가 만든 은빛 독수리 아킬라 소피아는 인간의 기술과 자연의 지혜가 만나 태어났습니다."),
    ("artist.jpg", "Artist", "예술가",
     "Poems, songs, characters and images gather under one lighthouse. Sea, light and a patient, gentle hope fill his visual world.",
     "시와 노래, 캐릭터와 이미지가 하나의 등대 아래 모입니다. 바다와 빛, 그리고 끈기 있고 다정한 희망이 그의 화면을 채웁니다."),
]
NUMERALS = ["I", "II", "III", "IV", "V", "VI", "VII"]
COLL_DETAIL = json.load(open(os.path.join(ROOT, "content/collection.json"), encoding="utf-8"))

VENTURES = [
    ("", "Pactive Korea", "팩티브코리아", "CEO", "대표", "https://www.pactivekorea.com", "pactivekorea.com",
     "Extrusion and coating technology for Korean industry. Exclusive Korean agent for Cloeren extrusion dies and feedblocks.",
     "한국 산업을 위한 압출·코팅 기술. 클로렌(Cloeren) 압출 다이·피드블록 한국 독점 에이전트."),
    ("wi", "ePactive", "ePactive", "Founder", "설립자", "https://www.epactive.com", "epactive.com",
     "Energy in motion. A deep-tech platform connecting international energy-efficiency technology with Korean industry across many fields.",
     "Energy in motion. 해외의 에너지 효율 기술을 한국의 여러 산업 분야와 잇는 딥테크 플랫폼."),
    ("em", "NEIPCLOVA", "NEIPCLOVA", "Founder", "설립자", "https://www.neipclova.com", "neipclova.com",
     "Nature · Technology · A Better Life. A Korean lifestyle house named after the four-leaf clover, from moon-jar ceramics to mindful wear.",
     "자연 · 기술 · 더 나은 삶. 네잎클로버에서 이름을 딴 라이프스타일 하우스. 달항아리 도자에서 마인드풀 웨어까지."),
]

S = {
 "en": dict(
  lang="en", other="ko", other_label="한국어", other_aria="Read this page in Korean",
  nav=[("index.html#about", "About"), ("poems.html", "Poems"), ("songs.html", "Songs"), ("speaking.html", "Talks"), ("index.html#ventures", "Ventures"), ("contact.html", "Contact")],
  menu="Menu", skip="Skip to content",
  name="Yoo Hyeon", pen="Flowsophia · Lighthouse Poet", brand_sub="LIGHTHOUSE POET",
  site_title="Flowsophia — Yoo Hyeon, Lighthouse Poet",
  desc="Yoo Hyeon (Flowsophia), the Lighthouse Poet: poems and songs in Korean and English, and the founder behind Pactive Korea, ePactive and NEIPCLOVA.",
  hero_eyebrow="Poet · Songwriter · Physicist · Business leader",
  hero_sub="Flowsophia, the Lighthouse Poet",
  tagline="As long as there is light, a better tomorrow will come.",
  cta_poems="Read the poems", cta_songs="Listen to the songs",
  about_eyebrow="About", about_title="One flow, seven lights",
  about_p1="Yoo Hyeon (born CheongKwon Yu, Gapyeong, 1970) writes as Flowsophia: Flow and Sophia, wisdom that moves the way water does. He studied physics at Kyungnam University and spent three decades in plastics extrusion and multilayer film, the work that became Pactive Korea.",
  about_p2="He calls himself a lighthouse poet. The lighthouse in his poems never judges or steers anyone. It stays where it is and keeps shining, so that each person can find their own way home.",
  about_cap="On the long haul: business travel, 2026.",
  facts=["Born 1970, Gapyeong", "Physics, Kyungnam University", "30 years in extrusion", "Poems in Korean & English"],
  faces_eyebrow="Seven faces", faces_title="The many lights of one person",
  faces_sub="Business leader, physicist, philosopher, poet, songwriter, futurist and artist: seven ways of keeping the same light.",
  aq_eyebrow="Aquila Sophia", aq_quote="Wisdom becomes light, freedom becomes wings.",
  aq_text="A silver eagle with a wine-red scarf and an emerald four-leaf clover, Aquila Sophia first appears at the end of the song The Record of the Wind. Wisdom, freedom, tomorrow.",
  aq_link="Listen to The Record of the Wind",
  v_eyebrow="Ventures", v_title="Where the light goes to work",
  v_sub="Pactive Korea and ePactive carry industry's how. NEIPCLOVA asks life's why.",
  visit="Visit",
  pf_eyebrow="From the new poems", pf_more="All poems",
  songs_eyebrow="Songs", new_songs="New songs", songs_title="Poems that became songs",
  songs_sub="Lyrics by Yoo Hyeon. Music produced with Suno, artwork with ChatGPT, video edited in CapCut.",
  all_songs="All songs and lyrics", channel="YouTube channel",
  nb_eyebrow="New book · December 2026", nb_title="Whose Life the Light Reaches", nb_alt="빛은 누구의 삶에 닿는가",
  nb_quote="“Not how far the light travels, but whose life it reaches.”",
  nb_text="Sixty-nine songs that became poems, set in Korean and English on facing pages, in eight parts from The Lighthouse’s Choice to One Sea. Paperback, 304 pages.",
  nb_btn="Buy on Amazon", nb_in_book="All 69 are collected in the new book",
  book_eyebrow="First collection", book_title="The Lighthouse That Fled to the Mountain",
  book_text="His debut collection, in Korean and English: lighthouse poems on love, waiting and the courage to keep shining.",
  book_btn="View on Amazon",
  book_quote="“A solitary light in the deepest darkness, a silent testament to love.”",
  gal_eyebrow="Gallery", gal_title="From the lighthouse world",
  cta_title="May there always be a lighthouse on your road.",
  cta_text="Readings and lectures, collaborations on poems and songs, interviews, or business with Pactive Korea, ePactive and NEIPCLOVA.",
  cta_btn="Get in touch",
  # poems page
  poems_title="Poems", poems_doc="Poems — Flowsophia",
  poems_sub="Lighthouse poems by Yoo Hyeon, in English and Korean.",
  part1="From The Lighthouse That Fled to the Mountain", part1_sub="Seven poems from the debut collection, each with its opening lines. The complete poems are in the book.",
  read_book="Read them in the book",
  part2="Poems and songs, 2026", part2_sub="Every work appears in two forms, as a poem and as lyrics. Where the poet wrote only one, the other was adapted from it, keeping his own lines, and is marked as such.",
  origin_poem_note="Poem drawn from the song’s lyrics", origin_lyrics_note="Lyrics adapted from the poem",
  from_song="From the song", other_poem="Read in Korean", listen="Listen", lyrics_link="Lyrics",
  # songs page
  songs_doc="Songs and lyrics — Flowsophia",
  songs_page_sub="Every song with its lyrics in English and Korean. Tap a title to listen on YouTube.",
  full_lyrics="Full lyrics", other_lyrics="Korean lyrics", poem_link="Poem version", blog_link="Blog", watch="Watch on YouTube",
  pending="English and Korean lyrics will be added here soon.",
  # contact
  contact_doc="Contact — Flowsophia", contact_title="Contact",
  contact_sub="Write in English or Korean. Every message is read by Yoo Hyeon himself.",
  f_type="What is it about?", types=["Reading / lecture", "Poem & song collaboration", "Media / interview", "Business: Pactive Korea", "Business: ePactive", "Business: NEIPCLOVA", "Other"],
  f_name="Name", f_org="Organization / title", f_email="E-mail", f_phone="Phone (optional)", f_lang="Reply in", f_langs=["English", "Korean"], f_msg="Message",
  f_consent="I agree that my name, e-mail, phone number and organization are used only to reply to this inquiry.",
  f_privacy="Collected: name, e-mail, phone (optional), organization. Purpose: replying to your inquiry. Kept until the inquiry is resolved, and deleted within one year at the latest. You may decline, but then we cannot reply.",
  f_send="Send inquiry",
  direct="Direct channels", email_lbl="E-mail", wa_lbl="WhatsApp", yt_lbl="YouTube", blog_lbl="Naver Blog",
  hours="Hours", hours_text="Mon–Fri, 09:00–17:00 KST. Closed weekends and Korean public holidays. Replies within two to three business days.",
  biz="Company contacts", biz_pk="Pactive Korea", biz_ep="ePactive", copy="Copy",
  office="Seongsu Academy Tower #1611, 118 Seongsui-ro, Seongdong-gu, Seoul",
  # footer
  f_explore="Explore", f_listen="Listen & read", f_ventures="Ventures",
  rights="© 2026 Yoo Hyeon (Flowsophia). All rights reserved. Poems and lyrics may not be reproduced without permission.",
  credits="Illustrations made with AI tools (ChatGPT); photographs by Yoo Hyeon.",
 ),
 "ko": dict(
  lang="ko", other="en", other_label="English", other_aria="영어 페이지로 보기",
  nav=[("index.html#about", "소개"), ("poems.html", "시"), ("songs.html", "노래"), ("speaking.html", "강연"), ("index.html#ventures", "사업"), ("contact.html", "문의")],
  menu="메뉴", skip="본문으로 건너뛰기",
  name="유현", pen="Flowsophia · 등대시인", brand_sub="등대시인 유현",
  site_title="Flowsophia — 등대시인 유현",
  desc="등대시인 유현(Flowsophia)의 시와 노래, 그리고 팩티브코리아·ePactive·NEIPCLOVA를 이끄는 비즈니스 리더의 이야기.",
  hero_eyebrow="시인 · 노래 작가 · 물리학자 · 비즈니스 리더",
  hero_sub="Flowsophia, 등대시인",
  tagline="빛이 있는 한, 더 나은 내일은 온다.",
  cta_poems="시 읽기", cta_songs="노래 듣기",
  about_eyebrow="소개", about_title="하나의 흐름, 일곱 개의 빛",
  about_p1="등대시인 유현(본명 유정권)은 1970년 가평에서 태어나 경남대학교에서 물리학을 공부했습니다. 이후 30여 년을 플라스틱 압출과 다층 필름 산업의 현장에서 보냈고, 그 길 위에서 팩티브코리아를 세웠습니다. 필명 Flowsophia는 흐름(Flow)과 지혜(Sophia)를 합친 말로, 물처럼 흘러 마음에 스며드는 지혜를 뜻합니다.",
  about_p2="그의 시 속 등대는 누구도 심판하거나 이끌지 않습니다. 그 자리에 서서 빛을 보낼 뿐, 돌아갈 길은 각자가 찾게 합니다.",
  about_cap="먼 길 위에서. 2026년 출장길.",
  facts=["1970년 가평 출생", "경남대학교 물리학", "압출 산업 30여 년", "한·영 대역 시"],
  faces_eyebrow="일곱 개의 얼굴", faces_title="한 사람 안의 여러 빛",
  faces_sub="비즈니스 리더, 물리학자, 철학자, 시인, 노래 작가, 미래학자, 예술가. 같은 빛을 지키는 일곱 가지 방식입니다.",
  aq_eyebrow="아킬라 소피아", aq_quote="지혜는 빛이 되고, 자유는 날개가 된다.",
  aq_text="와인빛 스카프와 에메랄드 네잎클로버를 단 은빛 독수리. 아킬라 소피아는 노래 「바람의 기록」의 마지막에 처음 등장합니다. 지혜, 자유, 내일.",
  aq_link="「바람의 기록」 듣기",
  v_eyebrow="사업", v_title="빛이 일하는 곳",
  v_sub="팩티브코리아와 ePactive는 산업의 How를, NEIPCLOVA는 삶의 Why를 맡습니다.",
  visit="방문하기",
  pf_eyebrow="새로 쓴 시에서", pf_more="모든 시 보기",
  songs_eyebrow="노래", new_songs="새 노래", songs_title="노래가 된 시",
  songs_sub="작사 등대시인 유현. 음악 Suno, 그림 ChatGPT, 영상 편집 CapCut.",
  all_songs="모든 노래와 가사", channel="유튜브 채널",
  nb_eyebrow="새 시집 · 2026년 12월", nb_title="빛은 누구의 삶에 닿는가", nb_alt="Whose Life the Light Reaches",
  nb_quote="“빛이 얼마나 멀리 가느냐가 아니라, 누구의 삶에 닿느냐”",
  nb_text="노래가 된 시, 다시 시가 된 노래 69편을 한국어와 영어로 마주 보게 엮었습니다. 「등대의 선택」에서 「하나의 바다」까지 여덟 부로 나뉜 304쪽 종이책입니다.",
  nb_btn="아마존에서 구매하기", nb_in_book="69편 모두 새 시집에 실려 있습니다",
  book_eyebrow="첫 시집", book_title="산으로 간 등대",
  book_text="한·영 대역 첫 시집. 사랑과 기다림, 그리고 계속 빛나는 용기를 노래한 등대의 시들입니다.",
  book_btn="아마존에서 보기",
  book_quote="“가장 깊은 어둠 속에서 빛나는 고독, 사랑에 대한 묵묵한 증명.”",
  gal_eyebrow="갤러리", gal_title="등대의 세계에서",
  cta_title="당신의 길에도 늘, 등대가 있기를.",
  cta_text="낭독과 강연, 시와 노래 협업, 인터뷰, 그리고 팩티브코리아·ePactive·NEIPCLOVA 사업 문의.",
  cta_btn="문의하기",
  poems_title="시", poems_doc="시 — Flowsophia",
  poems_sub="등대시인 유현의 시를 한국어와 영어로 읽습니다.",
  part1="시집 『산으로 간 등대』에서", part1_sub="첫 시집에 실린 일곱 편과 그 첫 구절입니다. 전문은 시집에서 읽으실 수 있습니다.",
  read_book="시집에서 읽기",
  part2="시와 노래, 2026", part2_sub="모든 작품을 시와 가사 두 형식으로 실었습니다. 시인이 한 가지 형식만 쓴 작품은 시인의 문장을 살려 다른 형식으로 옮겼고, 따로 표시해 두었습니다.",
  origin_poem_note="노래 가사에서 옮긴 시", origin_lyrics_note="시에서 옮긴 가사",
  from_song="노래", other_poem="영어로 읽기", listen="듣기", lyrics_link="가사",
  songs_doc="노래와 가사 — Flowsophia",
  songs_page_sub="모든 노래의 가사를 한국어와 영어로 담았습니다. 제목을 누르면 유튜브에서 들을 수 있습니다.",
  full_lyrics="가사 전체", other_lyrics="영어 가사", poem_link="시로 읽기", blog_link="블로그", watch="유튜브에서 보기",
  pending="한국어·영어 가사를 곧 추가합니다.",
  contact_doc="문의 — Flowsophia", contact_title="문의",
  contact_sub="한국어나 영어로 편하게 남겨 주세요. 모든 글은 유현이 직접 읽습니다.",
  f_type="어떤 문의인가요?", types=["낭독 · 강연", "시 · 노래 협업", "언론 · 인터뷰", "사업: 팩티브코리아", "사업: ePactive", "사업: NEIPCLOVA", "기타"],
  f_name="이름", f_org="소속 / 직함", f_email="이메일", f_phone="전화 (선택)", f_lang="답장 언어", f_langs=["한국어", "영어"], f_msg="내용",
  f_consent="문의에 답하기 위한 목적으로만 이름, 이메일, 전화번호, 소속을 이용하는 데 동의합니다.",
  f_privacy="수집 항목: 이름, 이메일, 전화번호(선택), 소속. 이용 목적: 문의 답변. 보유 기간: 문의 처리 완료 시까지, 늦어도 1년 안에 파기. 동의하지 않을 수 있으나, 그 경우 답변을 드릴 수 없습니다.",
  f_send="문의 보내기",
  direct="바로 연락하기", email_lbl="이메일", wa_lbl="왓츠앱", yt_lbl="유튜브", blog_lbl="네이버 블로그",
  hours="운영 시간", hours_text="평일 09:00–17:00 (한국 시간). 주말·공휴일 휴무. 영업일 기준 2~3일 안에 답장드립니다.",
  biz="회사 연락처", biz_pk="팩티브코리아", biz_ep="ePactive", copy="복사",
  office="서울 성동구 성수이로 118, 성수아카데미타워 1611호",
  f_explore="둘러보기", f_listen="듣고 읽기", f_ventures="사업",
  rights="© 2026 유현 (Flowsophia). 모든 권리 보유. 시와 가사의 무단 복제를 금합니다.",
  credits="일러스트는 AI 도구(ChatGPT)로 제작했고, 사진은 유현이 직접 찍었습니다.",
 ),
}

# ---------------------------------------------------------------- helpers
LOGO = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path class="beam" d="M12 7 L23 3 L23 11 Z" fill="#E2B867" opacity=".6"/>'
        '<path d="M10 9h4l1.2 13H8.8z" fill="#F2EEE7"/><rect x="9.3" y="5" width="5.4" height="3.6" rx=".6" fill="#E2B867"/>'
        '<path d="M9 5 12 2.5 15 5z" fill="#F2EEE7"/><rect x="8" y="22" width="8" height="1.2" fill="#E2B867"/></svg>')
PLAY = '<svg viewBox="0 0 10 12" aria-hidden="true"><path d="M0 0 10 6 0 12z"/></svg>'

def stanzas(text):
    blocks = [b.strip("\n") for b in re.split(r"\n\s*\n", text.strip()) if b.strip()]
    return "".join('<p class="stanza">' + "<br>".join(e(l) for l in b.splitlines()) + "</p>" for b in blocks)

def stanza_list(text):
    return [b.strip("\n") for b in re.split(r"\n\s*\n", text.strip()) if b.strip()]

def yt(id_):
    return f"https://youtu.be/{id_}" if id_ else YT_CHANNEL

def t(song, lang):
    return song["title_" + lang]

def base_title(song, lang):
    return re.split(r" — ", t(song, lang))[0]

PERSON_ID = SITE + "/#person"

def jsonld(lang, page):
    """Schema.org JSON-LD: Person on every page, WebSite on the home page,
    Book entries on the home and poems pages. Each node is its own <script>
    block, linked by @id."""
    ko = lang == "ko"
    person = {
        "@context": "https://schema.org", "@type": "Person", "@id": PERSON_ID,
        "name": "등대시인 유현" if ko else "Yoo Hyeon",
        "alternateName": [n for n in ["등대시인 유현", "Yoo Hyeon", "유현", "Flowsophia", "등대시인유현",
                          "Flowsophia Yoo Hyeon", "Lighthouse Poet Yoo Hyeon", "Yoo Hyun", "유정권", "CheongKwon Yu"]
                          if n != ("등대시인 유현" if ko else "Yoo Hyeon")],
        "url": SITE + "/",
        "image": SITE + "/assets/img/face-poet.jpg",
        "jobTitle": ["시인", "팩티브코리아 대표"] if ko else ["Poet", "CEO, Pactive Korea"],
        "description": ("깨어 있는 등대를 상징으로 희망과 사유를 노래하는 시인. 필명 Flowsophia(흐름+지혜)." if ko else
                        "The Lighthouse Poet, writing of hope and reflection with the wakeful lighthouse as his emblem. Pen name Flowsophia (Flow + Sophia)."),
        "worksFor": {"@type": "Organization", "name": "Pactive Korea", "url": "https://www.pactivekorea.com"},
        "sameAs": [AMAZON_AUTHOR, YT_CHANNEL, BLOG, "https://medium.com/@flowsophia", "https://blog.naver.com/cloeren",
                   "https://www.epactive.com", "https://www.neipclova.com"],
    }
    nodes = [person]
    if page == "index.html":
        nodes.append({
            "@context": "https://schema.org", "@type": "WebSite", "@id": SITE + "/#website",
            "url": SITE + "/", "name": "Flowsophia", "alternateName": ["등대시인 유현", "Flowsophia — Yoo Hyeon, Lighthouse Poet"],
            "inLanguage": ["en", "ko"],
            "description": ("깨어 있는 등대를 상징으로 희망과 사유를 노래하는 등대시인 유현(Flowsophia)의 공식 웹사이트입니다." if ko else
                            "Official website of Yoo Hyeon (Flowsophia), the Lighthouse Poet, who writes of hope and reflection with the wakeful lighthouse as his emblem."),
            "publisher": {"@id": PERSON_ID}, "author": {"@id": PERSON_ID},
        })
    if page in ("index.html", "poems.html"):
        nodes.append({
            "@context": "https://schema.org", "@type": "Book", "@id": SITE + "/#book-whose-life-the-light-reaches",
            "name": "빛은 누구의 삶에 닿는가" if ko else "Whose Life the Light Reaches: 69 Songs That Became Poems",
            "alternateName": "Whose Life the Light Reaches: 69 Songs That Became Poems" if ko else "빛은 누구의 삶에 닿는가",
            "author": {"@id": PERSON_ID}, "isbn": "9798151838832", "bookFormat": "https://schema.org/Paperback",
            "numberOfPages": 304, "inLanguage": ["ko", "en"], "datePublished": "2026-12-13",
            "publisher": {"@type": "Organization", "name": "Independently published"},
            "image": SITE + "/assets/img/book2.jpg", "url": AMAZON2,
        })
        nodes.append({
            "@context": "https://schema.org", "@type": "Book", "@id": SITE + "/#book-lighthouse-fled-to-the-mountain",
            "name": "산으로 간 등대" if ko else "The Lighthouse That Fled to the Mountain: A Collection of Poetry",
            "alternateName": "The Lighthouse That Fled to the Mountain" if ko else "산으로 간 등대",
            "author": {"@id": PERSON_ID}, "isbn": "9798193875598", "bookFormat": "https://schema.org/Paperback",
            "numberOfPages": 46, "datePublished": "2026-08-25",
            "publisher": {"@type": "Organization", "name": "Independently published"},
            "image": SITE + "/assets/img/book.jpg", "url": "https://www.amazon.com/dp/B0HGRY9318",
        })
    return "\n".join('<script type="application/ld+json">' + json.dumps(n, ensure_ascii=False, indent=1) + "</script>" for n in nodes)

def head(L, page_title, desc, page, prefix):
    other_href = (("ko/" if L["lang"] == "en" else "../") + page)
    canon = SITE + ("/" if L["lang"] == "en" else "/ko/") + ("" if page == "index.html" else page)
    alt_en = SITE + "/" + ("" if page == "index.html" else page)
    alt_ko = SITE + "/ko/" + ("" if page == "index.html" else page)
    ld_html = jsonld(L["lang"], page)
    return f"""<!DOCTYPE html>
<html lang="{L['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(page_title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="en" href="{alt_en}">
<link rel="alternate" hreflang="ko" href="{alt_ko}">
<link rel="alternate" hreflang="x-default" href="{alt_en}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(page_title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}/assets/img/hero.jpg">
<meta property="og:url" content="{canon}">
<meta name="theme-color" content="#0B1722">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Gowun+Batang:wght@400;700&family=IBM+Plex+Sans+KR:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{prefix}assets/site.css">
{ld_html}
</head>
<body>
<a class="skip" href="#main">{L['skip']}</a>
<header class="site-head"><div class="wrap head-row">
<a class="brand" href="index.html">{LOGO}<span><b>Flowsophia</b><small>{e(L['brand_sub'])}</small></span></a>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav">{L['menu']}</button>
<nav class="nav" id="nav" aria-label="Main">
{''.join(f'<a href="{h}"' + (' aria-current="page"' if h == page else '') + f'>{e(lbl)}</a>' for h, lbl in L['nav'])}
<a class="lang" href="{other_href}" hreflang="{L['other']}" lang="{L['other']}" aria-label="{e(L['other_aria'])}">{L['other_label']}</a>
</nav></div></header>
<main id="main">
"""

def foot(L, prefix):
    pages = L["nav"]
    return f"""</main>
<footer class="site-foot"><div class="wrap">
<div class="foot-grid">
<div><h4>Flowsophia</h4><p class="muted" style="font-size:var(--s-1)">{e(L['tagline'])}</p></div>
<div><h4>{L['f_explore']}</h4><ul>{''.join(f'<li><a href="{h}">{e(l)}</a></li>' for h, l in pages)}</ul></div>
<div><h4>{L['f_listen']}</h4><ul>
<li><a href="{YT_CHANNEL}">YouTube @flowsophia</a></li>
<li><a href="{BLOG}">{L['blog_lbl']}</a></li>
<li><a href="{AMAZON2}">Amazon — {e(L['nb_title'])}</a></li>
<li><a href="{AMAZON}">Amazon — {e(L['book_title'])}</a></li>
<li><a href="{AMAZON_AUTHOR}">Amazon — {'저자 페이지' if L['lang']=='ko' else 'Author page'}</a></li></ul></div>
<div><h4>{L['f_ventures']}</h4><ul>
<li><a href="https://www.pactivekorea.com">Pactive Korea</a></li>
<li><a href="https://www.epactive.com">ePactive</a></li>
<li><a href="https://www.neipclova.com">NEIPCLOVA</a></li></ul></div>
</div>
<div class="fine"><span>{e(L['rights'])}</span><span>{e(L['credits'])}</span></div>
</div></footer>
<script src="{prefix}assets/site.js"></script>
</body>
</html>
"""

def img(prefix, name, alt, cls="", loading="lazy"):
    return f'<img src="{prefix}assets/img/{name}" alt="{e(alt)}" loading="{loading}"' + (f' class="{cls}"' if cls else "") + ">"

# ---------------------------------------------------------------- pages
def page_index(L, prefix):
    lg = L["lang"]
    o = head(L, L["site_title"], L["desc"], "index.html", prefix)
    o += f"""<section class="hero" aria-labelledby="hero-title">
{img(prefix, 'hero.jpg', 'A lighthouse and a stone castle above the sea at sunset' if lg=='en' else '해 질 녘 바다 위의 등대와 성', loading='eager')}
<div class="wrap"><div class="hero-copy">
<p class="eyebrow">{e(L['hero_eyebrow'])}</p>
<h1 id="hero-title">{e(L['name'])}<span>{e(L['hero_sub'])}</span></h1>
<p class="tagline">{e(L['tagline'])}</p>
<div class="btns"><a class="btn" href="poems.html">{e(L['cta_poems'])}</a><a class="btn ghost" href="songs.html">{e(L['cta_songs'])}</a></div>
</div></div></section>

<section id="about"><div class="wrap about">
<div><p class="eyebrow">{e(L['about_eyebrow'])}</p><h2 style="font-size:var(--s3);margin-bottom:22px">{e(L['about_title'])}</h2>
<p class="lede">{e(L['about_p1'])}</p><p class="lede">{e(L['about_p2'])}</p>
<ul class="facts">{''.join(f'<li>{e(f)}</li>' for f in L['facts'])}</ul></div>
<figure>{img(prefix, 'travel.jpg', 'Yoo Hyeon at an airport terminal' if lg=='en' else '공항 터미널의 유현')}<figcaption>{e(L['about_cap'])}</figcaption></figure>
</div></section>

<section class="alt" id="faces"><div class="wrap">
<div class="sec-head"><p class="eyebrow">{e(L['faces_eyebrow'])}</p><h2>{e(L['faces_title'])}</h2><p>{e(L['faces_sub'])}</p></div>
<div class="faces">"""
    for i, (im, en_t, ko_t, en_p, ko_p) in enumerate(FACES):
        title = en_t if lg == "en" else ko_t
        o += f'<article class="face{" wide" if i == 6 else ""}">{img(prefix, im, title)}<div class="body"><span class="num">{NUMERALS[i]}</span><h3>{e(title)}</h3><p>{e(en_p if lg=="en" else ko_p)}</p></div></article>'
    o += f"""</div></div></section>

<section id="aquila"><div class="wrap aquila">
<figure>{img(prefix, 'aquila.jpg', 'Character sheet of Aquila Sophia, a silver eagle with a red scarf and a four-leaf clover' if lg=='en' else '은빛 독수리 아킬라 소피아 캐릭터 시트')}</figure>
<div><p class="eyebrow">{e(L['aq_eyebrow'])}</p><p class="quote">{e(L['aq_quote'])}</p>
<p class="muted" style="margin-top:18px">{e(L['aq_text'])}</p>
<div class="palette" aria-hidden="true"><i style="background:#E9E7E3"></i><i style="background:#C9CCD0"></i><i style="background:#D4AF6A"></i><i style="background:#7E1F33"></i><i style="background:#FFFFFF"></i><i style="background:#1F6B45"></i></div>
<div class="btns"><a class="btn ghost" href="{yt('MFjaSmKMXuw')}">{e(L['aq_link'])}</a></div></div>
</div></section>

<section class="alt" id="ventures"><div class="wrap">
<div class="sec-head"><p class="eyebrow">{e(L['v_eyebrow'])}</p><h2>{e(L['v_title'])}</h2><p>{e(L['v_sub'])}</p></div>
<div class="ventures">"""
    for cls, en_n, ko_n, en_r, ko_r, url, host, en_d, ko_d in VENTURES:
        o += f'<article class="venture {cls}"><span class="role">{e(en_r if lg=="en" else ko_r)}</span><h3>{e(en_n if lg=="en" else ko_n)}</h3><p>{e(en_d if lg=="en" else ko_d)}</p><a class="go" href="{url}">{e(L["visit"])} {host} →</a></article>'
    feat = FULL["deep-light"]
    st = stanza_list(feat[lg + "_poem"])
    excerpt = "\n\n".join(st[4:6])
    o += f"""</div></div></section>

<section id="poem"><div class="wrap poem-feature">
<figure>{img(prefix, 'poet-poster.jpg', 'Poster of the Lighthouse Poet holding a notebook by a lighthouse at sunset' if lg=='en' else '해 질 녘 등대 앞에서 수첩을 든 등대시인 포스터')}</figure>
<div><p class="eyebrow">{e(L['pf_eyebrow'])}</p><h2 style="font-size:var(--s3);margin-bottom:24px">{e(base_title(feat, lg))}</h2>
<div class="poem">{stanzas(excerpt)}</div>
<div class="btns"><a class="btn" href="poems.html#{feat['id']}">{e(base_title(feat, lg))} →</a><a class="btn ghost" href="poems.html">{e(L['pf_more'])}</a></div></div>
</div></section>

<section class="alt" id="songs"><div class="wrap">
<div class="sec-head"><p class="eyebrow">{e(L['new_songs'])}</p><h2>{e(L['songs_title'])}</h2><p>{e(L['songs_sub'])}</p></div>
<div class="song-strip">"""
    for sid in LATEST:
        s = ALL[sid]
        o += f'<a class="song-tile" href="{yt(s["youtube"]) if s.get("youtube") else "songs.html#" + sid}"><span class="play">{PLAY}</span><b>{e(base_title(s, lg))}</b><small>{e(s["genre_" + lg])}</small></a>'
    o += f"""</div>
<div class="btns"><a class="btn" href="songs.html">{e(L['all_songs'])}</a><a class="btn ghost" href="{YT_CHANNEL}">{e(L['channel'])}</a></div>
</div></section>

<section id="new-book"><div class="wrap book">
<figure><a href="{AMAZON2}">{img(prefix, 'book2.jpg', 'Book cover: Whose Life the Light Reaches' if lg=='en' else '시집 『빛은 누구의 삶에 닿는가』 표지')}</a></figure>
<div><p class="eyebrow">{e(L['nb_eyebrow'])}</p><h2 style="font-size:var(--s3);margin-bottom:6px">{e(L['nb_title'])}</h2>
<p class="alt-title" lang="{L['other']}" style="margin-bottom:18px">{e(L['nb_alt'])}</p>
<p class="quote" style="font-size:var(--s2);margin-bottom:18px">{e(L['nb_quote'])}</p>
<p class="lede">{e(L['nb_text'])}</p>
<div class="btns"><a class="btn" href="{AMAZON2}">{e(L['nb_btn'])}</a><a class="btn ghost" href="poems.html#poems2026">{e(L['cta_poems'])}</a></div></div>
</div></section>

<section class="alt" id="book"><div class="wrap book">
<figure><a href="{AMAZON}">{img(prefix, 'book.jpg', 'Book cover: The Lighthouse That Fled to the Mountain' if lg=='en' else '시집 『산으로 간 등대』 표지')}</a></figure>
<div><p class="eyebrow">{e(L['book_eyebrow'])}</p><h2 style="font-size:var(--s3);margin-bottom:18px">{e(L['book_title'])}</h2>
<p class="quote" style="font-size:var(--s2);margin-bottom:18px">{e(L['book_quote'])}</p>
<p class="lede">{e(L['book_text'])}</p>
<div class="btns"><a class="btn" href="{AMAZON}">{e(L['book_btn'])}</a><a class="btn ghost" href="poems.html">{e(L['cta_poems'])}</a></div></div>
</div></section>

<section class="alt" id="gallery"><div class="wrap">
<div class="sec-head"><p class="eyebrow">{e(L['gal_eyebrow'])}</p><h2>{e(L['gal_title'])}</h2></div>
<div class="gallery">
<figure class="g1">{img(prefix, 'g-ride.jpg', 'Riding a coastal road toward a lighthouse' if lg=='en' else '등대를 향해 해안 도로를 달리는 모습')}</figure>
<figure class="g2">{img(prefix, 'g-face.jpg', 'Portrait in golden light with a lighthouse behind' if lg=='en' else '등대를 뒤로한 황금빛 초상')}</figure>
<figure class="g3">{img(prefix, 'futurist.jpg', 'The poet walking with a robot companion' if lg=='en' else '로봇 친구와 함께 걷는 시인')}</figure>
<figure class="g4">{img(prefix, 'g-garden.jpg', 'Walking with a book through a garden of light, among angels and musicians' if lg=='en' else '천사와 악사들 사이, 책을 들고 빛의 정원을 걷는 시인')}</figure>
<figure class="g5">{img(prefix, 'g-gallery.jpg', 'Playing with dogs in a gallery' if lg=='en' else '갤러리에서 강아지들과 뛰노는 모습')}</figure>
</div></div></section>

<section class="band" id="contact-cta">{img(prefix, 'fountain.jpg', '')}
<div class="wrap"><div class="sec-head" style="margin-bottom:0"><h2>{e(L['cta_title'])}</h2><p>{e(L['cta_text'])}</p>
<div class="btns"><a class="btn" href="contact.html">{e(L['cta_btn'])}</a><a class="btn ghost" href="speaking.html#request">{e(speaking.SP[lg]['home_cta'])}</a></div></div></div></section>
"""
    return o + foot(L, prefix)

def page_poems(L, prefix):
    lg, ot = L["lang"], L["other"]
    o = head(L, L["poems_doc"], L["poems_sub"], "poems.html", prefix)
    o += f"""<section><div class="wrap">
<div class="sec-head"><h1 style="font-size:var(--s4)">{e(L['poems_title'])}</h1><p>{e(L['poems_sub'])}</p>
<div class="toc"><a href="#collection">{e(L['part1'])}</a>{''.join(f'<a href="#{sid}">{e(base_title(FULL[sid], lg))}</a>' for sid in POEM_ORDER)}</div></div>

<div id="collection" class="sec-head" style="margin-top:24px"><p class="eyebrow">I</p><h2>{e(L['part1'])}</h2><p>{e(L['part1_sub'])}</p></div>
<div class="collection">"""
    for i, (ko_t, en_t, ko_d, en_d) in enumerate(COLLECTION, 1):
        main_t, sub_t = (en_t, ko_t) if lg == "en" else (ko_t, en_t)
        dd = COLL_DETAIL[i - 1]
        open_main = dd["open_" + lg].replace("...", "…")
        open_other = dd["open_" + ot].replace("...", "…")
        o += (f'<article class="col-item" id="c{i}"><span class="n">{i:02d}</span><h3>{e(main_t)}</h3><span class="alt-title" lang="{ot}">{e(sub_t)}</span>'
              f'<p>{e(dd["intro_" + lg])}</p><div class="poem excerpt">{stanzas(open_main)}</div>'
              f'<details><summary>{e(L["other_poem"])}</summary><div class="poem" lang="{ot}">{stanzas(open_other)}</div></details></article>')
    o += f"""</div>
<div class="btns"><a class="btn" href="{AMAZON}">{e(L['read_book'])}</a></div>

<div id="poems2026" class="sec-head" style="margin-top:clamp(56px,8vw,96px)"><p class="eyebrow">II</p><h2>{e(L['part2'])}</h2><p>{e(L['part2_sub'])}</p>
<div class="btns"><a class="btn" href="{AMAZON2}">{e(L['nb_in_book'])} →</a></div></div>
"""
    for sid in POEM_ORDER:
        s = FULL[sid]
        sub = t(s, lg).split(" — ", 1)
        o += f"""<article class="poem-card" id="{sid}">
<div class="meta"><h3>{e(sub[0])}</h3>{f'<span class="sub">{e(sub[1])}</span>' if len(sub) > 1 else ''}
<span class="sub" lang="{ot}">{e(base_title(s, ot))}</span>
<span class="sub">{e(L['from_song'])}: <a href="songs.html#{sid}">{e(base_title(s, lg))}</a></span>{f'<span class="origin">{e(L["origin_poem_note"])}</span>' if s.get("origin") == "lyrics" else ''}
<div class="links">{f'<a class="chip yt" href="{yt(s.get("youtube"))}">{e(L["listen"])}</a>'}<a class="chip" href="songs.html#{sid}">{e(L['lyrics_link'])}</a></div></div>
<div><div class="poem">{stanzas(s[lg + '_poem'])}</div>
<details><summary>{e(L['other_poem'])}</summary><div class="poem" lang="{ot}">{stanzas(s[ot + '_poem'])}</div></details></div>
</article>"""
    o += "</div></section>"
    return o + foot(L, prefix)

def page_songs(L, prefix):
    lg, ot = L["lang"], L["other"]
    o = head(L, L["songs_doc"], L["songs_page_sub"], "songs.html", prefix)
    o += f"""<section><div class="wrap">
<div class="sec-head"><h1 style="font-size:var(--s4)">{e(L['songs_eyebrow'])}</h1><p>{e(L['songs_page_sub'])}</p>
<p class="muted" style="font-size:var(--s-1)">{e(L['songs_sub'])}</p>
<div class="toc">{''.join(f'<a href="#s-{k}">{e(en if lg=="en" else ko)}</a>' for k, en, ko, _ in SERIES)}</div></div>
"""
    for key, en, ko, ids in SERIES:
        o += f'<div class="series" id="s-{key}"><h3>{e(en if lg=="en" else ko)}</h3>'
        for sid in ids:
            s = ALL[sid]
            links = f'<a class="chip yt" href="{yt(s.get("youtube"))}">▶ {e(L["watch"] if s.get("youtube") else L["channel"])}</a>'
            if s.get("full"):
                links += f'<a class="chip" href="poems.html#{sid}">{e(L["poem_link"])}</a>'
            if s.get("blog"):
                links += f'<a class="chip" href="{s["blog"]}">{e(L["blog_link"])}</a>'
            o += f"""<article class="song" id="{sid}"><div class="meta">
<h4><a href="{yt(s.get('youtube'))}" style="color:inherit;text-decoration:none">{e(t(s, lg))}</a></h4>
<span class="alt-title" lang="{ot}">{e(t(s, ot))}</span><span class="genre">{e(s['genre_' + lg])}</span>{f'<span class="origin">{e(L["origin_lyrics_note"])}</span>' if s.get("origin") == "poem" else ''}
<div class="links">{links}</div></div><div>"""
            if s.get("full"):
                st = stanza_list(s[lg + "_lyrics"])
                o += f'<div class="poem">{stanzas(st[0])}</div>'
                if len(st) > 1:
                    o += f'<details><summary>{e(L["full_lyrics"])}</summary><div class="poem">{stanzas((chr(10)*2).join(st[1:]))}</div></details>'
                o += f'<details><summary>{e(L["other_lyrics"])}</summary><div class="poem" lang="{ot}">{stanzas(s[ot + "_lyrics"])}</div></details>'
            else:
                o += f'<p class="pending">{e(L["pending"])}</p>'
            o += "</div></article>"
        o += "</div>"
    o += "</div></section>"
    return o + foot(L, prefix)

def page_contact(L, prefix):
    lg = L["lang"]
    o = head(L, L["contact_doc"], L["contact_sub"], "contact.html", prefix)
    codes = [("+82", "🇰🇷 +82"), ("+1", "🇺🇸 +1"), ("+81", "🇯🇵 +81"), ("+86", "🇨🇳 +86"), ("+49", "🇩🇪 +49"), ("+44", "🇬🇧 +44"), ("+33", "🇫🇷 +33"), ("+39", "🇮🇹 +39"), ("+84", "🇻🇳 +84"), ("+62", "🇮🇩 +62"), ("+65", "🇸🇬 +65"), ("+91", "🇮🇳 +91"), ("+971", "🇦🇪 +971"), ("other", "Other" if lg == "en" else "기타")]
    o += f"""<section><div class="wrap">
<div class="sec-head"><h1 style="font-size:var(--s4)">{e(L['contact_title'])}</h1><p>{e(L['contact_sub'])}</p></div>
<div class="contact-grid">
<form id="inquiry" novalidate>
<fieldset class="field" style="border:0;padding:0;margin:0"><legend class="legend">{e(L['f_type'])}<span class="req">*</span></legend>
<div class="types">{''.join(f'<label><input type="radio" name="type" id="type-{i}" value="{e(tp)}" required> {e(tp)}</label>' for i, tp in enumerate(L['types']))}</div></fieldset>
<div class="row2">
<div class="field"><label for="f-name">{e(L['f_name'])}<span class="req">*</span></label><input id="f-name" name="name" autocomplete="name" required></div>
<div class="field"><label for="f-org">{e(L['f_org'])}</label><input id="f-org" name="org" autocomplete="organization"></div>
</div>
<div class="row2">
<div class="field"><label for="f-email">{e(L['f_email'])}<span class="req">*</span></label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
<div class="field"><label for="f-phone">{e(L['f_phone'])}</label><div class="phone"><select id="f-cc" name="cc" aria-label="Country code">{''.join(f'<option value="{v}">{l}</option>' for v, l in codes)}</select><input id="f-phone" name="phone" type="tel" autocomplete="tel-national"></div></div>
</div>
<div class="field"><label for="f-lang">{e(L['f_lang'])}</label><select id="f-lang" name="reply_lang">{''.join(f'<option>{e(x)}</option>' for x in L['f_langs'])}</select></div>
<div class="field"><label for="f-msg">{e(L['f_msg'])}<span class="req">*</span></label><textarea id="f-msg" name="message" required></textarea></div>
<input type="text" name="website" id="f-website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true">
<label class="consent" for="f-consent"><input type="checkbox" id="f-consent" name="consent" value="yes" required> <span>{e(L['f_consent'])}<span class="req">*</span></span></label>
<p class="privacy">{e(L['f_privacy'])}</p>
<div><button class="btn" type="submit">{e(L['f_send'])}</button></div>
<div id="form-status" class="status" role="status" aria-live="polite"></div>
</form>
<aside>
<div class="card"><h3>{e(speaking.SP[lg]['contact_card_h'])}</h3><p class="muted" style="font-size:var(--s-1)">{e(speaking.SP[lg]['contact_card_p'])}</p><a href="speaking.html#request">{e(speaking.SP[lg]['contact_card_a'])}</a></div>
<div class="card"><h3>{e(L['direct'])}</h3>
<div class="channel"><div><span>{e(L['email_lbl'])}</span><br><strong>{EMAIL}</strong></div><button class="copy" type="button" data-copy="{EMAIL}">{e(L['copy'])}</button></div>
<div class="channel"><div><span>{e(L['wa_lbl'])}</span><br><strong><a href="{WA_LINK}">{WHATSAPP}</a></strong></div><button class="copy" type="button" data-copy="{WHATSAPP}">{e(L['copy'])}</button></div>
<div class="channel"><div><span>{e(L['yt_lbl'])}</span><br><strong><a href="{YT_CHANNEL}">@flowsophia</a></strong></div></div>
<div class="channel"><div><span>{e(L['blog_lbl'])}</span><br><strong><a href="{BLOG}">blog.naver.com/flowsophia</a></strong></div></div>
</div>
<div class="card"><h3>{e(L['hours'])}</h3><p class="muted" style="font-size:var(--s-1)">{e(L['hours_text'])}</p></div>
<div class="card"><h3>{e(L['biz'])}</h3>
<div class="channel"><div><span>{e(L['biz_pk'])}</span><br><strong>innovation@pactivekorea.com</strong><br><span>+82 2-438-0287 · <a href="https://www.pactivekorea.com">pactivekorea.com</a></span></div><button class="copy" type="button" data-copy="innovation@pactivekorea.com">{e(L['copy'])}</button></div>
<div class="channel"><div><span>{e(L['biz_ep'])}</span><br><strong>Hyeon@epactive.com</strong><br><span><a href="https://www.epactive.com">epactive.com</a></span></div><button class="copy" type="button" data-copy="Hyeon@epactive.com">{e(L['copy'])}</button></div>
<div class="channel"><div><span>NEIPCLOVA</span><br><span><a href="https://www.neipclova.com">neipclova.com</a></span></div></div>
<p class="muted" style="font-size:var(--s-1)">{e(L['office'])}</p>
</div>
</aside></div></div></section>"""
    return o + foot(L, prefix)

def main():
    for lg, sub, prefix in (("en", "", ""), ("ko", "ko", "../")):
        L = S[lg]
        d = os.path.join(OUT, sub)
        os.makedirs(d, exist_ok=True)
        for name, fn in (("index.html", page_index), ("poems.html", page_poems), ("songs.html", page_songs), ("contact.html", page_contact)):
            open(os.path.join(d, name), "w", encoding="utf-8").write(fn(L, prefix))
        open(os.path.join(d, "speaking.html"), "w", encoding="utf-8").write(
            speaking.page_speaking(L, prefix, head, foot, img, e, EMAIL, WHATSAPP, WA_LINK))
    urls = []
    for p in ("", "poems.html", "songs.html", "speaking.html", "contact.html"):
        urls += [f"{SITE}/{p}", f"{SITE}/ko/{p}"]
    open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    print("songs with full text:", len(FULL), "| link-only:", len(LINK_ONLY))

if __name__ == "__main__":
    main()
