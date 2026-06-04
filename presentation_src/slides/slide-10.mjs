import { addBg, addFooter, C, label, panel, pill } from "./theme.mjs";

export async function slide10(presentation, ctx) {
  const slide = presentation.slides.add();
  addBg(slide, ctx, "Q-Token 시연 결과: 같은 검증기에서 정품은 통과, 위조는 거부");
  panel(slide, ctx, 118, 170, 438, 350, C.softGreen, "#BBDCC9");
  label(slide, ctx, "Genuine Q-Token", 160, 214, 300, 34, { size: 25, bold: true, color: C.green });
  label(slide, ctx, "S = 2.693", 160, 298, 300, 46, { size: 34, bold: true, color: C.ink, mono: true });
  label(slide, ctx, "AUTH PASS", 160, 386, 250, 36, { size: 28, bold: true, color: C.green });
  label(slide, ctx, "정품 모델은 고전 한계 S=2를 넘는 상관값을 보인다.", 160, 456, 320, 32, { size: 17, color: C.slate });
  panel(slide, ctx, 724, 170, 438, 350, C.softRed, "#E9B9B9");
  label(slide, ctx, "Fake Token", 766, 214, 300, 34, { size: 25, bold: true, color: C.red });
  label(slide, ctx, "S = 1.932", 766, 298, 300, 46, { size: 34, bold: true, color: C.ink, mono: true });
  label(slide, ctx, "AUTH REJECT", 766, 386, 270, 36, { size: 28, bold: true, color: C.red });
  label(slide, ctx, "고전적 위조 모델은 S≤2 영역에 머물러 거부된다.", 766, 456, 320, 32, { size: 17, color: C.slate });
  panel(slide, ctx, 166, 586, 948, 46, C.panel);
  label(slide, ctx, "입력: evk_C_1MB.bin에서 생성한 x,y challenge 10,000라운드", 194, 598, 892, 20, { size: 17, color: C.ink, align: "center" });
  addFooter(slide, ctx, 10);
  return slide;
}
