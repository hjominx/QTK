import { addBg, addFooter, C, label, metric, panel } from "./theme.mjs";

export async function slide05(presentation, ctx) {
  const slide = presentation.slides.add();
  addBg(slide, ctx, "QRNG 데이터는 인증에 쓰기 전에 품질을 기록한다");
  await ctx.addImage(slide, { path: "results/qrng_teamC/byte_histogram.png", x: 66, y: 160, w: 560, h: 336, fit: "contain", alt: "QRNG byte histogram" });
  await ctx.addImage(slide, { path: "results/qrng_teamC/bit_plot_256.png", x: 654, y: 160, w: 560, h: 246, fit: "contain", alt: "QRNG bit plot" });
  metric(slide, ctx, "1,048,576", "bytes in sample QRNG file", 670, 440, 180, C.blue);
  metric(slide, ctx, "7.9994", "bits/byte Shannon entropy", 868, 440, 180, C.green);
  metric(slide, ctx, "22", "longest equal-bit run", 1066, 440, 140, C.amber);
  panel(slide, ctx, 90, 558, 1100, 64, C.panel);
  label(slide, ctx, "해석 원칙: 이 검사는 '완전한 암호학적 안전성 증명'이 아니라, 내일 수집한 QRNG 파일이 challenge 입력으로 쓸 수 있는지 확인하는 실험 기록이다.", 118, 576, 1040, 28, {
    size: 17,
    color: C.slate,
    align: "center",
  });
  addFooter(slide, ctx, 5);
  return slide;
}
