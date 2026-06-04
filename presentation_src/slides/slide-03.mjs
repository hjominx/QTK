import { addBg, addFooter, C, label, panel, pill } from "./theme.mjs";

export async function slide03(presentation, ctx) {
  const slide = presentation.slides.add();
  addBg(slide, ctx, "실험은 EVK 난수 수집 → 품질 검증 → Q-Token 판정 순서로 진행했다");
  const rows = [
    ["A", "1MiB × 1회", "evk_A_1MB.bin", "대표 QRNG 파일의 전체 통계 확인"],
    ["B", "100KiB × 10회", "evk_B_01~10.bin", "반복 수집 안정성 확인"],
    ["C", "1MiB × 1회", "evk_C_1MB.bin", "1KiB 청크 1024개로 구간 변동 분석"],
    ["DEMO", "C 파일 앞 20,000비트", "x,y 10,000라운드", "CHSH 인증 시연 challenge로 사용"],
  ];
  const x0 = 78;
  const y0 = 166;
  const widths = [92, 210, 300, 500];
  const headers = ["조건", "수집 방식", "파일/입력", "실험 의미"];
  let x = x0;
  for (let i = 0; i < headers.length; i++) {
    panel(slide, ctx, x, y0, widths[i], 54, C.softBlue);
    label(slide, ctx, headers[i], x + 10, y0 + 16, widths[i] - 20, 22, { size: 16, bold: true, color: C.ink, align: "center" });
    x += widths[i] + 10;
  }
  for (let r = 0; r < rows.length; r++) {
    x = x0;
    const y = y0 + 72 + r * 76;
    for (let i = 0; i < rows[r].length; i++) {
      panel(slide, ctx, x, y, widths[i], 58, i === 0 ? C.softAmber : C.panel);
      label(slide, ctx, rows[r][i], x + 10, y + 14, widths[i] - 20, 28, {
        size: i === 0 ? 18 : 15,
        bold: i === 0,
        color: i === 0 ? C.amber : C.slate,
        align: i === 3 ? "left" : "center",
      });
      x += widths[i] + 10;
    }
  }
  panel(slide, ctx, 148, 574, 984, 54, C.softGreen, "#BBDCC9");
  label(slide, ctx, "실험 완성 포인트: 같은 EVK 데이터가 단순 난수 분석에서 끝나지 않고, Q-Token 인증 challenge로 이어진다.", 178, 590, 924, 22, {
    size: 18,
    bold: true,
    color: C.green,
    align: "center",
  });
  addFooter(slide, ctx, 3);
  return slide;
}
