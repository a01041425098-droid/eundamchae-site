# -*- coding: utf-8 -*-
"""은담채 자체 제작 SVG 일러스트 — 도형만으로 그림 (타사 이미지·사진 0건).
따뜻한 아이보리 바탕, 짙은 세이지 잉크 선, 은빛 그레이·세이지 포인트."""

LINE = "#4c574b"
SAGE = "#dfe7da"
SAGE_D = "#6f8570"
SAND = "#f1e6d2"
WOOD = "#d9c3ab"
WHITE = "#ffffff"
SOFT = "#c9d2c6"
WATER = "#b9c9c2"
BG = "#f6f3ec"
BASE_SHADOW = "#e9e4d8"
# 한 끼 돌봄(죽·오트밀) — 따뜻한 아이보리 계열 보조색
PEACH = "#ead0bd"
BERRY = "#b9806f"
NUT = "#dcc29c"
SESAME = "#6d6661"
BLACKSEED = "#57514b"
PUMP = "#e7c873"
CREAM = "#f4ead2"
MUSH = "#c7ad86"


def svg(inner, bg=BG, extra=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" role="img" aria-hidden="true" '
        f'focusable="false"{extra}><rect width="400" height="400" fill="{bg}"/>'
        f'<ellipse cx="200" cy="340" rx="128" ry="14" fill="{BASE_SHADOW}"/>{inner}</svg>'
    )


def _wheel(cx, cy, r, hub=6):
    return (
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#e6e3da" stroke="{LINE}" stroke-width="6"/>'
        f'<circle cx="{cx}" cy="{cy}" r="{hub}" fill="{LINE}"/>'
    )


def _drop(x, y, s=1.0):
    return (
        f'<path d="M{x} {y} q{-10*s} {14*s} 0 {22*s} q{10*s} {-8*s} 0 {-22*s} z" '
        f'fill="{WATER}" stroke="{LINE}" stroke-width="4" stroke-linejoin="round"/>'
    )


# ---------------------------------------------------------------- products

def adult_walker():
    return svg(
        f'<path d="M120 132 L120 210 M280 132 L280 210 M120 132 H280" stroke="{LINE}" stroke-width="8" stroke-linecap="round" fill="none"/>'
        f'<path d="M120 132 L98 122 M280 132 L302 122" stroke="{LINE}" stroke-width="10" stroke-linecap="round"/>'
        f'<circle cx="96" cy="121" r="7" fill="{SAGE_D}"/><circle cx="304" cy="121" r="7" fill="{SAGE_D}"/>'
        f'<rect x="110" y="198" width="180" height="28" rx="12" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M126 226 L114 312 M274 226 L286 312 M152 226 L154 312 M248 226 L246 312" stroke="{LINE}" stroke-width="7" stroke-linecap="round"/>'
        f'<path d="M126 278 H274" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/>'
        f'{_wheel(116, 320, 22)}'
        f'{_wheel(284, 320, 22)}'
        f'{_wheel(154, 322, 14, 4)}'
        f'{_wheel(246, 322, 14, 4)}'
    )


def rollator():
    return svg(
        f'<path d="M92 124 H308" stroke="{LINE}" stroke-width="9" stroke-linecap="round"/>'
        f'<rect x="78" y="112" width="40" height="22" rx="10" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="282" y="112" width="40" height="22" rx="10" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M128 128 L166 212 L128 304 M166 128 L128 212 L166 304" stroke="{LINE}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
        f'<path d="M234 128 L272 212 L234 304 M272 128 L234 212 L272 304" stroke="{LINE}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
        f'<rect x="146" y="206" width="108" height="22" rx="10" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'{_wheel(128, 318, 18, 5)}'
        f'{_wheel(166, 318, 18, 5)}'
        f'{_wheel(234, 318, 18, 5)}'
        f'{_wheel(272, 318, 18, 5)}'
    )


def cane():
    return svg(
        f'<path d="M172 116 q2 -34 38 -30 q30 3 26 30" fill="none" stroke="{LINE}" stroke-width="12" stroke-linecap="round"/>'
        f'<path d="M228 112 L212 302" stroke="{LINE}" stroke-width="12" stroke-linecap="round"/>'
        f'<path d="M226 120 L213 296" stroke="{SAGE_D}" stroke-width="4" stroke-linecap="round"/>'
        f'<rect x="198" y="298" width="28" height="26" rx="10" fill="{LINE}"/>'
        f'<circle cx="190" cy="113" r="9" fill="{SAND}" stroke="{LINE}" stroke-width="5"/>'
    )


def quad_cane():
    return svg(
        f'<rect x="166" y="92" width="70" height="22" rx="11" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="190" y="110" width="22" height="170" rx="8" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M201 274 L142 318 M201 274 L186 326 M201 274 L218 326 M201 274 L262 318" stroke="{LINE}" stroke-width="7" stroke-linecap="round"/>'
        f'<circle cx="140" cy="320" r="10" fill="{LINE}"/><circle cx="186" cy="328" r="10" fill="{LINE}"/>'
        f'<circle cx="218" cy="328" r="10" fill="{LINE}"/><circle cx="264" cy="320" r="10" fill="{LINE}"/>'
        f'<circle cx="201" cy="150" r="12" fill="{SAND}" stroke="{LINE}" stroke-width="5"/>'
    )


