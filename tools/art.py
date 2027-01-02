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


# ------------------------------------------------ 2026-12-30 (1회차) 소싱 30종

def walker_forward():
    return svg(
        f'<path d="M124 130 H276" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
        f'<path d="M124 130 L100 120 M276 130 L300 120" stroke="{LINE}" stroke-width="10" stroke-linecap="round"/>'
        f'<circle cx="98" cy="119" r="7" fill="{SAGE_D}"/><circle cx="302" cy="119" r="7" fill="{SAGE_D}"/>'
        f'<path d="M130 130 L140 300 M270 130 L260 300 M152 130 L162 300 M248 130 L238 300" stroke="{LINE}" stroke-width="7" stroke-linecap="round"/>'
        f'<path d="M136 224 H264" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/>'
        f'<path d="M132 302 h16 M154 302 h16 M230 302 h16 M252 302 h16" stroke="{LINE}" stroke-width="11" stroke-linecap="round"/>'
    )


def rollator_three_wheel():
    return svg(
        f'<path d="M112 124 H288" stroke="{LINE}" stroke-width="9" stroke-linecap="round"/>'
        f'<rect x="92" y="110" width="42" height="22" rx="11" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="266" y="110" width="42" height="22" rx="11" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M160 128 L200 232 V306" stroke="{LINE}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
        f'<path d="M240 128 L200 232" stroke="{LINE}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
        f'<path d="M160 128 L136 300 M240 128 L264 300" stroke="{LINE}" stroke-width="7" stroke-linecap="round"/>'
        f'<rect x="150" y="206" width="100" height="20" rx="9" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'{_wheel(200, 322, 17, 5)}'
        f'{_wheel(134, 314, 19, 5)}'
        f'{_wheel(266, 314, 19, 5)}'
    )


def cane_folding():
    return svg(
        f'<rect x="144" y="92" width="112" height="26" rx="13" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="188" y="118" width="24" height="176" rx="10" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M188 170 H212 M188 228 H212" stroke="{SOFT}" stroke-width="4"/>'
        f'<circle cx="200" cy="170" r="4" fill="{SAGE_D}"/><circle cx="200" cy="228" r="4" fill="{SAGE_D}"/>'
        f'<path d="M192 294 V304" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
        f'<rect x="186" y="300" width="28" height="20" rx="8" fill="{LINE}"/>'
        f'<path d="M214 198 l16 -12" stroke="{SAGE_D}" stroke-width="4" stroke-linecap="round"/>'
    )


def cane_seat():
    return svg(
        f'<rect x="150" y="84" width="100" height="24" rx="12" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="190" y="108" width="20" height="96" rx="8" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<ellipse cx="200" cy="222" rx="70" ry="18" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M150 236 L136 314 M250 236 L264 314 M200 240 V314" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
        f'<circle cx="136" cy="316" r="8" fill="{LINE}"/><circle cx="264" cy="316" r="8" fill="{LINE}"/><circle cx="200" cy="316" r="8" fill="{LINE}"/>'
        f'<path d="M160 222 H240" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
    )


def wheelchair_lightweight():
    return svg(
        f'<circle cx="250" cy="254" r="60" fill="none" stroke="{LINE}" stroke-width="8"/>'
        f'<circle cx="250" cy="254" r="50" fill="none" stroke="{SOFT}" stroke-width="4"/>'
        f'<path d="M250 194 V314 M190 254 H310" stroke="{SOFT}" stroke-width="4"/>'
        f'<circle cx="250" cy="254" r="9" fill="{LINE}"/>'
        f'<rect x="116" y="206" width="108" height="18" rx="8" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="108" y="112" width="18" height="100" rx="8" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M112 116 L94 104" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
        f'<circle cx="92" cy="103" r="7" fill="{SAGE_D}"/>'
        f'<path d="M120 224 L120 290" stroke="{LINE}" stroke-width="7" stroke-linecap="round"/>'
        f'{_wheel(124, 304, 16, 5)}'
        f'<path d="M130 246 L86 284 H62" stroke="{LINE}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
        f'<path d="M86 284 v8 M62 284 v8" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/>'
    )


def power_wheelchair():
    return svg(
        f'{_wheel(128, 292, 44, 10)}{_wheel(272, 292, 44, 10)}'
        f'<rect x="132" y="190" width="136" height="50" rx="18" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="120" y="110" width="40" height="110" rx="16" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="112" y="94" width="56" height="24" rx="12" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="222" y="182" width="62" height="16" rx="8" fill="{SAND}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M268 190 V160" stroke="{LINE}" stroke-width="7" stroke-linecap="round"/>'
        f'<circle cx="268" cy="152" r="10" fill="{WHITE}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="152" y="238" width="96" height="30" rx="9" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M168 252 H206 M214 252 H232" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        f'<path d="M128 248 Q200 286 272 248" stroke="{LINE}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    )


def bed_rail():
    return svg(
        f'<path d="M86 288 V322 M314 288 V322" stroke="{LINE}" stroke-width="9" stroke-linecap="round"/>'
        f'<rect x="66" y="238" width="268" height="52" rx="12" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="80" y="220" width="240" height="22" rx="10" fill="{WHITE}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M118 220 V150 Q118 130 138 130 H264 Q284 130 284 150 V220" fill="none" stroke="{LINE}" stroke-width="9" stroke-linecap="round"/>'
        f'<path d="M150 136 V214 M200 136 V214 M250 136 V214" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/>'
        f'<rect x="106" y="256" width="188" height="18" rx="9" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
    )


def positioning_belt():
    curve = "M112 258 Q112 150 200 150 Q288 150 288 258"
    return svg(
        f'<path d="{curve}" fill="none" stroke="{LINE}" stroke-width="42" stroke-linecap="round"/>'
        f'<path d="{curve}" fill="none" stroke="{SAGE}" stroke-width="30" stroke-linecap="round"/>'
        f'<path d="{curve}" fill="none" stroke="{SOFT}" stroke-width="4" stroke-dasharray="10 12"/>'
        f'<circle cx="200" cy="250" r="18" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<circle cx="200" cy="250" r="6" fill="{LINE}"/>'
        f'<rect x="76" y="244" width="34" height="56" rx="12" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="290" y="244" width="34" height="56" rx="12" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M86 272 H100 M300 272 H314" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/>'
    )


def pressure_mattress_static():
    bumps = " ".join(["q9 -24 18 0"] * 13)
    return svg(
        f'<path d="M62 302 H338 M84 302 V326 M316 302 V326" stroke="{LINE}" stroke-width="9" stroke-linecap="round"/>'
        f'<rect x="70" y="186" width="260" height="100" rx="16" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M84 206 {bumps}" fill="none" stroke="{LINE}" stroke-width="5" stroke-linejoin="round"/>'
        f'<path d="M70 246 H330" stroke="{SOFT}" stroke-width="4"/>'
        f'<circle cx="100" cy="266" r="5" fill="{SOFT}"/><circle cx="150" cy="266" r="5" fill="{SOFT}"/>'
        f'<circle cx="200" cy="266" r="5" fill="{SOFT}"/><circle cx="250" cy="266" r="5" fill="{SOFT}"/>'
        f'<circle cx="300" cy="266" r="5" fill="{SOFT}"/>'
    )


def waterproof_bed_cover():
    return svg(
        f'<path d="M96 288 V322 M304 288 V322" stroke="{LINE}" stroke-width="9" stroke-linecap="round"/>'
        f'<rect x="80" y="238" width="240" height="56" rx="12" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="80" y="220" width="240" height="30" rx="13" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M84 220 Q200 180 316 220 L300 250 H100 Z" fill="{SAGE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M140 218 Q200 198 260 218" fill="none" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        + _drop(122, 92, 0.9) + _drop(180, 74, 1.0) + _drop(244, 94, 0.8)
        + f'<ellipse cx="140" cy="204" rx="24" ry="6" fill="{WATER}" opacity=".7"/>'
    )


def fall_alarm_mat():
    dots = "".join(
        f'<circle cx="{x}" cy="{y}" r="4" fill="{SOFT}"/>'
        for y in (282, 298) for x in (100, 124, 148)
    )
    return svg(
        f'<rect x="72" y="258" width="256" height="62" rx="16" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="88" y="270" width="224" height="38" rx="10" fill="none" stroke="{SOFT}" stroke-width="4" stroke-dasharray="8 8"/>'
        + dots
        + f'<rect x="168" y="196" width="64" height="50" rx="12" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<circle cx="200" cy="222" r="9" fill="{SAGE_D}" stroke="{LINE}" stroke-width="4"/>'
        f'<path d="M152 188 a50 50 0 0 1 96 0" fill="none" stroke="{SAGE_D}" stroke-width="6" stroke-linecap="round"/>'
        f'<path d="M134 168 a76 76 0 0 1 132 0" fill="none" stroke="{SOFT}" stroke-width="5" stroke-linecap="round"/>'
        f'<path d="M200 246 V258" stroke="{LINE}" stroke-width="5" stroke-linecap="round"/>'
    )


def tub_grab_handle():
    return svg(
        f'<path d="M70 244 H330" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
        f'<path d="M82 244 V292 Q82 320 112 320 H288 Q318 320 318 292 V244" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M100 280 q22 -10 44 0 t44 0 t44 0 t44 0" fill="none" stroke="{WATER}" stroke-width="5" stroke-linecap="round"/>'
        f'<path d="M124 244 V150 Q124 128 146 128 H254 Q276 128 276 150 V244" fill="none" stroke="{LINE}" stroke-width="11" stroke-linecap="round"/>'
        f'<path d="M124 244 V150 Q124 128 146 128 H254 Q276 128 276 150 V244" fill="none" stroke="{SAGE_D}" stroke-width="3" stroke-linecap="round"/>'
        f'<rect x="104" y="226" width="40" height="30" rx="10" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="256" y="226" width="40" height="30" rx="10" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<circle cx="332" cy="232" r="9" fill="{SAGE}" stroke="{LINE}" stroke-width="5"/>'
    )


def non_slip_liquid():
    dots = "".join(
        f'<circle cx="{x}" cy="{y}" r="4" fill="{SAGE_D}"/>'
        for y in (304, 318) for x in range(80, 330, 24)
    )
    return svg(
        f'<path d="M60 292 H340" stroke="{LINE}" stroke-width="7" stroke-linecap="round"/>'
        + dots
        + f'<rect x="190" y="112" width="56" height="40" rx="10" fill="{SAGE_D}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="152" y="148" width="132" height="144" rx="20" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="168" y="188" width="100" height="70" rx="10" fill="{SAND}" stroke="{LINE}" stroke-width="5"/>'
        f'<circle cx="190" cy="210" r="4" fill="{LINE}"/><circle cx="214" cy="210" r="4" fill="{LINE}"/><circle cx="238" cy="210" r="4" fill="{LINE}"/>'
        f'<circle cx="202" cy="238" r="4" fill="{LINE}"/><circle cx="226" cy="238" r="4" fill="{LINE}"/>'
        f'<path d="M176 164 H260" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
    )


def bath_board():
    holes = "".join(f'<circle cx="{x}" cy="246" r="4.5" fill="{LINE}"/>' for x in (132, 166, 200, 234, 268))
    return svg(
        f'<path d="M78 252 V292 Q78 320 108 320 H292 Q322 320 322 292 V252" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M98 286 q22 -10 44 0 t44 0 t44 0 t44 0" fill="none" stroke="{WATER}" stroke-width="5" stroke-linecap="round"/>'
        f'<rect x="92" y="234" width="216" height="22" rx="10" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M100 252 V264 M300 252 V264" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
        + holes
        + f'<path d="M104 243 H124 M276 243 H296" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
    )


def shower_chair_swivel():
    return svg(
        f'<path d="M116 178 a92 36 0 0 1 66 -48" fill="none" stroke="{SAGE_D}" stroke-width="6" stroke-linecap="round"/>'
        f'<path d="M170 114 l10 18 l-20 0 z" fill="{SAGE_D}"/>'
        f'<ellipse cx="200" cy="200" rx="86" ry="28" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<ellipse cx="200" cy="196" rx="60" ry="16" fill="none" stroke="{SOFT}" stroke-width="4"/>'
        f'<rect x="182" y="226" width="36" height="60" rx="10" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="158" y="252" width="84" height="14" rx="7" fill="{SAGE_D}" stroke="{LINE}" stroke-width="4"/>'
        f'<ellipse cx="200" cy="300" rx="62" ry="14" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        + _drop(304, 112, 0.8) + _drop(84, 132, 0.7)
    )


def floor_grab_bar():
    return svg(
        f'<ellipse cx="200" cy="300" rx="76" ry="18" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<ellipse cx="200" cy="296" rx="52" ry="11" fill="{WHITE}" stroke="{SOFT}" stroke-width="4"/>'
        f'<rect x="186" y="136" width="28" height="164" rx="12" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<ellipse cx="200" cy="140" rx="46" ry="34" fill="none" stroke="{LINE}" stroke-width="9"/>'
        f'<ellipse cx="200" cy="140" rx="46" ry="34" fill="none" stroke="{SAGE_D}" stroke-width="3"/>'
        f'<path d="M176 200 H224" stroke="{LINE}" stroke-width="7" stroke-linecap="round"/>'
    )


def commode_backrest():
    return svg(
        f'<rect x="130" y="70" width="140" height="122" rx="18" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M158 96 H242 M158 118 H242" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        f'<rect x="160" y="204" width="80" height="58" rx="10" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="112" y="190" width="176" height="30" rx="12" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<ellipse cx="200" cy="205" rx="34" ry="9" fill="{BG}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="88" y="164" width="28" height="14" rx="7" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="284" y="164" width="28" height="14" rx="7" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M126 220 L114 314 M274 220 L286 314" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
        f'{_wheel(114, 320, 11, 4)}{_wheel(286, 320, 11, 4)}'
    )


def toilet_safety_frame():
    return svg(
        f'<rect x="152" y="92" width="96" height="66" rx="12" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M200 158 V212" stroke="{LINE}" stroke-width="10" stroke-linecap="round"/>'
        f'<ellipse cx="200" cy="238" rx="58" ry="26" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<ellipse cx="200" cy="236" rx="38" ry="15" fill="{BG}" stroke="{LINE}" stroke-width="4"/>'
        f'<path d="M170 260 Q200 292 230 260" fill="none" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/>'
        f'<path d="M108 318 V178 Q108 162 124 162 H276 Q292 162 292 178 V318" fill="none" stroke="{LINE}" stroke-width="9" stroke-linecap="round"/>'
        f'<rect x="88" y="152" width="52" height="18" rx="9" fill="{SAGE}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="260" y="152" width="52" height="18" rx="9" fill="{SAGE}" stroke="{LINE}" stroke-width="5"/>'
    )


def bedpan():
    return svg(
        f'<path d="M96 224 Q104 300 200 300 Q296 300 304 224 Z" fill="{WHITE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<ellipse cx="200" cy="224" rx="104" ry="30" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<ellipse cx="200" cy="224" rx="72" ry="18" fill="{SAND}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M112 262 Q200 288 288 262" fill="none" stroke="{SOFT}" stroke-width="5" stroke-linecap="round"/>'
        f'<path d="M292 216 q28 -6 32 -26" fill="none" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
    )


def urinal_portable():
    return svg(
        f'<path d="M248 232 q44 6 40 56 q-2 22 -28 24" fill="none" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
        f'<path d="M152 196 V300 Q152 328 180 328 H220 Q248 328 248 300 V196 Z" fill="{WHITE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<ellipse cx="200" cy="196" rx="48" ry="14" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<ellipse cx="200" cy="196" rx="28" ry="7" fill="{BG}" stroke="{LINE}" stroke-width="4"/>'
        f'<rect x="158" y="106" width="84" height="24" rx="12" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M178 174 q22 -20 44 0" fill="none" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/>'
        f'<path d="M172 250 H200 M172 272 H200 M172 294 H228" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
    )


def adult_diaper_night():
    return svg(
        f'<circle cx="298" cy="118" r="18" fill="{SAND}" stroke="{LINE}" stroke-width="5"/>'
        f'<circle cx="306" cy="112" r="15" fill="{BG}"/>'
        f'<rect x="118" y="130" width="164" height="32" rx="10" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M120 162 L280 162 L270 286 Q200 310 130 286 Z" fill="{WHITE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<rect x="158" y="184" width="84" height="106" rx="20" fill="{SAGE}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M178 210 H222 M178 232 H222 M178 254 H222" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        f'<rect x="94" y="158" width="30" height="22" rx="8" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="276" y="158" width="30" height="22" rx="8" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
    )


def disposable_pad():
    return svg(
        f'<rect x="92" y="238" width="232" height="66" rx="14" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="86" y="212" width="232" height="66" rx="14" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="80" y="184" width="232" height="66" rx="14" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="98" y="200" width="196" height="34" rx="8" fill="none" stroke="{SOFT}" stroke-width="4" stroke-dasharray="8 8"/>'
        f'<path d="M272 184 L318 148 L338 176 L292 210 Z" fill="{WHITE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        + _drop(316, 116, 0.8)
    )


def blood_pressure_monitor():
    return svg(
        f'<rect x="68" y="104" width="122" height="66" rx="16" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="84" y="120" width="90" height="34" rx="8" fill="none" stroke="{SOFT}" stroke-width="4" stroke-dasharray="8 8"/>'
        f'<path d="M190 138 Q248 148 250 186" fill="none" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/>'
        f'<rect x="98" y="188" width="204" height="124" rx="18" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="120" y="206" width="160" height="52" rx="10" fill="{SAGE}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M136 226 H178 M136 240 H214" stroke="{LINE}" stroke-width="5" stroke-linecap="round"/>'
        f'<circle cx="152" cy="284" r="11" fill="{SAGE_D}" stroke="{LINE}" stroke-width="4"/>'
        f'<circle cx="186" cy="284" r="11" fill="{SAND}" stroke="{LINE}" stroke-width="4"/>'
        f'<circle cx="220" cy="284" r="11" fill="{SAND}" stroke="{LINE}" stroke-width="4"/>'
        f'<circle cx="266" cy="284" r="14" fill="{WHITE}" stroke="{LINE}" stroke-width="5"/>'
    )


def thermometer():
    return svg(
        f'<g transform="rotate(-28 200 220)">'
        f'<rect x="52" y="200" width="44" height="30" rx="12" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="90" y="190" width="240" height="50" rx="24" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="206" y="202" width="102" height="26" rx="7" fill="{SAGE}" stroke="{LINE}" stroke-width="4"/>'
        f'<circle cx="132" cy="215" r="11" fill="{SAND}" stroke="{LINE}" stroke-width="4"/>'
        f'<path d="M232 215 H282" stroke="{LINE}" stroke-width="5" stroke-linecap="round"/>'
        f'</g>'
    )


def nebulizer():
    return svg(
        f'<rect x="76" y="212" width="136" height="100" rx="18" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<circle cx="144" cy="262" r="26" fill="{SAGE}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M144 250 V262 L154 270" stroke="{LINE}" stroke-width="4" stroke-linecap="round" fill="none"/>'
        f'<path d="M144 212 Q220 164 258 190" fill="none" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/>'
        f'<rect x="252" y="146" width="56" height="76" rx="14" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="262" y="126" width="36" height="26" rx="9" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M268 172 H292" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="{SAGE_D}"/>' for x, y in ((252, 106), (280, 92), (306, 112)))
        + f'<path d="M100 298 H188" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
    )


