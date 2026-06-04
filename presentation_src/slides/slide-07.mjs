import { addBg, addFooter, C, label, panel } from "./theme.mjs";

export async function slide07(presentation, ctx) {
  const slide = presentation.slides.add();
  addBg(slide, ctx, "시연 화면은 PASS와 REJECT를 한 장면에서 대비시킨다");
  await ctx.addImage(slide, { path: "results/qtoken_demo/qtoken_demo_result.png", x: 118, y: 154, w: 1044, h: 452, fit: "contain", alt: "Q-Token demo result" });
  panel(slide, ctx, 124, 618, 1030, 44, "#FFFFFFDD");
  label(slide, ctx, "발표 멘트: 같은 QRNG challenge를 사용해 정품 모델은 S>2로 통과하고, 고전적 위조 모델은 S≤2에서 거부된다.", 152, 629, 974, 22, {
    size: 17,
    color: C.ink,
    align: "center",
  });
  addFooter(slide, ctx, 7);
  return slide;
}