def manual_wheelchair():
    return svg(
        f'<circle cx="252" cy="256" r="66" fill="none" stroke="{LINE}" stroke-width="8"/>'
        f'<path d="M252 190 V322 M186 256 H318 M206 210 L298 302 M298 210 L206 302" stroke="{SOFT}" stroke-width="4"/>'
        f'<circle cx="252" cy="256" r="10" fill="{LINE}"/>'
        f'<rect x="118" y="206" width="112" height="20" rx="8" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="112" y="108" width="20" height="104" rx="9" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M116 112 L94 102" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
        f'<circle cx="92" cy="101" r="7" fill="{SAGE_D}"/>'
        f'<path d="M122 226 L122 292 M122 292 L126 304" stroke="{LINE}" stroke-width="7" stroke-linecap="round"/>'
        f'{_wheel(128, 304, 17, 5)}'
        f'<path d="M132 248 L94 282 H70" stroke="{LINE}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
    )


def electric_bed():
    return svg(
        f'<rect x="296" y="120" width="18" height="170" rx="8" fill="{WOOD}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="76" y="214" width="16" height="76" rx="8" fill="{WOOD}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M84 252 H300 M112 252 V312 M276 252 V312" stroke="{LINE}" stroke-width="9" stroke-linecap="round"/>'
        f'{_wheel(112, 320, 10, 4)}{_wheel(276, 320, 10, 4)}'
        f'<path d="M92 240 L232 240 L294 162 L300 190 L246 244 L92 244 Z" fill="{SAND}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<ellipse cx="270" cy="184" rx="20" ry="14" transform="rotate(-38 270 184)" fill="{WHITE}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="96" y="176" width="42" height="62" rx="10" fill="{WHITE}" stroke="{LINE}" stroke-width="5"/>'
        f'<circle cx="117" cy="194" r="7" fill="{SAGE_D}"/><circle cx="117" cy="216" r="7" fill="{SAND}" stroke="{LINE}" stroke-width="3"/>'
        f'<path d="M117 238 q16 12 34 4" fill="none" stroke="{LINE}" stroke-width="4" stroke-linecap="round"/>'
    )


def manual_bed():
    return svg(
        f'<rect x="296" y="126" width="18" height="160" rx="8" fill="{WOOD}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="78" y="182" width="16" height="104" rx="8" fill="{WOOD}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="88" y="212" width="210" height="30" rx="10" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<ellipse cx="264" cy="200" rx="34" ry="14" fill="{WHITE}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M86 250 H300 M112 250 V312 M276 250 V312" stroke="{LINE}" stroke-width="9" stroke-linecap="round"/>'
        f'{_wheel(112, 320, 10, 4)}{_wheel(276, 320, 10, 4)}'
        f'<path d="M84 270 H56" stroke="{LINE}" stroke-width="7" stroke-linecap="round"/>'
        f'<path d="M56 270 L48 250" stroke="{LINE}" stroke-width="7" stroke-linecap="round"/>'
        f'<circle cx="46" cy="246" r="10" fill="{SAGE}" stroke="{LINE}" stroke-width="5"/>'
    )


def pressure_mattress():
    return svg(
        f'<path d="M62 302 H338 M84 302 V326 M316 302 V326" stroke="{LINE}" stroke-width="9" stroke-linecap="round"/>'
        f'<rect x="70" y="184" width="260" height="94" rx="16" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<circle cx="104" cy="212" r="18" fill="{SAGE}" stroke="{LINE}" stroke-width="4"/>'
        f'<circle cx="154" cy="212" r="18" fill="{WHITE}" stroke="{LINE}" stroke-width="4"/>'
        f'<circle cx="204" cy="212" r="18" fill="{SAGE}" stroke="{LINE}" stroke-width="4"/>'
        f'<circle cx="254" cy="212" r="18" fill="{WHITE}" stroke="{LINE}" stroke-width="4"/>'
        f'<circle cx="300" cy="212" r="18" fill="{SAGE}" stroke="{LINE}" stroke-width="4"/>'
        f'<circle cx="104" cy="252" r="18" fill="{WHITE}" stroke="{LINE}" stroke-width="4"/>'
        f'<circle cx="154" cy="252" r="18" fill="{SAGE}" stroke="{LINE}" stroke-width="4"/>'
        f'<circle cx="204" cy="252" r="18" fill="{WHITE}" stroke="{LINE}" stroke-width="4"/>'
        f'<circle cx="254" cy="252" r="18" fill="{SAGE}" stroke="{LINE}" stroke-width="4"/>'
        f'<circle cx="300" cy="252" r="18" fill="{WHITE}" stroke="{LINE}" stroke-width="4"/>'
        f'<path d="M330 198 V166" fill="none" stroke="{LINE}" stroke-width="5" stroke-linecap="round"/>'
        f'<rect x="300" y="102" width="62" height="60" rx="12" fill="{WHITE}" stroke="{LINE}" stroke-width="5"/>'
        f'<circle cx="331" cy="128" r="12" fill="{SAGE}" stroke="{LINE}" stroke-width="4"/>'
        f'<path d="M314 146 H348" stroke="{LINE}" stroke-width="4" stroke-linecap="round"/>'
    )