def pulse_oximeter():
    return svg(
        f'<path d="M62 232 H150 Q170 232 170 252 V272 Q170 292 150 292 H62 Q42 292 42 272 V252 Q42 232 62 232 Z" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<ellipse cx="84" cy="246" rx="14" ry="8" fill="{WHITE}" stroke="{SOFT}" stroke-width="3"/>'
        f'<rect x="140" y="148" width="150" height="128" rx="26" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="160" y="168" width="110" height="56" rx="10" fill="{SAGE}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M178 186 q14 20 0 30 q-14 -10 0 -30" fill="{WHITE}" stroke="{LINE}" stroke-width="4"/>'
        f'<path d="M216 186 H252 M216 200 H240 M216 214 H248" stroke="{LINE}" stroke-width="5" stroke-linecap="round"/>'
        f'<circle cx="184" cy="248" r="10" fill="{SAGE_D}" stroke="{LINE}" stroke-width="4"/>'
        f'<circle cx="216" cy="248" r="10" fill="{SAND}" stroke="{LINE}" stroke-width="4"/>'
        f'<path d="M240 234 q10 8 0 16" fill="none" stroke="{SAGE_D}" stroke-width="5" stroke-linecap="round"/>'
    )


def tableware_grip():
    return svg(
        f'<rect x="132" y="98" width="34" height="154" rx="17" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<ellipse cx="149" cy="286" rx="42" ry="30" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M128 286 Q149 300 170 286" fill="none" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        f'<rect x="230" y="98" width="34" height="142" rx="17" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M228 244 H264" stroke="{LINE}" stroke-width="7" stroke-linecap="round"/>'
        f'<path d="M232 246 V322 M243 246 V322 M254 246 V322 M264 246 V322" stroke="{LINE}" stroke-width="7" stroke-linecap="round"/>'
        f'<path d="M140 124 H158 M238 124 H256" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
    )


def non_slip_tape():
    dots = "".join(
        f'<circle cx="{x}" cy="{y}" r="3.6" fill="{LINE}"/>'
        for y in (250, 268) for x in range(196, 322, 18)
    )
    return svg(
        f'<circle cx="140" cy="200" r="66" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<circle cx="140" cy="200" r="58" fill="none" stroke="{SOFT}" stroke-width="4" stroke-dasharray="8 8"/>'
        f'<circle cx="140" cy="200" r="26" fill="{BG}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="186" y="236" width="148" height="46" rx="10" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        + dots
        + f'<path d="M186 259 H196" stroke="{LINE}" stroke-width="5" stroke-linecap="round"/>'
    )


def pill_box():
    dividers = "".join(
        f'<path d="M{x} 190 V290" stroke="{LINE}" stroke-width="4"/>' for x in (107, 144, 181, 218, 255, 292)
    )
    dots = "".join(
        f'<circle cx="{x}" cy="240" r="5" fill="{LINE}"/>' for x in (88, 125, 162, 199, 236, 273, 310)
    )
    return svg(
        f'<rect x="70" y="190" width="260" height="100" rx="16" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        + dividers
        + f'<rect x="70" y="190" width="37" height="100" rx="10" fill="{SAGE}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="74" y="150" width="33" height="44" rx="8" fill="{SAND}" stroke="{LINE}" stroke-width="5" transform="rotate(-14 90 190)"/>'
        + dots
    )


def big_clock():
    import math
    ticks = ""
    for i in range(12):
        ang = math.radians(i * 30)
        x1 = 200 + 78 * math.sin(ang)
        y1 = 200 - 78 * math.cos(ang)
        x2 = 200 + 66 * math.sin(ang)
        y2 = 200 - 66 * math.cos(ang)
        w = 9 if i % 3 == 0 else 5
        ticks += f'<path d="M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}" stroke="{LINE}" stroke-width="{w}" stroke-linecap="round"/>'
    return svg(
        f'<circle cx="200" cy="200" r="104" fill="{SAND}" stroke="{LINE}" stroke-width="8"/>'
        f'<circle cx="200" cy="200" r="88" fill="{WHITE}" stroke="{LINE}" stroke-width="5"/>'
        + ticks
        + f'<path d="M200 200 V142" stroke="{LINE}" stroke-width="12" stroke-linecap="round"/>'
        f'<path d="M200 200 L248 228" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
        f'<circle cx="200" cy="200" r="10" fill="{SAGE_D}" stroke="{LINE}" stroke-width="4"/>'
        f'<rect x="188" y="70" width="24" height="24" rx="8" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
    )


# -*- coding: utf-8 -*-
"""은담채 2026-12-31 (2회차) 소싱 30종 — 자체 제작 SVG 함수."""


# ------------------------------------------------ 2026-12-31 (2회차) 소싱 30종

