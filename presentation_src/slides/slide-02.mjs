import { addBg, addFooter, arrow, C, label, panel, pill } from "./theme.mjs";

export async function slide02(presentation, ctx) {
  const slide = presentation.slides.add();
  addBg(slide, ctx, "기존 인증의 약점은 '복제 후 구분 불가'에 있다");
  const xs = [72, 352, 632, 912];
  const titles = ["OTP / 인증서", "키 탈취", "복제 토큰", "서버 판정"];
  const bodies = [
    "보안 근거는\n비밀키 은닉",
    "내부 키가 노출되면\n소프트웨어적으로 복제 가능",
    "원본과 같은 응답을\n흉내 내는 장치",
    "키가 맞으면\n원본/복제 구분 어려움",
  ];
  for (let i = 0; i < xs.length; i++) {
    panel(slide, ctx, xs[i], 190, 218, 210, i === 3 ? C.softRed : C.panel);
    pill(slide, ctx, titles[i], xs[i] + 20, 214, 178, i === 3 ? C.softRed : C.softBlue, i === 3 ? C.red : C.ink);
    label(slide, ctx, bodies[i], xs[i] + 24, 278, 170, 88, { size: 18, color: C.slate, align: "center" });
    if (i < xs.length - 1) arrow(slide, ctx, xs[i] + 230, 282, 72, i === 2 ? C.red : C.blue);
  }
  panel(slide, ctx, 122, 464, 1036, 116, C.softAmber, "#F3D18A");
  label(slide, ctx, "QTK의 전환점", 156, 488, 170, 26, { size: 17, bold: true, color: C.amber });
  label(slide, ctx, "정품 여부를 저장된 키 하나로만 보지 않고, 매 인증마다 QRNG가 고른 challenge에 대해 Bell-CHSH S값이 고전 한계 2를 넘는지 확인한다.", 156, 520, 930, 42, {
    size: 20,
    color: C.ink,
  });
  addFooter(slide, ctx, 2);
  return slide;
}
