import { addBg, addFooter, C, label, metric, panel } from "./theme.mjs";

export async function slide05(presentation, ctx) {
  const slide = presentation.slides.add();
  addBg(slide, ctx, "QRNG 전체 통계: A와 C 모두 1MiB 기준에서 균형적인 출력");
  await ctx.addImage(slide, {
    path: "results/evk_experiment/experiment_dashboard.png",
    x: 72,
    y: 142,
    w: 1136,
    h: 430,
    fit: "contain",
    alt: "EVK QRNG experiment summary",
  });
  panel(slide, ctx, 118, 604, 1044, 46, C.panel);
  label(slide, ctx, "A: p(1)=0.499873, entropy=7.999837 bits/byte  |  C: p(1)=0.500170, entropy=7.999822 bits/byte", 144, 616, 992, 20, {
    size: 17,
    color: C.ink,
    align: "center",
  });
  addFooter(slide, ctx, 5);
  return slide;
}
