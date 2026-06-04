import { addBg, addFooter, arrow, C, label, panel, pill } from "./theme.mjs";

export async function slide04(presentation, ctx) {
  const slide = presentation.slides.add();
  addBg(slide, ctx, "인증 시퀀스: 매 라운드가 QRNG로 새로 선택된다");
  const y = 194;
  const lanes = [
    ["Server / Verifier", 74, C.softAmber],
    ["QRNG Setting", 346, C.softBlue],
    ["Q-Token", 618, C.softGreen],
    ["Decision", 890, C.softRed],
  ];
  for (const [name, x, fill] of lanes) {
    panel(slide, ctx, x, y, 220, 340, fill);
    label(slide, ctx, name, x + 18, y + 18, 184, 26, { size: 18, bold: true, color: C.ink, align: "center" });
  }
  label(slide, ctx, "1\n거래 승인 요청", 104, 280, 160, 56, { size: 18, color: C.slate, align: "center" });
  label(slide, ctx, "2\nQRNG bits → x,y", 376, 280, 160, 56, { size: 18, color: C.slate, align: "center" });
  label(slide, ctx, "3\nresponse a,b", 648, 280, 160, 56, { size: 18, color: C.slate, align: "center" });
  label(slide, ctx, "4\nS 계산 후 판정", 920, 280, 160, 56, { size: 18, color: C.slate, align: "center" });
  arrow(slide, ctx, 296, 302, 48);
  arrow(slide, ctx, 568, 302, 48);
  arrow(slide, ctx, 840, 302, 48, C.red);
  panel(slide, ctx, 208, 574, 864, 64, C.panel);
  label(slide, ctx, "Decision rule: S > 2 → AUTH PASS  |  S ≤ 2 → AUTH REJECT", 238, 592, 804, 28, {
    size: 23,
    bold: true,
    color: C.ink,
    align: "center",
  });
  addFooter(slide, ctx, 4);
  return slide;
}
