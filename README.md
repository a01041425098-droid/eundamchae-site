# 은담채 — 부모님 돌봄·생활 안전용품 (비공개 미리보기)

- 라이브(비공개 미리보기): https://a01041425098-droid.github.io/eundamchae-site/
- 상태: **noindex, nofollow** (전 페이지 `<meta name="robots">`), `robots.txt` `Disallow: /`, 주문·결제 없음, 가격 전부 `별도 문의 · 급여 적용 여부 확인`
- 운영: 주식회사 세보에너지 · 대전광역시 대덕구 벚꽃길 116-1 · 1522-1506 · a01041425098@gmail.com

## 구성

| 항목 | 내용 |
| --- | --- |
| 홈 | `index.html` — 히어로, 약속 3, 카테고리 7, 먼저 보여 드리는 품목 6, 보호자·병원 로비 안내(급여 확인 4줄), 급여 구분 표, FAQ 6 (FAQPage JSON-LD) |
| 전체 품목 | `shop/index.html` — 카테고리 필터 + 검색(`?cat=`·`?q=`) |
| 카테고리 | `c/mobility.html`(이동·보행 보조 5), `c/bedroom.html`(침실·욕창 예방 5), `c/bathroom.html`(욕실·안전 손잡이 5), `c/toileting.html`(배변·간병 케어 5), `c/daily.html`(생활·식사 편의 4), `c/meal.html`(한 끼 돌봄 · 죽·오트밀 10 — ㈜푸른가족 식품), `c/consult.html`(보호자 상담·병원 로비 체험) |
| 상품 상세 | `p/<slug>.html` 34종 — 자체 SVG 일러스트, 복지용구는 가격 `별도 문의 · 급여 적용 여부 확인`·고시 품목 표, 식품은 `별도 문의`(급여 대상 아님), 확인 사항, 전화·이메일 문의 |
| 기타 | `404.html`, `sitemap.xml`, `robots.txt`, `llms.txt` |
| 디자인 | 따뜻한 아이보리 `#faf9f6` · 먹색 글씨 · 세이지 그린/은빛 그레이 포인트 · 본문 17px · Pretendard 서브셋 자체 호스팅(SIL OFL 1.1) |
| 이미지 | `assets/img/p/*.svg` 34 + `assets/img/cat/*.svg` 7 + `hero.svg` + `favicon.svg` + `og.png` — 전부 자체 제작 도형 일러스트(타사 사진·로고 0건) |

## 다시 만들기

```bash
python3 tools/build.py        # data/products.json + tools/art.py → HTML·SVG·sitemap·llms.txt
python3 tools/subset_fonts.py # 사이트 글자만 남겨 Pretendard woff2 서브셋 (원본: /workspace/.tmp-fonts)
```

- 데이터: `data/products.json` (카테고리 7·품목 34·스펙·문의 문구)
- 그림: `tools/art.py` (상품 34·분류 7·히어로·파비콘)

## 법적·표기 원칙

- 의료기기·비의료기기 구분과 고시 품목은 2026-09-01 시행 고시 제2026-180호·공개 자료 기준. 허가되지 않은 효능·효과 표현 0건.
- 복지용구 급여는 공단 지정 복지용구사업소에서만 이용 가능 — 은담채는 아직 지정 전이며 상담·안내 중심으로 표기.
- 가격 숫자 0건(제품 가격), 모든 품목 `별도 문의 · 급여 적용 여부 확인`. 제도 안내의 연 한도 160만 원·본인부담률은 공개 제도 사실.
- 공식 연락처 3종만 사용: 대전광역시 대덕구 벚꽃길 116-1 / 1522-1506 / a01041425098@gmail.com. 개인 휴대폰 번호 0건.
- 오투조이 언급은 `c/consult.html` 1회 — "가정용 웰니스 기기(1.0~1.3 ATA, KC 적합등록), 의료 행위가 아닌 휴식용"으로만 표기.
- 공개 전환 시: `tools/build.py`의 `robots` 메타 제거·`robots.txt` Disallow 해제·도메인(CNAME) 연결·sitemap 제출.
- 식품(`meal`, 2026-12-30) — ㈜푸른가족 완제품 포장 그대로 재판매(소분·재포장 없음), 장기요양 복지용구 급여(공단 청구) 대상 아님, 가격 `별도 문의`. 효능·효과 표현 0건. 고령친화우수식품은 지정서(제2021-15호~제2025-24호)에 품목명이 실제로 적힌 5종만 지정번호까지 표기.
