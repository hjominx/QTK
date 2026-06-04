import { addBg, addFooter, C, label, panel, pill } from "./theme.mjs";

export async function slide09(presentation, ctx) {
  const slide = presentation.slides.add();
  addBg(slide, ctx, "Bell-CHSH 판정: S값 하나로 정품 모델과 위조 모델을 가른다");
  panel(slide, ctx, 86, 170, 510, 340, C.panel);
  label(slide, ctx, "CHSH 계산식", 126, 204, 180, 28, { size: 20, bold: true, color: C.blue });
  label(slide, ctx, "S = E(0,0) + E(0,1) + E(1,0) - E(1,1)", 126, 262, 408, 40, { size: 21, bold: true, color: C.ink, mono: true });
  label(slide, ctx, "고전적 한계", 126, 354, 160, 28, { size: 18, bold: true, color: C.red });
  label(slide, ctx, "|S| ≤ 2", 332, 350, 128, 34, { size: 27, bold: true, color: C.red, mono: true });
  label(slide, ctx, "양자 이론 상한", 126, 424, 160, 28, { size: 18, bold: true, color: C.green });
  label(slide, ctx, "2√2 ≈ 2.828", 332, 420, 180, 34, { size: 26, bold: true, color: C.green, mono: true });
  panel(slide, ctx, 690, 170, 420, 340, C.softAmber);
  label(slide, ctx, "정품 모델 E값", 730, 204, 200, 28, { size: 20, bold: true, color: C.amber });
  const vals = [
    ["E00", "0.6713"],
    ["E01", "0.6701"],
    ["E10", "0.6758"],
    ["E11", "-0.6763"],
  ];
  for (let i = 0; i < vals.length; i++) {
    label(slide, ctx, vals[i][0], 760, 270 + i * 42, 70, 24, { size: 18, color: C.slate, mono: true });
    label(slide, ctx, vals[i][1], 850, 270 + i * 42, 110, 24, { size: 19, bold: true, color: C.ink, mono: true });
  }
  label(slide, ctx, "S = 2.693", 760, 454, 190, 32, { size: 27, bold: true, color: C.green, mono: true });
  panel(slide, ctx, 158, 578, 964, 48, C.softBlue);
  label(slide, ctx, "판정 기준: S>2이면 정품 모델 통과, S≤2이면 고전적 위조 모델로 거부", 190, 590, 900, 22, { size: 18, bold: true, color: C.ink, align: "center" });
  addFooter(slide, ctx, 9);
  return slide;
}
