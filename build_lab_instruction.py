from pathlib import Path

from docx import Document
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


ROOT = Path(__file__).parent
OUT = ROOT / "docs" / "QToken_IDQ250_QRNG_내일실험_지시서.docx"
IMG_HIST = ROOT / "results" / "qrng_teamC" / "byte_histogram.png"
IMG_BITS = ROOT / "results" / "qrng_teamC" / "bit_plot_256.png"
IMG_DEMO = ROOT / "results" / "qtoken_demo" / "qtoken_demo_result.png"


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), fill)


def set_cell_width(cell, width_dxa):
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_w = tc_pr.find(qn("w:tcW"))
    if tc_w is None:
        tc_w = OxmlElement("w:tcW")
        tc_pr.append(tc_w)
    tc_w.set(qn("w:w"), str(width_dxa))
    tc_w.set(qn("w:type"), "dxa")


def set_table_width(table, width_dxa=9360):
    tbl_pr = table._tbl.tblPr
    tbl_w = tbl_pr.find(qn("w:tblW"))
    if tbl_w is None:
        tbl_w = OxmlElement("w:tblW")
        tbl_pr.append(tbl_w)
    tbl_w.set(qn("w:w"), str(width_dxa))
    tbl_w.set(qn("w:type"), "dxa")
    tbl_layout = tbl_pr.find(qn("w:tblLayout"))
    if tbl_layout is None:
        tbl_layout = OxmlElement("w:tblLayout")
        tbl_pr.append(tbl_layout)
    tbl_layout.set(qn("w:type"), "fixed")


def style_cell(cell, bold=False, fill=None, align=None, size=9.3):
    if fill:
        set_cell_shading(cell, fill)
    cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    for p in cell.paragraphs:
        p.paragraph_format.space_after = Pt(0)
        if align:
            p.alignment = align
        for r in p.runs:
            r.font.name = "Malgun Gothic"
            r._element.rPr.rFonts.set(qn("w:eastAsia"), "Malgun Gothic")
            r.font.size = Pt(size)
            r.font.bold = bold


def run_font(run, size=10.5, bold=False, color="000000", name="Malgun Gothic"):
    run.font.name = name
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Malgun Gothic")
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = RGBColor.from_string(color)


def para(doc, text="", style=None, size=10.5, bold=False):
    p = doc.add_paragraph(style=style)
    if text:
        r = p.add_run(text)
        run_font(r, size=size, bold=bold)
    return p


def heading(doc, text, level=1):
    p = doc.add_heading(text, level=level)
    for r in p.runs:
        run_font(r, size={1: 16, 2: 13, 3: 12}.get(level, 11), bold=True, color="2E74B5" if level == 1 else "1F4D78")
    return p


