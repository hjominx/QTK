import { addBg, addFooter, C, label, panel, pill } from "./theme.mjs";

export async function slide08(presentation, ctx) {
  const slide = presentation.slides.add();
  addBg(slide, ctx, "상품성은 '물리 검증 보안'이라는 차별화에서 나온다");
  const cols = [
    [74, "금융/자산", "고액 송금, 디지털 자산 출금, 기관 지갑 승인", C.softBlue],
    [366, "기업 보안", "관리자 권한 접근, 내부망 접속, 공급망 장치 등록", C.softGreen],
    [658, "국방/인프라", "장비 정품성 확인, 현장 인증, 변조 탐지 워크플로", C.softAmber],
    [950, "한계/로드맵", "실제 얽힘 장치, loophole 분석, 오차율 정책 필요", C.softRed],
  ];
  for (const [x, title, body, fill] of cols) {
    panel(slide, ctx, x, 190, 236, 250, fill);
    label(slide, ctx, title, x + 22, 220, 192, 30, { size: 21, bold: true, color: C.ink, align: "center" });
    label(slide, ctx, body, x + 24, 286, 188, 96, { size: 17, color: C.slate, align: "center" });
  }
  panel(slide, ctx, 132, 508, 1016, 86, C.panel);
  label(slide, ctx, "Next build with Claude Code", 166, 528, 280, 28, { size: 19, bold: true, color: C.blue });
  label(slide, ctx, "1) 웹 시연 UI  2) QRNG report 자동 생성  3) CHSH round CSV export  4) 주장/한계 검증 체크리스트", 166, 562, 920, 24, {
    size: 18,
    color: C.slate,
  });
  addFooter(slide, ctx, 8);
  return slide;
}