def pressure_cushion():
    return svg(
        f'<rect x="88" y="168" width="224" height="122" rx="32" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="104" y="184" width="192" height="90" rx="22" fill="none" stroke="{SOFT}" stroke-width="4" stroke-dasharray="8 8"/>'
        f'<circle cx="146" cy="212" r="22" fill="{SAGE}" stroke="{LINE}" stroke-width="4"/>'
        f'<circle cx="200" cy="208" r="22" fill="{WHITE}" stroke="{LINE}" stroke-width="4"/>'
        f'<circle cx="254" cy="212" r="22" fill="{SAGE}" stroke="{LINE}" stroke-width="4"/>'
        f'<circle cx="160" cy="252" r="22" fill="{WHITE}" stroke="{LINE}" stroke-width="4"/>'
        f'<circle cx="232" cy="252" r="22" fill="{SAGE}" stroke="{LINE}" stroke-width="4"/>'
        f'<circle cx="304" cy="270" r="10" fill="{WHITE}" stroke="{LINE}" stroke-width="4"/>'
    )


def positioning_aid():
    return svg(
        f'<path d="M106 302 L106 198 Q106 178 124 186 L300 280 Q318 290 306 302 Z" fill="{SAND}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M106 240 L200 290" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        f'<rect x="232" y="112" width="104" height="46" rx="23" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M252 135 H316" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        f'<path d="M120 250 L162 274" stroke="{LINE}" stroke-width="4" stroke-linecap="round" stroke-dasharray="6 8"/>'
    )


def safety_handle():
    return svg(
        f'<rect x="84" y="86" width="232" height="220" rx="18" fill="#fbfaf7" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M84 196 H316 M84 300 H316" stroke="{SOFT}" stroke-width="3"/>'
        f'<rect x="102" y="186" width="196" height="28" rx="14" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<circle cx="124" cy="200" r="13" fill="{WHITE}" stroke="{LINE}" stroke-width="5"/>'
        f'<circle cx="276" cy="200" r="13" fill="{WHITE}" stroke="{LINE}" stroke-width="5"/>'
        f'<circle cx="124" cy="200" r="3" fill="{LINE}"/><circle cx="276" cy="200" r="3" fill="{LINE}"/>'
        f'<path d="M150 200 H250" stroke="{LINE}" stroke-width="4" stroke-linecap="round" stroke-dasharray="4 10"/>'
    )


def no_drill_handle():
    return svg(
        f'<rect x="84" y="86" width="232" height="220" rx="18" fill="{WHITE}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M84 196 H316 M84 300 H316 M200 86 V306" stroke="{SOFT}" stroke-width="3"/>'
        f'<circle cx="136" cy="196" r="26" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<circle cx="264" cy="196" r="26" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="120" y="186" width="160" height="22" rx="11" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="152" y="220" width="44" height="16" rx="8" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
        f'<circle cx="136" cy="196" r="8" fill="{WHITE}" stroke="{LINE}" stroke-width="4"/>'
        f'<circle cx="264" cy="196" r="8" fill="{WHITE}" stroke="{LINE}" stroke-width="4"/>'
    )


def bath_chair():
    return svg(
        f'<rect x="122" y="104" width="156" height="96" rx="16" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M150 132 H250" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        f'<rect x="112" y="198" width="176" height="30" rx="12" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<circle cx="152" cy="213" r="4" fill="{LINE}"/><circle cx="200" cy="213" r="4" fill="{LINE}"/><circle cx="248" cy="213" r="4" fill="{LINE}"/>'
        f'<rect x="92" y="170" width="26" height="14" rx="7" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="282" y="170" width="26" height="14" rx="7" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M128 228 L118 312 M272 228 L282 312 M160 228 V312 M240 228 V312" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
        f'<path d="M112 318 H126 M276 318 H290 M154 318 H166 M234 318 H246" stroke="{LINE}" stroke-width="10" stroke-linecap="round"/>'
        f'{_drop(300, 96, 0.8)}{_drop(322, 116, 0.6)}'
    )


def non_slip_mat():
    return svg(
        f'<rect x="74" y="182" width="252" height="124" rx="20" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="92" y="198" width="216" height="92" rx="14" fill="none" stroke="{SOFT}" stroke-width="4" stroke-dasharray="8 8"/>'
        + "".join(
            f'<circle cx="{x}" cy="{y}" r="5" fill="{LINE}"/>'
            for y in (224, 254, 284) for x in (118, 158, 198, 238, 278)
        )
        + f'<path d="M84 330 q26 -12 52 0 t52 0 t52 0 t52 0" fill="none" stroke="{WATER}" stroke-width="5" stroke-linecap="round"/>'
        + _drop(140, 106, 0.9) + _drop(232, 88, 0.9) + _drop(294, 118, 0.7)
    )