def bullet(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(text)
    run_font(r, size=10.2)
    return p


def number(doc, text):
    p = doc.add_paragraph(style="List Number")
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(text)
    run_font(r, size=10.2)
    return p


def code_block(doc, code):
    t = doc.add_table(rows=1, cols=1)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_width(t)
    cell = t.cell(0, 0)
    set_cell_shading(cell, "F2F4F7")
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    for i, line in enumerate(code.strip("\n").split("\n")):
        if i:
            p.add_run("\n")
        r = p.add_run(line)
        run_font(r, size=8.2, name="Menlo", color="1F2933")
    return t


def image(doc, path, caption, width=6.2):
    if not path.exists():
        return
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(str(path), width=Inches(width))
    c = doc.add_paragraph()
    c.alignment = WD_ALIGN_PARAGRAPH.CENTER
    c.paragraph_format.space_after = Pt(7)
    r = c.add_run(caption)
    run_font(r, size=8.8, color="555555")


def table(doc, headers, rows, widths=None):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_width(t)
    for i, h in enumerate(headers):
        t.cell(0, i).text = h
        style_cell(t.cell(0, i), bold=True, fill="F2F4F7", align=WD_ALIGN_PARAGRAPH.CENTER)
    for row in rows:
        cells = t.add_row().cells
        for i, value in enumerate(row):
            cells[i].text = str(value)
            style_cell(cells[i], align=WD_ALIGN_PARAGRAPH.CENTER if len(str(value)) < 18 else WD_ALIGN_PARAGRAPH.LEFT)
    if widths:
        for row in t.rows:
            for i, w in enumerate(widths):
                set_cell_width(row.cells[i], w)
    return t


doc = Document()
section = doc.sections[0]
for side in ["top_margin", "bottom_margin", "left_margin", "right_margin"]:
    setattr(section, side, Inches(1))
section.header_distance = Inches(0.492)
section.footer_distance = Inches(0.492)

styles = doc.styles
normal = styles["Normal"]
normal.font.name = "Malgun Gothic"
normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Malgun Gothic")
normal.font.size = Pt(10.5)
normal.paragraph_format.line_spacing = 1.12
normal.paragraph_format.space_after = Pt(6)

for name, size, color in [
    ("Title", 21, "0B2545"),
    ("Subtitle", 11, "555555"),
    ("Heading 1", 16, "2E74B5"),
    ("Heading 2", 13, "1F4D78"),
    ("Heading 3", 12, "1F4D78"),
]:
    st = styles[name]
    st.font.name = "Malgun Gothic"
    st._element.rPr.rFonts.set(qn("w:eastAsia"), "Malgun Gothic")
    st.font.size = Pt(size)
    st.font.color.rgb = RGBColor.from_string(color)
    st.paragraph_format.space_before = Pt(10)
    st.paragraph_format.space_after = Pt(5)

title = doc.add_paragraph(style="Title")
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = title.add_run("Q-Token 내일 실험 지시서")
run_font(r, size=21, bold=True, color="0B2545")
subtitle = doc.add_paragraph(style="Subtitle")
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = subtitle.add_run("IDQ250-6M EVK QRNG 수집, 난수 검증, Bell-CHSH 보안토큰 시연")
run_font(r, size=11, color="555555")
meta = doc.add_paragraph()
meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = meta.add_run("목표: 실제 QRNG 하드웨어 데이터를 제품형 보안 인증 데모로 연결하기")
run_font(r, size=10, color="555555")

heading(doc, "0. 이 문서의 사용 원칙", 1)
para(doc, "이 지시서는 내일 실험실에서 조원이 같은 절차로 데이터를 수집하고, 같은 코드로 검증하며, 발표용 시연 화면까지 확보하기 위한 운영 문서이다. 장비명은 제공된 수업 자료 파일명 기준으로 IDQ250-6M Evaluation Kit로 표기한다.")
bullet(doc, "검증 가능한 사실과 제품 개념을 구분한다. 실제로 검증하는 것은 QRNG 출력 품질과 CHSH 판정 알고리즘의 데모 흐름이다.")
bullet(doc, "Q-Token은 개념 증명(PoC)이다. 내일 실험에서 실제 얽힘 광원이나 상용 device-independent 인증 장치를 구현했다고 주장하지 않는다.")
bullet(doc, "EVK QRNG는 Bell 실험의 큐비트가 아니라, 측정 설정 x,y를 예측 불가능하게 고르는 외부 난수원 역할을 한다.")
bullet(doc, "모든 결과에는 파일명, 파일 크기, 사용 비트 구간, 실행 시각을 기록한다.")

heading(doc, "1. 실험 목표", 1)
table(
    doc,
    ["목표", "구체적 산출물", "발표 메시지"],
    [
        ["QRNG 하드웨어 수집", "1MiB 기준 파일, 100KiB 반복 파일, 로그/캡처", "보안토큰 challenge가 실제 하드웨어 난수에서 생성됨"],
        ["난수 품질 검증", "bit mean, entropy, histogram, longest run", "난수가 완벽하다는 주장보다 측정·검증 절차가 핵심"],
        ["Bell-CHSH 인증 데모", "정품 S>2 PASS, 위조 S<=2 REJECT 화면", "복제하면 물리 원리 기반 검증에서 들통남"],
        ["상품성 제시", "금융 인증 흐름, 보안 차별점, 한계", "키 은닉 보안에서 물리 검증 보안으로 확장"],
    ],
    [2300, 3500, 3560],
)

heading(doc, "2. 준비물과 역할 분담", 1)
table(
    doc,
    ["구분", "필수 항목", "담당"],
    [
        ["하드웨어", "IDQ250-6M Evaluation Kit, 전원, LAN/USB 연결, Host PC", "장비 담당"],
        ["EVK 환경", "Linux/ODROID 또는 수업용 EVK PC, qrng_app, /dev/qrng-char 또는 /dev/hwrng 확인", "수집 담당"],
        ["분석 환경", "Google Colab 또는 로컬 Python, 본 폴더의 scripts", "분석 담당"],
        ["시연 환경", "발표 노트북, 결과 PNG, Q-Token demo 화면", "발표 담당"],
        ["기록", "사진, 캡처, 파일명, 크기, 이상 상황", "기록 담당"],
    ],
    [1800, 5560, 2000],
)

heading(doc, "3. 실험 전 안전·정확성 체크리스트", 1)
bullet(doc, "EVK 장치가 연결되었는지 확인하고, 장치 파일 존재 여부를 먼저 확인한다.")
bullet(doc, "1MB라고 말할 때는 반드시 1MiB = 1,048,576 bytes로 통일한다. 1,000,000 bytes가 나오면 재수집한다.")
bullet(doc, "기존 파일과 새 파일이 섞이지 않도록 날짜/조명/조건을 파일명에 포함한다.")
bullet(doc, "QRNG 분석 결과가 기대와 다르더라도 임의로 삭제하지 말고, 수집 조건과 파일 크기부터 확인한다.")

heading(doc, "4. EVK QRNG 수집 절차", 1)
heading(doc, "4.1 장치 확인", 2)
code_block(
    doc,
    """
pwd
ls -l
ls -l /dev/qrng-char /dev/hwrng
./qrng_app
""",
)
para(doc, "캡처 지시: 위 명령을 실행하여 현재 경로, 실행 파일, 장치 파일, qrng_app 초기 화면이 보이도록 촬영한다.")

heading(doc, "4.2 수집 파일명 규칙", 2)
table(
    doc,
    ["조건", "크기", "파일명", "목적"],
    [
        ["A", "1,048,576 bytes", "qtoken_A_1MiB.bin", "대표 QRNG 파일"],
        ["B", "102,400 bytes × 10", "qtoken_B_01.bin ~ qtoken_B_10.bin", "반복 수집 안정성"],
        ["C", "1,048,576 bytes", "qtoken_C_1MiB.bin", "1KiB 청크 변동 분석"],
        ["DEMO", "1,048,576 bytes", "qtoken_demo_1MiB.bin", "Q-Token 시연 입력"],
    ],
    [900, 1900, 3000, 3560],
)

heading(doc, "4.3 수집 명령 예시", 2)
para(doc, "qrng_app이 대화형이면 프로그램을 실행한 뒤 칩 선택에서 IDQ250 계열을 선택하고, 파일 크기에 1048576 또는 102400을 정확히 입력한다. qrng_app이 인자형 실행을 지원하는 환경에서는 아래 예시처럼 진행할 수 있다.")
code_block(
    doc,
    """
# A: 기준 파일
./qrng_app 1048576 qtoken_A_1MiB.bin

# B: 반복 수집 파일 10개
for i in $(seq -w 1 10); do
    ./qrng_app 102400 qtoken_B_${i}.bin
    sleep 1
done

# C: 청크 분석용 파일
./qrng_app 1048576 qtoken_C_1MiB.bin

# DEMO: 발표 시연용 파일
./qrng_app 1048576 qtoken_demo_1MiB.bin
""",
)
para(doc, "대화형 프로그램에서 파일명이 자동으로 test.bin 등으로 저장되면, 파일 크기 확인 후 mv 명령으로 이름을 바꾼다.")
code_block(
    doc,
    """
wc -c test.bin
mv test.bin qtoken_demo_1MiB.bin
wc -c qtoken_demo_1MiB.bin
hexdump -C qtoken_demo_1MiB.bin | head -30
""",
)

heading(doc, "5. QRNG 품질 검증 절차", 1)
para(doc, "분석의 목적은 난수를 '완벽하다'고 선언하는 것이 아니라, 인증 시스템 입력으로 사용할 파일의 상태를 기록하고 이상 징후를 판단하는 것이다. 교육용 기준과 엄격한 통계 검정은 구분한다.")
table(
    doc,
    ["검사 항목", "교육용 해석 기준", "주의점"],
    [
        ["파일 크기", "조건별 목표 byte와 일치", "가장 먼저 확인. 틀리면 분석하지 말고 재수집"],
        ["bit mean", "대략 0.49~0.51", "표본이 매우 크면 작은 편차도 통계적으로 유의할 수 있음"],
        ["entropy", "8 bits/byte에 가까움", "압축 불가능성·보안성 전체를 증명하는 값은 아님"],
        ["histogram", "0~255가 심하게 몰리지 않음", "시각 자료로 좋지만 단독 판정 금지"],
        ["longest run", "비정상적으로 긴 run이 없는지 확인", "파일 크기에 따라 자연스러운 run 길이가 달라짐"],
    ],
    [1700, 3300, 4360],
)
code_block(
    doc,
    """
# 로컬 실행 예시
python scripts/analyze_qrng.py qtoken_demo_1MiB.bin --out results/qrng_demo

# 결과 파일
results/qrng_demo/summary.json
results/qrng_demo/byte_histogram.png
results/qrng_demo/bit_plot_256.png
""",
)
image(doc, IMG_HIST, "예시 그림: 기존 QRNG 파일의 byte histogram. 내일은 새 수집 파일로 다시 생성한다.")
image(doc, IMG_BITS, "예시 그림: 최초 256 QRNG 비트. Bell-CHSH 측정 설정 x,y 선택에 사용할 비트열의 일부를 시각화한다.")

heading(doc, "6. Q-Token Bell-CHSH 인증 데모", 1)
para(doc, "내일 시연은 실제 얽힘 토큰 완제품이 아니라, QRNG로 측정 설정을 선택하고 정품/위조 응답 모델을 비교하는 제품형 개념 증명이다. 발표에서는 이 한계를 명확히 말해야 한다.")
table(
    doc,
    ["요소", "실험에서 실제 수행", "제품화 시 필요한 것"],
    [
        ["QRNG challenge", "EVK 파일에서 x,y 설정 생성", "토큰/서버 내장 QRNG 또는 검증된 난수 인터페이스"],
        ["정품 응답", "S≈2.7이 나오도록 설계한 양자형 교육 모델", "실제 얽힘 상태 생성·측정 장치"],
        ["위조 응답", "S<=2 고전 모델", "공격자 모델별 보안 분석"],
        ["서버 판정", "S>2이면 PASS, S<=2이면 REJECT", "오차율, 검출 효율, 반복 라운드 수 최적화"],
    ],
    [1600, 3900, 3860],
)
code_block(
    doc,
    """
python scripts/qtoken_chsh_demo.py --qrng qtoken_demo_1MiB.bin --rounds 10000 --out results/qtoken_demo

# 발표 화면으로 사용할 파일
results/qtoken_demo/qtoken_demo_result.png
results/qtoken_demo/qtoken_chsh_result.json
""",
)
image(doc, IMG_DEMO, "예시 시연 화면: 정품 모델은 S>2로 통과, 위조 모델은 S<=2로 거부된다.")

heading(doc, "7. 현장 발표용 캡처·사진 지시", 1)
table(
    doc,
    ["번호", "캡처/사진", "화면에 반드시 보여야 하는 것", "발표 멘트"],
    [
        ["1", "장비 사진", "IDQ250-6M EVK, 연결 상태", "보안토큰 challenge를 실제 하드웨어 QRNG에서 얻는다"],
        ["2", "장치 확인 터미널", "/dev/qrng-char 또는 /dev/hwrng, qrng_app", "난수 파일이 소프트웨어 가상이 아니라 EVK에서 수집됨"],
        ["3", "파일 크기 확인", "wc -c 결과 1,048,576", "1MiB 기준 파일을 정확히 확보"],
        ["4", "hexdump 화면", "무작위 byte 출력 일부", "raw binary 난수의 실제 형태"],
        ["5", "QRNG 그래프", "histogram, bit plot, summary", "난수 입력을 검증 후 인증에 사용"],
        ["6", "Q-Token 시연", "S=2.6~2.8 PASS, S<=2 REJECT", "정품/위조품 대비가 한 화면에서 보임"],
    ],
    [650, 1850, 3800, 3060],
)

heading(doc, "8. 발표 스크립트 핵심 문장", 1)
bullet(doc, "기존 인증은 비밀키가 안전하게 숨겨져 있다는 가정에 크게 의존한다.")
bullet(doc, "Q-Token은 키 자체보다 장치가 만들어내는 Bell-CHSH 상관값을 검증한다.")
bullet(doc, "정품 모델은 S>2를 보이며, 고전적 위조 모델은 S<=2 한계를 넘지 못한다.")
bullet(doc, "이때 측정 설정 x,y가 예측 가능하면 검증이 약해지므로, EVK QRNG가 핵심 역할을 한다.")
bullet(doc, "내일 실험의 정확한 범위는 QRNG 하드웨어 수집과 Bell-CHSH 인증 원리 시연이며, 상용화에는 실제 얽힘 장치와 loophole 분석이 추가로 필요하다.")

heading(doc, "9. 결과 기록표", 1)
table(
    doc,
    ["항목", "내일 기록값", "판정/메모"],
    [
        ["EVK 장비명", "IDQ250-6M Evaluation Kit", ""],
        ["A 파일 크기", "", ""],
        ["B 파일 10개 크기", "", ""],
        ["DEMO 파일 bit mean", "", ""],
        ["DEMO 파일 entropy", "", ""],
        ["DEMO 파일 longest run", "", ""],
        ["정품 Q-Token S", "", "S>2이면 PASS"],
        ["위조 Token S", "", "S<=2이면 REJECT"],
        ["이상 상황", "", ""],
    ],
    [2800, 3500, 3060],
)

heading(doc, "10. 환각 방지: 주장 가능/불가능 목록", 1)
table(
    doc,
    ["구분", "발표에서 말해도 되는 표현", "피해야 할 표현"],
    [
        ["QRNG", "EVK에서 수집한 난수 파일을 통계적으로 분석했다", "이 파일 하나로 암호학적 완전 안전성을 증명했다"],
        ["Bell-CHSH", "CHSH 판정 원리를 제품형 데모로 구현했다", "내일 실험에서 실제 얽힘 보안토큰을 제작했다"],
        ["Q-Token", "복제 탐지형 보안토큰의 PoC를 제안했다", "상용 금융 보안을 즉시 대체할 수 있다"],
        ["상품성", "고액 승인·디지털 자산 지갑·기업 보안 인증에 응용 가능성이 있다", "모든 공격을 물리 법칙으로 완전히 차단한다"],
    ],
    [1200, 4200, 3960],
)

heading(doc, "11. 최종 제출 산출물", 1)
number(doc, "내일 새로 수집한 QRNG 원본 bin 파일")
number(doc, "summary.json과 QRNG 그래프 2종")
number(doc, "Q-Token CHSH 시연 결과 JSON과 PNG")
number(doc, "장비·터미널·분석·시연 캡처")
number(doc, "발표용 슬라이드 또는 최종 보고서에 들어갈 해석 문장")

footer = section.footer.paragraphs[0]
footer.alignment = WD_ALIGN_PARAGRAPH.RIGHT
r = footer.add_run("Q-Token IDQ250 QRNG Lab Protocol")
run_font(r, size=8, color="555555")

OUT.parent.mkdir(parents=True, exist_ok=True)
doc.save(OUT)
print(OUT)
