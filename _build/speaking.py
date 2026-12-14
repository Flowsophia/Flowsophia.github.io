"""Speaking page (Talks / 강연) for flowsophia.com — content in EN and KO, and the page template."""

TALKS = {
 "en": [
  ("Whose Life the Light Reaches", "Book talk · poems and songs",
   "A talk concert built on the new collection: poems read aloud in Korean and English, the songs played on screen, and the story of how songs became poems again.",
   "Libraries, cultural centres, book clubs, company culture events", "60–90 minutes", ""),
  ("From Factory Floor to Lighthouse", "Career · humanities",
   "What thirty years of production lines and overseas commissioning taught an engineer about people, patience and meaning, and why he began to write poems.",
   "Employees, leadership forums, universities, career-change and retirement programmes", "60 minutes", ""),
  ("Writing with AI, Staying the Author", "Creativity · AI",
   "How he writes every word himself and uses AI tools for music, images and translation, and how to credit them honestly, shown step by step with his own songs.",
   "Writers, creators, teachers, corporate training", "90 minutes, or a 2-hour workshop", ""),
  ("Publish Your Book on Amazon", "Self-publishing · workshop",
   "A hands-on path from manuscript to Amazon paperback and Kindle: layout, cover, ISBN, pricing and review, drawn from publishing two bilingual poetry collections himself.",
   "Aspiring authors, seniors, one-person businesses, library programmes", "2–3 hour workshop", ""),
  ("Extrusion & Coating Technology Seminar", "Industry · technical",
   "For film and packaging manufacturers: extrusion coating die operation, thickness control, defects and scrap reduction, taught from thirty years on the line with Cloeren dies.",
   "Process engineers, operators, production managers", "Half day (about 4 hours), on site or in a classroom", "Arranged through Pactive Korea."),
 ],
 "ko": [
  ("빛은 누구의 삶에 닿는가", "북토크 · 시와 노래",
   "새 시집을 바탕으로 한 토크 콘서트입니다. 한국어와 영어로 시를 낭독하고, 노래를 화면으로 함께 들으며, 노래가 다시 시가 되기까지의 이야기를 나눕니다.",
   "도서관, 문화센터, 독서 모임, 기업 문화 행사", "60~90분", ""),
  ("공장에서 등대까지", "삶 · 인문",
   "30년 동안 생산 라인과 해외 시운전 현장에서 한 엔지니어가 배운 사람, 인내, 의미에 대하여. 그리고 그가 시를 쓰기 시작한 이유를 이야기합니다.",
   "기업 임직원, 리더십 포럼, 대학, 경력 전환·은퇴 준비 과정", "60분", ""),
  ("AI와 함께 쓰되, 작가로 남기", "창작 · AI",
   "노랫말은 모두 직접 쓰고 음악·이미지·번역에는 AI 도구를 쓰는 작업 방식, 그리고 AI 사용을 정직하게 밝히는 법을 자신의 노래로 하나씩 보여 줍니다.",
   "작가, 크리에이터, 교사, 기업 교육", "90분 또는 2시간 워크숍", ""),
  ("아마존에 내 책 올리기", "1인 출판 · 워크숍",
   "원고에서 아마존 종이책과 킨들 전자책까지. 편집, 표지, ISBN, 가격, 심사를 한·영 시집 두 권을 직접 낸 경험으로 안내합니다.",
   "예비 작가, 시니어, 1인 기업, 도서관 프로그램", "2~3시간 워크숍", ""),
  ("압출·코팅 기술 세미나", "산업 · 기술",
   "필름·포장 제조사를 위한 압출코팅 다이 운전, 두께 관리, 불량과 스크랩 줄이기. 클로렌 다이와 함께한 30년 현장 경험으로 가르칩니다.",
   "공정 엔지니어, 오퍼레이터, 생산 관리자", "반나절(약 4시간), 현장 또는 교육장", "팩티브코리아를 통해 진행합니다."),
 ],
}

