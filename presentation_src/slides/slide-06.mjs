import { addBg, addFooter, C, label, panel } from "./theme.mjs";

export async function slide06(presentation, ctx) {
  const slide = presentation.slides.add();
  addBg(slide, ctx, "B 조건: 100KiB 파일 10개로 반복 수집 안정성을 확인했다");
  await ctx.addImage(slide, {
    path: "results/evk_experiment/b_repeatability.png",
    x: 72,
    y: 152,
    w: 1136,
    h: 414,
    fit: "contain",
    alt: "B repeatability chart",
  });
  panel(slide, ctx, 146, 606, 988, 46, C.softGreen, "#BBDCC9");
  label(slide, ctx, "10개 파일의 p(1) 범위는 0.499404~0.501292로, 반복 호출에서도 0.5 근처의 안정적인 변동을 보였다.", 176, 618, 928, 22, {
    size: 17,
    bold: true,
    color: C.green,
    align: "center",
  });
  addFooter(slide, ctx, 6);
  return slide;
}