def mobile_bath():
    return svg(
        f'<rect x="86" y="140" width="228" height="22" rx="11" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M100 162 V256 Q100 286 132 286 H268 Q300 286 300 256 V162" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M118 196 q22 -12 44 0 t44 0 t44 0 t44 0" fill="none" stroke="{WATER}" stroke-width="5" stroke-linecap="round"/>'
        f'<path d="M136 290 V310 M264 290 V310" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
        f'{_wheel(136, 318, 12, 4)}{_wheel(264, 318, 12, 4)}'
        f'<path d="M292 140 V100 Q292 88 280 88 H246" fill="none" stroke="{LINE}" stroke-width="7" stroke-linecap="round"/>'
        f'<rect x="238" y="80" width="20" height="16" rx="6" fill="{SAGE_D}" stroke="{LINE}" stroke-width="4"/>'
        f'<circle cx="296" cy="120" r="9" fill="{SAND}" stroke="{LINE}" stroke-width="4"/>'
    )


def commode_chair():
    return svg(
        f'<rect x="134" y="96" width="132" height="98" rx="16" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="160" y="220" width="80" height="52" rx="10" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="114" y="192" width="172" height="30" rx="12" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<ellipse cx="200" cy="207" rx="34" ry="9" fill="{BG}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="94" y="164" width="26" height="14" rx="7" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="280" y="164" width="26" height="14" rx="7" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M128 222 L116 314 M272 222 L284 314" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
        f'{_wheel(116, 320, 11, 4)}{_wheel(284, 320, 11, 4)}'
    )


def incontinence_panty():
    return svg(
        f'<rect x="126" y="112" width="148" height="30" rx="12" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M130 142 L270 142 L260 252 Q232 270 200 232 Q168 270 140 252 Z" fill="{SAGE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<rect x="166" y="156" width="68" height="74" rx="18" fill="{WHITE}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M180 176 H220 M180 196 H220 M180 216 H220" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        f'<path d="M150 118 H250" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
    )


def wandering_sensor():
    return svg(
        f'<path d="M252 122 a44 44 0 0 1 34 34 M250 100 a66 66 0 0 1 52 52" fill="none" stroke="{SAGE_D}" stroke-width="6" stroke-linecap="round"/>'
        f'<rect x="144" y="156" width="112" height="122" rx="28" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<circle cx="200" cy="190" r="13" fill="{BG}" stroke="{LINE}" stroke-width="5"/>'
        f'<circle cx="200" cy="244" r="11" fill="{SAGE_D}" stroke="{LINE}" stroke-width="4"/>'
        f'<path d="M172 214 H228" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        f'<path d="M186 160 Q170 120 142 108" fill="none" stroke="{LINE}" stroke-width="5" stroke-linecap="round" stroke-dasharray="3 9"/>'
    )


def adult_diaper():
    return svg(
        f'<rect x="118" y="122" width="164" height="32" rx="10" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M120 154 L280 154 L270 278 Q200 302 130 278 Z" fill="{WHITE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<rect x="158" y="176" width="84" height="106" rx="20" fill="{SAGE}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M178 202 H222 M178 224 H222 M178 246 H222" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        f'<rect x="94" y="150" width="30" height="22" rx="8" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="276" y="150" width="30" height="22" rx="8" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
    )


def waterproof_pad():
    return svg(
        f'<rect x="82" y="164" width="236" height="146" rx="16" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="98" y="180" width="204" height="114" rx="10" fill="none" stroke="{SOFT}" stroke-width="4" stroke-dasharray="8 8"/>'
        f'<path d="M140 180 V294 M200 180 V294 M260 180 V294" stroke="{SOFT}" stroke-width="3"/>'
        + _drop(138, 98, 0.9) + _drop(214, 82, 1.0) + _drop(290, 104, 0.8)
    )


def indoor_ramp():
    return svg(
        f'<path d="M58 302 H342" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
        f'<rect x="266" y="232" width="70" height="70" rx="6" fill="#e6e1d3" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M96 302 L266 236 L266 302 Z" fill="{SAGE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M100 298 L262 235" stroke="{SAGE_D}" stroke-width="7" stroke-linecap="round"/>'
        f'<path d="M124 262 L190 236" stroke="{LINE}" stroke-width="5" stroke-linecap="round"/>'
        f'<path d="M190 236 L174 236 M190 236 L182 250" stroke="{LINE}" stroke-width="5" stroke-linecap="round"/>'
        f'<path d="M150 284 l14 -22 M186 272 l14 -22 M222 258 l14 -22" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
    )


def oral_irrigator():
    return svg(
        f'<rect x="132" y="196" width="112" height="112" rx="20" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="152" y="118" width="72" height="78" rx="14" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M166 144 H210" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        f'<circle cx="188" cy="252" r="13" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M244 238 Q292 232 292 184" fill="none" stroke="{LINE}" stroke-width="7" stroke-linecap="round"/>'
        f'<rect x="276" y="150" width="58" height="24" rx="12" fill="{SAND}" stroke="{LINE}" stroke-width="6" transform="rotate(-18 305 162)"/>'
        f'<circle cx="166" cy="286" r="4" fill="{LINE}"/><circle cx="188" cy="286" r="4" fill="{LINE}"/><circle cx="210" cy="286" r="4" fill="{LINE}"/>'
        f'{_drop(330, 116, 0.7)}'
    )


