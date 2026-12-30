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
        </ul>
      </div>
    </div>
    <div class="foot-biz"><b>사업자 정보</b> · {COMPANY} · 대표 김대현 · 사업자등록번호 {BIZNO} · {ADDR} · {TEL} · {EMAIL}</div>
    <p class="foot-note">이 페이지는 상품 정보 안내용 미리보기입니다. 제품의 가격과 장기요양 급여 적용 여부는 상담을 통해 확인해 주세요. 제품 그림은 연출용 일러스트로 실제 제품과 다를 수 있습니다. 복지용구 급여는 공단이 지정한 복지용구사업소에서만 이용하실 수 있습니다.</p>
  </div>
</footer>
{mbar(rel, "home" if active == "home" else ("shop" if active == "shop" else ("cat:consult" if active == "cat:consult" else "")))}'''


def page(rel, title, desc, canonical, body, active="", jsonld_text="", body_class=""):
    full_title = title if title.endswith("은담채") or "|" in title else f"{title} | 은담채"
    og_img = BASE + "assets/img/og.png"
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
{jsonld_text}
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


# ------------------------------------------------------------------ misc

def build_misc():
    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>',
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    urls = ["index.html", "shop/index.html"] + [f"c/{c['slug']}.html" for c in CATS] + [f"p/{p['slug']}.html" for p in PRODUCTS]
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
             "## 페이지", "- 홈: " + BASE + "index.html", "- 전체 품목: " + BASE + "shop/index.html"]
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
    build_misc()
    print("built:", len(CATS), "categories,", len(PRODUCTS), "products")


if __name__ == "__main__":
    main()
