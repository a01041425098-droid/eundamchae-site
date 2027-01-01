#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""은담채(비공개 미리보기) 정적 사이트 빌더.
data/products.json + tools/art.py → HTML·SVG·sitemap·llms.txt 일괄 생성.
실행: python3 tools/build.py
"""
import json, os, sys, html, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import art  # noqa: E402

D = json.load(open(os.path.join(ROOT, "data", "products.json"), encoding="utf-8"))
SITE = D["site"]
BASE = SITE["base"]
CATS = D["categories"]
CAT = {c["slug"]: c for c in CATS}
PRODUCTS = D["products"]
BY = {p["slug"]: p for p in PRODUCTS}
CAT_PRODUCTS = {c["slug"]: [p for p in PRODUCTS if p["cat"] == c["slug"]] for c in CATS}

TEL = SITE["tel"]
EMAIL = SITE["email"]
ADDR = SITE["address"]
COMPANY = SITE["company"]
BIZNO = SITE["bizno"]

DATE_NOTE = "2026년 9월 기준"
PRICE_LINE = "별도 문의 · 급여 적용 여부 확인"
FOOD_PRICE_LINE = "별도 문의"


def is_food(p):
    """식품(한 끼 돌봄) 분류 여부 — 복지용구와 표기·문구를 나눈다."""
    return CAT[p["cat"]].get("group") == "food"


def price_line(p):
    return FOOD_PRICE_LINE if is_food(p) else PRICE_LINE


def kind_of(p):
    return p.get("kind") or p.get("gosi", "")

CHECKLIST = [
    "어르신이 장기요양 인정을 받으셨는지 확인하세요. 인정서에 적힌 등급을 함께 봅니다.",
    "복지용구 연간 한도(2026년 기준 160만 원) 안에 남은 금액이 있는지 확인하세요.",
    "공단이 지정한 복지용구사업소인지 확인하세요. 급여는 지정 사업소에서만 이용할 수 있습니다.",
    "본인부담률(15%·9%·6%·0%) 중 어디에 해당하는지 확인하세요. 등급과 감경 여부에 따라 달라집니다.",
]

HOME_FAQ = [
    ("가격이 왜 '별도 문의'로 적혀 있나요?",
     "품목마다 고시 급여가와 본인부담률, 설치·배송 조건이 달라 확인하지 않은 숫자는 적지 않습니다. 상담 때 급여 적용 여부와 함께 정확히 안내해 드립니다."),
    ("장기요양 복지용구 급여는 누가 받을 수 있나요?",
     "장기요양 인정을 받으신 분이 공단이 지정한 복지용구사업소에서 연간 한도 안에서 이용하실 수 있습니다. 대상과 한도, 본인부담률은 상담 때 함께 확인해 드립니다."),
    ("은담채는 복지용구사업소인가요?",
     "아직 아닙니다. 은담채는 상품 소개와 상담을 먼저 드리고 있으며, 복지용구 급여는 공단이 지정한 복지용구사업소에서만 이용하실 수 있습니다. 가까운 지정 사업소를 찾는 방법도 알려 드립니다."),
    ("지금 주문할 수 있나요?",
     "지금은 비공개 미리보기 단계로 주문과 결제는 받지 않습니다. 품목과 가격이 정리되는 대로 이곳에 안내해 드립니다."),
    ("병원 로비 무료체험이 무엇인가요?",
     "병원이나 복지기관 로비에 전시 공간을 마련해 어르신과 보호자가 직접 앉아 보고 만져 보신 뒤 상담하실 수 있게 안내하는 것입니다. 일정이 정해지면 이곳에 알려 드립니다."),
    ("배송·설치·회수는 어떻게 되나요?",
     "품목과 지역에 따라 달라 상담 때 안내해 드립니다. 안전손잡이처럼 벽에 고정하는 품목은 설치 여부를 먼저 확인합니다."),
]

TEL_SVG = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
           'stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 '
           '19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 '
           '2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>')
MENU_SVG = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
            'aria-hidden="true"><path d="M4 6h16M4 12h16M4 18h16"/></svg>')
HOME_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 11l9-8 9 8"/><path d="M5 10v10h14V10"/></svg>'
GRID_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/></svg>'
CHAT_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12a8 8 0 0 1-8 8H5l-2 2V12a8 8 0 0 1 8-8h2a8 8 0 0 1 8 8z"/></svg>'


def esc(s):
    return html.escape(str(s), quote=True)


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)


def jsonld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "</script>"


def org_node():
    return {
        "@type": "Organization",
        "@id": BASE + "#org",
        "name": "은담채",
        "alternateName": "주식회사 세보에너지",
        "url": BASE,
        "logo": BASE + "assets/img/favicon.svg",
        "telephone": TEL,
        "email": EMAIL,
        "parentOrganization": {"@type": "Organization", "name": COMPANY, "identifier": BIZNO},
        "address": {"@type": "PostalAddress", "streetAddress": "벚꽃길 116-1", "addressLocality": "대덕구, 대전광역시",
                    "addressRegion": "대전광역시", "addressCountry": "KR"},
    }


def crumb_node(items):
    lst = []
    for i, (name, url) in enumerate(items, 1):
        lst.append({"@type": "ListItem", "position": i, "name": name, "item": BASE + url})
    return {"@type": "BreadcrumbList", "itemListElement": lst}


# ------------------------------------------------------------------ layout

def header(rel, active):
    cats = ""
    for c in CATS:
        if c["slug"] == "consult":
            continue
        on = " class=\"on\"" if active == "cat:" + c["slug"] else ""
        cats += f'<li><a href="{rel}c/{c["slug"]}.html"{on}>{esc(c["short"])}</a></li>\n'
    shop_on = ' class="on"' if active == "shop" else ""
    consult_on = ' class="on"' if active == "cat:consult" else ""
    drawer_cats = ""
    for c in CATS:
        n = f'{len(CAT_PRODUCTS[c["slug"]])}품목' if c["slug"] != "consult" else "안내"
        drawer_cats += f'<a class="d-cat" href="{rel}c/{c["slug"]}.html"><span>{esc(c["name"])}</span><small>{n}</small></a>\n'
    return f'''<a class="skip" href="#main">본문으로 바로가기</a>
<div class="topbar"><div class="wrap"><span>지금은 미리보기 중입니다. 가격과 주문은 전화나 이메일 상담으로 안내해 드립니다.</span><a href="tel:{TEL}">{TEL}</a></div></div>
<header class="site-head">
  <div class="wrap head-main">
    <a class="brand" href="{rel}index.html" aria-label="은담채 홈">{art.LOGO_MARK}<span class="brand-txt"><span class="brand-name">은담채</span><span class="brand-sub">부모님 돌봄 · 생활 안전용품</span></span></a>
    <form class="head-search" action="{rel}shop/index.html" method="get" role="search">
      <input type="search" name="q" placeholder="찾으시는 물건 (예: 목욕의자)" aria-label="품목 검색">
      <button type="submit">찾기</button>
    </form>
    <div class="head-actions">
      <a class="head-tel" href="tel:{TEL}"><span><small>상담 전화</small>{TEL}</span></a>
      <button class="icon-btn" type="button" data-drawer-open aria-label="메뉴 열기">{MENU_SVG}</button>
    </div>
  </div>
  <nav class="catnav" aria-label="카테고리 메뉴">
    <div class="wrap">
      <ul>
        <li><a href="{rel}shop/index.html"{shop_on}>전체 품목</a></li>
        {cats}<li><a href="{rel}c/consult.html"{consult_on}>보호자 안내</a></li>
      </ul>
    </div>
  </nav>
</header>
<aside class="drawer" id="drawer" aria-hidden="true">
  <div class="drawer-bg" data-drawer-close></div>
  <div class="drawer-panel" role="dialog" aria-label="메뉴">
    <div class="drawer-head"><strong>은담채 메뉴</strong><button class="drawer-close" type="button" data-drawer-close aria-label="메뉴 닫기">×</button></div>
    <form action="{rel}shop/index.html" method="get" role="search">
      <input type="search" name="q" placeholder="찾으시는 물건" aria-label="품목 검색">
      <button type="submit">찾기</button>
    </form>
    <nav class="drawer-menu" aria-label="모바일 메뉴">
      <a href="{rel}shop/index.html"><span>전체 품목</span><small>{len(PRODUCTS)}</small></a>
      {drawer_cats}
    </nav>
    <div class="drawer-foot">
      <a class="btn btn-sage" href="tel:{TEL}">{TEL_SVG} 전화 상담 {TEL}</a>
      <a class="btn btn-line" href="mailto:{EMAIL}">이메일 문의</a>
      <p style="font-size:14.5px;color:#7b756b;margin-top:8px;line-height:1.75">{COMPANY}<br>{ADDR}</p>
    </div>
  </div>
</aside>'''


def mbar(rel, active):
    on = lambda k: ' class="on"' if active == k else ""
    return f'''<nav class="mbar" aria-label="빠른 메뉴">
  <a href="{rel}index.html"{on("home")}>{HOME_SVG}<span>홈</span></a>
  <a href="{rel}shop/index.html"{on("shop")}>{GRID_SVG}<span>품목</span></a>
  <a href="{rel}c/consult.html"{on("cat:consult")}>{CHAT_SVG}<span>보호자 안내</span></a>
  <a class="mbar-tel" href="tel:{TEL}">{TEL_SVG}<span>전화</span></a>
</nav>'''


def footer(rel, active=""):
    cat_links = "".join(f'<li><a href="{rel}c/{c["slug"]}.html">{esc(c["name"])}</a></li>' for c in CATS)
    return f'''<footer class="foot" id="contact">
  <div class="wrap">
    <div class="foot-top">
      <div>
        <div class="foot-brand">{art.LOGO_MARK}<strong>은담채</strong></div>
        <p>어르신과 보호자를 위한 이동·욕실·침실·배변 보조용품을 알기 쉽게 정리합니다. 부모님이 실제로 쓰시는 물건을 먼저 보고 편하게 고르시도록 돕습니다.</p>
      </div>
      <div>
        <h4>품목</h4>
        <ul>{cat_links}</ul>
      </div>
      <div>
        <h4>상담</h4>
        <ul>
          <li>전화 <a href="tel:{TEL}">{TEL}</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li>{ADDR}</li>
          <li><a href="{rel}shop/index.html">전체 품목 보기</a></li>
          <li><a href="{rel}tools/care-checklist/">요양·장기요양 준비 체크리스트</a></li>
        </ul>
      </div>
    </div>
    <div class="foot-biz"><b>사업자 정보</b> · {COMPANY} · 대표 김대현 · 사업자등록번호 {BIZNO} · {ADDR} · {TEL} · {EMAIL}</div>
    <p class="foot-note">이 페이지는 상품 정보 안내용 미리보기입니다. 제품의 가격과 장기요양 급여 적용 여부는 상담을 통해 확인해 주세요. 제품 그림은 연출용 일러스트로 실제 제품과 다를 수 있습니다. 복지용구 급여는 공단이 지정한 복지용구사업소에서만 이용하실 수 있습니다.</p>
  </div>
</footer>
{mbar(rel, "home" if active == "home" else ("shop" if active == "shop" else ("cat:consult" if active == "cat:consult" else "")))}'''


def page(rel, title, desc, canonical, body, active="", jsonld_text="", body_class="", extra_head=""):
    full_title = title if title.endswith("은담채") or "|" in title else f"{title} | 은담채"
    og_img = BASE + "assets/img/og.png"
    head_extra = ("\n" + extra_head) if extra_head else ""
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full_title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#faf9f6">
<link rel="canonical" href="{BASE}{canonical}">
<link rel="icon" href="{rel}assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{rel}assets/fonts/Pretendard-Regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{rel}assets/fonts/Pretendard-Bold.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{rel}assets/css/style.css">
<meta property="og:type" content="website">
<meta property="og:site_name" content="은담채">
<meta property="og:locale" content="ko_KR">
<meta property="og:title" content="{esc(full_title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{BASE}{canonical}">
<meta property="og:image" content="{og_img}">
<meta name="twitter:card" content="summary_large_image">
{jsonld_text}{head_extra}
</head>
<body{body_class}>
{header(rel, active)}
<main id="main">
{body}
</main>
{footer(rel, active)}
<script src="{rel}assets/js/app.js" defer></script>
</body>
</html>
'''


def pcard(p, rel, show_cat=True):
    c = CAT[p["cat"]]
    cat_html = f'<span class="pcard-cat">{esc(c["short"])}</span>' if show_cat else ""
    return f'''<a class="pcard" href="{rel}p/{p["slug"]}.html" data-cat="{p["cat"]}" data-name="{esc(p["name"])}" data-card="{esc(p["card"])}" data-cat-name="{esc(c["name"])}">
  <span class="pcard-img"><img src="{rel}assets/img/p/{p["slug"]}.svg" alt="{esc(p["name"])} 연출 일러스트" width="400" height="400"></span>
  <span class="pcard-body">
    {cat_html}
    <strong class="pcard-name">{esc(p["name"])}</strong>
    <span class="pcard-card">{esc(p["card"])}</span>
    <span class="pcard-price">{price_line(p)}</span>
    <span class="pcard-more">자세히 보기 →</span>
  </span>
</a>'''


def checklist_html():
    items = "".join(f"<li>{esc(t)}</li>" for t in CHECKLIST)
    return f'<ol class="checklist">{items}</ol>'


# ------------------------------------------------------------------ home

def build_home():
    rel = ""
    n_food = sum(1 for p in PRODUCTS if is_food(p))
    n_gosi = len(PRODUCTS) - n_food
    featured = [p for p in PRODUCTS if p.get("featured")][:6]
    if len(featured) < 6:
        for p in PRODUCTS:
            if p not in featured:
                featured.append(p)
            if len(featured) == 6:
                break
    feat_html = "\n".join(pcard(p, rel) for p in featured)
    cats_html = ""
    for c in CATS:
        n = len(CAT_PRODUCTS[c["slug"]])
        badge = f"{n}품목" if c["slug"] != "consult" else "상담 안내"
        cats_html += f'''<a class="cat-card" href="c/{c["slug"]}.html">
  <span class="cat-art"><img src="assets/img/cat/{c["slug"]}.svg" alt="" width="400" height="400"></span>
  <span class="cat-txt"><strong>{esc(c["name"])}</strong><span>{esc(c["desc"])}</span><em>{badge}</em></span>
</a>\n'''
    faq_html = ""
    for q, a in HOME_FAQ:
        faq_html += f'<details><summary>{esc(q)}</summary><div class="ans">{esc(a)}</div></details>\n'

    faq_ld = {"@context": "https://schema.org", "@graph": [
        org_node(),
        {"@type": "WebSite", "@id": BASE + "#website", "url": BASE, "name": "은담채", "publisher": {"@id": BASE + "#org"},
         "inLanguage": "ko", "description": "부모님 돌봄 복지용구와 생활 안전용품 안내"},
        {"@type": "ItemList", "name": "카테고리", "itemListElement": [
            {"@type": "ListItem", "position": i, "name": c["name"], "url": BASE + "c/" + c["slug"] + ".html"}
            for i, c in enumerate(CATS, 1)]},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in HOME_FAQ]},
    ]}

    body = f'''
<section class="hero">
  <div class="wrap">
    <div class="hero-copy">
      <h1>부모님이 쓰시는 물건,<br><em>먼저 보고</em> 편하게 고르세요.</h1>
      <p class="lead">은담채는 어르신이 집 안에서 매일 쓰는 이동·욕실·침실·배변 보조용품을 한곳에 모은 안내몰입니다. 장기요양 복지용구 급여가 되는 품목인지 하나씩 확인해 드리고, 직접 만져 보신 뒤 고르실 수 있게 도와드립니다.</p>
      <form class="hero-search" action="shop/index.html" method="get" role="search">
        <input type="search" name="q" placeholder="어르신께 필요한 물건을 찾아보세요 (예: 목욕의자)" aria-label="품목 검색">
        <button type="submit">찾기</button>
      </form>
      <div class="quick"><a href="shop/index.html?q=%EC%84%B1%EC%9D%B8%EC%9A%A9%EB%B3%B4%ED%96%89%EA%B8%B0">성인용보행기</a><a href="shop/index.html?q=%EB%AA%A9%EC%9A%95%EC%9D%98%EC%9E%90">목욕의자</a><a href="shop/index.html?q=%EC%95%88%EC%A0%84%EC%86%90%EC%9E%A1%EC%9D%B4">안전손잡이</a><a href="shop/index.html?q=%EC%A0%84%EB%8F%99%EC%B9%A8%EB%8C%80">전동침대</a><a href="shop/index.html?q=%EC%9D%B4%EB%8F%99%EB%B3%80%EA%B8%B0">이동변기</a></div>
    </div>
    <div class="hero-art">
      <figure>{art.hero_svg()}</figure>
    </div>
  </div>
</section>

<section class="sec" style="padding-top:44px;padding-bottom:44px">
  <div class="wrap">
    <div class="promise">
      <div class="promise-item"><span class="num">1</span><h3>고시 품목 이름 그대로</h3><p>장기요양 복지용구 고시 품목 25종(2026년 9월 기준)을 바탕으로 품목 이름을 그대로 적었습니다.</p></div>
      <div class="promise-item"><span class="num">2</span><h3>급여 적용 여부부터 확인</h3><p>제품마다 급여가 되는 품목인지, 별도 문의인지 먼저 한 줄로 알려 드립니다.</p></div>
      <div class="promise-item"><span class="num">3</span><h3>먼저 만져 보는 상담</h3><p>전시 공간에서 직접 앉아 보고 손으로 만져 보신 뒤에 정하시도록 권합니다.</p></div>
    </div>
  </div>
</section>

<section class="sec sec-white" id="categories">
  <div class="wrap">
    <div class="sec-head"><span class="kicker">품목 둘러보기</span><h2>어디에 쓰시는 물건인지로 찾아보세요</h2><p>욕실, 침실, 이동, 배변처럼 쓰시는 곳을 떠올리시면 찾기 쉽습니다.</p></div>
    <div class="cat-grid">
{cats_html}    </div>
  </div>
</section>

<section class="sec" id="featured">
  <div class="wrap">
    <div class="sec-head"><span class="kicker">먼저 보여 드리는 품목</span><h2>상담이 가장 많은 여섯 가지</h2><p>가격은 모두 ‘{PRICE_LINE}’으로 적어 두었습니다. 어르신께 맞는지는 상담 때 함께 확인합니다.</p></div>
    <div class="pgrid">
{feat_html}
    </div>
    <p style="margin-top:28px"><a class="btn btn-line" href="shop/index.html">전체 {len(PRODUCTS)}품목 보기</a></p>
  </div>
</section>

<section class="sec sec-soft" id="guardian">
  <div class="wrap guard">
    <div>
      <span class="kicker">보호자 안내 · 병원 로비 체험</span>
      <h2>부모님이 쓰시는 물건,<br>먼저 보고 편하게 고르세요</h2>
      <p class="lead">사진만 보고 고르시면 실제로 쓰시는 어르신 몸에 맞지 않는 경우가 많습니다. 은담채는 직접 앉아 보고 손으로 만져 보신 뒤 상담하시도록 안내합니다. 방문 상담과 병원 로비 무료체험은 일정이 정해지는 대로 알려 드립니다.</p>
      <div class="steps">
        <div class="step"><span class="n">1</span><div><strong>먼저 보고 만져 보세요</strong><span>보행기·목욕의자·침대를 전시 공간에서 직접 앉아 보고 만져 보실 수 있습니다.</span></div></div>
        <div class="step"><span class="n">2</span><div><strong>생활을 함께 확인합니다</strong><span>어르신 키와 체격, 집 안 문 폭과 욕실 바닥, 밤 사이 움직임을 여쭙고 품목을 좁혀 드립니다.</span></div></div>
        <div class="step"><span class="n">3</span><div><strong>급여와 가격을 안내합니다</strong><span>장기요양 급여가 되는 품목인지, 지금 할 수 있는 구매·대여 방법이 무엇인지 하나씩 알려 드립니다.</span></div></div>
      </div>
      <p style="margin-top:24px"><a class="btn btn-sage" href="c/consult.html">보호자 안내 자세히 보기</a></p>
    </div>
    <div class="checkcard" id="benefit">
      <h3>장기요양 급여 확인 4줄</h3>
      <p class="sub">전화 상담 전에 이 네 가지를 미리 확인해 두시면 좋습니다.</p>
      {checklist_html()}
      <p class="small">위 내용은 공개된 제도를 알기 쉽게 정리한 참고 안내입니다. 실제 급여 결정과 청구는 국민건강보험공단과 지정 복지용구사업소의 안내가 기준입니다. 은담채는 아직 복지용구사업소 지정 전으로, 지금은 상품 소개와 상담을 먼저 드립니다.</p>
      <div class="contact-lines">
        <div><b>전화 상담</b> <a href="tel:{TEL}">{TEL}</a></div>
        <div><b>이메일</b> <a href="mailto:{EMAIL}">{EMAIL}</a></div>
        <div><b>오시는 곳</b> {ADDR}</div>
      </div>
    </div>
  </div>
</section>

<section class="sec sec-white" id="classes">
  <div class="wrap">
    <div class="sec-head"><span class="kicker">알아 두시면 좋은 것</span><h2>급여가 되는 품목과 아닌 품목, 어떻게 다를까요</h2><p>품목 이름이 고시에 올라 있으면 급여 대상이 될 수 있고, 성인용 기저귀나 방수패드처럼 급여 대상이 아닌 생활용품도 있습니다.</p></div>
    <div class="table-scroll">
      <table class="info-table">
        <thead><tr><th>구분</th><th>어떤 것인가요</th><th>은담채에서 안내하는 방법</th></tr></thead>
        <tbody>
          <tr><td>복지용구 급여 품목</td><td>보행기·지팡이·전동침대·욕창예방매트리스·안전손잡이 등 고시 품목 25종</td><td>고시 품목 이름과 사용 기간·수량을 그대로 적고, 급여 적용 여부는 상담 때 확인</td></tr>
          <tr><td>비급여 의료기기</td><td>수동휠체어·전동침대·욕창예방매트리스·방석 등 의료기기 1~2등급</td><td>제품별 허가 등급과 상담 시 확인 사항 안내</td></tr>
          <tr><td>비급여 생활용품</td><td>성인용 기저귀, 방수요·방수패드 등</td><td>급여 대상이 아님을 먼저 적고, 소비자 가격으로 별도 안내</td></tr>
          <tr><td>식품 (죽·오트밀)</td><td>㈜푸른가족의 죽·오트밀·연하도움식 완제품</td><td>식품은 복지용구 급여(공단 청구) 대상이 아님을 먼저 적고, 완제품 포장 그대로 재판매(소분·재포장 없음), 가격은 별도 문의</td></tr>
        </tbody>
      </table>
    </div>
    <p class="note" style="margin-top:20px"><strong>한 줄 안내</strong> · 복지용구 급여(공단 청구)는 공단이 지정한 복지용구사업소에서만 이용하실 수 있습니다. 은담채는 상품 소개와 상담을 먼저 드리고, 급여 적용 여부와 가까운 지정 사업소 안내를 도와드립니다.</p>
  </div>
</section>

<section class="sec" id="faq">
  <div class="wrap">
    <div class="sec-head"><span class="kicker">자주 묻는 질문</span><h2>궁금하신 것을 먼저 모았습니다</h2></div>
    <div class="faq">
{faq_html}    </div>
  </div>
</section>

<section class="sec" style="padding-top:0">
  <div class="wrap">
    <div class="cta-box">
      <div>
        <span class="kicker">상담 안내</span>
        <h2>어르신께 맞는 물건이 헷갈리시면<br>전화로 편하게 물어보세요</h2>
        <p>품목 이름, 어르신 키와 체격, 쓰실 곳을 알려 주시면 상담 때 함께 봅니다. 지금은 미리보기 단계로 주문과 결제는 받지 않습니다.</p>
      </div>
      <div class="cta-contact">
        <a class="btn btn-sage" href="tel:{TEL}">{TEL_SVG} 전화 상담 {TEL}</a>
        <a class="btn btn-line" href="mailto:{EMAIL}">이메일 문의 {EMAIL}</a>
        <p style="font-size:15.5px;color:#4d473f;margin-top:2px">오시는 곳 · {ADDR}</p>
      </div>
    </div>
  </div>
</section>
'''
    title = "은담채 | 부모님 돌봄 복지용구·생활 안전용품 — 먼저 보고 편하게 고르세요"
    desc = f"어르신과 보호자를 위한 이동·욕실·침실·배변 보조용품 {n_gosi}종과 ㈜푸른가족 한 끼 죽·오트밀 {n_food}종을 정리했습니다. 장기요양 급여 확인 4줄과 보호자·병원 로비체험 상담 안내."
    write("index.html", page(rel, title, desc, "index.html", body, "home", jsonld(faq_ld)))


# ------------------------------------------------------------------ shop

def build_shop():
    rel = "../"
    cards = "\n".join(pcard(p, rel) for p in PRODUCTS)
    chips = f'<a class="fchip on" href="?cat=all" data-cat="all" data-label="전체" aria-pressed="true">전체 <small>{len(PRODUCTS)}</small></a>\n'
    for c in CATS:
        if c["slug"] == "consult":
            continue
        n = len(CAT_PRODUCTS[c["slug"]])
        chips += f'<a class="fchip" href="?cat={c["slug"]}" data-cat="{c["slug"]}" data-label="{esc(c["name"])}" aria-pressed="false">{esc(c["name"])} <small>{n}</small></a>\n'
    ld = {"@context": "https://schema.org", "@graph": [
        crumb_node([("홈", "index.html"), ("전체 품목", "shop/index.html")]),
        {"@type": "ItemList", "name": "전체 품목", "itemListElement": [
            {"@type": "ListItem", "position": i, "name": p["name"], "url": BASE + "p/" + p["slug"] + ".html"}
            for i, p in enumerate(PRODUCTS, 1)]},
    ]}
    body = f'''
<div class="page-head">
  <div class="wrap">
    <nav class="crumb" aria-label="위치"><a href="../index.html">홈</a><span>&gt;</span>전체 품목</nav>
    <h1>전체 품목</h1>
    <p class="desc">복지용구 고시 품목과 생활·의료기기, 식품을 함께 정리한 {len(PRODUCTS)}개 품목입니다. 쓰시는 곳에 맞는 이름으로 찾아보시고, 복지용구·생활·의료기기는 ‘{PRICE_LINE}’, 식품은 ‘{FOOD_PRICE_LINE}’으로 적어 두었습니다.</p>
  </div>
</div>
<section class="sec" style="padding-top:34px">
  <div class="wrap">
    <div class="filter-bar" role="group" aria-label="카테고리로 거르기">
{chips}    </div>
    <form class="list-search" id="shopSearch" action="index.html" method="get" role="search">
      <input type="search" name="q" placeholder="품목 이름으로 찾기 (예: 목욕의자)" aria-label="품목 검색">
      <button type="submit">찾기</button>
    </form>
    <p class="result-line" id="resultLine" aria-live="polite">전체 {len(PRODUCTS)}품목</p>
    <div class="pgrid" id="shopList">
{cards}
    </div>
    <div class="empty" id="emptyBox" style="display:none">찾으시는 품목이 아직 없습니다. 다른 이름으로 찾아보시거나, 전화 {TEL}로 문의해 주세요.</div>
    <p class="note" style="margin-top:30px"><strong>잠깐 안내</strong> · 제품 그림은 연출용 일러스트로 실제 제품과 다를 수 있습니다. 급여 적용 여부와 가격, 설치 방법은 상담 때 품목마다 확인해 드립니다.</p>
  </div>
</section>
'''
    write("shop/index.html", page(rel, "전체 품목 | 은담채",
          f"은담채 전체 {len(PRODUCTS)}품목 — " + ", ".join(c["short"] for c in CATS if c["slug"] != "consult") + ". 복지용구는 별도 문의 · 급여 적용 여부 확인, 식품은 별도 문의.",
          "shop/index.html", body, "shop", jsonld(ld)))


# ------------------------------------------------------------------ categories

def build_category(c):
    rel = "../"
    slug = c["slug"]
    if slug == "consult":
        return build_consult(c)
    prods = CAT_PRODUCTS[slug]
    if c.get("group") == "food":
        cat_note = ('<p class="note" style="margin-top:24px"><strong>안내</strong> · 이 분류의 식품은 모두 ‘' + FOOD_PRICE_LINE + '’로 표시합니다. '
                    '㈜푸른가족의 완제품 포장 그대로 재판매하며, 소분·재포장은 하지 않습니다. '
                    '식품은 장기요양 복지용구 급여(공단 청구) 대상이 아닙니다.</p>')
    else:
        cat_note = ('<p class="note" style="margin-top:24px"><strong>안내</strong> · 이 분류의 품목은 모두 ‘' + PRICE_LINE + '’으로 표시합니다. '
                    '장기요양 복지용구 급여는 공단 지정 복지용구사업소에서만 이용하실 수 있으며, 은담채는 상담 때 급여 적용 여부를 함께 확인해 드립니다.</p>')
    cards = "\n".join(pcard(p, rel, show_cat=False) for p in prods)
    others = "".join(
        f'<a class="fchip" href="{o["slug"]}.html">{esc(o["name"])}</a>'
        for o in CATS if o["slug"] != slug)
    ld = {"@context": "https://schema.org", "@graph": [
        crumb_node([("홈", "index.html"), ("전체 품목", "shop/index.html"), (c["name"], f"c/{slug}.html")]),
        {"@type": "ItemList", "name": c["name"], "itemListElement": [
            {"@type": "ListItem", "position": i, "name": p["name"], "url": BASE + "p/" + p["slug"] + ".html"}
            for i, p in enumerate(prods, 1)]},
    ]}
    body = f'''
<div class="page-head">
  <div class="wrap">
    <nav class="crumb" aria-label="위치"><a href="../index.html">홈</a><span>&gt;</span><a href="../shop/index.html">전체 품목</a><span>&gt;</span>{esc(c["name"])}</nav>
    <h1>{esc(c["name"])}</h1>
    <p class="desc">{esc(c["desc"])}</p>
  </div>
</div>
<section class="sec" style="padding-top:42px">
  <div class="wrap">
    <p style="font-size:18px;line-height:1.88;color:#4d473f;max-width:860px;margin-bottom:30px">{esc(c["intro"])}</p>
    <div class="pgrid">
{cards}
    </div>
    <div style="margin-top:46px;padding-top:30px;border-top:1px solid var(--line)">
      <h2 style="font-size:24px;margin-bottom:14px">다른 품목도 둘러보세요</h2>
      <div class="filter-bar" style="padding-bottom:0">{others}</div>
    </div>
    {cat_note}
  </div>
</section>
'''
    write(f"c/{slug}.html", page(rel, f"{c['name']} | 은담채", c["desc"], f"c/{slug}.html", body,
                                f"cat:{slug}", jsonld(ld)))


def build_consult(c):
    rel = "../"
    body = f'''
<div class="page-head">
  <div class="wrap">
    <nav class="crumb" aria-label="위치"><a href="../index.html">홈</a><span>&gt;</span>보호자 안내</nav>
    <h1>보호자 상담과 병원 로비 체험 안내</h1>
    <p class="desc">부모님이 쓰시는 물건, 먼저 보고 편하게 고르세요. 방문 상담과 병원 로비 무료체험, 장기요양 급여 확인 방법을 알기 쉽게 안내합니다.</p>
  </div>
</div>

<section class="sec sec-white" style="padding-top:46px">
  <div class="wrap">
    <div class="sec-head"><span class="kicker">상담은 이렇게 합니다</span><h2>보시고, 만져 보시고, 천천히 정하세요</h2></div>
    <div class="promise">
      <div class="promise-item"><span class="num">1</span><h3>먼저 보고 만져 보세요</h3><p>전시 공간에서 보행기·목욕의자·침대를 직접 앉아 보고 손으로 만져 보실 수 있습니다. 판매하지 않는 물건이라도 어떤 것이 맞을지 함께 봐 드립니다.</p></div>
      <div class="promise-item"><span class="num">2</span><h3>생활을 함께 확인합니다</h3><p>어르신 키와 체격, 집 안 문 폭과 욕실 바닥, 밤 사이 움직임을 여쭙고 품목을 좁혀 드립니다.</p></div>
      <div class="promise-item"><span class="num">3</span><h3>급여와 가격을 안내합니다</h3><p>장기요양 급여가 되는 고시 품목인지, 지금 할 수 있는 구매·대여 방법이 무엇인지 하나씩 알려 드립니다.</p></div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap guard">
    <div>
      <span class="kicker">장기요양 급여 확인</span>
      <h2>전화 주시기 전에<br>이 네 가지를 확인해 두세요</h2>
      <p class="lead">복지용구 급여는 장기요양 인정을 받으신 분이 공단이 지정한 복지용구사업소에서 연간 한도 안에서 이용하실 수 있습니다. 아래 네 가지를 확인해 두시면 상담이 한결 빨라집니다.</p>
      <div class="note" style="margin-top:22px"><strong>은담채의 지금 위치</strong> · 은담채는 아직 복지용구사업소로 지정받기 전입니다. 지금은 상품 소개와 상담을 먼저 드리고, 급여 적용 여부는 상담 때 함께 확인해 드립니다. 가까운 지정 복지용구사업소를 찾는 방법도 알려 드립니다.</div>
      <p style="margin-top:22px;font-size:16.5px;color:#4d473f">주식회사 세보에너지는 의료기기 판매(임대)업 신고를 마친 회사입니다. 품목에 따라 비급여 일반 판매와 대여 상담이 가능합니다.</p>
    </div>
    <div class="checkcard">
      <h3>장기요양 급여 확인 4줄</h3>
      <p class="sub">공개된 제도 기준으로 정리한 참고 안내입니다.</p>
      {checklist_html()}
      <p class="small">실제 급여 결정과 청구는 국민건강보험공단과 지정 복지용구사업소의 안내가 기준입니다. 제도는 해마다 바뀔 수 있어, 상담 때 최신 기준을 함께 확인해 드립니다.</p>
      <div class="contact-lines">
        <div><b>전화 상담</b> <a href="tel:{TEL}">{TEL}</a></div>
        <div><b>이메일</b> <a href="mailto:{EMAIL}">{EMAIL}</a></div>
        <div><b>오시는 곳</b> {ADDR}</div>
      </div>
    </div>
  </div>
</section>

<section class="sec sec-soft">
  <div class="wrap">
    <div class="sec-head"><span class="kicker">병원 로비 체험</span><h2>병원 로비에서 먼저 써 보고 고르세요</h2><p>병원이나 복지기관 로비에 전시 공간을 마련해, 어르신과 보호자가 직접 앉아 보고 만져 보신 뒤 상담하실 수 있게 안내합니다.</p></div>
    <div class="promise">
      <div class="promise-item"><h3>지금 진행 상황</h3><p>2026년 12월 현재 미리보기 단계로, 아직 병원 로비 일정은 정해지지 않았습니다. 일정이 정해지는 대로 이 페이지에 알려 드립니다.</p></div>
      <div class="promise-item"><h3>기관 문의</h3><p>병원·복지기관에서 로비 전시를 문의하시려면 전화 {TEL} 또는 {EMAIL}로 연락해 주세요.</p></div>
      <div class="promise-item"><h3>쉬어 가는 자리</h3><p>기다리시는 동안 가정용 웰니스 기기 오투조이(1.0~1.3 ATA, KC 적합등록)를 앉아 쉬어 가실 수 있습니다. 의료 행위가 아닌 휴식용 기기입니다.</p></div>
    </div>
  </div>
</section>

<section class="sec sec-white">
  <div class="wrap">
    <div class="sec-head"><span class="kicker">방문 상담</span><h2>오시는 길과 연락처</h2><p>방문 상담은 전화로 미리 시간을 알려 주시면 기다리지 않으셔도 됩니다.</p></div>
    <div class="table-scroll">
      <table class="info-table">
        <tbody>
          <tr><th style="width:28%">전화</th><td><a href="tel:{TEL}" style="font-weight:700;color:#4f6352;text-decoration:underline;text-underline-offset:3px">{TEL}</a></td></tr>
          <tr><th>이메일</th><td><a href="mailto:{EMAIL}" style="font-weight:700;color:#4f6352;text-decoration:underline;text-underline-offset:3px">{EMAIL}</a></td></tr>
          <tr><th>주소</th><td>{ADDR}</td></tr>
          <tr><th>회사</th><td>{COMPANY} · 대표 김대현 · 사업자등록번호 {BIZNO}</td></tr>
          <tr><th>상담 내용</th><td>품목 추천, 급여 적용 여부 확인, 가격·대여·설치 안내, 병원 로비 체험 문의</td></tr>
        </tbody>
      </table>
    </div>
    <p class="note" style="margin-top:22px"><strong>꼭 알려 드립니다</strong> · 이 페이지는 상품 정보 안내용 미리보기이며, 주문과 결제는 아직 받지 않습니다. 제품의 가격과 장기요양 급여 적용 여부는 상담을 통해 확인해 주세요. 복지용구 급여(공단 청구)는 공단이 지정한 복지용구사업소에서만 이용하실 수 있습니다.</p>
    <p style="margin-top:26px"><a class="btn btn-sage" href="../shop/index.html">전체 {len(PRODUCTS)}품목 보기</a></p>
  </div>
</section>
'''
    ld = {"@context": "https://schema.org", "@graph": [
        crumb_node([("홈", "index.html"), ("보호자 상담·병원 로비 체험", "c/consult.html")]),
        {"@type": "ContactPage", "name": "은담채 보호자 상담·병원 로비 체험 안내", "url": BASE + "c/consult.html",
         "mainEntity": {"@id": BASE + "#org"}},
    ]}
    write("c/consult.html", page(rel, "보호자 상담·병원 로비 체험 안내 | 은담채",
                                  "부모님이 쓰시는 물건을 먼저 보고 편하게 고르시도록 방문 상담·병원 로비 무료체험과 장기요양 급여 확인 4줄을 안내합니다.",
                                  "c/consult.html", body, "cat:consult", jsonld(ld)))


# ------------------------------------------------------------------ product detail

def build_product(p):
    rel = "../"
    c = CAT[p["cat"]]
    specs = "".join(f"<tr><th>{esc(k)}</th><td>{esc(v)}</td></tr>" for k, v in p["specs"])
    fors = "".join(f"<li>{esc(t)}</li>" for t in p["for_whom"])
    feats = "".join(f'<div class="feature"><strong>{esc(t)}</strong><span>{esc(d)}</span></div>' for t, d in p["features"])
    checks = "".join(f"<li>{esc(t)}</li>" for t in p["check"])
    related = [q for q in CAT_PRODUCTS[p["cat"]] if q["slug"] != p["slug"]][:3]
    others = [q for q in PRODUCTS if q["cat"] != p["cat"]][:max(0, 3 - len(related))]
    rel_prods = (related + others)[:3]
    rel_html = "\n".join(pcard(q, rel) for q in rel_prods)
    mail_sub = urllib.parse.quote(f"[은담채 문의] {p['name']}")
    if is_food(p):
        price_hint = "식품은 장기요양 복지용구 급여(공단 청구) 대상이 아닙니다. 가격과 배송 조건은 상담 때 함께 확인해 드립니다."
        sub_line = "이 페이지는 상품 정보 안내용 미리보기이며, 주문과 결제는 아직 받지 않습니다. 이 품목은 식품(완제품 포장 그대로 재판매)이며, 장기요양 복지용구 급여 대상이 아닙니다."
        note_line = "위 내용은 ㈜푸른가족이 보내온 제품 기술서·제품사양서의 표기와 공개 자료를 바탕으로 정리했습니다. 원재료와 영양 정보는 상담 때 제품 표시를 함께 확인해 주세요. 이 페이지는 상품 정보 안내이며, 어떤 결과도 약속하지 않습니다."
        mail_body = urllib.parse.quote(
            f"안녕하세요. 은담채 품목 문의드립니다.\n\n- 품목: {p['name']}\n- 찾으시는 포장 단위: \n- 배송지 지역: \n- 문의 내용: \n\n답변 부탁드립니다.")
    elif p["gosi"].startswith("급여 대상 아님"):
        price_hint = "장기요양 복지용구 급여는 공단이 지정한 복지용구사업소에서만 이용하실 수 있습니다. 급여 적용 여부와 가격은 상담 때 함께 확인해 드립니다."
        sub_line = "이 페이지는 상품 정보 안내용 미리보기이며, 주문과 결제는 아직 받지 않습니다. 이 품목은 장기요양 복지용구 급여 대상이 아니며, 가격은 별도로 안내해 드립니다."
        note_line = f"위 내용은 {DATE_NOTE} 장기요양 복지용구 고시(보건복지부 고시 제2026-180호)와 공개 자료를 바탕으로 정리했습니다. 제품마다 등급과 허가 사항이 다르므로 상담 때 제품 표시를 함께 확인해 주세요. 이 페이지는 상품 정보 안내이며, 어떤 결과도 약속하지 않습니다."
        mail_body = urllib.parse.quote(
            f"안녕하세요. 은담채 품목 문의드립니다.\n\n- 품목: {p['name']}\n- 어르신 키와 체격: \n- 쓰실 곳: \n- 급여 적용 여부 확인 희망: 예/아니오\n\n답변 부탁드립니다.")
    elif p["gosi"].startswith("의료기기"):
        price_hint = "장기요양 복지용구 급여 대상은 아니며, 의료기기는 비급여로 안내해 드립니다. 등급과 가격은 상담 때 함께 확인해 드립니다."
        sub_line = "이 페이지는 상품 정보 안내용 미리보기이며, 주문과 결제는 아직 받지 않습니다. 이 품목은 장기요양 복지용구 급여 대상이 아닌 비급여 의료기기이며, 등급은 제품 표시와 상담 때 확인합니다."
        note_line = f"위 내용은 {DATE_NOTE} 장기요양 복지용구 고시(보건복지부 고시 제2026-180호)와 공개 자료를 바탕으로 정리했습니다. 제품마다 등급과 허가 사항이 다르므로 상담 때 제품 표시를 함께 확인해 주세요. 이 페이지는 상품 정보 안내이며, 어떤 결과도 약속하지 않습니다."
        mail_body = urllib.parse.quote(
            f"안녕하세요. 은담채 품목 문의드립니다.\n\n- 품목: {p['name']}\n- 어르신 키와 체격: \n- 쓰실 곳: \n- 급여 적용 여부 확인 희망: 예/아니오\n\n답변 부탁드립니다.")
    else:
        price_hint = "장기요양 복지용구 급여는 공단이 지정한 복지용구사업소에서만 이용하실 수 있습니다. 급여 적용 여부와 가격은 상담 때 함께 확인해 드립니다."
        sub_line = f"이 페이지는 상품 정보 안내용 미리보기이며, 주문과 결제는 아직 받지 않습니다. 품목명 ‘{esc(p['gosi'])}’은 장기요양 복지용구 고시 기준으로 적었습니다."
        note_line = f"위 내용은 {DATE_NOTE} 장기요양 복지용구 고시(보건복지부 고시 제2026-180호)와 공개 자료를 바탕으로 정리했습니다. 제품마다 등급과 허가 사항이 다르므로 상담 때 제품 표시를 함께 확인해 주세요. 이 페이지는 상품 정보 안내이며, 어떤 결과도 약속하지 않습니다."
        mail_body = urllib.parse.quote(
            f"안녕하세요. 은담채 품목 문의드립니다.\n\n- 품목: {p['name']}\n- 어르신 키와 체격: \n- 쓰실 곳: \n- 급여 적용 여부 확인 희망: 예/아니오\n\n답변 부탁드립니다.")
    ld = {"@context": "https://schema.org", "@graph": [
        crumb_node([("홈", "index.html"), ("전체 품목", "shop/index.html"), (c["name"], f"c/{c['slug']}.html"),
                    (p["name"], f"p/{p['slug']}.html")]),
    ]}
    body = f'''
<div class="wrap">
  <nav class="crumb" style="padding-top:26px" aria-label="위치"><a href="../index.html">홈</a><span>&gt;</span><a href="../shop/index.html">전체 품목</a><span>&gt;</span><a href="../c/{c["slug"]}.html">{esc(c["name"])}</a><span>&gt;</span>{esc(p["name"])}</nav>
  <div class="product-top">
    <figure class="product-art">
      <img src="../assets/img/p/{p["slug"]}.svg" alt="{esc(p["name"])} 연출 일러스트" width="400" height="400">
      <figcaption>이미지는 연출용 일러스트로 실제 제품과 다를 수 있습니다.</figcaption>
    </figure>
    <div class="product-info">
      <div class="cat-line"><a href="../c/{c["slug"]}.html">{esc(c["name"])}</a></div>
      <h1>{esc(p["name"])}</h1>
      <p class="tagline">{esc(p["card"])}</p>
      <div class="price-box">
        <div class="label">가격 안내</div>
        <div class="price">{price_line(p)}</div>
        <p class="hint">{price_hint}</p>
      </div>
      <div class="btn-row">
        <a class="btn btn-sage" href="tel:{TEL}">{TEL_SVG} 전화 상담 {TEL}</a>
        <a class="btn btn-line" href="mailto:{EMAIL}?subject={mail_sub}&amp;body={mail_body}">이메일로 문의</a>
      </div>
      <p class="product-sub">{sub_line}</p>
    </div>
  </div>

  <div class="detail-grid">
    <div>
      <h2>어떤 물건인가요</h2>
      <p class="para">{esc(p["intro"])}</p>
      <h3 style="font-size:20px;margin-top:28px">이런 분께 권합니다</h3>
      <ul class="for-list">{fors}</ul>
      <h3 style="font-size:20px;margin-top:32px">주요 사항</h3>
      <div class="features">{feats}</div>
    </div>
    <div>
      <h2>품목 정보</h2>
      <table class="spec-table"><tbody>{specs}</tbody></table>
      <h3 style="font-size:20px;margin-top:30px">고르시기 전에 확인하세요</h3>
      <ul class="check-list">{checks}</ul>
      <p class="note" style="margin-top:20px">{note_line}</p>
    </div>
  </div>

  <div class="also">
    <div class="sec-head"><span class="kicker">함께 보시면 좋은 품목</span><h2>같이 찾으시는 물건</h2></div>
    <div class="pgrid">
{rel_html}
    </div>
  </div>
</div>
'''
    write(f"p/{p['slug']}.html", page(rel, f"{p['name']} | 은담채",
                                      f"{p['name']} — {p['card']}. {kind_of(p)}. 가격은 {price_line(p)}.",
                                      f"p/{p['slug']}.html", body, f"cat:{c['slug']}", jsonld(ld)))


# ------------------------------------------------------------------ care checklist (/tools/care-checklist/)

CARE_CSS = r'''<style>
.care-toolbar{display:flex;flex-wrap:wrap;gap:18px 24px;align-items:center;justify-content:space-between;background:#fff;border:1px solid var(--line);border-radius:16px;padding:22px 24px}
.care-overall{flex:1 1 320px;min-width:0}
.care-overall-top{display:flex;flex-wrap:wrap;align-items:baseline;justify-content:space-between;gap:6px 14px;margin-bottom:10px}
.care-overall-top strong{font-size:19px}
.care-overall-top span{font-size:16px;font-weight:700;color:var(--sage-d)}
.care-bar{height:12px;background:#eceae2;border-radius:999px;overflow:hidden;flex:1 1 auto;min-width:0}
.care-bar-lg{height:16px}
.care-bar-fill{display:block;height:100%;width:0%;background:linear-gradient(90deg,var(--sage) 0%,#8ea88f 100%);border-radius:999px;transition:width .25s ease}
.care-tools{display:flex;flex-wrap:wrap;gap:10px}
.care-tools .btn{flex:0 0 auto}
.care-save-note{margin-top:10px;font-size:14.5px;color:var(--muted);line-height:1.7}
.care-jumps{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:20px}
.care-jump{display:flex;flex-direction:column;gap:2px;background:#fff;border:1px solid var(--line);border-radius:12px;padding:14px 16px;min-height:104px}
.care-jump:hover{border-color:var(--sage);background:#fcfdfa}
.care-jump-num{display:inline-flex;align-items:center;justify-content:center;width:28px;height:28px;border-radius:50%;background:var(--sage-s);color:var(--sage-d);font-weight:700;font-size:14.5px;margin-bottom:4px}
.care-jump strong{font-size:17.5px;line-height:1.4}
.care-jump small{font-size:14.5px;color:var(--muted);font-weight:600}
.care-jump.is-done{border-color:var(--sage);background:var(--sage-s)}
.care-jump.is-done .care-jump-num{background:var(--sage);color:#fff}
.care-stage{margin-top:22px;background:#fff;border:1px solid var(--line);border-radius:16px;padding:28px 28px 24px}
.care-stage-head{margin-bottom:14px}
.care-stage-head h2{font-size:clamp(23px,2.5vw,29px);line-height:1.35}
.care-lead{margin-top:8px;font-size:17px;line-height:1.8;color:var(--ink-2)}
.care-stage-progress{display:flex;align-items:center;gap:12px;margin-bottom:16px}
.care-stage-count{font-size:15px;font-weight:700;color:var(--sage-d);white-space:nowrap;min-width:52px;text-align:right}
.care-items{display:grid;gap:10px}
.care-item{display:flex;gap:14px;align-items:flex-start;padding:14px 16px;border:1px solid var(--line);border-radius:12px;background:#fff;cursor:pointer;transition:background .15s,border-color .15s}
.care-item:hover{border-color:var(--sage)}
.care-item input{flex:0 0 auto;width:24px;height:24px;margin:2px 0 0;accent-color:var(--sage);cursor:pointer}
.care-item-txt{min-width:0;display:block}
.care-item-txt strong{display:block;font-size:17px;line-height:1.62;font-weight:700}
.care-hint{display:block;margin-top:3px;font-size:15.5px;line-height:1.7;color:var(--muted)}
.care-item.is-done{background:var(--sage-s);border-color:var(--sage)}
.care-item.is-done strong{color:var(--sage-d)}
.care-rel{margin-top:18px;padding:14px 16px;border-radius:12px;background:#f8f5ee;border-left:4px solid var(--sage)}
.care-rel-label{display:block;font-size:14.5px;font-weight:700;color:var(--sage-d);margin-bottom:8px}
.care-rel-links{display:flex;flex-wrap:wrap;gap:8px}
.care-rel-link{display:inline-flex;align-items:center;min-height:40px;padding:0 14px;border-radius:999px;border:1px solid var(--line-2);background:#fff;font-size:15.5px;font-weight:600;color:var(--ink-2)}
.care-rel-link:hover{border-color:var(--sage);color:var(--sage-d)}
.care-facts{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
.care-fact{background:#fff;border:1px solid var(--line);border-radius:12px;padding:18px 20px}
.care-fact b{display:block;font-size:22px;color:var(--sage-d);line-height:1.3}
.care-fact strong{display:block;margin-top:4px;font-size:15.5px;line-height:1.5}
.care-fact small{display:block;margin-top:4px;font-size:14px;color:var(--muted);line-height:1.65}
.care-flow{counter-reset:cf;display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.care-flow-step{background:#fff;border:1px solid var(--line);border-radius:12px;padding:20px 20px 18px}
.care-flow-step::before{counter-increment:cf;content:counter(cf);display:inline-flex;align-items:center;justify-content:center;width:32px;height:32px;border-radius:50%;background:var(--sage);color:#fff;font-weight:700;font-size:15px;margin-bottom:8px}
.care-flow-step strong{display:block;font-size:18px;margin-bottom:4px}
.care-flow-step span{display:block;font-size:15.5px;line-height:1.72;color:var(--ink-2)}
.care-official{display:grid;grid-template-columns:repeat(2,1fr);gap:12px;margin-top:16px}
.care-official a{display:block;background:#fff;border:1px solid var(--line);border-radius:12px;padding:16px 18px}
.care-official a:hover{border-color:var(--sage)}
.care-official strong{display:block;font-size:17px;color:var(--sage-d)}
.care-official span{display:block;margin-top:2px;font-size:14.5px;color:var(--muted);word-break:break-all;line-height:1.6}
.care-sub{font-size:22px;line-height:1.4;margin:34px 0 14px}
.care-sub:first-of-type{margin-top:26px}
.print-only{display:none}
@media (max-width:900px){
  .care-jumps{grid-template-columns:repeat(2,1fr)}
  .care-facts{grid-template-columns:repeat(2,1fr)}
  .care-flow{grid-template-columns:repeat(2,1fr)}
  .care-official{grid-template-columns:1fr}
}
@media (max-width:640px){
  .care-toolbar{padding:18px 16px}
  .care-tools{width:100%}
  .care-tools .btn{flex:1 1 0}
  .care-stage{padding:22px 18px 18px}
  .care-item{padding:12px 13px;gap:10px}
  .care-facts{grid-template-columns:1fr}
  .care-flow{grid-template-columns:1fr}
  .care-jump{min-height:96px;padding:12px 14px}
  .care-tables .table-scroll{overflow-x:visible}
  .care-tables .info-table{min-width:0;table-layout:auto}
  .care-tables .info-table th,.care-tables .info-table td{padding:10px 10px;font-size:14.5px;line-height:1.55}
  .care-tables .info-table th{width:27%}
}
@media print{
  .topbar,.site-head,.mbar,.foot,.drawer,.no-print{display:none!important}
  .print-only{display:block}
  body{padding-bottom:0!important;background:#fff;font-size:13px;line-height:1.6}
  .page-head{background:#fff;border-bottom:1px solid #bbb;padding:0 0 8px}
  .page-head h1{font-size:22px}
  .page-head .desc{font-size:13px}
  .sec{padding:12px 0!important}
  .sec-white{border:0}
  .care-stage{break-inside:auto;border:1px solid #bbb;border-radius:8px;padding:12px 14px;margin-top:10px}
  .care-stage-head,.care-stage-progress{break-inside:avoid;break-after:avoid;page-break-after:avoid}
  .care-stage-head h2{font-size:17px}
  .care-lead{font-size:12.5px}
  .care-item{display:block;position:relative;break-inside:avoid;page-break-inside:avoid;padding:8px 10px 8px 34px}
  .care-item input{position:absolute;left:10px;top:10px;width:17px;height:17px;margin:0}
  .care-item-txt strong{font-size:12.5px}
  .care-hint{font-size:11.5px}
  .care-rel{background:#fff;border:1px solid #ccc;border-left:4px solid #888;padding:8px 10px}
  .care-rel-link{min-height:0;padding:0 8px;font-size:11.5px}
  .care-fact,.care-flow-step,.care-official a{break-inside:avoid}
  .care-facts,.care-flow,.care-official{grid-template-columns:repeat(2,1fr)}
  .faq summary::after{display:none}
  a{text-decoration:none;color:inherit}
  .info-table{min-width:0!important;font-size:11.5px}
  .info-table th,.info-table td{padding:7px 9px;font-size:11.5px}
  .table-scroll{overflow:visible}
  .cta-box{background:#fff;border:1px solid #bbb;padding:14px 16px}
  .cta-box .btn{display:none}
  @page{margin:12mm}
}
</style>'''

CARE_JS = r'''<script>
(function () {
  "use strict";
  var KEY = "eundamchae-care-checklist-v1";
  var boxes = Array.prototype.slice.call(document.querySelectorAll(".care-check"));
  if (!boxes.length) return;
  var stages = Array.prototype.slice.call(document.querySelectorAll(".care-stage"));
  var store = {};
  try { store = JSON.parse(window.localStorage.getItem(KEY) || "{}") || {}; } catch (e) { store = {}; }
  function save() {
    try { window.localStorage.setItem(KEY, JSON.stringify(store)); } catch (e) {}
  }
  function mark(label, on) {
    if (label && label.classList) label.classList.toggle("is-done", !!on);
  }
  function render() {
    var totalDone = 0;
    stages.forEach(function (st) {
      var id = st.getAttribute("data-stage");
      var bs = boxes.filter(function (b) { return b.getAttribute("data-stage") === id; });
      var done = bs.filter(function (b) { return b.checked; }).length;
      var pct = bs.length ? Math.round(done * 100 / bs.length) : 0;
      var fill = st.querySelector(".care-bar-fill");
      var cnt = st.querySelector(".care-stage-count");
      if (fill) fill.style.width = pct + "%";
      if (cnt) cnt.textContent = done + " / " + bs.length;
      var jump = document.querySelector('.care-jump[data-jump="' + id + '"]');
      if (jump) {
        var jc = jump.querySelector("small");
        if (jc) jc.textContent = done + " / " + bs.length;
        jump.classList.toggle("is-done", bs.length > 0 && done === bs.length);
      }
      totalDone += done;
    });
    var totalAll = boxes.length;
    var pctAll = totalAll ? Math.round(totalDone * 100 / totalAll) : 0;
    var fillAll = document.getElementById("careOverallFill");
    var barAll = document.getElementById("careOverallBar");
    var txt = document.getElementById("careTotal");
    if (fillAll) fillAll.style.width = pctAll + "%";
    if (barAll) barAll.setAttribute("aria-valuenow", String(pctAll));
    if (txt) txt.textContent = totalDone + " / " + totalAll + " 완료 · " + pctAll + "%";
  }
  boxes.forEach(function (b) {
    var label = b.parentNode;
    if (store[b.id]) b.checked = true;
    mark(label, b.checked);
    b.addEventListener("change", function () {
      if (b.checked) { store[b.id] = 1; } else { delete store[b.id]; }
      mark(label, b.checked);
      save();
      render();
    });
  });
  var printBtn = document.getElementById("carePrint");
  if (printBtn) printBtn.addEventListener("click", function () { window.print(); });
  var resetBtn = document.getElementById("careReset");
  if (resetBtn) resetBtn.addEventListener("click", function () {
    if (!window.confirm("체크한 내용을 모두 지울까요?")) return;
    boxes.forEach(function (b) { b.checked = false; delete store[b.id]; mark(b.parentNode, false); });
    store = {};
    save();
    render();
  });
  render();
})();
</script>'''

CARE_STAGES = [
    {
        "id": "stage1", "num": "1", "kicker": "1단계", "short": "퇴원 전",
        "title": "퇴원 전 — 집으로 돌아가기 전에",
        "lead": "병원에서 퇴원하기 전에 미리 확인해 두면, 신청과 첫 주가 한결 수월해집니다.",
        "items": [
            ("주치의에게 지금 식사·씻기·화장실·옷 입기에서 어느 정도 도움이 필요한지 진료기록에 적어 달라고 요청합니다.",
             "방문조사와 의사소견서의 바탕이 됩니다."),
            ("최근 6개월 안에 입원·수술·골절이 있었는지 확인합니다.",
             "이런 ‘급성기 질환’ 때는 상태가 안정되기 전에 신청하면 등급판정이 보류되거나 기각될 수 있어, 공단 운영센터와 먼저 상의하는 것이 좋습니다."),
            ("퇴원 후 어디에서 지내실지 정합니다.",
             "노인요양시설(시설급여)에 입소하시면 복지용구 급여는 이용할 수 없습니다."),
            ("65세 이상인지, 65세 미만이면 치매·뇌혈관질환·파킨슨병 등 노인성 질병에 해당하는지 확인합니다.",
             "65세 미만은 노인성 질병 해당 여부를 등급판정위원회에서 최종 확인합니다."),
            ("관할 국민건강보험공단 노인장기요양보험 운영센터(1577-1000)에 전화해 신청 순서와 준비물을 먼저 확인합니다.",
             "가까운 지사·운영센터 안내는 공단 대표전화나 노인장기요양보험 누리집에서 받을 수 있습니다."),
            ("어르신과 보호자 신분증, 가족관계를 확인할 수 있는 서류를 한곳에 모읍니다.",
             "대리인이 신청할 때는 대리인지정서와 대리인 신분증도 필요합니다."),
            ("병원 진단서·검사 결과·복용 중인 약 목록을 한 파일에 정리합니다.",
             "의사소견서를 발급받을 때 의료기관에 함께 보여 주면 좋습니다."),
            ("같이 사는 가족이 있는지, 낮과 밤에 혼자 계시는 시간이 얼마나 되는지 적어 둡니다.",
             "돌볼 가족이 없는 경우 등에는 인정서가 도착하기 전에도 급여를 받을 수 있는 제도가 있습니다(공단 확인 필요)."),
        ],
        "related": [
            ("c/consult.html", "보호자 안내 · 급여 확인 4줄"),
            ("c/mobility.html", "이동·보행 보조"),
            ("c/bedroom.html", "침실·욕창 예방"),
            ("c/meal.html", "한 끼 돌봄 · 죽·오트밀"),
        ],
    },
    {
        "id": "stage2", "num": "2", "kicker": "2단계", "short": "장기요양 신청",
        "title": "장기요양 인정 신청 — 신청부터 결과 통지까지",
        "lead": "신청하면 공단 직원의 방문조사와 등급판정위원회 심의를 거쳐 등급이 정해집니다. 보통 신청일부터 30일 이내에 결과가 나옵니다.",
        "items": [
            ("신청 방법을 정합니다 — 공단 지사(운영센터) 방문, 우편, 팩스, 인터넷(노인장기요양보험 누리집), 「건강보험25시」 앱, 정부24(생애 최초).",
             "65세 미만의 첫 신청·재신청과 외국인은 인터넷·앱 신청이 되지 않습니다. 갱신은 전화 신청도 가능합니다."),
            ("장기요양인정신청서를 준비합니다.",
             "공단 지사 또는 노인장기요양보험 누리집 ‘서식자료실’에서 내려받습니다."),
            ("신분증을 챙깁니다.",
             "방문 신청은 신분증 제시, 우편·팩스 신청은 신분증 사본을 냅니다. 대리 신청이면 대리인지정서·대리인 신분증·가족관계를 확인할 신분증이 함께 필요합니다."),
            ("대리 신청이 가능한 사람인지 확인합니다.",
             "가족·친족·이해관계인, 사회복지전담공무원, 치매안심센터의 장(치매환자에 한정), 시장·군수·구청장이 지정한 사람이 신청할 수 있습니다."),
            ("공단에서 ‘의사소견서 발급의뢰서’를 받아 의료기관에서 의사소견서를 발급받습니다.",
             "신청서와 함께 내는 것이 원칙이지만 65세 이상은 등급판정위원회 심의 전까지 내도 됩니다. 의뢰서를 받아 내면 발급비용의 80%를 공단이 부담합니다(일반 본인부담 20%). 의뢰서 없이 발급받으면 전액 본인 부담입니다."),
            ("방문조사 날짜와 시간을 공단 직원과 정합니다.",
             "원하는 장소와 시간은 협의해 조정할 수 있습니다. 공단 직원이 거주지로 방문해 12개 영역 90개 항목을 조사합니다."),
            ("방문조사 때는 평소 모습 그대로 보여 드리고, 밤 시간·화장실·식사에서 실제로 어려운 점을 구체적으로 말씀합니다.", ""),
            ("결과를 기다립니다 — 신청일부터 30일 이내에 등급판정을 마칩니다.",
             "정밀조사가 필요한 경우 30일 범위 안에서 한 번 더 연장될 수 있습니다."),
            ("결과를 받으면 장기요양인정서·개별장기요양이용계획서·복지용구 급여확인서를 함께 보관합니다.",
             "결과에 이의가 있으면 통보받은 날부터 90일 이내에 공단에 심사청구할 수 있습니다."),
        ],
        "related": [
            ("c/consult.html", "보호자 안내 · 급여 확인 4줄"),
            ("p/electric-bed.html", "전동침대 (대여)"),
            ("p/manual-wheelchair.html", "수동휠체어 (대여)"),
            ("p/adult-walker.html", "성인용보행기 (실버카형)"),
        ],
    },
    {
        "id": "stage3", "num": "3", "kicker": "3단계", "short": "집 안 안전 점검",
        "title": "집 안 안전 점검 — 넘어지기 쉬운 곳부터",
        "lead": "퇴원 후 첫 주가 가장 위험합니다. 집 안을 한 바퀴 돌며 손볼 곳을 적어 두세요.",
        "items": [
            ("현관과 방 문턱, 좁은 통로를 살펴봅니다.",
             "문 폭이 보행기·휠체어에 맞는지, 문턱에 경사로가 필요한 곳이 있는지 적어 둡니다."),
            ("욕실 바닥의 물기와 미끄럼 위험을 확인합니다.",
             "미끄럼방지 매트·스티커·액, 미끄럼방지 욕실화를 함께 생각합니다."),
            ("욕조와 화장실 옆, 손잡이를 붙일 자리를 정합니다.",
             "벽 재질과 타공 가능 여부를 먼저 보고, 무타공 흡착형은 붙일 면의 조건을 확인합니다."),
            ("변기 높이와 앉았다 일어서는 동작을 살펴봅니다.",
             "변기 높임판, 변기 안전 프레임, 이동변기 중 어디에 손이 닿기 쉬운지 봅니다."),
            ("침대 높이와 밤 사이 낙상 위험을 확인합니다.",
             "침대 난간, 낙상 알림 매트, 침대 이탈 알림 센서, 침대 옆 야간등을 함께 봅니다."),
            ("밤에 다니는 길(침실→화장실→부엌)에 걸림돌과 어두운 곳이 없는지 확인합니다.",
             "모션 감지 야간등, 야광 스위치 커버, 문고리 보조 손잡이로 보완합니다."),
            ("자주 쓰는 물건의 높이와 보관 위치를 살펴봅니다.",
             "무릎을 굽히거나 의자에 올라가지 않아도 손이 닿는 곳으로 옮깁니다."),
            ("응급할 때 연락할 번호와 큰 글씨 안내를 눈에 띄는 곳에 붙입니다.",
             "보호자 호출 벨, 큰 글씨 전화기·메모판을 함께 두면 좋습니다."),
        ],
        "related": [
            ("c/bathroom.html", "욕실·안전 손잡이"),
            ("c/bedroom.html", "침실·욕창 예방"),
            ("c/daily.html", "생활·식사 편의"),
            ("p/safety-handle.html", "안전손잡이 (벽면 설치형)"),
            ("p/no-drill-handle.html", "무타공 안전손잡이"),
            ("p/non-slip-mat.html", "미끄럼방지 매트"),
            ("p/indoor-ramp.html", "경사로 (실내용)"),
            ("p/bed-rail.html", "침대 난간"),
            ("p/bedside-night-light.html", "침대 옆 야간등"),
        ],
    },
    {
        "id": "stage4", "num": "4", "kicker": "4단계", "short": "식사·위생·이동",
        "title": "식사·위생·이동 준비물 — 매일 쓰는 것부터",
        "lead": "큰 용구보다 매일 쓰는 작은 물건이 삶을 바꿉니다. 집 구조와 어르신 체격에 맞는지 함께 보세요.",
        "items": [
            ("식사: 삼키기 편한 죽·오트밀·미음과 손에 잡기 쉬운 식기를 준비합니다.",
             "죽·오트밀·연하도움식은 완제품 그대로이며 식품은 복지용구 급여 대상이 아닙니다. 식사 보조 그립 식기, 큰 손잡이 컵, 흡착 식판, 방수 턱받이를 함께 봅니다."),
            ("목욕·위생: 앉아서 씻을 자리와 샤워 도구를 준비합니다.",
             "목욕의자(등받이형·팔걸이형·스툴형·배스보드), 샤워 호스 연장, 샴푸캡, 이동욕조(대여) 중 집 욕실 구조에 맞는 것을 고릅니다."),
            ("배변: 밤 시간 화장실 이동과 기저귀 갈이를 준비합니다.",
             "이동변기(등받이형·접이식), 간이변기, 변기 안전 프레임, 성인용 기저귀·방수패드(비급여), 기저귀 갈이 매트·간병용 물티슈를 함께 봅니다."),
            ("이동: 집 안과 밖을 오갈 보행 보조를 정합니다.",
             "성인용보행기(실버카형·롤레이터형·전방형), 지팡이, 수동휠체어(대여), 실내·실외 경사로를 어르신 키와 체격에 맞춰 고릅니다."),
            ("침실: 침대와 욕창 예방 용구를 확인합니다.",
             "전동침대·수동침대(대여), 욕창예방매트리스·방석, 자세변환용구는 급여·대여 여부를 상담 때 확인합니다."),
            ("복용 중인 약을 요일별로 정리하고 약 목록을 한곳에 둡니다.",
             "요일별 약통, 약 냉장 보관함을 쓰고, 새로 받은 약은 목록에 적어 둡니다."),
            ("매일 재는 체온·혈압·산소포화도 값을 적어 둘 노트를 마련합니다.",
             "체온계·혈압계·산소포화도 측정기는 비급여 의료기기이며, 잰 값의 해석은 의료진과 상의합니다."),
            ("서류를 한 파일에 모읍니다.",
             "장기요양인정서, 개별장기요양이용계획서, 복지용구 급여확인서, 계약서, 급여제공 명세서를 함께 보관합니다. 복지용구 급여는 공단이 지정한 복지용구사업소에서만 이용할 수 있습니다."),
        ],
        "related": [
            ("c/bathroom.html", "욕실·안전 손잡이"),
            ("c/toileting.html", "배변·간병 케어"),
            ("c/mobility.html", "이동·보행 보조"),
            ("c/meal.html", "한 끼 돌봄 · 죽·오트밀"),
            ("p/bath-chair.html", "목욕의자 (등받이형)"),
            ("p/mobile-bath.html", "이동욕조 (대여)"),
            ("p/commode-chair.html", "이동변기"),
            ("p/wheelchair-lightweight.html", "수동휠체어 (경량 이동형)"),
            ("p/pressure-mattress.html", "욕창예방매트리스"),
            ("p/nubahe-pollock-egg.html", "NUBAHE 오트밀 황태계란"),
            ("p/tableware-grip.html", "식사 보조 그립 식기"),
            ("p/pill-box.html", "요일별 약통"),
        ],
    },
]

CARE_FAQ = [
    ("장기요양 신청은 누가, 언제부터 할 수 있나요?",
     "65세 이상이거나, 65세 미만이라도 치매·뇌혈관질환·파킨슨병 등 노인성 질병이 있어 6개월 이상 혼자서 일상생활을 하기 어렵다고 판단되면 본인 또는 대리인이 신청할 수 있습니다. 최근 6개월 안에 입원·수술·골절로 기능 상태가 갑자기 달라진 경우에는 등급판정이 보류되거나 기각될 수 있으니, 관할 공단 운영센터(1577-1000)에 먼저 상담해 보세요."),
    ("복지용구는 1년에 얼마까지 쓸 수 있나요?",
     "수급자 1인당 연간 160만 원 한도입니다. 공단부담금과 본인부담금을 합친 급여비용 기준이며, 구입과 대여를 모두 합산합니다. 기간은 달력 연도가 아니라 최초 장기요양인정 유효기간이 시작된 날부터 매 1년이고, 한도를 넘는 금액은 전액 본인이 부담합니다. 금액과 기준은 해마다 달라질 수 있어 공단 확인이 필요합니다."),
    ("복지용구 본인부담률은 얼마인가요?",
     "일반 15%, 40% 감경 9%, 60% 감경 6%, 기초생활수급자(의료급여) 0%입니다. 장기요양등급이 아니라 의료급여 자격과 건강보험료 순위·재산 기준에 따라 정해지며, 감경 여부는 국민건강보험공단에서 확인하실 수 있습니다."),
    ("급여로 복지용구를 사려면 어디서 사야 하나요?",
     "공단이 지정한 복지용구사업소에서만 급여로 구입·대여하실 수 있습니다. 방문할 때 장기요양인정서, 개별장기요양이용계획서, 복지용구 급여확인서를 내고 계약하며, 사업소가 급여 가능 여부와 남은 한도를 조회합니다. 은담채는 아직 복지용구사업소 지정 전으로, 지금은 상품 안내와 상담을 먼저 드리고 있습니다."),
]


def care_stage_html(s):
    items = []
    for i, pair in enumerate(s["items"], 1):
        title, hint = pair[0], pair[1] if len(pair) > 1 else ""
        cid = f"ci-{s['id']}-{i}"
        hint_html = f'<span class="care-hint">{esc(hint)}</span>' if hint else ""
        items.append(
            f'<label class="care-item" for="{cid}">'
            f'<input class="care-check" type="checkbox" id="{cid}" data-stage="{s["id"]}">'
            f'<span class="care-item-txt"><strong>{esc(title)}</strong>{hint_html}</span>'
            f'</label>'
        )
    rels = "".join(
        f'<a class="care-rel-link" href="../../{esc(href)}">{esc(label)}</a>'
        for href, label in s["related"]
    )
    n = len(s["items"])
    return f'''<article class="care-stage" id="{s["id"]}" data-stage="{s["id"]}" aria-labelledby="{s["id"]}-title">
  <div class="care-stage-head">
    <span class="kicker">{esc(s["kicker"])}</span>
    <h2 id="{s["id"]}-title">{esc(s["title"])}</h2>
    <p class="care-lead">{esc(s["lead"])}</p>
  </div>
  <div class="care-stage-progress"><div class="care-bar"><span class="care-bar-fill"></span></div><span class="care-stage-count">0 / {n}</span></div>
  <div class="care-items">
    {"".join(items)}
  </div>
  <div class="care-rel"><span class="care-rel-label">은담채에서 함께 보시면 좋은 품목 (가격은 별도 문의)</span><div class="care-rel-links">{rels}</div></div>
</article>'''


def build_care_checklist():
    rel = "../../"
    total = sum(len(s["items"]) for s in CARE_STAGES)
    jumps = ""
    for s in CARE_STAGES:
        jumps += (
            f'<a class="care-jump" href="#{s["id"]}" data-jump="{s["id"]}">'
            f'<span class="care-jump-num">{esc(s["num"])}</span>'
            f'<strong>{esc(s["short"])}</strong>'
            f'<small>0 / {len(s["items"])}</small></a>'
        )
    stages_html = "\n".join(care_stage_html(s) for s in CARE_STAGES)
    faq_html = ""
    for q, a in CARE_FAQ:
        faq_html += f'<details><summary>{esc(q)}</summary><div class="ans">{esc(a)}</div></details>\n'

    print_btn_svg = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
                     'stroke-linejoin="round" aria-hidden="true"><path d="M6 9V2h12v7"/><path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/>'
                     '<rect x="6" y="14" width="12" height="8"/></svg>')

    facts = [
        ("160만 원", "복지용구 연간 한도", "공단부담금과 본인부담금을 합친 급여비용 기준이며, 구입과 대여를 모두 합산합니다."),
        ("최초 유효기간부터 1년", "한도 적용 기간", "달력 연도가 아니라 최초 장기요양인정 유효기간 개시일부터 매 1년입니다. 한도를 넘는 금액은 전액 본인 부담입니다."),
        ("15% · 9% · 6% · 0%", "본인부담률", "일반 15%, 40% 감경 9%, 60% 감경 6%, 기초생활수급자(의료급여) 0%. 등급이 아니라 의료급여 자격과 건강보험료 순위·재산 기준에 따릅니다."),
        ("30일 이내", "등급판정 기간", "신청서를 제출한 날부터 30일 이내에 등급판정을 마칩니다. 정밀조사가 필요하면 30일 범위에서 연장될 수 있습니다."),
    ]
    facts_html = "".join(
        f'<div class="care-fact"><b>{esc(v)}</b><strong>{esc(t)}</strong><small>{esc(d)}</small></div>'
        for v, t, d in facts
    )

    flow = [
        ("신청", "공단 지사(운영센터) 방문·우편·팩스·인터넷, 「건강보험25시」 앱, 정부24(생애 최초). 장기요양인정신청서와 의사소견서(65세 이상은 심의 전까지), 신분증을 냅니다."),
        ("방문조사", "공단 직원이 거주지로 방문해 12개 영역 90개 항목을 조사합니다. 일정은 사전에 통보하며 원하는 장소와 시간을 협의해 조정할 수 있습니다."),
        ("의사소견서", "공단이 안내한 발급의뢰서를 받아 의료기관에서 발급받아 냅니다. 의뢰서를 받아 내면 발급비용의 80%를 공단이 부담합니다(일반 본인부담 20%)."),
        ("등급판정", "등급판정위원회가 방문조사 결과와 의사소견서를 바탕으로 심의해 1~5등급 또는 인지지원등급을 정합니다. 신청일부터 30일 이내가 원칙입니다."),
        ("결과 통지", "장기요양인정서, 개별장기요양이용계획서, 복지용구 급여확인서를 받습니다. 결과에 이의가 있으면 통보받은 날부터 90일 이내 공단에 심사청구할 수 있습니다."),
        ("복지용구 이용", "공단이 지정한 복지용구사업소에 인정서·이용계획서·급여확인서를 내고 계약한 뒤 본인부담금을 냅니다. 사업소가 급여 가능 여부와 남은 한도를 조회합니다."),
    ]
    flow_html = "".join(
        f'<div class="care-flow-step"><strong>{esc(t)}</strong><span>{esc(d)}</span></div>'
        for t, d in flow
    )

    grades = [
        ("1등급", "일상생활에서 전적으로 다른 사람의 도움이 필요한 상태", "95점 이상"),
        ("2등급", "일상생활에서 상당 부분 다른 사람의 도움이 필요한 상태", "75점 이상 95점 미만"),
        ("3등급", "일상생활에서 부분적으로 다른 사람의 도움이 필요한 상태", "60점 이상 75점 미만"),
        ("4등급", "일상생활에서 일정 부분 다른 사람의 도움이 필요한 상태", "51점 이상 60점 미만"),
        ("5등급", "치매환자", "45점 이상 51점 미만"),
        ("인지지원등급", "치매환자", "45점 미만"),
    ]
    grades_html = "".join(
        f"<tr><td><strong>{esc(g)}</strong></td><td>{esc(d)}</td><td>{esc(p)}</td></tr>"
        for g, d, p in grades
    )

    benefit_rows = [
        ("이용 대상", "장기요양인정서에 재가급여(또는 가족요양비 지급대상자)로 표시된 수급자. 노인요양시설에 입소한 분은 복지용구를 이용할 수 없습니다."),
        ("연간 한도", "수급자 1인당 연간 160만 원(공단부담금+본인부담금 합산, 구입·대여 합산). 최초 장기요양인정 유효기간 개시일부터 매 1년이며, 한도를 넘는 금액은 전액 본인 부담입니다."),
        ("본인부담률", "일반 15% · 40% 감경 9% · 60% 감경 6% · 기초생활수급자(의료급여) 0%. 등급이 아니라 의료급여 자격과 건강보험료 순위·재산 기준에 따라 정해집니다."),
        ("이용 방법", "공단이 지정한 복지용구사업소에서 장기요양인정서·개별장기요양이용계획서·복지용구 급여확인서를 내고 계약합니다. 사업소가 급여 가능 여부와 남은 한도, 사용 가능 기간을 조회합니다."),
        ("부대비용", "고시 가격에 배송비, 설치·철거비, 수리·부품 교체료, 세정·소독비가 포함되어 있어 사업소가 따로 청구할 수 없습니다."),
        ("의료급여 수급권자", "복지용구사업소에 가기 전에 주소지 시장·군수·구청장에게 장기요양급여를 신청해 입소·이용의뢰서를 먼저 발급받아야 합니다."),
        ("유효기간·갱신", "처음 인정 유효기간은 2년이고, 갱신 때는 1등급 5년 · 2~4등급 4년 · 5등급·인지지원등급 2년입니다. 갱신 신청은 유효기간이 끝나기 90일 전부터 30일 전까지 합니다."),
    ]
    benefit_html = "".join(
        f"<tr><th>{esc(k)}</th><td>{esc(v)}</td></tr>" for k, v in benefit_rows
    )

    official = [
        ("노인장기요양보험 누리집", "국민건강보험공단 운영 · 신청서식·제도 안내", "https://www.longtermcare.or.kr"),
        ("장기요양인정 신청절차", "국민건강보험공단 공식 안내", "https://www.nhis.or.kr/static/html/wbda/c/wbdac02.html"),
        ("노인장기요양보험제도 안내", "보건복지부 정책 안내", "https://mohw.go.kr/menu.es?mid=a10712030100"),
        ("복지용구 급여범위 및 급여기준 등에 관한 고시", "보건복지부 고시 제2026-13호 · 국민건강보험공단 법령", "https://www.nhis.or.kr/lm/lmxsrv/law/lawFullContent.do?SEQ=96"),
    ]
    official_html = "".join(
        f'<a href="{esc(url)}" target="_blank" rel="noopener noreferrer"><strong>{esc(name)}</strong><span>{esc(note)}</span><span>{esc(url)}</span></a>'
        for name, note, url in official
    )

    body = f'''
<div class="page-head">
  <div class="wrap">
    <nav class="crumb" aria-label="위치"><a href="../../index.html">홈</a><span>&gt;</span>요양·장기요양 준비 체크리스트</nav>
    <h1>요양·장기요양 준비 체크리스트</h1>
    <p class="desc">부모님 퇴원을 앞두고 무엇부터 챙겨야 할지 막막하실 때, 단계별로 하나씩 확인해 보세요. 체크한 내용은 이 브라우저에만 저장되고, 인쇄해서 병원·가족과 함께 보실 수 있습니다.</p>
  </div>
</div>

<section class="sec" style="padding-top:36px" id="checklist">
  <div class="wrap">
    <p class="print-only" style="margin:0 0 8px;font-size:12px;color:#555">은담채 · 요양·장기요양 준비 체크리스트 · 2027년 1월 확인 기준 · eundamchae.com</p>
    <div class="care-toolbar no-print">
      <div class="care-overall">
        <div class="care-overall-top"><strong>전체 진행률</strong><span id="careTotal" aria-live="polite">0 / {total} 완료 · 0%</span></div>
        <div class="care-bar care-bar-lg" id="careOverallBar" role="progressbar" aria-label="전체 체크 진행률" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0"><span class="care-bar-fill" id="careOverallFill"></span></div>
      </div>
      <div class="care-tools">
        <button type="button" class="btn btn-sage btn-sm" id="carePrint">{print_btn_svg} 인쇄하기</button>
        <button type="button" class="btn btn-line btn-sm" id="careReset">체크 초기화</button>
      </div>
    </div>
    <p class="care-save-note no-print">체크한 내용은 이 브라우저에만 저장되며 서버로 보내지 않습니다. 다른 기기에서는 체크 내용이 보이지 않습니다.</p>
    <div class="care-jumps no-print">
      {jumps}
    </div>
    {stages_html}
  </div>
</section>

<section class="sec sec-white" id="official">
  <div class="wrap">
    <div class="sec-head">
      <span class="kicker">공식 제도 안내</span>
      <h2>노인장기요양보험, 이 순서로 진행됩니다</h2>
      <p>국민건강보험공단이 안내하는 장기요양인정 신청과 복지용구 이용 절차를 한 장으로 정리했습니다. 2027년 1월 확인 기준입니다.</p>
    </div>
    <div class="care-facts">
      {facts_html}
    </div>

    <h3 class="care-sub">인정 신청부터 복지용구 이용까지 6단계</h3>
    <div class="care-flow">
      {flow_html}
    </div>

    <h3 class="care-sub">장기요양 인정등급 기준</h3>
    <div class="table-scroll care-tables">
      <table class="info-table">
        <thead><tr><th>등급</th><th>심신의 기능상태</th><th>장기요양인정점수</th></tr></thead>
        <tbody>{grades_html}</tbody>
      </table>
    </div>
    <p class="note" style="margin-top:14px"><strong>알아 두세요</strong> · 신청일부터 30일 이내에 등급판정을 마치며, 정밀조사가 필요한 경우 30일 범위에서 연장될 수 있습니다. 처음 인정 유효기간은 2년이고, 갱신 때는 1등급 5년 · 2~4등급 4년 · 5등급·인지지원등급 2년입니다(노인장기요양보험법 시행령 제8조, 2027년 1월 1일 시행).</p>

    <h3 class="care-sub">복지용구 급여, 이것만은 확인하세요</h3>
    <div class="table-scroll care-tables">
      <table class="info-table">
        <tbody>{benefit_html}</tbody>
      </table>
    </div>

    <h3 class="care-sub">공식 안내 링크</h3>
    <div class="care-official">
      {official_html}
    </div>
    <p class="note" style="margin-top:14px"><strong>전화 상담</strong> · 국민건강보험공단 대표전화 <a href="tel:1577-1000" style="font-weight:700;color:var(--sage-d);text-decoration:underline;text-underline-offset:3px">1577-1000</a> (평일 09:00~18:00). 가까운 공단 지사·노인장기요양보험 운영센터를 안내받을 수 있습니다.</p>
    <p class="note" style="margin-top:12px"><strong>참고 안내</strong> · 이 페이지는 공개된 제도와 공단 안내를 알기 쉽게 정리한 참고 자료입니다. 실제 급여 결정과 청구는 국민건강보험공단과 지정 복지용구사업소의 안내가 기준이며, 금액과 기준은 해마다 달라질 수 있어 신청 전 공단에 최신 기준을 확인해 주세요. 은담채는 아직 공단이 지정한 복지용구사업소가 아니며, 지금은 상품 소개와 상담을 먼저 드립니다.</p>
  </div>
</section>

<section class="sec" id="faq">
  <div class="wrap">
    <div class="sec-head">
      <span class="kicker">자주 묻는 질문</span>
      <h2>신청 전에 많이 물어보시는 것</h2>
    </div>
    <div class="faq">
{faq_html}    </div>
  </div>
</section>

<section class="sec" style="padding-top:0">
  <div class="wrap">
    <div class="cta-box">
      <div>
        <span class="kicker">상담 안내</span>
        <h2>체크하다 막히시면<br>전화로 편하게 물어보세요</h2>
        <p>어르신 키와 체격, 집 구조, 쓰시는 곳을 알려 주시면 상품을 함께 좁혀 드립니다. 지금은 미리보기 단계로 주문과 결제는 받지 않습니다.</p>
      </div>
      <div class="cta-contact">
        <a class="btn btn-sage" href="tel:{TEL}">{TEL_SVG} 전화 상담 {TEL}</a>
        <a class="btn btn-line" href="mailto:{EMAIL}">이메일 문의 {EMAIL}</a>
        <p style="font-size:15.5px;color:#4d473f;margin-top:2px">오시는 곳 · {ADDR}</p>
      </div>
    </div>
  </div>
</section>
'''

    faq_ld = {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in CARE_FAQ]}
    ld = {"@context": "https://schema.org", "@graph": [
        org_node(),
        crumb_node([("홈", "index.html"), ("요양·장기요양 준비 체크리스트", "tools/care-checklist/")]),
        {"@type": "WebApplication", "name": "은담채 요양·장기요양 준비 체크리스트",
         "url": BASE + "tools/care-checklist/",
         "applicationCategory": "LifestyleApplication", "operatingSystem": "Web",
         "browserRequirements": "자바스크립트 사용", "inLanguage": "ko",
         "isAccessibleForFree": True,
         "description": "퇴원 전 준비, 장기요양 인정 신청, 집 안 안전 점검, 식사·위생·이동 준비물을 단계별로 확인하는 체크리스트. 체크 내용은 브라우저에만 저장됩니다.",
         "publisher": {"@id": BASE + "#org"}},
        faq_ld,
    ]}
    extra_head = CARE_CSS
    body = body + "\n" + CARE_JS
    write("tools/care-checklist/index.html", page(
        rel,
        "요양·장기요양 준비 체크리스트 | 은담채",
        "퇴원 전 준비부터 장기요양 인정 신청, 집 안 안전 점검, 식사·위생·이동 준비물까지 단계별로 체크하는 무료 체크리스트. 진행률 저장과 인쇄를 지원합니다.",
        "tools/care-checklist/", body, "", jsonld(ld), extra_head=extra_head))


# ------------------------------------------------------------------ misc

def build_misc():
    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>',
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    urls = ["index.html", "shop/index.html", "tools/care-checklist/"] + [f"c/{c['slug']}.html" for c in CATS] + [f"p/{p['slug']}.html" for p in PRODUCTS]
    for u in urls:
        sitemap.append(f'  <url><loc>{BASE}{u}</loc><lastmod>{SITE["date"]}</lastmod></url>')
    sitemap.append("</urlset>")
    write("sitemap.xml", "\n".join(sitemap) + "\n")
    write("robots.txt", "User-agent: *\nDisallow: /\n")
    write(".nojekyll", "")
    n_food = sum(1 for p in PRODUCTS if is_food(p))
    n_gosi = len(PRODUCTS) - n_food
    lines = ["# 은담채 (비공개 미리보기 · noindex, nofollow)", "",
             f"부모님 돌봄 복지용구·생활 안전용품 안내몰. 장기요양 복지용구 고시 품목과 생활·의료기기 {n_gosi}품목, ㈜푸른가족 식품 {n_food}품목.",
             "가격은 복지용구 '별도 문의 · 급여 적용 여부 확인', 식품 '별도 문의'. 복지용구 급여는 공단 지정 복지용구사업소에서만 이용 가능. 식품은 급여 대상 아님.",
             f"문의: {COMPANY} · {TEL} · {EMAIL} · {ADDR}", "",
             "## 페이지", "- 홈: " + BASE + "index.html", "- 전체 품목: " + BASE + "shop/index.html", "- 요양·장기요양 준비 체크리스트: " + BASE + "tools/care-checklist/"]
    for c in CATS:
        lines.append(f"- {c['name']}: {BASE}c/{c['slug']}.html")
    for p in PRODUCTS:
        lines.append(f"- {p['name']}: {BASE}p/{p['slug']}.html")
    write("llms.txt", "\n".join(lines) + "\n")
    # 404
    body = f'''
<div class="page-head"><div class="wrap"><h1>찾으시는 페이지를 찾지 못했습니다</h1><p class="desc">주소가 바뀌었거나 없어진 페이지입니다. 아래에서 다시 찾아보세요.</p></div></div>
<section class="sec"><div class="wrap">
  <p style="font-size:18px;line-height:1.85;color:#4d473f;max-width:700px">품목 이름으로 찾으시거나, 전화 {TEL}로 문의해 주세요. 처음 화면으로 돌아가시려면 아래 버튼을 눌러 주세요.</p>
  <div class="btn-row" style="max-width:560px"><a class="btn btn-sage" href="index.html">처음 화면으로</a><a class="btn btn-line" href="shop/index.html">전체 품목 보기</a><a class="btn btn-line" href="tel:{TEL}">전화 상담 {TEL}</a></div>
</div></section>
'''
    write("404.html", page("", "페이지를 찾지 못했습니다 | 은담채", "찾으시는 페이지가 없습니다.", "404.html", body, ""))


def build_assets():
    write("assets/img/favicon.svg", art.FAVICON)
    write("assets/img/hero.svg", art.hero_svg())
    for c in CATS:
        write(f"assets/img/cat/{c['slug']}.svg", art.cat_art(c["slug"]))
    for p in PRODUCTS:
        fn = art.PRODUCT_ART[p["slug"]]
        write(f"assets/img/p/{p['slug']}.svg", fn())


def main():
    build_assets()
    build_home()
    build_shop()
    for c in CATS:
        build_category(c)
    for p in PRODUCTS:
        build_product(p)
    build_care_checklist()
    build_misc()
    print("built:", len(CATS), "categories,", len(PRODUCTS), "products")


if __name__ == "__main__":
    main()
