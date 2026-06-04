import { addBg, addFooter, arrow, C, label, panel, pill } from "./theme.mjs";

export async function slide11(presentation, ctx) {
  const slide = presentation.slides.add();
  addBg(slide, ctx, "제품화 관점: QTK는 고액 거래용 추가 인증 계층으로 설계할 수 있다");
  const boxes = [
    [72, 210, 220, 170, "사용자", "고액 송금\n자산 출금 요청", C.panel],
    [356, 210, 220, 170, "Q-Token", "QRNG challenge에\n응답 a,b 반환", C.softGreen],
    [640, 210, 220, 170, "검증 서버", "CHSH S 계산\n정책 기준 적용", C.softAmber],
    [924, 210, 220, 170, "금융 시스템", "승인 / 보류\n감사 로그 저장", C.softBlue],
  ];
  for (const [x, y, w, h, title, body, fill] of boxes) {
    panel(slide, ctx, x, y, w, h, fill);
    label(slide, ctx, title, x + 20, y + 24, w - 40, 28, { size: 20, bold: true, color: C.ink, align: "center" });
    label(slide, ctx, body, x + 22, y + 82, w - 44, 58, { size: 17, color: C.slate, align: "center" });
  }
  arrow(slide, ctx, 304, 290, 38);
  arrow(slide, ctx, 588, 290, 38);
  arrow(slide, ctx, 872, 290, 38);
  const useCases = [
    ["금융", "고액 이체 승인"],
    ["디지털 자산", "기관 지갑 출금"],
    ["기업 보안", "관리자 권한 접근"],
    ["국방/인프라", "장비 정품성 확인"],
  ];
  for (let i = 0; i < useCases.length; i++) {
    const x = 150 + i * 250;
    panel(slide, ctx, x, 482, 190, 72, i % 2 ? C.softGreen : C.softBlue);
    label(slide, ctx, useCases[i][0], x + 20, 500, 150, 18, { size: 16, bold: true, color: C.ink, align: "center" });
    label(slide, ctx, useCases[i][1], x + 20, 528, 150, 18, { size: 15, color: C.slate, align: "center" });
  }
  addFooter(slide, ctx, 11);
  return slide;
}