SP = {
 "en": dict(
  doc="Talks — Yoo Hyeon (Flowsophia)", nav="Talks",
  desc="Book a talk by Yoo Hyeon (Flowsophia), the Lighthouse Poet: poetry and song talk concerts, career and humanities talks, AI and creativity, self-publishing workshops and extrusion technology seminars, in Korean or English.",
  eyebrow="Speaking", title="Talks by Yoo Hyeon",
  sub="Thirty years on the factory floor, a degree in physics and two collections of poems. Talks for companies, libraries, schools and industry, in Korean or English.",
  btn_req="Request a talk", btn_topics="See the topics",
  chips=["Korean & English", "In person or online", "40 minutes to half a day", "Korea and overseas"],
  photo_alt="Yoo Hyeon reading a poem aloud with a microphone and an open book", photo_cap="Poems read aloud, songs on screen.",
  t_eyebrow="Signature talks", t_title="Five talks",
  t_sub="Each talk can be shortened into a keynote or extended into a workshop, and shaped around your audience.",
  for_lbl="For", len_lbl="Length",
  f_eyebrow="Formats", f_title="Shaped to your event",
  formats=[("Keynote", "40–60 minutes. One message to open or close an event."), ("Lecture", "60–90 minutes, with questions and answers."),
           ("Workshop", "2–4 hours. Hands-on work in small groups."), ("Talk concert", "Poems read aloud with the songs on screen."),
           ("Online", "Zoom, Microsoft Teams or Google Meet.")],
  lang_note="Talks are given in Korean or English, and both languages can be used in one session.",
  p_eyebrow="For organizers", p_title="Speaker profile",
  p_sub="Copy this introduction for posters, programmes and the host’s introduction. High-resolution photos are sent on request.",
  bio_en_h="English bio", bio_ko_h="Korean bio (한국어 소개)",
  s_eyebrow="How it works", s_title="From request to event",
  steps=["Send the request form below, or e-mail us.", "Within two to three business days you receive available dates and a short proposal.",
         "We agree the topic, length, fee and logistics, and you receive the bio and photos for promotion.", "After the talk, slides or the reading list can be shared if you wish."],
  r_eyebrow="Request a talk", r_title="Request a talk",
  r_sub="Tell us about your event. Fields marked * are required; the rest can be decided together.",
  q_topic="Topic", custom="Custom topic",
  q_format="Format", format_opts=["Not sure yet", "Keynote", "Lecture", "Workshop", "Talk concert", "Technical seminar"],
  q_org="Organization", q_name="Contact person", q_title="Title / department", q_email="E-mail", q_phone="Phone", q_web="Website (optional)",
  q_date="Preferred date", q_date2="Alternative date", q_mode="Venue", mode_opts=["In person", "Online", "Not decided"],
  q_city="City / venue address", q_size="Audience size", size_opts=["Not sure", "Under 30", "30–100", "100–300", "Over 300"],
  q_aud="Audience", aud_ph="e.g. employees, students, the public",
  q_len="Length", len_opts=["Flexible", "40–60 minutes", "60–90 minutes", "2–4 hours", "Half day or more"],
  q_lang="Language", lang_opts=["Korean", "English", "Both"],
  q_budget="Budget / honorarium (optional)", budget_ph="e.g. to be discussed",
  q_msg="About the event", msg_ph="Purpose of the event, what you hope the audience takes away, and anything else we should know.",
  consent="I agree that my name, e-mail, phone number and organization are used only to reply to this request.",
  privacy="Collected: contact name, e-mail, phone (optional), organization. Purpose: replying to your request and arranging the talk. Kept until the arrangement is finished, and deleted within one year at the latest. You may decline, but then we cannot reply.",
  send="Send request",
  side_mail_h="Prefer e-mail?", side_good_h="Good to know",
  good=["Fees depend on format, length and travel; a quote comes with the proposal.", "If possible, please write at least four weeks before the event.",
        "A book signing can be arranged with the talk.", "Technical seminars can also be requested through Pactive Korea (innovation@pactivekorea.com)."],
  home_cta="Request a talk",
  contact_card_h="Booking a talk?", contact_card_p="The talk request form asks for the date, audience and format, so we can reply with a proposal.", contact_card_a="Go to the talk request form →",
 ),
 "ko": dict(
  doc="강연 — 등대시인 유현 (Flowsophia)", nav="강연",
  desc="등대시인 유현(Flowsophia)의 강연: 시와 노래 토크 콘서트, 삶과 인문 강연, AI와 창작, 1인 출판 워크숍, 압출·코팅 기술 세미나를 한국어와 영어로 진행합니다.",
  eyebrow="강연", title="등대시인 유현의 강연",
  sub="30년 산업 현장, 물리학, 그리고 두 권의 시집. 기업, 도서관, 학교, 산업 현장을 위한 강연을 한국어와 영어로 합니다.",
  btn_req="강연 요청하기", btn_topics="강연 주제 보기",
  chips=["한국어·영어", "대면·온라인", "40분부터 반나절까지", "전국·해외"],
  photo_alt="마이크를 들고 책을 펼쳐 시를 낭독하는 유현", photo_cap="시는 낭독으로, 노래는 화면으로.",
  t_eyebrow="대표 강연", t_title="다섯 가지 강연",
  t_sub="모든 강연은 짧은 기조강연으로 줄이거나 워크숍으로 늘릴 수 있고, 청중에 맞춰 다듬습니다.",
  for_lbl="대상", len_lbl="시간",
  f_eyebrow="진행 방식", f_title="행사에 맞춘 형식",
  formats=[("기조강연", "40~60분. 행사의 처음이나 끝을 여는 하나의 메시지."), ("강연", "60~90분. 질의응답 포함."),
           ("워크숍", "2~4시간. 소그룹으로 직접 해 보는 실습."), ("토크 콘서트", "시 낭독과 화면 속 노래."),
           ("온라인", "Zoom, Microsoft Teams, Google Meet.")],
  lang_note="한국어 또는 영어로 진행하며, 한 강연 안에서 두 언어를 함께 쓸 수도 있습니다.",
  p_eyebrow="주최 측을 위해", p_title="강사 소개",
  p_sub="포스터, 안내문, 사회자 소개에 그대로 쓰실 수 있습니다. 고해상도 프로필 사진은 요청하시면 보내 드립니다.",
  bio_en_h="영문 소개 (English bio)", bio_ko_h="한국어 소개",
  s_eyebrow="진행 절차", s_title="요청에서 강연까지",
  steps=["아래 요청서를 보내 주세요. 이메일도 좋습니다.", "영업일 기준 2~3일 안에 가능한 일정과 간단한 제안을 드립니다.",
         "주제, 시간, 강연료, 진행 방식을 정하고 홍보용 소개문과 사진을 드립니다.", "강연 뒤 원하시면 발표 자료나 낭독 목록을 공유합니다."],
  r_eyebrow="강연 요청", r_title="강연 요청서",
  r_sub="행사에 대해 알려 주세요. * 표시는 필수 항목이고, 나머지는 함께 정해도 됩니다.",
  q_topic="강연 주제", custom="맞춤 주제",
  q_format="형식", format_opts=["아직 미정", "기조강연", "강연", "워크숍", "토크 콘서트", "기술 세미나"],
  q_org="기관·단체명", q_name="담당자 이름", q_title="직함·부서", q_email="이메일", q_phone="전화", q_web="웹사이트 (선택)",
  q_date="희망 일자", q_date2="대체 일자", q_mode="진행 방식", mode_opts=["대면", "온라인", "미정"],
  q_city="도시·장소", q_size="예상 인원", size_opts=["미정", "30명 미만", "30~100명", "100~300명", "300명 이상"],
  q_aud="청중 구성", aud_ph="예: 임직원, 대학생, 시민",
  q_len="강연 시간", len_opts=["협의", "40~60분", "60~90분", "2~4시간", "반나절 이상"],
  q_lang="언어", lang_opts=["한국어", "영어", "두 언어"],
  q_budget="예산·강연료 (선택)", budget_ph="예: 협의",
  q_msg="행사 소개", msg_ph="행사 취지, 청중이 얻어 갔으면 하는 것, 그 밖에 알아야 할 점을 적어 주세요.",
  consent="이름, 이메일, 전화번호, 기관명을 이 요청에 회신하는 데에만 사용하는 데 동의합니다.",
  privacy="수집 항목: 담당자 이름, 이메일, 전화번호(선택), 기관명. 목적: 강연 요청 회신과 일정 협의. 보유 기간: 협의가 끝날 때까지, 늦어도 1년 안에 파기. 동의하지 않으실 수 있으나 그 경우 회신할 수 없습니다.",
  send="강연 요청 보내기",
  side_mail_h="이메일로 보내셔도 됩니다", side_good_h="미리 알아 두세요",
  good=["강연료는 형식, 시간, 이동 거리에 따라 정하며 제안과 함께 견적을 드립니다.", "가능하면 행사 4주 전까지 요청해 주세요.",
        "시집 사인회도 함께 협의할 수 있습니다.", "기술 세미나는 팩티브코리아(innovation@pactivekorea.com)로도 요청하실 수 있습니다."],
  home_cta="강연 요청하기",
  contact_card_h="강연을 요청하시나요?", contact_card_p="강연 요청서에 일정, 청중, 형식을 적어 주시면 바로 제안을 드릴 수 있습니다.", contact_card_a="강연 요청서로 가기 →",
 ),
}

