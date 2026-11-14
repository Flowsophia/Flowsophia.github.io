/* Flowsophia site script: mobile menu, copy buttons, inquiry form.
   To deliver inquiries straight to your inbox, create a free form endpoint
   (for example Formspree or Getform) and paste its URL below.
   Leave it empty and the form prepares an e-mail instead. */
const FORM_ENDPOINT = "https://api.web3forms.com/submit";
const FORM_KEY = "a703d188-3380-42bf-a43f-d698fed6af10"; // Web3Forms key already used on the current flowsophia.com contact pages
const INBOX = "asiafield@msn.com";

(function () {
  const ko = document.documentElement.lang === "ko";
  const T = ko ? {
    copied: "복사됨", copy: "복사",
    need: "필수 항목(이름, 이메일, 문의 유형, 내용)과 개인정보 동의를 확인해 주세요.",
    badEmail: "이메일 주소 형식을 확인해 주세요.",
    sending: "보내는 중…",
    sent: "문의가 접수되었습니다. 영업일 기준 2~3일 안에 답장드리겠습니다.",
    failed: "전송하지 못했습니다. 아래 내용을 복사해 이메일로 보내 주세요.",
    ready: "아래 버튼으로 이메일 앱을 열거나, 내용을 복사해 " + INBOX + " 으로 보내 주세요. 아직 전송된 것은 아닙니다.",
    open: "이메일 앱에서 열기", copyMsg: "내용 복사",
    subjectPrefix: "[Flowsophia 문의]"
  } : {
    copied: "Copied", copy: "Copy",
    need: "Please fill in your name, e-mail, inquiry type and message, and tick the privacy consent.",
    badEmail: "Please check the e-mail address.",
    sending: "Sending…",
    sent: "Thank you. Your inquiry has been received; expect a reply within two to three business days.",
    failed: "The message could not be sent. Please copy it below and e-mail it instead.",
    ready: "Open it in your e-mail app, or copy the text and send it to " + INBOX + ". Nothing has been sent yet.",
    open: "Open in e-mail app", copyMsg: "Copy message",
    subjectPrefix: "[Flowsophia inquiry]"
  };

  // mobile menu
  const btn = document.querySelector(".menu-btn");
  const nav = document.getElementById("nav");
  if (btn && nav) {
    btn.addEventListener("click", () => {
      const open = nav.classList.toggle("open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
    });
    nav.querySelectorAll("a").forEach(a => a.addEventListener("click", () => {
      nav.classList.remove("open"); btn.setAttribute("aria-expanded", "false");
    }));
  }

  async function copyText(text, el) {
    try {
      await navigator.clipboard.writeText(text);
      if (el) { const o = el.textContent; el.textContent = T.copied; setTimeout(() => el.textContent = o, 1600); }
    } catch (e) {
      const r = document.createRange();
      const tgt = el && el.previousElementSibling;
      if (tgt) { r.selectNodeContents(tgt); const s = getSelection(); s.removeAllRanges(); s.addRange(r); }
    }
  }
  document.querySelectorAll("[data-copy]").forEach(b => b.addEventListener("click", () => copyText(b.dataset.copy, b)));

  // inquiry form
  const form = document.getElementById("inquiry");
  if (!form) return;
  const status = document.getElementById("form-status");
  const show = (html, err) => { status.innerHTML = html; status.className = "status show" + (err ? " err" : ""); status.scrollIntoView({ behavior: "smooth", block: "nearest" }); };
  const esc = s => s.replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

  form.addEventListener("submit", async (ev) => {
    ev.preventDefault();
    const d = Object.fromEntries(new FormData(form).entries());
    if (d.website) return; // spam trap
    if (!d.name || !d.email || !d.type || !d.message || !d.consent) { show(esc(T.need), true); return; }
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(d.email)) { show(esc(T.badEmail), true); return; }
    const phone = d.phone ? (d.cc + " " + d.phone) : "-";
    const subject = T.subjectPrefix + " " + d.type + " — " + d.name;
    const body = [
      (ko ? "이름" : "Name") + ": " + d.name,
      (ko ? "소속/직함" : "Organization / title") + ": " + (d.org || "-"),
      (ko ? "이메일" : "E-mail") + ": " + d.email,
      (ko ? "전화" : "Phone") + ": " + phone,
      (ko ? "문의 유형" : "Inquiry type") + ": " + d.type,
      (ko ? "희망 언어" : "Preferred language") + ": " + (d.reply_lang || "-"),
      "",
      d.message
    ].join("\n");

    if (FORM_ENDPOINT) {
      show(esc(T.sending));
      try {
        const res = await fetch(FORM_ENDPOINT, { method: "POST", headers: { "Accept": "application/json", "Content-Type": "application/json" }, body: JSON.stringify({ access_key: FORM_KEY, subject: subject, from_name: "flowsophia.com", name: d.name, email: d.email, phone: phone, organization: d.org || "", inquiry_type: d.type, reply_language: d.reply_lang || "", message: d.message }) });
        const data = await res.json().catch(() => ({}));
        if (res.ok && data.success !== false) { show(esc(T.sent)); form.reset(); return; }
        throw new Error(res.status);
      } catch (e) { /* fall through to manual */ }
      show(esc(T.failed) + "<pre>" + esc(subject + "\n\n" + body) + "</pre>", true);
      return;
    }
    const mailto = "mailto:" + INBOX + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
    show("<p>" + esc(T.ready) + "</p><div class=\"btns\" style=\"margin-top:14px\"><a class=\"btn\" href=\"" + mailto + "\">" + esc(T.open) + "</a><button type=\"button\" class=\"btn ghost\" id=\"copy-msg\">" + esc(T.copyMsg) + "</button></div><pre>" + esc("To: " + INBOX + "\n" + subject + "\n\n" + body) + "</pre>");
    const cm = document.getElementById("copy-msg");
    cm && cm.addEventListener("click", () => copyText("To: " + INBOX + "\n" + subject + "\n\n" + body, cm));
  });
})();
