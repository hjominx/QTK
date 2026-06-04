import { addBg, addFooter, arrow, C, label, panel, pill } from "./theme.mjs";

export async function slide04(presentation, ctx) {
  const slide = presentation.slides.add();
  addBg(slide, ctx, "실험 데이터 흐름: 원시 bin 파일을 인증 판단까지 연결했다");
  const boxes = [
    [72, 204, 210, 170, "IDQ250-6M EVK", "QRNG hardware\nbinary output", C.softBlue],
    [358, 204, 220, 170, "A/B/C bin files", "1MiB baseline\n100KiB repeats\n1KiB chunks", C.panel],
    [654, 204, 220, 170, "QRNG analysis", "p(1), entropy\nhistogram, run", C.softGreen],
    [950, 204, 230, 170, "Q-Token demo", "x,y challenge\nCHSH S decision", C.softAmber],
  ];
  for (const [x, y, w, h, title, body, fill] of boxes) {
    panel(slide, ctx, x, y, w, h, fill);
    label(slide, ctx, title, x + 18, y + 22, w - 36, 28, { size: 19, bold: true, color: C.ink, align: "center" });
    label(slide, ctx, body, x + 20, y + 78, w - 40, 60, { size: 16, color: C.slate, align: "center" });
  }
  arrow(slide, ctx, 296, 284, 50);
  arrow(slide, ctx, 590, 284, 50);
  arrow(slide, ctx, 886, 284, 50);
  panel(slide, ctx, 110, 462, 1060, 108, C.panel);
  label(slide, ctx, "사용한 실제 파일", 150, 486, 180, 26, { size: 18, bold: true, color: C.blue });
  label(slide, ctx, "evk_A_1MB.bin · evk_B_01.bin~evk_B_10.bin · evk_C_1MB.bin", 350, 486, 680, 26, { size: 18, color: C.ink, mono: true });
  label(slide, ctx, "evk_C_1MB.bin의 앞 20,000비트를 10,000라운드의 Bell-CHSH 설정 x,y로 변환해 시연에 사용했다.", 150, 528, 950, 24, {
    size: 18,
    color: C.slate,
  });
  addFooter(slide, ctx, 4);
  return slide;
}
