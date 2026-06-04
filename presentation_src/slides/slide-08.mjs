import { addBg, addFooter, C, label, panel, pill } from "./theme.mjs";

export async function slide08(presentation, ctx) {
  const slide = presentation.slides.add();
  addBg(slide, ctx, "QRNG 비트는 Bell-CHSH의 측정 설정 x,y가 된다");
  panel(slide, ctx, 92, 176, 438, 330, C.panel);
  label(slide, ctx, "Setting mapping", 130, 210, 210, 28, { size: 20, bold: true, color: C.blue });
  label(slide, ctx, "QRNG bit pair", 134, 276, 170, 24, { size: 17, color: C.muted });
  label(slide, ctx, "(b0, b1)", 334, 270, 150, 34, { size: 26, bold: true, color: C.ink, mono: true });
  label(slide, ctx, "→", 260, 334, 40, 34, { size: 28, bold: true, color: C.blue, align: "center" });
  label(slide, ctx, "x = b0,  y = b1", 334, 330, 160, 34, { size: 23, bold: true, color: C.ink, mono: true });
  label(slide, ctx, "EVK는 큐비트가 아니라, 매 라운드의 측정 설정을 예측 불가능하게 고르는 외부 난수원 역할을 한다.", 130, 406, 340, 58, {
    size: 17,
    color: C.slate,
  });
  panel(slide, ctx, 650, 176, 438, 330, C.softBlue);
  label(slide, ctx, "evk_C 기반 10,000라운드 설정 분포", 690, 210, 330, 26, { size: 20, bold: true, color: C.blue });
  const rows = [
    ["(0,0)", "2464"],
    ["(0,1)", "2461"],
    ["(1,0)", "2511"],
    ["(1,1)", "2564"],
  ];
  for (let i = 0; i < rows.length; i++) {
    const y = 270 + i * 46;
    panel(slide, ctx, 728, y, 120, 34, "#FFFFFF");
    panel(slide, ctx, 868, y, 120, 34, "#FFFFFF");
    label(slide, ctx, rows[i][0], 740, y + 7, 96, 18, { size: 17, bold: true, color: C.ink, align: "center", mono: true });
    label(slide, ctx, rows[i][1], 880, y + 7, 96, 18, { size: 17, color: C.slate, align: "center", mono: true });
  }
  panel(slide, ctx, 184, 574, 912, 54, C.softGreen, "#BBDCC9");
  label(slide, ctx, "네 설정 조합이 거의 25%씩 나오므로, CHSH 시연에서 특정 설정으로 치우친 challenge가 아니라는 점을 보여준다.", 214, 590, 852, 22, {
    size: 17,
    bold: true,
    color: C.green,
    align: "center",
  });
  addFooter(slide, ctx, 8);
  return slide;
}
