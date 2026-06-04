import { addBg, addFooter, arrow, C, label, panel, pill } from "./theme.mjs";

export async function slide02(presentation, ctx) {
  const slide = presentation.slides.add();
  addBg(slide, ctx, "프로젝트 질문: 복제된 토큰을 서버가 어떻게 구분할 수 있을까?");
  panel(slide, ctx, 72, 168, 500, 314, C.panel);
  label(slide, ctx, "기존 인증의 핵심 가정", 108, 202, 250, 28, { size: 20, bold: true, color: C.blue });
  label(slide, ctx, "OTP·인증서·보안키는 대체로 “비밀키가 안전하게 숨겨져 있다”는 가정 위에서 동작한다.", 108, 250, 400, 56, {
    size: 19,
    color: C.slate,
  });
  label(slide, ctx, "문제는 키가 털리거나 장치가 복제되면 서버가 원본성과 복제품을 구분하기 어려워진다는 점이다.", 108, 340, 400, 62, {
    size: 19,
    color: C.red,
    bold: true,
  });
  panel(slide, ctx, 692, 168, 500, 314, C.softBlue);
  label(slide, ctx, "QTK의 접근", 728, 202, 220, 28, { size: 20, bold: true, color: C.blue });
  label(slide, ctx, "비밀키만 확인하지 않고, QRNG가 매번 고른 challenge에 대한 응답 통계가 Bell-CHSH 고전 한계 S=2를 넘는지 확인한다.", 728, 250, 400, 70, {
    size: 19,
    color: C.ink,
  });
  label(slide, ctx, "정품 모델은 S>2, 위조 모델은 S≤2로 판정되는 대비를 시연한다.", 728, 356, 400, 42, {
    size: 20,
    color: C.green,
    bold: true,
  });
  arrow(slide, ctx, 590, 300, 82, C.blue);
  panel(slide, ctx, 154, 542, 972, 70, C.softAmber, "#F3D18A");
  label(slide, ctx, "발표의 핵심 문장", 194, 560, 180, 24, { size: 17, bold: true, color: C.amber });
  label(slide, ctx, "QTK는 “키를 숨기는 보안”에 QRNG 기반 challenge와 CHSH 통계 검증을 추가한 복제 탐지형 보안토큰 PoC이다.", 390, 558, 690, 28, {
    size: 19,
    color: C.ink,
  });
  addFooter(slide, ctx, 2);
  return slide;
}