BIO_EN = ("Yoo Hyeon (Flowsophia) is a lighthouse poet and the CEO of Pactive Korea, the exclusive Korean agent for Cloeren extrusion dies "
          "and feedblocks. He studied physics at Kyungnam University and has worked in plastics extrusion and multilayer film for thirty years. "
          "He is the author of the bilingual poetry collections The Lighthouse That Fled to the Mountain and Whose Life the Light Reaches (2026), "
          "and turns his poems into songs on YouTube.")
BIO_KO = ("등대시인 유현(Flowsophia)은 클로렌(Cloeren) 압출 다이·피드블록 한국 독점 에이전트인 팩티브코리아의 대표다. 경남대학교에서 물리학을 "
          "공부했고, 30년 동안 플라스틱 압출·다층필름 산업에 몸담아 왔다. 한·영 대역 시집 『산으로 간 등대』와 『빛은 누구의 삶에 닿는가』(2026)를 "
          "썼으며, 자신의 시를 노래로 만들어 유튜브에 발표하고 있다.")


def page_speaking(L, prefix, head, foot, img, e, EMAIL, WHATSAPP, WA_LINK):
    lg = L["lang"]; P = SP[lg]; T = TALKS[lg]
    codes = [("+82", "🇰🇷 +82"), ("+1", "🇺🇸 +1"), ("+81", "🇯🇵 +81"), ("+86", "🇨🇳 +86"), ("+84", "🇻🇳 +84"), ("+49", "🇩🇪 +49"),
             ("+44", "🇬🇧 +44"), ("+65", "🇸🇬 +65"), ("+62", "🇮🇩 +62"), ("+91", "🇮🇳 +91"), ("other", "Other" if lg == "en" else "기타")]
    opts = lambda xs: ''.join(f'<option>{e(x)}</option>' for x in xs)
    o = head(L, P["doc"], P["desc"], "speaking.html", prefix)
    # hero
    o += f"""<section><div class="wrap about">
<div><p class="eyebrow">{e(P['eyebrow'])}</p><h1 style="font-size:var(--s4);margin-bottom:20px">{e(P['title'])}</h1>
<p class="lede">{e(P['sub'])}</p>
<div class="btns" style="margin-top:26px"><a class="btn" href="#request">{e(P['btn_req'])}</a><a class="btn ghost" href="#topics">{e(P['btn_topics'])}</a></div>
<ul class="facts">{''.join(f'<li>{e(c)}</li>' for c in P['chips'])}</ul></div>
<figure>{img(prefix, 'face-poet.jpg', P['photo_alt'], loading='eager')}<figcaption>{e(P['photo_cap'])}</figcaption></figure>
</div></section>
"""
    # topics
    cards = ''
    for i, (ti, kind, desc, aud, ln, note) in enumerate(T):
        cards += (f'<article class="venture talk"><p class="role">{i+1:02d} · {e(kind)}</p><h3>{e(ti)}</h3><p>{e(desc)}</p>'
                  f'<dl class="tmeta"><div><dt>{e(P["for_lbl"])}</dt><dd>{e(aud)}</dd></div><div><dt>{e(P["len_lbl"])}</dt><dd>{e(ln)}</dd></div></dl>'
                  + (f'<p class="tnote">{e(note)}</p>' if note else '') +
                  f'<a class="go" href="#request" data-topic="{e(ti)}">{e(P["btn_req"])} →</a></article>')
    o += f"""<section class="alt" id="topics"><div class="wrap">
<div class="sec-head"><p class="eyebrow">{e(P['t_eyebrow'])}</p><h2>{e(P['t_title'])}</h2><p>{e(P['t_sub'])}</p></div>
<div class="ventures talks">{cards}</div></div></section>
"""
    # formats
    o += f"""<section id="formats"><div class="wrap">
<div class="sec-head"><p class="eyebrow">{e(P['f_eyebrow'])}</p><h2>{e(P['f_title'])}</h2></div>
<div class="fmts">{''.join(f'<div class="fmt"><h3>{e(h)}</h3><p>{e(t)}</p></div>' for h, t in P['formats'])}</div>
<p class="muted" style="margin-top:28px">{e(P['lang_note'])}</p></div></section>
"""
    # speaker profile
    bios = [(P['bio_ko_h'], BIO_KO, 'ko'), (P['bio_en_h'], BIO_EN, 'en')]
    if lg == 'en':
        bios.reverse()
    o += f"""<section class="alt" id="profile"><div class="wrap">
<div class="sec-head"><p class="eyebrow">{e(P['p_eyebrow'])}</p><h2>{e(P['p_title'])}</h2><p>{e(P['p_sub'])}</p></div>
<div class="bios">{''.join(f'<div class="card bio"><div class="bio-h"><h3>{e(h)}</h3><button class="copy" type="button" data-copy="{e(b)}">{e(L["copy"])}</button></div><p lang="{bl}">{e(b)}</p></div>' for h, b, bl in bios)}</div>
</div></section>
"""
    # process
    o += f"""<section id="process"><div class="wrap">
<div class="sec-head"><p class="eyebrow">{e(P['s_eyebrow'])}</p><h2>{e(P['s_title'])}</h2></div>
<ol class="steps">{''.join(f'<li>{e(s)}</li>' for s in P['steps'])}</ol></div></section>
"""
    # request form
    topics = [ti for ti, *_ in T] + [P['custom']]
    o += f"""<section class="alt" id="request"><div class="wrap">
<div class="sec-head"><p class="eyebrow">{e(P['r_eyebrow'])}</p><h2>{e(P['r_title'])}</h2><p>{e(P['r_sub'])}</p></div>
<div class="contact-grid">
<form id="talk-request" novalidate>
<fieldset class="field" style="border:0;padding:0;margin:0"><legend class="legend">{e(P['q_topic'])}<span class="req">*</span></legend>
<div class="types">{''.join(f'<label><input type="radio" name="topic" value="{e(tp)}" required> {e(tp)}</label>' for tp in topics)}</div></fieldset>
<div class="row2">
<div class="field"><label for="t-format">{e(P['q_format'])}</label><select id="t-format" name="format">{opts(P['format_opts'])}</select></div>
<div class="field"><label for="t-lang">{e(P['q_lang'])}</label><select id="t-lang" name="language">{opts(P['lang_opts'])}</select></div>
</div>
<div class="row2">
<div class="field"><label for="t-org">{e(P['q_org'])}<span class="req">*</span></label><input id="t-org" name="org" autocomplete="organization" required></div>
<div class="field"><label for="t-name">{e(P['q_name'])}<span class="req">*</span></label><input id="t-name" name="name" autocomplete="name" required></div>
</div>
<div class="row2">
<div class="field"><label for="t-title">{e(P['q_title'])}</label><input id="t-title" name="title" autocomplete="organization-title"></div>
<div class="field"><label for="t-email">{e(P['q_email'])}<span class="req">*</span></label><input id="t-email" name="email" type="email" autocomplete="email" required></div>
</div>
<div class="row2">
<div class="field"><label for="t-phone">{e(P['q_phone'])}</label><div class="phone"><select id="t-cc" name="cc" aria-label="Country code">{''.join(f'<option value="{v}">{l}</option>' for v, l in codes)}</select><input id="t-phone" name="phone" type="tel" autocomplete="tel-national"></div></div>
<div class="field"><label for="t-web">{e(P['q_web'])}</label><input id="t-web" name="web" type="url" inputmode="url" placeholder="https://"></div>
</div>
<div class="row2">
<div class="field"><label for="t-date">{e(P['q_date'])}<span class="req">*</span></label><input id="t-date" name="date" type="date" required></div>
<div class="field"><label for="t-date2">{e(P['q_date2'])}</label><input id="t-date2" name="date2" type="date"></div>
</div>
<div class="row2">
<div class="field"><label for="t-mode">{e(P['q_mode'])}</label><select id="t-mode" name="mode">{opts(P['mode_opts'])}</select></div>
<div class="field"><label for="t-city">{e(P['q_city'])}</label><input id="t-city" name="city" autocomplete="address-level2"></div>
</div>
<div class="row2">
<div class="field"><label for="t-size">{e(P['q_size'])}</label><select id="t-size" name="size">{opts(P['size_opts'])}</select></div>
<div class="field"><label for="t-aud">{e(P['q_aud'])}</label><input id="t-aud" name="audience" placeholder="{e(P['aud_ph'])}"></div>
</div>
<div class="row2">
<div class="field"><label for="t-len">{e(P['q_len'])}</label><select id="t-len" name="length">{opts(P['len_opts'])}</select></div>
<div class="field"><label for="t-budget">{e(P['q_budget'])}</label><input id="t-budget" name="budget" placeholder="{e(P['budget_ph'])}"></div>
</div>
<div class="field"><label for="t-msg">{e(P['q_msg'])}<span class="req">*</span></label><textarea id="t-msg" name="message" placeholder="{e(P['msg_ph'])}" required></textarea></div>
<input type="text" name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true">
<label class="consent" for="t-consent"><input type="checkbox" id="t-consent" name="consent" value="yes" required> <span>{e(P['consent'])}<span class="req">*</span></span></label>
<p class="privacy">{e(P['privacy'])}</p>
<div><button class="btn" type="submit">{e(P['send'])}</button></div>
<div id="talk-status" class="status" role="status" aria-live="polite"></div>
</form>
<aside>
<div class="card"><h3>{e(P['side_mail_h'])}</h3>
<div class="channel"><div><span>{e(L['email_lbl'])}</span><br><strong>{EMAIL}</strong></div><button class="copy" type="button" data-copy="{EMAIL}">{e(L['copy'])}</button></div>
<div class="channel"><div><span>{e(L['wa_lbl'])}</span><br><strong><a href="{WA_LINK}">{WHATSAPP}</a></strong></div><button class="copy" type="button" data-copy="{WHATSAPP}">{e(L['copy'])}</button></div>
</div>
<div class="card"><h3>{e(P['side_good_h'])}</h3><ul class="good">{''.join(f'<li>{e(g)}</li>' for g in P['good'])}</ul></div>
</aside></div></div></section>
"""
    return o + foot(L, prefix)