def lift_chair():
    return svg(
        f'<rect x="150" y="84" width="104" height="148" rx="24" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="166" y="106" width="72" height="104" rx="18" fill="none" stroke="{SOFT}" stroke-width="4"/>'
        f'<path d="M118 250 L282 224 L286 262 L124 288 Z" fill="{SAND}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<rect x="100" y="206" width="26" height="68" rx="12" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="278" y="196" width="26" height="68" rx="12" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="126" y="280" width="148" height="42" rx="14" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<circle cx="158" cy="312" r="11" fill="{SAGE}" stroke="{LINE}" stroke-width="5"/>'
        f'<circle cx="242" cy="312" r="11" fill="{SAGE}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M84 268 V148" stroke="{SAGE_D}" stroke-width="8" stroke-linecap="round"/>'
        f'<path d="M66 168 L84 140 L102 168" fill="none" stroke="{SAGE_D}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    )


def wheelchair_blanket():
    lines = ""
    for x in (124, 152, 180, 208, 236, 264):
        lines += f'<path d="M{x} 174 V294" stroke="{SOFT}" stroke-width="4"/>'
    for y in (200, 230, 260, 288):
        lines += f'<path d="M104 {y} H296" stroke="{SOFT}" stroke-width="4"/>'
    fringe = "".join(
        f'<path d="M{x} 310 V326" stroke="{LINE}" stroke-width="5" stroke-linecap="round"/>'
        for x in range(104, 300, 16))
    return svg(
        f'<rect x="92" y="152" width="216" height="158" rx="26" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        + lines + fringe
        + f'<path d="M104 186 H296" stroke="{SAGE_D}" stroke-width="8"/>'
        + f'<path d="M132 160 V302 M268 160 V302" stroke="{SAGE_D}" stroke-width="8"/>'
    )


def wheelchair_footrest():
    return svg(
        f'<path d="M126 104 V206 Q126 236 156 246 L236 272" fill="none" stroke="{LINE}" stroke-width="14" stroke-linecap="round"/>'
        f'<path d="M126 104 V206 Q126 236 156 246 L236 272" fill="none" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        f'<path d="M228 258 L326 228 L336 258 L242 292 Z" fill="{SAND}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M250 250 Q270 226 292 240" fill="none" stroke="{SAGE_D}" stroke-width="6" stroke-linecap="round"/>'
        f'<circle cx="126" cy="112" r="12" fill="{WHITE}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M104 96 H150" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
        f'<path d="M146 190 l38 10 M146 210 l38 10" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
    )


def cane_tip():
    return svg(
        f'<rect x="150" y="52" width="36" height="170" rx="14" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="138" y="208" width="60" height="30" rx="10" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M128 238 H208 Q216 238 214 258 L210 300 Q208 320 188 320 H148 Q128 320 126 300 L122 258 Q120 238 128 238 Z" fill="{LINE}"/>'
        f'<path d="M134 296 H202" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        f'<rect x="270" y="214" width="64" height="26" rx="9" fill="{WHITE}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M262 240 H342 Q350 240 348 258 L344 296 Q342 316 324 316 H280 Q262 316 260 296 L256 258 Q254 240 262 240 Z" fill="{SAGE_D}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M270 296 H336" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
    )


def walker_basket():
    mesh = "".join(
        f'<path d="M{x} 170 V266" stroke="{SOFT}" stroke-width="4"/>'
        for x in (156, 184, 212, 240, 266))
    holes = "".join(
        f'<circle cx="{x}" cy="276" r="4" fill="{SOFT}"/>' for x in (154, 180, 206, 232, 256))
    return svg(
        f'<path d="M80 128 H320" stroke="{LINE}" stroke-width="10" stroke-linecap="round"/>'
        f'<path d="M102 128 L84 114 M298 128 L316 114" stroke="{LINE}" stroke-width="11" stroke-linecap="round"/>'
        f'<rect x="118" y="138" width="164" height="28" rx="10" fill="{SAGE}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M126 166 H274 L258 284 Q200 302 142 284 Z" fill="{SAND}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        + mesh + holes
        + f'<rect x="232" y="120" width="30" height="54" rx="7" fill="{WHITE}" stroke="{LINE}" stroke-width="5"/>'
        + f'<path d="M232 136 H262" stroke="{SOFT}" stroke-width="4"/>'
    )


def bed_ladder():
    rungs = "".join(
        f'<rect x="118" y="{y}" width="124" height="16" rx="8" fill="{SAGE}" stroke="{LINE}" stroke-width="5"/>'
        for y in (156, 202, 248, 294))
    return svg(
        f'<path d="M126 70 V326 M234 70 V326" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
        + rungs
        + f'<rect x="214" y="70" width="136" height="34" rx="12" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="200" y="54" width="26" height="36" rx="11" fill="{WHITE}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M126 84 H200" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
    )


def waterproof_pillow_cover():
    zipper = "".join(
        f'<path d="M{x} 196 V206" stroke="{SAGE_D}" stroke-width="4" stroke-linecap="round"/>'
        for x in range(112, 292, 14))
    return svg(
        f'<path d="M84 206 Q84 150 140 142 Q200 128 260 142 Q316 150 316 206 Q316 262 260 270 Q200 284 140 270 Q84 262 84 206 Z" fill="{SAGE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M104 206 Q104 164 148 158 Q200 146 252 158 Q296 164 296 206 Q296 248 252 254 Q200 266 148 254 Q104 248 104 206 Z" fill="{WHITE}" stroke="{SOFT}" stroke-width="4" stroke-linejoin="round"/>'
        f'<path d="M84 206 H316" stroke="{LINE}" stroke-width="4"/>'
        + zipper
        + _drop(150, 78, 0.9) + _drop(232, 62, 1.0) + _drop(280, 96, 0.7)
    )


def bedside_night_light():
    return svg(
        f'<circle cx="170" cy="196" r="94" fill="#f1e8d4"/>'
        f'<rect x="108" y="118" width="116" height="140" rx="26" fill="#efe2c4" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="136" y="142" width="76" height="92" rx="14" fill="{PUMP}" opacity=".6"/>'
        f'<path d="M108 232 H224" stroke="{LINE}" stroke-width="5" stroke-linecap="round"/>'
        f'<path d="M80 132 q-24 34 0 68 M62 116 q-34 50 0 100" fill="none" stroke="{SAGE_D}" stroke-width="5" stroke-linecap="round"/>'
        f'<path d="M160 86 q12 -16 24 0 q12 -16 24 0" fill="none" stroke="{SOFT}" stroke-width="5" stroke-linecap="round"/>'
        f'<rect x="250" y="238" width="80" height="86" rx="16" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<circle cx="276" cy="268" r="9" fill="{SAGE_D}" stroke="{LINE}" stroke-width="4"/>'
        f'<path d="M264 302 H318 M264 316 H298" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        f'<path d="M224 262 H250" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/>'
    )


def wedge_cushion():
    return svg(
        f'<path d="M84 294 H318 V150 Z" fill="{SAGE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M148 294 L304 196" stroke="{SOFT}" stroke-width="4" stroke-dasharray="8 8"/>'
        + "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="{SAGE_D}"/>' for x, y in ((190, 262), (232, 240)))
        + f'<path d="M318 216 q16 8 0 20" fill="none" stroke="{LINE}" stroke-width="5" stroke-linecap="round"/>'
    )


def air_cushion():
    cells = "".join(
        f'<circle cx="{x}" cy="{y}" r="20" fill="{WHITE}" stroke="{LINE}" stroke-width="5"/>'
        for y in (182, 224, 266) for x in (132, 176, 220, 264))
    return svg(
        f'<rect x="88" y="140" width="224" height="168" rx="28" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        + cells
        + f'<path d="M312 224 H344 V264" fill="none" stroke="{LINE}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<rect x="330" y="262" width="28" height="22" rx="7" fill="{SAND}" stroke="{LINE}" stroke-width="5"/>'
    )


def bath_chair_armrest():
    return svg(
        f'<rect x="134" y="108" width="132" height="64" rx="16" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M160 132 H240 M160 150 H226" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        f'<rect x="104" y="188" width="192" height="28" rx="12" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="86" y="150" width="22" height="72" rx="10" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="292" y="150" width="22" height="72" rx="10" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M120 216 V310 M280 216 V310 M148 216 V310 M252 216 V310" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
        f'<path d="M120 270 H280" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/>'
        + _drop(330, 118, 0.7) + _drop(68, 140, 0.6)
    )


def non_slip_sticker():
    def flower(cx, cy, s=1.0):
        petals = "".join(
            f'<circle cx="{cx + dx:.1f}" cy="{cy + dy:.1f}" r="{11 * s:.1f}" fill="{WHITE}" stroke="{LINE}" stroke-width="4"/>'
            for dx, dy in ((0, -17 * s), (16 * s, -5 * s), (10 * s, 14 * s), (-10 * s, 14 * s), (-16 * s, -5 * s)))
        return petals + f'<circle cx="{cx}" cy="{cy}" r="{8 * s:.1f}" fill="{SAGE}" stroke="{LINE}" stroke-width="4"/>'
    return svg(
        f'<rect x="76" y="120" width="248" height="210" rx="26" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        + flower(148, 190, 1.0) + flower(252, 190, 1.0) + flower(200, 268, 1.0)
        + _drop(318, 86, 0.8)
    )


def shower_hose_extension():
    loops = "".join(
        f'<ellipse cx="222" cy="{cy}" rx="96" ry="26" fill="none" stroke="{LINE}" stroke-width="11"/>'
        for cy in (252, 276, 300))
    nozzles = "".join(
        f'<circle cx="{x}" cy="{y}" r="4" fill="{LINE}"/>' for x in (104, 120, 136, 152) for y in (98, 110))
    return svg(
        f'<rect x="84" y="70" width="88" height="56" rx="20" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        + nozzles
        + f'<rect x="114" y="126" width="28" height="22" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="110" y="146" width="36" height="102" rx="16" fill="{SAGE_D}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M120 170 V226" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        + loops
        + f'<rect x="292" y="238" width="46" height="28" rx="9" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M304 252 H326" stroke="{LINE}" stroke-width="4" stroke-linecap="round"/>'
        + _drop(80, 160, 0.7) + _drop(280, 108, 0.7)
    )


def bath_step_stool():
    dots = "".join(
        f'<circle cx="{x}" cy="{y}" r="4" fill="{SAGE_D}"/>' for y in (178, 192) for x in range(128, 280, 22))
    return svg(
        f'<rect x="104" y="164" width="192" height="30" rx="14" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        + dots
        + f'<path d="M124 194 L110 316 M276 194 L290 316 M200 194 V316" stroke="{LINE}" stroke-width="9" stroke-linecap="round"/>'
        f'<path d="M118 260 H282" stroke="{LINE}" stroke-width="7" stroke-linecap="round"/>'
        f'<rect x="150" y="144" width="100" height="18" rx="9" fill="{SAGE}" stroke="{LINE}" stroke-width="5"/>'
    )


def shampoo_cap():
    return svg(
        f'<path d="M112 212 Q112 108 200 108 Q288 108 288 212 Z" fill="{SAGE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M76 206 Q200 282 324 206 Q322 248 200 276 Q78 248 76 206 Z" fill="{SAND}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<ellipse cx="200" cy="220" rx="56" ry="20" fill="{BG}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M150 150 q50 -22 100 0" fill="none" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        + _drop(140, 76, 0.9) + _drop(210, 58, 0.9) + _drop(272, 82, 0.8)
    )


def toilet_seat_raiser():
    return svg(
        f'<rect x="152" y="84" width="96" height="58" rx="12" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M200 142 V190" stroke="{LINE}" stroke-width="10" stroke-linecap="round"/>'
        f'<path d="M142 256 Q142 322 200 322 Q258 322 258 256 Z" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<ellipse cx="200" cy="250" rx="76" ry="36" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<ellipse cx="200" cy="232" rx="76" ry="36" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<ellipse cx="200" cy="232" rx="44" ry="18" fill="{BG}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="96" y="204" width="34" height="16" rx="8" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="270" y="204" width="34" height="16" rx="8" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M112 214 Q100 252 124 288 M288 214 Q300 252 276 288" fill="none" stroke="{LINE}" stroke-width="7" stroke-linecap="round"/>'
    )


def toilet_footstool():
    dots = "".join(
        f'<circle cx="{x}" cy="{y}" r="4" fill="{SAGE_D}"/>'
        for x, y in ((140, 246), (176, 234), (224, 234), (260, 246)))
    return svg(
        f'<path d="M92 258 Q200 218 308 258 L296 306 Q200 336 104 306 Z" fill="{SAND}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M118 256 Q200 228 282 256" fill="none" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        + dots
        + f'<path d="M132 298 Q200 320 268 298" fill="none" stroke="{SAGE}" stroke-width="6" stroke-linecap="round"/>'
    )


def diaper_changing_mat():
    return svg(
        f'<rect x="70" y="216" width="260" height="92" rx="18" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="102" y="150" width="196" height="76" rx="18" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M104 196 H296" stroke="{SOFT}" stroke-width="4" stroke-dasharray="10 8"/>'
        f'<path d="M150 164 H250 Q256 164 256 172 V186 Q200 208 144 186 V172 Q144 164 150 164 Z" fill="{SAND}" stroke="{LINE}" stroke-width="5" stroke-linejoin="round"/>'
        + _drop(330, 118, 0.8) + _drop(84, 128, 0.7)
    )


def diaper_pail():
    return svg(
        f'<path d="M122 164 H278 L266 318 Q200 338 134 318 Z" fill="{WHITE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<rect x="116" y="156" width="168" height="14" rx="7" fill="{SAGE_D}" stroke="{LINE}" stroke-width="4"/>'
        f'<rect x="108" y="132" width="184" height="36" rx="14" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="186" y="112" width="28" height="22" rx="9" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="172" y="320" width="56" height="16" rx="8" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M150 208 H250 M150 234 H250 M150 260 H226" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        f'<path d="M150 104 q10 -16 20 0 M230 104 q10 -16 20 0" fill="none" stroke="{SOFT}" stroke-width="5" stroke-linecap="round"/>'
    )


def care_wipes():
    return svg(
        f'<rect x="76" y="200" width="248" height="120" rx="22" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="150" y="176" width="100" height="34" rx="14" fill="{WHITE}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M172 180 Q184 116 216 124 Q236 130 228 180 Z" fill="{WHITE}" stroke="{LINE}" stroke-width="5" stroke-linejoin="round"/>'
        f'<path d="M112 254 H288" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        f'<path d="M112 276 H232" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        f'<rect x="188" y="164" width="24" height="14" rx="6" fill="{SAGE_D}" stroke="{LINE}" stroke-width="4"/>'
    )


def outdoor_ramp():
    treads = ""
    for i in range(1, 7):
        t = i / 7
        x = 110 + (322 - 110) * t
        y = 300 - (300 - 190) * t
        treads += f'<path d="M{x:.1f} {y:.1f} l11 26" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
    return svg(
        f'<path d="M60 322 H344" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
        f'<path d="M84 302 L322 190 L346 206 L112 322 Z" fill="{SAND}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        + treads
        + f'<path d="M92 276 L330 162" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
        f'<path d="M92 276 V302 M330 162 V190" stroke="{LINE}" stroke-width="7" stroke-linecap="round"/>'
    )


def two_handle_cup():
    return svg(
        f'<path d="M118 168 H282 V240 Q282 312 200 312 Q118 312 118 240 Z" fill="{WHITE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<ellipse cx="200" cy="168" rx="82" ry="22" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<ellipse cx="200" cy="168" rx="56" ry="12" fill="{BG}" stroke="{LINE}" stroke-width="4"/>'
        f'<path d="M118 198 H86 Q58 198 58 234 Q58 270 86 270 H118" fill="none" stroke="{LINE}" stroke-width="13" stroke-linecap="round"/>'
        f'<path d="M282 198 H314 Q342 198 342 234 Q342 270 314 270 H282" fill="none" stroke="{LINE}" stroke-width="13" stroke-linecap="round"/>'
        f'<path d="M134 252 H266" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
    )


def suction_plate():
    return svg(
        f'<ellipse cx="200" cy="296" rx="112" ry="24" fill="{SAGE_D}" stroke="{LINE}" stroke-width="6"/>'
        f'<ellipse cx="200" cy="282" rx="112" ry="24" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<ellipse cx="200" cy="226" rx="136" ry="66" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<ellipse cx="200" cy="220" rx="116" ry="50" fill="none" stroke="{SOFT}" stroke-width="4"/>'
        f'<path d="M200 172 V270" stroke="{SOFT}" stroke-width="4"/>'
        f'<ellipse cx="146" cy="216" rx="38" ry="24" fill="{SAND}" stroke="{SOFT}" stroke-width="4"/>'
        f'<ellipse cx="254" cy="216" rx="38" ry="24" fill="{SAGE}" stroke="{SOFT}" stroke-width="4"/>'
        f'<rect x="252" y="284" width="46" height="16" rx="7" fill="{SAGE_D}" stroke="{LINE}" stroke-width="4"/>'
    )


def door_handle_grip():
    return svg(
        f'<rect x="238" y="76" width="112" height="244" rx="12" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<circle cx="272" cy="198" r="24" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="150" y="184" width="140" height="28" rx="14" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="110" y="170" width="112" height="56" rx="26" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M134 186 V210 M158 186 V210" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        f'<circle cx="272" cy="198" r="8" fill="{LINE}"/>'
    )


def glow_switch():
    rays = "".join(
        f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{PUMP}" stroke-width="6" stroke-linecap="round"/>'
        for x1, y1, x2, y2 in ((112, 60, 112, 76), (200, 48, 200, 66), (288, 60, 288, 76),
                               (66, 108, 82, 116), (334, 108, 318, 116)))
    return svg(
        f'<rect x="108" y="96" width="184" height="184" rx="18" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="152" y="138" width="96" height="100" rx="12" fill="#f3e6c4" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M152 188 H248" stroke="{LINE}" stroke-width="4" stroke-dasharray="6 6"/>'
        f'<rect x="188" y="168" width="24" height="40" rx="7" fill="{SAGE_D}" stroke="{LINE}" stroke-width="4"/>'
        + rays
    )


def big_print_calendar():
    cells = ""
    for r in range(2):
        for c in range(3):
            x = 106 + c * 66
            y = 168 + r * 62
            fill = SAND if (r + c) % 2 else SAGE
            cells += f'<rect x="{x}" y="{y}" width="48" height="44" rx="8" fill="{fill}" stroke="{LINE}" stroke-width="4"/>'
            cells += f'<path d="M{x + 10} {y + 14} h28 M{x + 10} {y + 30} h20" stroke="{LINE}" stroke-width="5" stroke-linecap="round"/>'
    return svg(
        f'<rect x="76" y="72" width="248" height="252" rx="18" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M76 90 Q76 72 94 72 H306 Q324 72 324 90 V132 H76 Z" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="126" y="52" width="18" height="40" rx="9" fill="{LINE}"/>'
        f'<rect x="256" y="52" width="18" height="40" rx="9" fill="{LINE}"/>'
        + cells
    )


def big_button_phone():
    keys = "".join(
        f'<circle cx="{x}" cy="{y}" r="17" fill="{SAND}" stroke="{LINE}" stroke-width="5"/>'
        for y in (214, 254, 294) for x in (162, 200, 238))
    return svg(
        f'<rect x="120" y="118" width="160" height="200" rx="20" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="132" y="90" width="136" height="46" rx="22" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M146 113 H254" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        f'<rect x="140" y="146" width="120" height="30" rx="8" fill="{SAGE}" stroke="{LINE}" stroke-width="4"/>'
        f'<path d="M152 161 H200" stroke="{LINE}" stroke-width="5" stroke-linecap="round"/>'
        + keys
        + f'<path d="M280 250 q26 -8 24 22" fill="none" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/>'
    )


def caregiver_call_bell():
    return svg(
        f'<rect x="58" y="144" width="118" height="164" rx="22" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="76" y="162" width="82" height="48" rx="10" fill="{SAGE}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M86 186 H148" stroke="{LINE}" stroke-width="5" stroke-linecap="round"/>'
        f'<circle cx="117" cy="256" r="24" fill="{SAND}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M186 196 q26 12 0 28 M204 178 q46 32 0 64" fill="none" stroke="{SAGE_D}" stroke-width="6" stroke-linecap="round"/>'
        f'<path d="M282 148 V186" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/>'
        f'<circle cx="282" cy="236" r="56" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<circle cx="282" cy="236" r="28" fill="{WHITE}" stroke="{LINE}" stroke-width="5"/>'
        f'<circle cx="282" cy="236" r="8" fill="{SAGE_D}" stroke="{LINE}" stroke-width="4"/>'
    )


def wheelchair_tray():
    return svg(
        f'<rect x="136" y="112" width="128" height="80" rx="16" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="70" y="204" width="52" height="28" rx="14" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="278" y="204" width="52" height="28" rx="14" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="58" y="150" width="284" height="52" rx="16" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<circle cx="112" cy="176" r="14" fill="{BG}" stroke="{LINE}" stroke-width="4"/>'
        f'<rect x="152" y="164" width="164" height="24" rx="8" fill="none" stroke="{SOFT}" stroke-width="4" stroke-dasharray="8 8"/>'
        f'<path d="M90 232 V316 M310 232 V316" stroke="{LINE}" stroke-width="9" stroke-linecap="round"/>'
    )


def blood_glucose_meter():
    return svg(
        f'<rect x="126" y="110" width="132" height="196" rx="24" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="146" y="134" width="92" height="50" rx="10" fill="{SAGE}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M160 152 H224 M160 168 H204" stroke="{LINE}" stroke-width="5" stroke-linecap="round"/>'
        f'<circle cx="166" cy="218" r="11" fill="{SAGE_D}" stroke="{LINE}" stroke-width="4"/>'
        f'<circle cx="218" cy="218" r="11" fill="{SAND}" stroke="{LINE}" stroke-width="4"/>'
        f'<rect x="184" y="270" width="16" height="54" rx="6" fill="{SAND}" stroke="{LINE}" stroke-width="5"/>'
        f'<circle cx="192" cy="330" r="10" fill="{BERRY}" stroke="{LINE}" stroke-width="4"/>'
        + _drop(300, 130, 0.8)
    )


# ---------------------------------------------------------------- 2027-01-01 (3회차) 소싱 30종

def transfer_board():
    return svg(
        f'<rect x="40" y="226" width="120" height="100" rx="14" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="40" y="198" width="120" height="30" rx="11" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="240" y="226" width="120" height="100" rx="14" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="240" y="198" width="120" height="30" rx="11" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M104 198 L288 186 L292 214 L108 226 Z" fill="{SAND}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<circle cx="262" cy="203" r="7" fill="{BG}" stroke="{LINE}" stroke-width="4"/>'
        f'<path d="M64 326 H128 M252 326 H316" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
    )


def wheelchair_safety_belt():
    return svg(
        f'<rect x="124" y="80" width="152" height="156" rx="26" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="150" y="104" width="100" height="108" rx="18" fill="none" stroke="{SOFT}" stroke-width="4"/>'
        f'<path d="M124 196 H276" stroke="{LINE}" stroke-width="18" stroke-linecap="round"/>'
        f'<rect x="182" y="176" width="36" height="40" rx="10" fill="{WHITE}" stroke="{LINE}" stroke-width="5"/>'
        f'<circle cx="200" cy="196" r="8" fill="{SAND}" stroke="{LINE}" stroke-width="4"/>'
        f'<path d="M130 196 V150 M270 196 V150" stroke="{SOFT}" stroke-width="6" stroke-linecap="round"/>'
        f'<rect x="98" y="236" width="204" height="34" rx="15" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="86" y="218" width="26" height="96" rx="12" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="288" y="218" width="26" height="96" rx="12" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M106 314 V326 M294 314 V326" stroke="{LINE}" stroke-width="9" stroke-linecap="round"/>'
    )


def wheelchair_seat_cushion():
    return svg(
        f'<path d="M116 150 Q116 118 148 116 H252 Q284 118 284 150 V206 Q284 238 252 240 H148 Q116 238 116 206 Z" fill="{SAND}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M116 178 H284 M200 116 V240" stroke="{SOFT}" stroke-width="4"/>'
        f'<circle cx="132" cy="130" r="5" fill="{SAGE_D}"/><circle cx="268" cy="130" r="5" fill="{SAGE_D}"/>'
        f'<rect x="138" y="240" width="124" height="60" rx="14" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M118 300 V326 M282 300 V326" stroke="{LINE}" stroke-width="9" stroke-linecap="round"/>'
    )


def walker_glides():
    return svg(
        f'<path d="M118 70 L118 236 M282 70 L282 236" stroke="{LINE}" stroke-width="9" stroke-linecap="round"/>'
        f'<path d="M118 118 H282" stroke="{LINE}" stroke-width="7" stroke-linecap="round"/>'
        f'<path d="M94 274 Q94 240 118 240 Q142 240 146 274 L150 290 Q118 302 88 290 Z" fill="{SAGE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M254 274 Q258 240 282 240 Q306 240 306 274 L310 290 Q282 302 250 290 Z" fill="{SAGE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M92 286 Q118 296 148 286 M252 286 Q282 296 308 286" fill="none" stroke="{SOFT}" stroke-width="4"/>'
    )


def cane_holder():
    return svg(
        f'<path d="M48 206 H352" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
        f'<path d="M92 206 V330" stroke="{LINE}" stroke-width="9" stroke-linecap="round"/>'
        f'<rect x="254" y="176" width="58" height="52" rx="13" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<circle cx="283" cy="202" r="10" fill="{BG}" stroke="{LINE}" stroke-width="4"/>'
        f'<path d="M283 208 V316" stroke="{LINE}" stroke-width="11" stroke-linecap="round"/>'
        f'<path d="M283 214 Q246 214 246 186 Q246 168 262 168 Q276 168 276 182" fill="none" stroke="{LINE}" stroke-width="10" stroke-linecap="round"/>'
        f'<path d="M275 308 H291 V326 H275 Z" fill="{SAGE_D}" stroke="{LINE}" stroke-width="4" stroke-linejoin="round"/>'
    )


def shopping_cart_walker():
    mesh = "".join(
        f'<path d="M{x} 170 V256" stroke="{SOFT}" stroke-width="4"/>' for x in (162, 198, 234, 270))
    return svg(
        f'<path d="M108 108 H292" stroke="{LINE}" stroke-width="10" stroke-linecap="round"/>'
        f'<path d="M128 108 V162 M272 108 V162" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
        f'<path d="M112 162 H300 L280 262 H132 Z" fill="{SAND}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        + mesh
        + f'<path d="M132 262 L118 306 M280 262 L294 306" stroke="{LINE}" stroke-width="9" stroke-linecap="round"/>'
        f'<path d="M152 262 V282 M200 262 V282 M248 262 V282" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/>'
        f'{_wheel(116, 318, 20)}{_wheel(296, 318, 20)}'
    )


def bed_sheet_clips():
    return svg(
        f'<rect x="96" y="132" width="208" height="140" rx="20" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M96 166 H304 M96 240 H304" stroke="{SOFT}" stroke-width="4"/>'
        f'<path d="M96 166 Q200 142 304 166" fill="none" stroke="{SAGE_D}" stroke-width="5" opacity=".7"/>'
        f'<path d="M148 272 Q148 244 176 244 H224 Q252 244 252 272 V290 Q200 306 148 290 Z" fill="{SAGE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M200 244 V280" stroke="{LINE}" stroke-width="5" stroke-linecap="round"/>'
        f'<circle cx="180" cy="284" r="5" fill="{LINE}"/><circle cx="220" cy="284" r="5" fill="{LINE}"/>'
    )


def bedside_storage_basket():
    slats = "".join(
        f'<path d="M{x} 146 L{200 + (x - 200) * 0.82:.0f} 298" stroke="{SOFT}" stroke-width="4"/>' for x in (144, 172, 200, 228, 256))
    return svg(
        f'<path d="M56 108 H344" stroke="{LINE}" stroke-width="10" stroke-linecap="round"/>'
        f'<path d="M200 108 Q200 72 224 72 Q248 72 248 108" fill="none" stroke="{LINE}" stroke-width="7" stroke-linecap="round"/>'
        f'<rect x="136" y="86" width="34" height="58" rx="9" fill="{WHITE}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="142" y="76" width="22" height="14" rx="5" fill="{SAGE}" stroke="{LINE}" stroke-width="4"/>'
        f'<path d="M92 134 H308 L282 300 Q200 320 118 300 Z" fill="{SAND}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        + slats
        + f'<path d="M92 134 H308" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/>'
        f'<circle cx="264" cy="168" r="14" fill="none" stroke="{LINE}" stroke-width="5"/>'
        f'<circle cx="296" cy="168" r="14" fill="none" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M278 164 H282" stroke="{LINE}" stroke-width="5"/>'
    )


def bed_backrest_cushion():
    return svg(
        f'<rect x="118" y="72" width="164" height="186" rx="34" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="104" y="238" width="192" height="70" rx="30" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M150 118 Q200 96 250 118" fill="none" stroke="{SOFT}" stroke-width="4"/>'
        f'<path d="M150 236 V92 M250 236 V92" stroke="{SOFT}" stroke-width="4"/>'
        f'<path d="M132 308 V326 M268 308 V326" stroke="{LINE}" stroke-width="9" stroke-linecap="round"/>'
    )


def bed_exit_sensor():
    return svg(
        f'<rect x="52" y="212" width="204" height="96" rx="14" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="52" y="172" width="204" height="44" rx="15" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="88" y="184" width="132" height="18" rx="8" fill="{SAND}" stroke="{LINE}" stroke-width="4" stroke-dasharray="10 7"/>'
        f'<path d="M262 132 Q288 156 262 180 M282 112 Q320 156 282 200" fill="none" stroke="{SAGE_D}" stroke-width="6" stroke-linecap="round"/>'
        f'<rect x="256" y="222" width="88" height="88" rx="18" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="274" y="240" width="52" height="30" rx="8" fill="{SAGE}" stroke="{LINE}" stroke-width="4"/>'
        f'<circle cx="300" cy="290" r="7" fill="{SAGE_D}" stroke="{LINE}" stroke-width="4"/>'
        f'<path d="M70 308 V326 M238 308 V326" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
    )


def overbed_table():
    return svg(
        f'<rect x="62" y="140" width="272" height="24" rx="12" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M62 140 Q62 128 78 128 H92 M334 140 Q334 128 318 128 H304" fill="none" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/>'
        f'<rect x="264" y="164" width="24" height="126" rx="10" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M120 314 H332" stroke="{LINE}" stroke-width="10" stroke-linecap="round"/>'
        f'<circle cx="126" cy="324" r="13" fill="{WHITE}" stroke="{LINE}" stroke-width="5"/>'
        f'<circle cx="326" cy="324" r="13" fill="{WHITE}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="96" y="104" width="50" height="38" rx="8" fill="{WHITE}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M146 116 Q164 122 146 132" fill="none" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="176" y="116" width="92" height="24" rx="9" fill="{SAGE}" stroke="{LINE}" stroke-width="5"/>'
    )


def bath_stool_low():
    return svg(
        f'<rect x="104" y="190" width="192" height="30" rx="14" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M128 220 L112 314 M272 220 L288 314 M154 220 L150 314 M246 220 L250 314" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
        f'<path d="M120 286 H280" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/>'
        f'<path d="M104 314 H124 M276 314 H296 M142 314 H158 M242 314 H258" stroke="{SAGE_D}" stroke-width="10" stroke-linecap="round"/>'
        f'<ellipse cx="200" cy="204" rx="16" ry="6" fill="{BG}" stroke="{LINE}" stroke-width="4"/>'
    )


def bidet_portable():
    return svg(
        f'<rect x="152" y="118" width="96" height="120" rx="16" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="120" y="238" width="164" height="22" rx="11" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M128 260 H276 V300 Q276 322 254 322 H150 Q128 322 128 300 Z" fill="{WHITE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<circle cx="258" cy="250" r="18" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
        f'<circle cx="258" cy="250" r="6" fill="{WHITE}" stroke="{LINE}" stroke-width="3"/>'
        f'<path d="M258 268 Q258 300 226 302" fill="none" stroke="{SOFT}" stroke-width="5" stroke-linecap="round"/>'
        f'<circle cx="200" cy="196" r="7" fill="{WHITE}" stroke="{LINE}" stroke-width="4"/>'
        + _drop(90, 122, 0.9) + _drop(318, 96, 0.7)
    )


def non_slip_bath_slippers():
    dots1 = "".join(
        f'<circle cx="{x}" cy="{y}" r="4" fill="{SAGE_D}"/>'
        for x, y in ((104, 214), (124, 240), (146, 262), (170, 250), (92, 188)))
    dots2 = "".join(
        f'<circle cx="{x}" cy="{y}" r="4" fill="{SAGE_D}"/>'
        for x, y in ((238, 238), (262, 262), (286, 276), (306, 252), (226, 208), (258, 216), (290, 216), (314, 232)))
    return svg(
        f'<path d="M78 150 Q78 118 116 118 Q154 118 156 152 L158 252 Q160 292 118 294 Q76 292 76 252 Z" fill="{SAGE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M80 176 Q118 158 156 176" fill="none" stroke="{LINE}" stroke-width="5"/>'
        + dots1
        + f'<path d="M212 174 Q212 142 250 142 Q288 142 290 176 L292 272 Q294 312 252 314 Q210 312 210 272 Z" fill="{SAND}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        + dots2
    )


def faucet_grip():
    return svg(
        f'<rect x="140" y="296" width="112" height="22" rx="10" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M196 296 V214 Q196 150 254 150 Q290 150 290 190" fill="none" stroke="{LINE}" stroke-width="14" stroke-linecap="round"/>'
        f'<path d="M162 150 H232" stroke="{LINE}" stroke-width="10" stroke-linecap="round"/>'
        f'<circle cx="156" cy="150" r="11" fill="{SAND}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="232" y="130" width="96" height="40" rx="20" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M250 150 H310" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        + _drop(290, 208, 0.8)
    )


def toilet_lid_handle():
    return svg(
        f'<rect x="106" y="152" width="188" height="140" rx="44" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="128" y="174" width="144" height="96" rx="30" fill="none" stroke="{SOFT}" stroke-width="4"/>'
        f'<path d="M180 214 Q180 176 200 176 Q220 176 220 214 V246 Q220 262 200 262 Q180 262 180 246 Z" fill="{SAND}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M200 176 V262" stroke="{SOFT}" stroke-width="4"/>'
        f'<rect x="150" y="288" width="100" height="30" rx="12" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M318 212 V168 M304 182 L318 166 L332 182" fill="none" stroke="{SAGE_D}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
    )


def diaper_bags():
    return svg(
        f'<path d="M112 240 Q112 196 160 188 L150 140 Q148 116 170 116 L212 116 Q234 116 232 140 L222 188 Q270 196 270 240 Q270 312 191 312 Q112 312 112 240 Z" fill="{SAGE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M150 152 H232" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/>'
        f'<path d="M150 124 Q132 108 122 118 Q112 130 134 140" fill="none" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/>'
        f'<path d="M232 124 Q250 108 260 118 Q270 130 248 140" fill="none" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/>'
        f'<path d="M162 232 Q191 252 220 232 M162 262 Q191 282 220 262" fill="none" stroke="{SOFT}" stroke-width="5" stroke-linecap="round"/>'
        f'<path d="M300 190 Q314 208 300 226 M318 176 Q340 206 318 238" fill="none" stroke="{SAGE_D}" stroke-width="6" stroke-linecap="round"/>'
    )


def commode_cleaning_wipes():
    return svg(
        f'<rect x="98" y="176" width="204" height="126" rx="24" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="146" y="154" width="108" height="40" rx="15" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M168 176 Q178 120 216 108 Q228 128 212 152 Q232 142 240 122 Q258 156 222 178 Z" fill="{WHITE}" stroke="{LINE}" stroke-width="5" stroke-linejoin="round"/>'
        f'<path d="M128 240 H272 M128 268 H240" stroke="{SOFT}" stroke-width="5" stroke-linecap="round"/>'
        + _drop(308, 104, 0.7)
    )


def wash_bottle_portable():
    return svg(
        f'<rect x="142" y="196" width="122" height="126" rx="26" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M170 196 L186 130 H206 L214 196 Z" fill="{SAND}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M186 130 L148 96 L162 82 L208 116 L206 130 Z" fill="{SAGE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M166 250 H240 M166 278 H220" stroke="{SOFT}" stroke-width="5" stroke-linecap="round"/>'
        + _drop(132, 106, 0.9) + _drop(112, 78, 0.6)
    )


def diaper_liner():
    return svg(
        f'<path d="M104 158 H296 Q300 212 286 248 Q272 302 200 306 Q128 302 114 248 Q100 212 104 158 Z" fill="{SAND}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<rect x="144" y="140" width="112" height="26" rx="11" fill="{SAGE}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="148" y="176" width="104" height="112" rx="40" fill="{WHITE}" stroke="{SAGE_D}" stroke-width="5" stroke-dasharray="10 7"/>'
        f'<path d="M104 158 Q128 186 142 196 M296 158 Q272 186 258 196" fill="none" stroke="{LINE}" stroke-width="5" stroke-linecap="round"/>'
        f'<circle cx="176" cy="214" r="5" fill="{SAGE_D}"/><circle cx="224" cy="214" r="5" fill="{SAGE_D}"/>'
        f'<circle cx="200" cy="246" r="5" fill="{SAGE_D}"/>'
    )


def commode_folding():
    return svg(
        f'<rect x="118" y="146" width="164" height="32" rx="14" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<ellipse cx="200" cy="162" rx="36" ry="9" fill="{BG}" stroke="{LINE}" stroke-width="5"/>'
        f'<circle cx="132" cy="162" r="7" fill="{WHITE}" stroke="{LINE}" stroke-width="4"/>'
        f'<circle cx="268" cy="162" r="7" fill="{WHITE}" stroke="{LINE}" stroke-width="4"/>'
        f'<rect x="150" y="200" width="100" height="60" rx="12" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M150 200 H250" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M130 178 L112 312 M270 178 L288 312 M146 260 L122 300 M254 260 L278 300" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
        f'<path d="M112 312 H144 M256 312 H288" stroke="{LINE}" stroke-width="9" stroke-linecap="round"/>'
    )


def sock_aid():
    return svg(
        f'<path d="M92 222 Q92 158 158 150 L236 142 Q274 138 274 174 L274 214 Q274 240 246 240 L136 240 Q92 240 92 222 Z" fill="{SAGE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M118 210 Q160 190 244 196" fill="none" stroke="{SOFT}" stroke-width="4"/>'
        f'<path d="M170 150 Q170 92 214 92 Q258 92 258 142" fill="none" stroke="{LINE}" stroke-width="7" stroke-linecap="round"/>'
        f'<path d="M126 240 Q122 286 144 312 M252 240 Q252 286 232 312" fill="none" stroke="{SAGE_D}" stroke-width="6" stroke-linecap="round"/>'
    )


def shoe_horn_long():
    return svg(
        f'<rect x="140" y="62" width="108" height="44" rx="22" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M166 104 L232 104 L270 288 Q274 322 236 322 H206 Q170 322 166 288 Z" fill="{SAND}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M199 140 V282" stroke="{SOFT}" stroke-width="4"/>'
        f'<path d="M196 288 Q214 306 250 290" fill="none" stroke="{LINE}" stroke-width="5" stroke-linecap="round"/>'
        f'<path d="M168 104 H234" stroke="{LINE}" stroke-width="5" stroke-linecap="round"/>'
    )


def button_hook():
    return svg(
        f'<path d="M128 300 L238 190" stroke="{LINE}" stroke-width="14" stroke-linecap="round"/>'
        f'<rect x="96" y="286" width="62" height="44" rx="19" transform="rotate(-45 127 308)" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M238 190 Q262 158 290 174 Q304 192 278 206 Q254 214 238 190 Z" fill="none" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<circle cx="274" cy="186" r="15" fill="{SAND}" stroke="{LINE}" stroke-width="5"/>'
        f'<circle cx="268" cy="182" r="3" fill="{LINE}"/><circle cx="281" cy="182" r="3" fill="{LINE}"/>'
    )


def meal_bib():
    crumbs = "".join(
        f'<circle cx="{x}" cy="{y}" r="4" fill="{SAGE_D}"/>' for x, y in ((150, 300), (180, 308), (222, 306), (256, 298)))
    return svg(
        f'<path d="M120 146 Q200 108 280 146 L302 292 Q200 330 98 292 Z" fill="{SAGE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M120 146 Q98 108 132 96 Q164 88 178 130" fill="none" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/>'
        f'<path d="M280 146 Q302 108 268 96 Q236 88 222 130" fill="none" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/>'
        f'<path d="M104 274 Q200 306 296 274 L290 302 Q200 334 110 302 Z" fill="{SAND}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        + crumbs
        + f'<path d="M170 200 Q200 214 230 200" fill="none" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
    )


def big_print_whiteboard():
    return svg(
        f'<rect x="92" y="92" width="216" height="184" rx="14" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="92" y="92" width="216" height="36" rx="14" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M118 102 H200" stroke="{LINE}" stroke-width="6" stroke-linecap="round" opacity=".55"/>'
        f'<path d="M122 170 H278 M122 204 H246 M122 238 H260" stroke="{LINE}" stroke-width="10" stroke-linecap="round"/>'
        f'<rect x="132" y="276" width="136" height="18" rx="8" fill="{SAND}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="226" y="262" width="70" height="16" rx="8" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M168 303 V324 M240 303 V324" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
    )


def medication_cool_box():
    return svg(
        f'<rect x="106" y="138" width="188" height="172" rx="22" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="106" y="138" width="188" height="50" rx="20" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="186" y="176" width="28" height="18" rx="7" fill="{SAND}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M200 228 V272 M172 240 L228 260 M228 240 L172 260" stroke="{SAGE_D}" stroke-width="6" stroke-linecap="round"/>'
        f'<rect x="128" y="278" width="44" height="22" rx="6" fill="{SAND}" stroke="{LINE}" stroke-width="4"/>'
        f'<rect x="196" y="278" width="44" height="22" rx="6" fill="{SAND}" stroke="{LINE}" stroke-width="4"/>'
    )


def jar_opener():
    return svg(
        f'<rect x="152" y="200" width="96" height="114" rx="14" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M168 246 H232 M168 270 H220" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        f'<rect x="148" y="168" width="104" height="34" rx="10" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M106 152 Q106 138 122 138 H150 V186 H122 Q106 186 106 172 Z" fill="{SAGE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M294 152 Q294 138 278 138 H250 V186 H278 Q294 186 294 172 Z" fill="{SAGE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M158 176 H242" stroke="{SOFT}" stroke-width="4"/>'
        f'<path d="M80 152 H106 M294 152 H320" stroke="{LINE}" stroke-width="10" stroke-linecap="round"/>'
    )


def easy_grip_nail_clipper():
    return svg(
        f'<rect x="96" y="196" width="208" height="58" rx="29" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M120 226 H280" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        f'<path d="M174 152 Q174 136 194 136 H236 Q256 136 256 152 V206 H174 Z" fill="{SAND}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M172 196 H258" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M160 254 Q160 292 196 298 H252 Q284 292 284 254 Z" fill="{WHITE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M130 254 V278 M270 254 V278" stroke="{LINE}" stroke-width="7" stroke-linecap="round"/>'
    )


def ear_thermometer():
    return svg(
        f'<rect x="150" y="118" width="100" height="192" rx="30" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M192 118 L192 68 Q192 48 212 48 H218 Q236 48 236 68 L230 118 Z" fill="{SAGE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M200 60 H228" stroke="{LINE}" stroke-width="7" stroke-linecap="round"/>'
        f'<rect x="166" y="152" width="68" height="52" rx="10" fill="{SAGE}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M182 170 H218 M182 186 H204" stroke="{LINE}" stroke-width="5" stroke-linecap="round"/>'
        f'<circle cx="200" cy="248" r="18" fill="{SAND}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M180 284 H220" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        f'<path d="M276 190 Q298 212 276 234 M292 174 Q326 210 292 250" fill="none" stroke="{SAGE_D}" stroke-width="5" stroke-linecap="round"/>'
    )


# -*- coding: utf-8 -*-
"""은담채 2027-01-02 (4회차) 소싱 30종 — 자체 제작 SVG 함수."""


# ------------------------------------------------ 2027-01-02 (4회차) 소싱 30종

def walker_brake_lever():
    return svg(
        f'<path d="M150 124 V290" stroke="{LINE}" stroke-width="10" stroke-linecap="round"/>'
        f'<rect x="96" y="92" width="208" height="34" rx="17" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M120 108 H176 M148 100 V124 M196 100 V124" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        f'<path d="M184 132 Q214 168 254 134" fill="none" stroke="{LINE}" stroke-width="11" stroke-linecap="round"/>'
        f'<rect x="246" y="122" width="26" height="22" rx="8" fill="{SAGE}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M152 132 Q178 150 192 138" fill="none" stroke="{SAGE_D}" stroke-width="7" stroke-linecap="round"/>'
        f'{_wheel(150, 310, 24, 7)}'
    )


def wheelchair_handle_pad():
    return svg(
        f'<path d="M72 204 H244" stroke="{LINE}" stroke-width="14" stroke-linecap="round"/>'
        f'<rect x="128" y="176" width="164" height="56" rx="28" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M156 192 V216 M184 192 V216 M212 192 V216 M240 192 V216 M268 192 V216" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        f'<path d="M244 204 Q288 214 292 262 Q296 304 262 314" fill="none" stroke="{LINE}" stroke-width="11" stroke-linecap="round"/>'
        f'<path d="M84 204 Q80 248 108 270" fill="none" stroke="{LINE}" stroke-width="9" stroke-linecap="round"/>'
        f'<path d="M260 176 Q300 186 300 228" fill="none" stroke="{SAGE_D}" stroke-width="5" stroke-linecap="round"/>'
    )


def wheelchair_side_bag():
    return svg(
        f'<path d="M70 118 H330" stroke="{LINE}" stroke-width="10" stroke-linecap="round"/>'
        f'<path d="M136 118 Q136 146 164 146 H196 Q224 146 224 118" fill="none" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
        f'<path d="M252 118 Q252 146 280 146 H292 Q308 146 308 128" fill="none" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
        f'<rect x="110" y="156" width="180" height="136" rx="24" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M110 196 Q200 220 290 196" fill="none" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="138" y="216" width="104" height="52" rx="12" fill="{SAND}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M124 292 Q200 312 276 292" fill="none" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        f'<rect x="288" y="118" width="34" height="82" rx="13" fill="{WHITE}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="297" y="100" width="16" height="20" rx="6" fill="{SAGE_D}" stroke="{LINE}" stroke-width="4"/>'
        f'<path d="M288 152 H322" stroke="{SOFT}" stroke-width="4"/>'
    )


def power_wheelchair_charger():
    return svg(
        f'<rect x="104" y="160" width="152" height="118" rx="22" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="126" y="182" width="66" height="34" rx="8" fill="{SAGE}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M138 196 H180 M138 206 H164" stroke="{LINE}" stroke-width="4" stroke-linecap="round"/>'
        f'<circle cx="222" cy="198" r="9" fill="{SAGE_D}" stroke="{LINE}" stroke-width="4"/>'
        f'<circle cx="222" cy="228" r="9" fill="{SAND}" stroke="{LINE}" stroke-width="4"/>'
        f'<path d="M126 252 H234" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        f'<path d="M104 218 Q70 224 66 270 Q62 308 96 316" fill="none" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
        f'<rect x="86" y="300" width="34" height="26" rx="8" fill="{SAGE}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M256 194 Q300 198 318 166" fill="none" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
        f'<rect x="304" y="144" width="36" height="26" rx="8" fill="{SAND}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M318 144 V124 M332 144 V124" stroke="{LINE}" stroke-width="5" stroke-linecap="round"/>'
    )


def cane_umbrella_holder():
    return svg(
        f'<path d="M146 316 V150 Q146 106 112 106 Q80 106 80 140" fill="none" stroke="{LINE}" stroke-width="12" stroke-linecap="round"/>'
        f'<rect x="130" y="140" width="78" height="38" rx="16" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M200 158 H300" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/>'
        f'<path d="M214 120 Q236 104 258 120 Q272 130 272 150 V296 Q272 322 242 322 Q212 322 212 296 V150 Q212 132 214 120 Z" fill="{SAGE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M226 168 H258" stroke="{LINE}" stroke-width="5" stroke-linecap="round"/>'
        f'<path d="M214 232 H270" stroke="{SOFT}" stroke-width="4"/>'
        f'<path d="M242 322 V334" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
        f'<path d="M104 300 H132" stroke="{SOFT}" stroke-width="5" stroke-linecap="round"/>'
    )


def waterproof_mattress_cover():
    return svg(
        f'<rect x="62" y="158" width="276" height="126" rx="24" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="78" y="172" width="244" height="98" rx="16" fill="{SAGE}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M94 194 H286" stroke="{LINE}" stroke-width="5" stroke-linecap="round" stroke-dasharray="9 7"/>'
        f'<rect x="282" y="182" width="30" height="24" rx="7" fill="{WHITE}" stroke="{LINE}" stroke-width="4"/>'
        f'<path d="M297 206 V224" stroke="{LINE}" stroke-width="5" stroke-linecap="round"/>'
        f'<path d="M128 232 Q200 252 272 232" fill="none" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        + _drop(120, 84, 1.0) + _drop(254, 96, 0.8)
    )


def bedside_cup_holder():
    return svg(
        f'<rect x="48" y="132" width="304" height="26" rx="13" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M200 158 Q200 196 170 200" fill="none" stroke="{LINE}" stroke-width="9" stroke-linecap="round"/>'
        f'<rect x="162" y="142" width="76" height="94" rx="14" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="162" y="142" width="76" height="20" rx="10" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M222 150 L246 110" stroke="{LINE}" stroke-width="7" stroke-linecap="round"/>'
        f'<path d="M128 204 H272 L258 298 Q200 316 142 298 Z" fill="{SAND}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M142 226 H258" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        f'<path d="M196 176 V196" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
    )


def bed_remote_holder():
    return svg(
        f'<rect x="44" y="150" width="312" height="24" rx="12" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M180 174 Q180 196 158 198" fill="none" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
        f'<rect x="164" y="104" width="72" height="124" rx="20" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<circle cx="200" cy="136" r="15" fill="{SAGE}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M200 128 V136" stroke="{LINE}" stroke-width="4" stroke-linecap="round"/>'
        f'<circle cx="184" cy="174" r="8" fill="{SAND}" stroke="{LINE}" stroke-width="4"/>'
        f'<circle cx="216" cy="174" r="8" fill="{SAND}" stroke="{LINE}" stroke-width="4"/>'
        f'<rect x="182" y="196" width="36" height="14" rx="7" fill="{SAND}" stroke="{LINE}" stroke-width="4"/>'
        f'<rect x="140" y="196" width="120" height="94" rx="16" fill="{SAGE_D}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M140 228 H260" stroke="{SOFT}" stroke-width="4"/>'
        f'<path d="M156 272 H204" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
    )


def air_mattress_pump():
    return svg(
        f'<rect x="94" y="166" width="150" height="122" rx="20" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<circle cx="138" cy="228" r="26" fill="{SAND}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M138 226 L152 212" stroke="{LINE}" stroke-width="5" stroke-linecap="round"/>'
        f'<path d="M186 200 H222 M186 224 H222 M186 248 H210" stroke="{SOFT}" stroke-width="5" stroke-linecap="round"/>'
        f'<path d="M244 214 Q296 210 302 158" fill="none" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
        f'<rect x="284" y="128" width="38" height="30" rx="9" fill="{SAGE}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M94 258 Q62 268 60 294" fill="none" stroke="{LINE}" stroke-width="7" stroke-linecap="round"/>'
        f'<rect x="44" y="288" width="34" height="24" rx="8" fill="{SAGE}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M118 288 H218" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
    )


def heel_cushion():
    return svg(
        f'<path d="M84 244 Q84 158 200 158 Q316 158 316 244 Q316 304 200 304 Q84 304 84 244 Z" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<ellipse cx="200" cy="236" rx="58" ry="36" fill="{BG}" stroke="{SOFT}" stroke-width="5"/>'
        f'<path d="M116 244 Q116 190 200 190" fill="none" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        f'<path d="M284 244 Q284 190 200 190" fill="none" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        f'<circle cx="112" cy="266" r="5" fill="{SAGE_D}"/><circle cx="288" cy="266" r="5" fill="{SAGE_D}"/>'
    )


def bath_chair_folding():
    return svg(
        f'<path d="M124 196 L108 314 M276 196 L292 314" stroke="{LINE}" stroke-width="9" stroke-linecap="round"/>'
        f'<path d="M272 196 L128 314 M128 196 L272 314" stroke="{SAGE_D}" stroke-width="8" stroke-linecap="round"/>'
        f'<rect x="104" y="164" width="192" height="34" rx="15" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<ellipse cx="200" cy="181" rx="24" ry="8" fill="{BG}" stroke="{LINE}" stroke-width="4"/>'
        f'<path d="M104 314 H126 M274 314 H296" stroke="{LINE}" stroke-width="10" stroke-linecap="round"/>'
        f'<circle cx="124" cy="200" r="6" fill="{WHITE}" stroke="{LINE}" stroke-width="4"/>'
        f'<circle cx="276" cy="200" r="6" fill="{WHITE}" stroke="{LINE}" stroke-width="4"/>'
    )


def shower_curtain():
    folds = "".join(f'<path d="M{x} 122 V288" stroke="{SOFT}" stroke-width="4"/>' for x in (124, 164, 204, 244, 284))
    rings = "".join(f'<circle cx="{x}" cy="108" r="8" fill="none" stroke="{LINE}" stroke-width="5"/>' for x in (100, 140, 180, 220, 260, 300))
    return svg(
        f'<path d="M50 108 H350" stroke="{LINE}" stroke-width="10" stroke-linecap="round"/>'
        + rings
        + f'<path d="M84 116 H316 V284 Q298 268 280 284 Q262 300 244 284 Q226 268 208 284 Q190 300 172 284 Q154 268 136 284 Q118 300 100 284 Q92 276 84 270 Z" fill="{SAGE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        + folds
        + f'<path d="M84 116 Q200 128 316 116" fill="none" stroke="{LINE}" stroke-width="5"/>'
    )


def shower_head_holder():
    drops = "".join(
        f'<path d="M{x} {y} v14" stroke="{SAGE_D}" stroke-width="5" stroke-linecap="round"/>'
        for x, y in ((304, 172), (284, 184), (324, 184)))
    return svg(
        f'<rect x="94" y="70" width="212" height="256" rx="18" fill="#fbfaf7" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M94 168 H306 M94 262 H306" stroke="{SOFT}" stroke-width="3"/>'
        f'<path d="M200 88 V292" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
        f'<rect x="164" y="144" width="72" height="34" rx="14" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M222 162 L264 130" stroke="{LINE}" stroke-width="9" stroke-linecap="round"/>'
        f'<path d="M250 108 L320 134 L288 170 L238 136 Z" fill="{SAND}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        + drops
        + f'<circle cx="200" cy="96" r="8" fill="{SAGE_D}" stroke="{LINE}" stroke-width="4"/>'
    )


def shower_shelf():
    return svg(
        f'<path d="M84 106 L200 76 L316 106" fill="none" stroke="{SOFT}" stroke-width="5" stroke-linecap="round"/>'
        f'<rect x="112" y="176" width="176" height="22" rx="10" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="124" y="236" width="152" height="20" rx="10" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="136" y="290" width="128" height="18" rx="9" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="140" y="118" width="40" height="58" rx="10" fill="{SAGE}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="152" y="104" width="16" height="16" rx="5" fill="{SAGE_D}" stroke="{LINE}" stroke-width="4"/>'
        f'<rect x="196" y="138" width="46" height="38" rx="10" fill="{WHITE}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M254 156 Q254 140 268 140 Q282 140 282 156 V176 H254 Z" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="180" y="214" width="76" height="22" rx="11" fill="{WHITE}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M158 300 H240" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
    )


def bath_thermometer():
    return svg(
        f'<path d="M40 282 Q90 262 140 282 Q190 302 240 282 Q290 262 360 282" fill="none" stroke="{WATER}" stroke-width="8" stroke-linecap="round"/>'
        f'<path d="M70 306 Q120 290 170 306 Q220 322 270 306 Q310 292 344 306" fill="none" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        f'<rect x="154" y="92" width="92" height="186" rx="34" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="172" y="116" width="56" height="48" rx="10" fill="{SAGE}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M184 132 H216 M184 146 H204" stroke="{LINE}" stroke-width="5" stroke-linecap="round"/>'
        f'<circle cx="200" cy="252" r="22" fill="{SAND}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M200 206 V240" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
        f'<path d="M176 100 H224" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        f'<path d="M286 140 Q306 158 286 176 M306 124 Q334 158 306 192" fill="none" stroke="{SAGE_D}" stroke-width="5" stroke-linecap="round"/>'
    )


def commode_liner():
    return svg(
        f'<path d="M128 154 Q104 122 144 120 H256 Q296 122 272 154 L268 176 H132 Z" fill="{SAGE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M126 176 H274 L256 300 Q200 316 144 300 Z" fill="{WHITE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M132 176 Q200 196 268 176" fill="none" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M128 166 Q104 150 98 134 M272 166 Q296 150 302 134" fill="none" stroke="{LINE}" stroke-width="7" stroke-linecap="round"/>'
        f'<path d="M164 218 H236 M168 244 H232" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
    )


def odor_absorbing_gel():
    waves = "".join(
        f'<path d="M{x} {y} q10 -10 20 0" fill="none" stroke="{SAGE_D}" stroke-width="5" stroke-linecap="round"/>'
        for x, y in ((126, 118), (168, 96), (212, 116), (242, 90)))
    return svg(
        waves
        + f'<rect x="132" y="176" width="136" height="118" rx="22" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="146" y="226" width="108" height="54" rx="14" fill="{SAGE}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M146 226 Q200 246 254 226" fill="none" stroke="{SOFT}" stroke-width="4"/>'
        f'<circle cx="176" cy="252" r="5" fill="{SAGE_D}"/><circle cx="214" cy="260" r="5" fill="{SAGE_D}"/><circle cx="232" cy="242" r="5" fill="{SAGE_D}"/>'
        f'<ellipse cx="200" cy="176" rx="68" ry="14" fill="{SAND}" stroke="{LINE}" stroke-width="5"/>'
        f'<rect x="284" y="248" width="66" height="20" rx="9" fill="{SAGE_D}" stroke="{LINE}" stroke-width="5"/>'
    )


def toilet_backrest():
    return svg(
        f'<rect x="132" y="96" width="136" height="108" rx="30" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M160 128 Q200 110 240 128" fill="none" stroke="{SOFT}" stroke-width="4"/>'
        f'<path d="M160 172 Q200 154 240 172" fill="none" stroke="{SOFT}" stroke-width="4"/>'
        f'<path d="M176 204 V236 M224 204 V236" stroke="{LINE}" stroke-width="9" stroke-linecap="round"/>'
        f'<rect x="108" y="232" width="184" height="34" rx="16" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M140 266 H260 L248 314 Q200 326 152 314 Z" fill="{WHITE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
    )


def commode_seat_cover():
    return svg(
        f'<rect x="92" y="146" width="216" height="156" rx="64" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<ellipse cx="200" cy="224" rx="54" ry="40" fill="{BG}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M120 166 Q200 196 280 166" fill="none" stroke="{SOFT}" stroke-width="4" stroke-dasharray="10 8"/>'
        f'<path d="M104 186 Q80 170 74 152 M296 186 Q320 170 326 152" fill="none" stroke="{LINE}" stroke-width="7" stroke-linecap="round"/>'
        f'<path d="M112 270 Q80 286 78 304 M288 270 Q320 286 322 304" fill="none" stroke="{LINE}" stroke-width="7" stroke-linecap="round"/>'
        f'<path d="M200 146 V184" stroke="{SOFT}" stroke-width="4"/>'
    )


def disposable_care_gloves():
    return svg(
        f'<rect x="98" y="196" width="204" height="112" rx="18" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<ellipse cx="200" cy="200" rx="70" ry="14" fill="{BG}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M200 232 H272 M180 256 H240" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        f'<path d="M156 198 Q146 150 156 118 Q162 100 170 112 L176 152 L180 92 Q182 76 190 90 L194 150 L200 86 Q202 70 210 88 L212 150 L220 100 Q224 84 230 102 L230 160 Q242 176 236 198 Z" fill="{WHITE}" stroke="{LINE}" stroke-width="5" stroke-linejoin="round"/>'
        f'<path d="M156 166 Q200 156 236 168" fill="none" stroke="{SOFT}" stroke-width="4"/>'
    )


def non_slip_placemat():
    dots = "".join(
        f'<circle cx="{x}" cy="{y}" r="3.5" fill="{SOFT}"/>' for y in (224, 280) for x in range(100, 300, 22))
    return svg(
        f'<path d="M52 314 H348" stroke="{LINE}" stroke-width="9" stroke-linecap="round"/>'
        f'<rect x="66" y="196" width="268" height="112" rx="18" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        + dots
        + f'<circle cx="150" cy="252" r="40" fill="{WHITE}" stroke="{LINE}" stroke-width="5"/>'
        f'<circle cx="150" cy="252" r="24" fill="none" stroke="{SOFT}" stroke-width="4"/>'
        f'<rect x="236" y="220" width="52" height="52" rx="11" fill="{SAND}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M288 234 Q312 238 288 258" fill="none" stroke="{LINE}" stroke-width="5"/>'
    )


def led_flashlight():
    return svg(
        f'<rect x="112" y="172" width="128" height="62" rx="22" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="222" y="158" width="46" height="90" rx="14" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="266" y="168" width="22" height="70" rx="9" fill="{WHITE}" stroke="{LINE}" stroke-width="5"/>'
        f'<circle cx="150" cy="203" r="12" fill="{SAGE_D}" stroke="{LINE}" stroke-width="4"/>'
        f'<path d="M124 196 V212" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        f'<path d="M300 182 L344 162 M300 203 H348 M300 224 L344 244" stroke="{SAGE_D}" stroke-width="6" stroke-linecap="round"/>'
        f'<path d="M108 246 H210" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
    )


def pill_crusher():
    return svg(
        f'<rect x="108" y="238" width="184" height="62" rx="18" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="128" y="150" width="144" height="46" rx="20" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M128 196 Q200 214 272 196" fill="{WHITE}" stroke="{LINE}" stroke-width="5"/>'
        f'<circle cx="272" cy="232" r="11" fill="{WHITE}" stroke="{LINE}" stroke-width="5"/>'
        f'<circle cx="176" cy="270" r="15" fill="{WHITE}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M166 270 H186" stroke="{LINE}" stroke-width="4" stroke-linecap="round"/>'
        f'<path d="M210 270 H262" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
    )


def big_print_address_book():
    rings = "".join(f'<circle cx="116" cy="{y}" r="7" fill="none" stroke="{LINE}" stroke-width="4"/>' for y in (120, 152, 184, 216, 248, 280))
    return svg(
        f'<rect x="108" y="88" width="196" height="228" rx="18" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="126" y="104" width="160" height="196" rx="10" fill="{WHITE}" stroke="{LINE}" stroke-width="4"/>'
        f'<path d="M144 136 H268 M144 176 H268 M144 216 H230 M144 256 H268" stroke="{LINE}" stroke-width="10" stroke-linecap="round"/>'
        + rings
        + f'<circle cx="252" cy="112" r="10" fill="{SAGE_D}" stroke="{LINE}" stroke-width="4"/>'
    )


def key_turner_grip():
    return svg(
        f'<path d="M72 252 H210" stroke="{LINE}" stroke-width="14" stroke-linecap="round"/>'
        f'<path d="M92 252 V286 H112 V252 M136 252 V276 H156 V252 M176 252 V292 H194 V252" fill="none" stroke="{LINE}" stroke-width="8" stroke-linejoin="round"/>'
        f'<circle cx="252" cy="232" r="62" fill="{SAGE}" stroke="{LINE}" stroke-width="7"/>'
        f'<circle cx="252" cy="232" r="24" fill="{BG}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M252 170 V194 M252 270 V294 M190 232 H214 M290 232 H314" stroke="{SOFT}" stroke-width="5" stroke-linecap="round"/>'
        f'<circle cx="204" cy="252" r="10" fill="{SAND}" stroke="{LINE}" stroke-width="4"/>'
    )


def medication_reminder_clock():
    return svg(
        f'<path d="M138 118 Q110 98 96 118 Q86 136 108 146" fill="none" stroke="{LINE}" stroke-width="7" stroke-linecap="round"/>'
        f'<path d="M262 118 Q290 98 304 118 Q314 136 292 146" fill="none" stroke="{LINE}" stroke-width="7" stroke-linecap="round"/>'
        f'<rect x="104" y="118" width="192" height="164" rx="28" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="126" y="140" width="148" height="64" rx="12" fill="{SAGE}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M142 162 H188 M142 182 H240 M206 158 V190" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/>'
        f'<circle cx="154" cy="240" r="12" fill="{SAND}" stroke="{LINE}" stroke-width="4"/>'
        f'<circle cx="200" cy="240" r="12" fill="{SAND}" stroke="{LINE}" stroke-width="4"/>'
        f'<circle cx="246" cy="240" r="12" fill="{SAGE_D}" stroke="{LINE}" stroke-width="4"/>'
        f'<path d="M144 302 H256" stroke="{LINE}" stroke-width="9" stroke-linecap="round"/>'
    )


def big_display_scale():
    return svg(
        f'<rect x="132" y="92" width="136" height="76" rx="18" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="150" y="108" width="100" height="44" rx="9" fill="{SAGE}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M166 124 H188 M206 124 H234 M166 140 H208 M220 140 H234" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/>'
        f'<path d="M188 168 V214 M212 168 V214" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
        f'<rect x="86" y="214" width="228" height="62" rx="24" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M120 280 V306 M280 280 V306" stroke="{LINE}" stroke-width="10" stroke-linecap="round"/>'
        f'<path d="M52 312 H348" stroke="{LINE}" stroke-width="9" stroke-linecap="round"/>'
        f'<path d="M120 286 H280" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
    )


def angled_cup():
    return svg(
        f'<path d="M136 150 H264 L246 300 Q200 316 154 300 Z" fill="{WHITE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M144 236 L256 202" stroke="{WATER}" stroke-width="14" stroke-linecap="round"/>'
        f'<path d="M262 184 Q312 196 298 252 Q288 296 250 288" fill="none" stroke="{LINE}" stroke-width="10" stroke-linecap="round"/>'
        f'<path d="M136 150 H264" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/>'
        f'<path d="M214 150 Q230 138 244 150" fill="none" stroke="{LINE}" stroke-width="5" stroke-linecap="round"/>'
        f'<path d="M158 274 Q200 290 242 274" fill="none" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
    )


def insulated_bowl():
    return svg(
        _steam(174, 226, 176)
        + f'<path d="M96 206 H304 Q292 296 200 308 Q108 296 96 206 Z" fill="{SAGE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
        f'<ellipse cx="200" cy="206" rx="104" ry="22" fill="{SAND}" stroke="{LINE}" stroke-width="6"/>'
        f'<ellipse cx="200" cy="208" rx="74" ry="13" fill="{WHITE}" stroke="{SOFT}" stroke-width="4"/>'
        f'<path d="M118 244 Q200 270 282 244" fill="none" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
        f'<path d="M130 300 H270" stroke="{SOFT}" stroke-width="4" stroke-linecap="round"/>'
    )


def forehead_thermometer():
    return svg(
        f'<rect x="176" y="204" width="58" height="110" rx="26" fill="{SAGE}" stroke="{LINE}" stroke-width="6"/>'
        f'<path d="M160 118 H296 Q322 118 322 144 V176 Q322 204 296 204 H160 Q136 204 136 174 V146 Q136 118 160 118 Z" fill="{WHITE}" stroke="{LINE}" stroke-width="6"/>'
        f'<rect x="162" y="136" width="98" height="52" rx="12" fill="{SAGE}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M178 154 H216 M178 170 H240" stroke="{LINE}" stroke-width="5" stroke-linecap="round"/>'
        f'<circle cx="150" cy="162" r="14" fill="{SAND}" stroke="{LINE}" stroke-width="5"/>'
        f'<path d="M130 150 L92 134 M128 162 H84 M130 174 L92 190" stroke="{SAGE_D}" stroke-width="6" stroke-linecap="round"/>'
        f'<circle cx="250" cy="230" r="11" fill="{SAND}" stroke="{LINE}" stroke-width="4"/>'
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
    # ---- 2026-12-30 (1회차) 소싱 30종
"walker-forward": walker_forward,
    "rollator-three-wheel": rollator_three_wheel,
    "cane-folding": cane_folding,
    "cane-seat": cane_seat,
    "wheelchair-lightweight": wheelchair_lightweight,
    "power-wheelchair": power_wheelchair,
    "bed-rail": bed_rail,
    "positioning-belt": positioning_belt,
    "pressure-mattress-static": pressure_mattress_static,
    "waterproof-bed-cover": waterproof_bed_cover,
    "fall-alarm-mat": fall_alarm_mat,
    "tub-grab-handle": tub_grab_handle,
    "non-slip-liquid": non_slip_liquid,
    "bath-board": bath_board,
    "shower-chair-swivel": shower_chair_swivel,
    "floor-grab-bar": floor_grab_bar,
    "commode-backrest": commode_backrest,
    "toilet-safety-frame": toilet_safety_frame,
    "bedpan": bedpan,
    "urinal-portable": urinal_portable,
    "adult-diaper-night": adult_diaper_night,
    "disposable-pad": disposable_pad,
    "blood-pressure-monitor": blood_pressure_monitor,
    "thermometer": thermometer,
    "nebulizer": nebulizer,
    "pulse-oximeter": pulse_oximeter,
    "tableware-grip": tableware_grip,
    "non-slip-tape": non_slip_tape,
    "pill-box": pill_box,
    "big-clock": big_clock,
    # ---- 2026-12-31 (2회차) 소싱 30종
"lift-chair": lift_chair,
    "wheelchair-blanket": wheelchair_blanket,
    "wheelchair-footrest": wheelchair_footrest,
    "cane-tip": cane_tip,
    "walker-basket": walker_basket,
    "bed-ladder": bed_ladder,
    "waterproof-pillow-cover": waterproof_pillow_cover,
    "bedside-night-light": bedside_night_light,
    "wedge-cushion": wedge_cushion,
    "air-cushion": air_cushion,
    "bath-chair-armrest": bath_chair_armrest,
    "non-slip-sticker": non_slip_sticker,
    "shower-hose-extension": shower_hose_extension,
    "bath-step-stool": bath_step_stool,
    "shampoo-cap": shampoo_cap,
    "toilet-seat-raiser": toilet_seat_raiser,
    "toilet-footstool": toilet_footstool,
    "diaper-changing-mat": diaper_changing_mat,
    "diaper-pail": diaper_pail,
    "care-wipes": care_wipes,
    "outdoor-ramp": outdoor_ramp,
    "two-handle-cup": two_handle_cup,
    "suction-plate": suction_plate,
    "door-handle-grip": door_handle_grip,
    "glow-switch": glow_switch,
    "big-print-calendar": big_print_calendar,
    "big-button-phone": big_button_phone,
    "caregiver-call-bell": caregiver_call_bell,
    "wheelchair-tray": wheelchair_tray,
    "blood-glucose-meter": blood_glucose_meter,
    # ---- 2027-01-01 (3회차) 소싱 30종
    "transfer-board": transfer_board,
    "wheelchair-safety-belt": wheelchair_safety_belt,
    "wheelchair-seat-cushion": wheelchair_seat_cushion,
    "walker-glides": walker_glides,
    "cane-holder": cane_holder,
    "shopping-cart-walker": shopping_cart_walker,
    "bed-sheet-clips": bed_sheet_clips,
    "bedside-storage-basket": bedside_storage_basket,
    "bed-backrest-cushion": bed_backrest_cushion,
    "bed-exit-sensor": bed_exit_sensor,
    "overbed-table": overbed_table,
    "bath-stool-low": bath_stool_low,
    "bidet-portable": bidet_portable,
    "non-slip-bath-slippers": non_slip_bath_slippers,
    "faucet-grip": faucet_grip,
    "toilet-lid-handle": toilet_lid_handle,
    "diaper-bags": diaper_bags,
    "commode-cleaning-wipes": commode_cleaning_wipes,
    "wash-bottle-portable": wash_bottle_portable,
    "diaper-liner": diaper_liner,
    "commode-folding": commode_folding,
    "sock-aid": sock_aid,
    "shoe-horn-long": shoe_horn_long,
    "button-hook": button_hook,
    "meal-bib": meal_bib,
    "big-print-whiteboard": big_print_whiteboard,
    "medication-cool-box": medication_cool_box,
    "jar-opener": jar_opener,
    "easy-grip-nail-clipper": easy_grip_nail_clipper,
    "ear-thermometer": ear_thermometer,
    # ---- 2027-01-02 (4회차) 소싱 30종
"walker-brake-lever": walker_brake_lever,
    "wheelchair-handle-pad": wheelchair_handle_pad,
    "wheelchair-side-bag": wheelchair_side_bag,
    "power-wheelchair-charger": power_wheelchair_charger,
    "cane-umbrella-holder": cane_umbrella_holder,
    "waterproof-mattress-cover": waterproof_mattress_cover,
    "bedside-cup-holder": bedside_cup_holder,
    "bed-remote-holder": bed_remote_holder,
    "air-mattress-pump": air_mattress_pump,
    "heel-cushion": heel_cushion,
    "bath-chair-folding": bath_chair_folding,
    "shower-curtain": shower_curtain,
    "shower-head-holder": shower_head_holder,
    "shower-shelf": shower_shelf,
    "bath-thermometer": bath_thermometer,
    "commode-liner": commode_liner,
    "odor-absorbing-gel": odor_absorbing_gel,
    "toilet-backrest": toilet_backrest,
    "commode-seat-cover": commode_seat_cover,
    "disposable-care-gloves": disposable_care_gloves,
    "non-slip-placemat": non_slip_placemat,
    "led-flashlight": led_flashlight,
    "pill-crusher": pill_crusher,
    "big-print-address-book": big_print_address_book,
    "key-turner-grip": key_turner_grip,
    "medication-reminder-clock": medication_reminder_clock,
    "big-display-scale": big_display_scale,
    "angled-cup": angled_cup,
    "insulated-bowl": insulated_bowl,
    "forehead-thermometer": forehead_thermometer,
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