def diaper_sensor():
    return svg(
        f'<path d="M246 112 a40 40 0 0 1 30 30 M250 88 a64 64 0 0 1 48 48" fill="none" stroke="{SAGE_D}" stroke-width="6" stroke-linecap="round"/>'
        f'<rect x="142" y="168" width="116" height="104" rx="50" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<circle cx="200" cy="220" r="30" fill="{WHITE}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M200 204 q-10 14 0 22 q10 -8 0 -22 z" fill="{WATER}" stroke="{LINE}" stroke-width="4" stroke-linejoin="round"/>'
        f'<path d="M162 168 Q152 130 128 120" fill="none" stroke="{LINE}" stroke-width="5" stroke-linecap="round" stroke-dasharray="3 9"/>'
        f'<circle cx="166" cy="258" r="5" fill="{LINE}"/><circle cx="234" cy="258" r="5" fill="{LINE}"/>'
    )


def _sock(dx=0, dy=0):
    return (
        f'<g transform="translate({dx} {dy})">'
        f'<path d="M22 0 H92 V114 Q92 132 112 140 L138 152 Q156 162 150 180 Q144 196 124 196 H34 Q2 196 2 164 V24 Q2 0 22 0 Z" '
        f'fill="{SAGE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<rect x="18" y="0" width="78" height="22" rx="8" fill="{SAND}" stroke="{LINE}" stroke-width="5"/>'
        + "".join(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{LINE}"/>' for y in (150, 170, 186) for x in (46, 74, 102, 128) if (x, y) != (128, 186))
        + '</g>'
    )


def non_slip_socks():
    return svg(_sock(70, 92) + _sock(180, 112))


# ------------------------------------------------ 한 끼 돌봄 (죽·오트밀)

def _steam(x1=178, x2=222, y=122):
    return (
        f'<path d="M{x1} {y} q-12 -14 0 -28 M{x2} {y} q12 -14 0 -28" fill="none" '
        f'stroke="{SOFT}" stroke-width="5" stroke-linecap="round"/>'
    )


def _oat_cup(body, band, surface, seeds=None, seed_fill=LINE):
    """뚜껑 연 오트밀·컵죽 한 컵 (자체 도형)"""
    out = (
        _steam(176, 224, 118)
        + f'<path d="M126 158 L149 314 Q152 332 170 332 H230 Q248 332 251 314 L274 158 Z" fill="{body}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        + f'<path d="M137 214 H263 L258 274 H142 Z" fill="{band}" stroke="{LINE}" stroke-width="5" stroke-linejoin="round"/>'
        + f'<path d="M168 236 H232 M178 256 H222" stroke="{WHITE}" stroke-width="5" stroke-linecap="round" opacity=".75"/>'
        + f'<ellipse cx="200" cy="158" rx="74" ry="19" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        + f'<ellipse cx="200" cy="158" rx="58" ry="12" fill="{surface}" stroke="{LINE}" stroke-width="4"/>'
    )
    for (x, y) in (seeds or []):
        out += f'<circle cx="{x}" cy="{y}" r="3.4" fill="{seed_fill}"/>'
    return out


def _bowl(surface, extra=""):
    """죽·미음 한 그릇 (자체 도형)"""
    return (
        f'<path d="M94 238 Q102 320 200 320 Q298 320 306 238 Z" fill="{WHITE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<ellipse cx="200" cy="238" rx="106" ry="22" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<ellipse cx="200" cy="238" rx="90" ry="15" fill="{surface}" stroke="{LINE}" stroke-width="4"/>'
        f'<path d="M128 278 Q200 296 272 278" fill="none" stroke="{SOFT}" stroke-width="5" stroke-linecap="round"/>'
        + extra
    )


def _spoon():
    return (
        f'<path d="M322 120 L262 202" stroke="{LINE}" stroke-width="9" stroke-linecap="round"/>'
        f'<ellipse cx="250" cy="218" rx="20" ry="12" fill="{WHITE}" stroke="{LINE}" stroke-width="5" transform="rotate(55 250 218)"/>'
    )


def _pot(surface, extra=""):
    """죽을 끓이는 냄비 (자체 도형)"""
    return (
        _steam(170, 230, 136)
        + f'<rect x="70" y="214" width="38" height="18" rx="9" fill="{SAND}" stroke="{LINE}" stroke-width="5"/>'
        + f'<rect x="292" y="214" width="38" height="18" rx="9" fill="{SAND}" stroke="{LINE}" stroke-width="5"/>'
        + f'<path d="M108 196 H292 V282 Q292 318 256 318 H144 Q108 318 108 282 Z" fill="{WHITE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        + f'<rect x="100" y="180" width="200" height="26" rx="11" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        + f'<ellipse cx="200" cy="182" rx="82" ry="11" fill="{surface}" stroke="{LINE}" stroke-width="4"/>'
        + extra
    )


def _almond(x, y, rot=-24, s=1.0):
    return (
        f'<ellipse cx="{x}" cy="{y}" rx="{14*s}" ry="{8*s}" fill="{NUT}" stroke="{LINE}" '
        f'stroke-width="4" transform="rotate({rot} {x} {y})"/>'
    )


def nubahe_pollock_egg():
    return svg(_oat_cup(WHITE, SAND, "#f0dfae", [(180, 156), (208, 162), (224, 152)], "#d9b554"))


def nubahe_beef_seaweed():
    return svg(_oat_cup(WHITE, SAGE_D, "#d7dfc8", [(184, 158), (212, 152), (222, 164)], "#5d7356"))


def nubahe_siraegi_haejang():
    return svg(_oat_cup(WHITE, BERRY, "#e7c4a9", [(182, 154), (206, 162), (226, 154)], "#a7624e"))


def haharak_black_sesame_cup():
    return svg(_oat_cup(SAND, BLACKSEED, SESAME,
                        [(176, 156), (190, 162), (204, 152), (218, 160), (230, 154), (196, 150)], "#3d3833"))


def haharak_nut_cup():
    return svg(_oat_cup(SAND, NUT, "#ead9b8", [], LINE) + _almond(186, 156, -22, 0.9) + _almond(214, 162, 18, 0.8)
               + f'<circle cx="200" cy="150" r="4" fill="{LINE}"/>')


def dysphagia_nut_almond():
    return svg(
        _steam(150, 196, 176)
        + _bowl("#f1e4c4", _almond(170, 236, -20, 1.0) + _almond(210, 244, 16, 0.85) + f'<circle cx="236" cy="232" r="4" fill="{LINE}"/>' + f'<circle cx="156" cy="246" r="3.6" fill="{LINE}"/>')
        + _spoon()
    )


def dysphagia_seafood_shrimp():
    return svg(
        _steam(150, 196, 176)
        + _bowl("#f2e6c9",
                f'<path d="M164 242 q10 -18 34 -14 q20 4 20 20 q0 12 -14 12 q-10 0 -10 -9 q0 -7 8 -7" fill="none" stroke="{BERRY}" stroke-width="8" stroke-linecap="round"/>'
                + f'<circle cx="232" cy="232" r="4" fill="{SAGE_D}"/><circle cx="242" cy="244" r="4" fill="{SAGE_D}"/><circle cx="146" cy="236" r="4" fill="{SAGE_D}"/>')
        + _spoon()
    )


def tarak_black_sesame():
    return svg(_pot(SESAME, f'<circle cx="176" cy="182" r="3.2" fill="#3d3833"/><circle cx="200" cy="186" r="3.2" fill="#3d3833"/><circle cx="224" cy="180" r="3.2" fill="#3d3833"/>'))


def tarak_pumpkin():
    return svg(_pot(PUMP, f'<ellipse cx="188" cy="182" rx="10" ry="5" fill="#f1dc9d" stroke="{LINE}" stroke-width="3" transform="rotate(-12 188 182)"/><ellipse cx="218" cy="184" rx="10" ry="5" fill="#f1dc9d" stroke="{LINE}" stroke-width="3" transform="rotate(10 218 184)"/>'))


def mieum_shiitake():
    return svg(
        _steam(160, 212, 172)
        + _bowl(CREAM,
                f'<rect x="186" y="226" width="28" height="20" rx="6" fill="{WHITE}" stroke="{LINE}" stroke-width="4"/>'
                + f'<ellipse cx="200" cy="222" rx="30" ry="13" fill="{MUSH}" stroke="{LINE}" stroke-width="5"/>'
                + f'<path d="M182 220 q8 -6 16 0 M204 222 q8 -6 16 0" fill="none" stroke="{LINE}" stroke-width="3" stroke-linecap="round"/>'
                + f'<circle cx="146" cy="236" r="3.6" fill="{SAGE_D}"/><circle cx="252" cy="240" r="3.6" fill="{SAGE_D}"/>')
        + _spoon()
    )


PRODUCT_ART = {
    "adult-walker": adult_walker,
    "rollator": rollator,
    "cane": cane,
    "quad-cane": quad_cane,
    "manual-wheelchair": manual_wheelchair,
    "electric-bed": electric_bed,
    "manual-bed": manual_bed,
    "pressure-mattress": pressure_mattress,
    "pressure-cushion": pressure_cushion,
    "positioning-aid": positioning_aid,
    "safety-handle": safety_handle,
    "no-drill-handle": no_drill_handle,
    "bath-chair": bath_chair,
    "non-slip-mat": non_slip_mat,
    "mobile-bath": mobile_bath,
    "commode-chair": commode_chair,
    "incontinence-panty": incontinence_panty,
    "wandering-sensor": wandering_sensor,
    "adult-diaper": adult_diaper,
    "waterproof-pad": waterproof_pad,
    "indoor-ramp": indoor_ramp,
    "oral-irrigator": oral_irrigator,
    "diaper-sensor": diaper_sensor,
    "non-slip-socks": non_slip_socks,
    "nubahe-pollock-egg": nubahe_pollock_egg,
    "nubahe-beef-seaweed": nubahe_beef_seaweed,
    "nubahe-siraegi-haejang": nubahe_siraegi_haejang,
    "haharak-black-sesame-cup": haharak_black_sesame_cup,
    "haharak-nut-cup": haharak_nut_cup,
    "dysphagia-nut-almond": dysphagia_nut_almond,
    "dysphagia-seafood-shrimp": dysphagia_seafood_shrimp,
    "yeongyangmat-black-sesame-tarak": tarak_black_sesame,
    "yeongyangmat-pumpkin-tarak": tarak_pumpkin,
    "yeongyangmat-shiitake-mieum": mieum_shiitake,
}


# ---------------------------------------------------------------- categories

def cat_art(slug):
    if slug == "mobility":
        return svg(
            f'<path d="M132 130 V216 M268 130 V216 M132 130 H268" stroke="{LINE}" stroke-width="8" stroke-linecap="round" fill="none"/>'
            f'<path d="M132 130 L108 120 M268 130 L292 120" stroke="{LINE}" stroke-width="10" stroke-linecap="round"/>'
            f'<rect x="120" y="206" width="160" height="26" rx="11" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
            f'<path d="M136 232 L122 314 M264 232 L278 314" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
            f'{_wheel(122, 322, 24)}{_wheel(278, 322, 24)}'
        )
    if slug == "bedroom":
        return svg(
            f'<rect x="296" y="120" width="20" height="176" rx="8" fill="{WOOD}" stroke="{LINE}" stroke-width="5"/>'
            f'<path d="M84 256 H300 M116 256 V318 M272 256 V318" stroke="{LINE}" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="M96 244 L226 244 L292 164 L300 192 L244 248 L96 248 Z" fill="{SAND}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
            f'<ellipse cx="268" cy="186" rx="22" ry="14" transform="rotate(-38 268 186)" fill="{WHITE}" stroke="{LINE}" stroke-width="5"/>'
            f'{_wheel(116, 324, 11, 4)}{_wheel(272, 324, 11, 4)}'
        )
    if slug == "bathroom":
        return svg(
            f'<rect x="88" y="90" width="224" height="212" rx="18" fill="#fbfaf7" stroke="{LINE}" stroke-width="5"/>'
            f'<path d="M88 196 H312" stroke="{SOFT}" stroke-width="3"/>'
            f'<rect x="104" y="186" width="192" height="28" rx="14" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
            f'<circle cx="126" cy="200" r="13" fill="{WHITE}" stroke="{LINE}" stroke-width="5"/>'
            f'<circle cx="274" cy="200" r="13" fill="{WHITE}" stroke="{LINE}" stroke-width="5"/>'
            + _drop(300, 108, 0.8) + _drop(150, 252, 0.9)
        )
    if slug == "toileting":
        return svg(
            f'<rect x="134" y="96" width="132" height="100" rx="16" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
            f'<rect x="114" y="196" width="172" height="30" rx="12" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
            f'<ellipse cx="200" cy="211" rx="34" ry="9" fill="{BG}" stroke="{LINE}" stroke-width="5"/>'
            f'<rect x="160" y="226" width="80" height="50" rx="10" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
            f'<path d="M128 226 L116 314 M272 226 L284 314" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
            f'{_wheel(116, 322, 12, 4)}{_wheel(284, 322, 12, 4)}'
        )
    if slug == "daily":
        return svg(
            f'<path d="M58 304 H342" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
            f'<rect x="266" y="234" width="70" height="70" rx="6" fill="#e6e1d3" stroke="{LINE}" stroke-width="5"/>'
            f'<path d="M96 304 L266 238 L266 304 Z" fill="{SAGE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M100 300 L262 237" stroke="{SAGE_D}" stroke-width="7" stroke-linecap="round"/>'
        )
    if slug == "meal":
        return svg(
            _steam(158, 204, 172)
            + _bowl(CREAM,
                    f'<circle cx="170" cy="234" r="4" fill="{LINE}"/><circle cx="190" cy="242" r="4" fill="{LINE}"/>'
                    f'<circle cx="212" cy="232" r="4" fill="{LINE}"/><circle cx="232" cy="242" r="4" fill="{LINE}"/>')
            + _spoon()
        )
    # consult — 두 사람이 앉는 자리와 작은 탁자
    return svg(
        f'<rect x="118" y="146" width="120" height="120" rx="28" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="96" y="230" width="164" height="34" rx="14" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M112 264 V320 M244 264 V320" stroke="{LINE}" stroke-width="9" stroke-linecap="round"/>'
        f'<circle cx="288" cy="292" r="30" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M288 292 V320" stroke="{LINE}" stroke-width="7" stroke-linecap="round"/>'
        f'<rect x="272" y="268" width="34" height="24" rx="7" fill="{SAGE}" stroke="{LINE}" stroke-width="4"/>'
        f'<path d="M292 254 q-8 -18 10 -30 q6 18 -10 30 z" fill="{SAGE}" stroke="{LINE}" stroke-width="4"/>'
    )


# ---------------------------------------------------------------- hero / favicon

def hero_svg():
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 480" role="img" '
        'aria-label="햇살이 드는 거실에 안락의자와 보행 보조기, 작은 탁자가 놓인 편안한 풍경 일러스트" focusable="false">'
        f'<rect width="640" height="480" fill="#f3f0e7"/>'
        f'<circle cx="520" cy="110" r="86" fill="#efe4cc"/>'
        # 창문
        f'<rect x="46" y="46" width="196" height="190" rx="12" fill="#fbfaf6" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M144 46 V236 M46 140 H242" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M70 80 q46 30 0 62 M216 168 q-40 24 0 52" fill="none" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        # 커튼
        f'<path d="M46 46 q36 60 6 190 M242 46 q-30 60 -4 190" fill="none" stroke="{SAGE_D}" stroke-width="7" stroke-linecap="round" opacity=".55"/>'
        # 햇살
        f'<path d="M242 150 L470 300 L420 400 L200 260 Z" fill="#f5ebd6" opacity=".55"/>'
        # 바닥
        f'<ellipse cx="320" cy="444" rx="292" ry="28" fill="{BASE_SHADOW}"/>'
        # 안락의자
        f'<rect x="104" y="220" width="200" height="124" rx="30" fill="{SAGE}" stroke="{LINE}" stroke-width="7"/>'
        f'<rect x="92" y="296" width="224" height="56" rx="20" fill="{SAND}" stroke="{LINE}" stroke-width="7"/>'
        f'<rect x="86" y="280" width="38" height="86" rx="16" fill="{SAGE}" stroke="{LINE}" stroke-width="7"/>'
        f'<rect x="284" y="280" width="38" height="86" rx="16" fill="{SAGE}" stroke="{LINE}" stroke-width="7"/>'
        f'<path d="M116 352 V424 M292 352 V424" stroke="{LINE}" stroke-width="10" stroke-linecap="round"/>'
        f'<rect x="146" y="248" width="116" height="34" rx="16" fill="{WHITE}" stroke="{LINE}" stroke-width="5" opacity=".85"/>'
        # 작은 탁자 + 컵
        f'<ellipse cx="404" cy="322" rx="62" ry="16" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M372 336 L364 424 M436 336 L444 424 M404 338 V424" stroke="{LINE}" stroke-width="7" stroke-linecap="round"/>'
        f'<rect x="392" y="296" width="26" height="24" rx="7" fill="{WHITE}" stroke="{LINE}" stroke-width="4"/>'
        # 보행기(작게)
        f'<path d="M480 316 V236 M580 316 V236 M480 236 H580" stroke="{LINE}" stroke-width="7" stroke-linecap="round" fill="none"/>'
        f'<path d="M480 236 L466 229 M580 236 L594 229" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
        f'<rect x="480" y="268" width="100" height="18" rx="8" fill="{SAND}" stroke="{LINE}" stroke-width="5"/>'
        f'<circle cx="480" cy="326" r="15" fill="#e6e3da" stroke="{LINE}" stroke-width="5"/>'
        f'<circle cx="580" cy="326" r="15" fill="#e6e3da" stroke="{LINE}" stroke-width="5"/>'
        # 화분
        f'<path d="M600 420 L590 368 H626 L616 420 Z" fill="{SAND}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M608 368 q-22 -34 2 -66 M608 368 q24 -26 20 -58 M608 368 q-34 -8 -40 -40" fill="none" stroke="{SAGE_D}" stroke-width="6" stroke-linecap="round"/>'
        # 러그
        f'<path d="M120 452 q200 30 420 0" fill="none" stroke="{SOFT}" stroke-width="5" stroke-linecap="round"/>'
        '</svg>'
    )


FAVICON = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
    '<rect width="64" height="64" rx="15" fill="#6f8570"/>'
    '<path d="M14 31 L32 15 L50 31 V50 H39 V39 H25 V50 H14 Z" fill="#faf9f6"/>'
    '<path d="M32 15 C34 10 38 8 43 8" stroke="#e8efe6" stroke-width="3" fill="none" stroke-linecap="round"/>'
    '<circle cx="43" cy="8" r="3" fill="#e8efe6"/>'
    '</svg>'
)

LOGO_MARK = (
    '<svg viewBox="0 0 64 64" width="38" height="38" aria-hidden="true" focusable="false">'
    '<rect width="64" height="64" rx="15" fill="#6f8570"/>'
    '<path d="M14 31 L32 15 L50 31 V50 H39 V39 H25 V50 H14 Z" fill="#faf9f6"/>'
    '<path d="M32 15 C34 10 38 8 43 8" stroke="#e8efe6" stroke-width="3" fill="none" stroke-linecap="round"/>'
    '<circle cx="43" cy="8" r="3" fill="#e8efe6"/>'
    '</svg>'
)
