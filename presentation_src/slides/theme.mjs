export const C = {
  ink: "#0B2545",
  blue: "#2E74B5",
  cyan: "#12A4D9",
  green: "#238B5B",
  red: "#A23B3B",
  amber: "#B7791F",
  slate: "#334155",
  muted: "#64748B",
  line: "#CBD5E1",
  bg: "#F8FAFC",
  panel: "#FFFFFF",
  softBlue: "#E8F2FB",
  softGreen: "#EAF7EF",
  softRed: "#FBECEC",
  softAmber: "#FFF7E6",
};

export const FONT = {
  title: "Apple SD Gothic Neo",
  body: "Apple SD Gothic Neo",
  mono: "Menlo",
};

export function addBg(slide, ctx, title, kicker = "QTK / Q-Token") {
  ctx.addShape(slide, { x: 0, y: 0, w: 1280, h: 720, fill: C.bg });
  ctx.addText(slide, {
    text: kicker,
    x: 58,
    y: 30,
    w: 360,
    h: 28,
    fontSize: 15,
    bold: true,
    color: C.blue,
    typeface: FONT.body,
  });
  ctx.addShape(slide, { x: 58, y: 62, w: 1164, h: 2, fill: C.line });
  ctx.addText(slide, {
    text: title,
    x: 58,
    y: 78,
    w: 900,
    h: 60,
    fontSize: 31,
    bold: true,
    color: C.ink,
    typeface: FONT.title,
  });
  ctx.addText(slide, {
    text: "QRNG-driven Bell-CHSH security-token PoC",
    x: 894,
    y: 33,
    w: 330,
    h: 24,
    fontSize: 13,
    color: C.muted,
    align: "right",
    typeface: FONT.body,
  });
}

export function addFooter(slide, ctx, n) {
  ctx.addText(slide, {
    text: String(n).padStart(2, "0"),
    x: 1168,
    y: 668,
    w: 54,
    h: 28,
    fontSize: 14,
    bold: true,
    color: C.muted,
    align: "right",
    typeface: FONT.body,
  });
}

export function panel(slide, ctx, x, y, w, h, fill = C.panel, line = C.line) {
  return ctx.addShape(slide, {
    x,
    y,
    w,
    h,
    geometry: "roundRect",
    fill,
    line: ctx.line(line, 1),
  });
}

export function label(slide, ctx, text, x, y, w, h, opts = {}) {
  return ctx.addText(slide, {
    text,
    x,
    y,
    w,
    h,
    fontSize: opts.size ?? 18,
    bold: opts.bold ?? false,
    color: opts.color ?? C.slate,
    typeface: opts.mono ? FONT.mono : FONT.body,
    align: opts.align ?? "left",
    valign: opts.valign ?? "top",
    fill: opts.fill ?? "#00000000",
    line: { style: "solid", fill: "#00000000", width: 0 },
    insets: opts.insets ?? { left: 8, right: 8, top: 4, bottom: 4 },
  });
}

export function pill(slide, ctx, text, x, y, w, fill, color = C.ink) {
  panel(slide, ctx, x, y, w, 34, fill, fill);
  label(slide, ctx, text, x + 8, y + 6, w - 16, 22, {
    size: 14,
    bold: true,
    color,
    align: "center",
    insets: { left: 2, right: 2, top: 0, bottom: 0 },
  });
}

export function metric(slide, ctx, value, caption, x, y, w, color = C.blue) {
  panel(slide, ctx, x, y, w, 98, C.panel);
  label(slide, ctx, value, x + 18, y + 15, w - 36, 38, { size: 29, bold: true, color });
  label(slide, ctx, caption, x + 18, y + 57, w - 36, 26, { size: 13, color: C.muted });
}

export function arrow(slide, ctx, x, y, w, color = C.blue) {
  ctx.addShape(slide, { x, y: y + 11, w, h: 4, fill: color });
  ctx.addShape(slide, { x: x + w - 8, y: y + 5, w: 12, h: 16, geometry: "triangle", fill: color, line: { style: "solid", fill: color, width: 0 } });
}
