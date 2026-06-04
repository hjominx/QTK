import { addBg, addFooter, C, label, panel, pill } from "./theme.mjs";

export async function slide06(presentation, ctx) {
  const slide = presentation.slides.add();
  addBg(slide, ctx, "Bell-CHSH 판정은 정품과 위조품의 통계적 경계를 만든다");
  panel(slide, ctx, 90, 168, 500, 330, C.panel);
  label(slide, ctx, "CHSH statistic", 126, 198, 220, 26, { size: 19, bold: true, color: C.blue });
  label(slide, ctx, "S = E(0,0) + E(0,1) + E(1,0) - E(1,1)", 126, 254, 420, 36, { size: 23, bold: true, color: C.ink, mono: true });
  label(slide, ctx, "고전적 장치의 한계", 126, 342, 200, 28, { size: 18, bold: true, color: C.red });
  label(slide, ctx, "|S| ≤ 2", 362, 338, 130, 36, { size: 29, bold: true, color: C.red, mono: true });
  label(slide, ctx, "이상적 양자 상관의 상한", 126, 414, 230, 28, { size: 18, bold: true, color: C.green });
  label(slide, ctx, "2√2 ≈ 2.828", 362, 410, 170, 36, { size: 28, bold: true, color: C.green, mono: true });
  panel(slide, ctx, 690, 168, 410, 330, C.softBlue);
  pill(slide, ctx, "QTK DEMO RULE", 782, 204, 226, C.panel, C.blue);
  label(slide, ctx, "정품 모델", 758, 278, 120, 28, { size: 20, bold: true, color: C.green });
  label(slide, ctx, "S ≈ 2.7  →  PASS", 906, 274, 170, 34, { size: 23, bold: true, color: C.green, mono: true });
  label(slide, ctx, "위조 모델", 758, 356, 120, 28, { size: 20, bold: true, color: C.red });
  label(slide, ctx, "S ≤ 2    →  REJECT", 906, 352, 178, 34, { size: 23, bold: true, color: C.red, mono: true });
  panel(slide, ctx, 156, 558, 968, 64, C.softAmber, "#F3D18A");
  label(slide, ctx, "중요: 내일 시연은 Bell-CHSH 원리 기반 PoC이다. 실제 상용 device-independent 토큰 제작 주장은 하지 않는다.", 184, 576, 912, 28, {
    size: 18,
    color: C.ink,
    align: "center",
  });
  addFooter(slide, ctx, 6);
  return slide;
}
