import { addBg, addFooter, C, FONT, label, metric, panel, pill } from "./theme.mjs";

export async function slide01(presentation, ctx) {
  const slide = presentation.slides.add();
  ctx.addShape(slide, { x: 0, y: 0, w: 1280, h: 720, fill: "#071A2E" });
  ctx.addShape(slide, { x: 0, y: 0, w: 1280, h: 720, fill: "#071A2E" });
  label(slide, ctx, "QTK", 58, 46, 190, 58, { size: 31, bold: true, color: "#FFFFFF" });
  label(slide, ctx, "QRNG + Bell-CHSH 기반 복제 탐지형 보안토큰", 58, 178, 860, 110, {
    size: 39,
    bold: true,
    color: "#FFFFFF",
  });
  label(slide, ctx, "비밀키를 숨기는 인증을 넘어, QRNG challenge와 CHSH S값으로 정품성과 위조 가능성을 시각적으로 검증하는 제품형 PoC", 62, 306, 800, 80, {
    size: 20,
    color: "#BFD7EA",
  });
  label(slide, ctx, "조원: 202139813 전성은 · 202334565 황정민", 62, 402, 540, 24, {
    size: 14,
    color: "#93AFC5",
  });
  panel(slide, ctx, 880, 166, 300, 336, "#0F2D4A", "#244B6D");
  pill(slide, ctx, "DEMO OUTPUT", 920, 204, 220, "#163B61", "#D7ECFF");
  label(slide, ctx, "Genuine\nQ-Token", 930, 262, 190, 72, { size: 25, bold: true, color: "#FFFFFF", align: "center" });
  label(slide, ctx, "S ≈ 2.7", 930, 356, 190, 52, { size: 35, bold: true, color: "#63D391", align: "center" });
  label(slide, ctx, "AUTH PASS", 930, 422, 190, 34, { size: 21, bold: true, color: "#63D391", align: "center" });
  metric(slide, ctx, "IDQ250-6M", "EVK QRNG hardware source", 58, 528, 260, C.cyan);
  metric(slide, ctx, "CHSH S", "single decision statistic", 344, 528, 236, C.blue);
  metric(slide, ctx, "PoC", "honest scope: demo, not final product", 606, 528, 310, C.amber);
  label(slide, ctx, "01", 1172, 668, 50, 28, { size: 14, bold: true, color: "#BFD7EA", align: "right" });
  return slide;
}
