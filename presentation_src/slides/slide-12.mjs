import { addBg, addFooter, C, label, panel } from "./theme.mjs";

export async function slide12(presentation, ctx) {
  const slide = presentation.slides.add();
  addBg(slide, ctx, "결론: 실험 데이터와 제품 시연을 하나의 QTK 흐름으로 연결했다");
  panel(slide, ctx, 88, 166, 520, 360, C.softGreen, "#BBDCC9");
  label(slide, ctx, "실험적으로 확인한 것", 128, 204, 260, 28, { size: 21, bold: true, color: C.green });
  label(slide, ctx, "1. EVK에서 A/B/C 난수 파일을 수집했다.\n2. A와 C의 1MiB 전체 통계는 p(1)≈0.5, entropy≈8로 안정적이었다.\n3. B 10회 반복 수집도 0.5 근처의 일관된 변동을 보였다.\n4. C의 1KiB 청크 변동은 표본 크기 차이로 설명 가능했다.\n5. evk_C 기반 challenge로 정품/위조 CHSH 판정 시연을 완성했다.", 126, 258, 420, 190, {
    size: 17,
    color: C.ink,
  });
  panel(slide, ctx, 700, 166, 492, 360, C.softAmber, "#F3D18A");
  label(slide, ctx, "정확한 한계", 740, 204, 220, 28, { size: 21, bold: true, color: C.amber });
  label(slide, ctx, "현재 QTK는 완성된 상용 device-independent 인증 장치가 아니라, QRNG 입력 검증과 Bell-CHSH 판정 원리를 결합한 제품형 PoC이다.\n\n후속 단계에서는 실제 얽힘 장치, 검출 효율, 오차율 정책, anti-replay 프로토콜, 보안키 결합 구조가 필요하다.", 740, 258, 380, 160, {
    size: 17,
    color: C.ink,
  });
  panel(slide, ctx, 170, 584, 940, 48, C.panel);
  label(slide, ctx, "핵심 메시지: QTK는 숨겨진 키만 믿는 인증에서, 측정 가능한 물리·통계 검증을 더하는 보안토큰 방향을 제시한다.", 196, 596, 888, 22, {
    size: 18,
    bold: true,
    color: C.ink,
    align: "center",
  });
  addFooter(slide, ctx, 12);
  return slide;
}
