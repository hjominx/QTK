import { addBg, addFooter, arrow, C, label, panel, pill } from "./theme.mjs";

export async function slide03(presentation, ctx) {
  const slide = presentation.slides.add();
  addBg(slide, ctx, "QTK 시스템 아키텍처: QRNG challenge에서 S값 판정까지");
  const boxes = [
    [64, 214, 210, 170, "IDQ250-6M EVK", "QRNG bits\nbinary file / stream", C.softBlue],
    [354, 214, 210, 170, "Setting Mapper", "bits → x,y\nmeasurement settings", "#EEF6FF"],
    [644, 214, 210, 170, "Q-Token", "response a,b\nper round", C.softGreen],
    [934, 214, 250, 170, "Verifier", "E(x,y) → CHSH S\nPASS / REJECT", C.softAmber],
  ];
  for (const [x, y, w, h, title, body, fill] of boxes) {
    panel(slide, ctx, x, y, w, h, fill);
    label(slide, ctx, title, x + 18, y + 22, w - 36, 32, { size: 20, bold: true, color: C.ink, align: "center" });
    label(slide, ctx, body, x + 20, y + 76, w - 40, 62, { size: 17, color: C.slate, align: "center" });
  }
  arrow(slide, ctx, 282, 290, 62);
  arrow(slide, ctx, 572, 290, 62);
  arrow(slide, ctx, 862, 290, 62);
  panel(slide, ctx, 110, 464, 1060, 104, C.panel);
  label(slide, ctx, "시연에서 실제 검증하는 것", 144, 488, 230, 26, { size: 18, bold: true, color: C.green });
  label(slide, ctx, "EVK 파일의 난수 품질과, 그 비트열을 challenge로 사용하는 Bell-CHSH 인증 흐름. 실제 상용 얽힘 토큰 구현은 후속 단계로 명확히 분리한다.", 144, 520, 930, 36, {
    size: 18,
    color: C.slate,
  });
  addFooter(slide, ctx, 3);
  return slide;
}
