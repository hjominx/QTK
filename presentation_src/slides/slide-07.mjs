import { addBg, addFooter, C, label, panel } from "./theme.mjs";

export async function slide07(presentation, ctx) {
  const slide = presentation.slides.add();
  addBg(slide, ctx, "C 조건: 짧은 구간은 더 흔들리지만 전체 파일은 안정적이다");
  await ctx.addImage(slide, {
    path: "results/evk_experiment/c_chunk_series.png",
    x: 56,
    y: 152,
    w: 642,
    h: 372,
    fit: "contain",
    alt: "C chunk p1 time series",
  });
  await ctx.addImage(slide, {
    path: "results/evk_experiment/c_chunk_histogram.png",
    x: 646,
    y: 152,
    w: 588,
    h: 372,
    fit: "contain",
    alt: "C chunk p1 histogram",
  });
  panel(slide, ctx, 144, 590, 992, 52, C.panel);
  label(slide, ctx, "1KiB 청크 1024개의 p(1)은 평균 0.500170, 표준편차 0.005481이다. 표본이 작아질수록 자연스러운 통계 변동이 커진다는 점을 실험적으로 확인했다.", 172, 600, 936, 36, {
    size: 16,
    color: C.ink,
    align: "center",
  });
  addFooter(slide, ctx, 7);
  return slide;
}
