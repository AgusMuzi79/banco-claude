#!/usr/bin/env python3
"""
Calcula el ratio de contraste WCAG 2.2 entre dos colores y reporta qué niveles cumple.

Uso:
    python contraste.py "#8A8A8A" "#F0F0F0"
    python contraste.py "rgb(138,138,138)" white
    python contraste.py "#333" "#fff" --size 20 --bold
    python contraste.py "rgba(0,0,0,0.6)" white

Si el color de frente tiene transparencia, se mezcla sobre el fondo antes de
medir. El fondo tiene que ser opaco.

Con --size (en px, mayor que 0) indica si el texto califica como "grande" (>= 24px normal, o
>= 18.66px bold), que baja el umbral AA de 4.5:1 a 3:1.

Sin argumentos, corre una batería de ejemplos de referencia.
"""

import math
import re
import sys

NAMED = {
    "white": (255, 255, 255), "black": (0, 0, 0), "red": (255, 0, 0),
    "green": (0, 128, 0), "blue": (0, 0, 255), "gray": (128, 128, 128),
    "grey": (128, 128, 128), "silver": (192, 192, 192), "yellow": (255, 255, 0),
    "orange": (255, 165, 0), "purple": (128, 0, 128), "navy": (0, 0, 128),
}


_NUM = r"(\d*\.?\d+)"
_RGB = re.compile(
    rf"rgba?\(\s*{_NUM}\s*[,\s]\s*{_NUM}\s*[,\s]\s*{_NUM}"
    rf"(?:\s*[,/]\s*{_NUM}(%?))?\s*\)"
)


def parse_color(s):
    """Devuelve (r, g, b, alpha). Acepta #rgb, #rgba, #rrggbb, #rrggbbaa,
    rgb()/rgba() (con comas o con espacios y /) o un nombre CSS basico."""
    s = s.strip().lower()

    if s in NAMED:
        return (*NAMED[s], 1.0)

    m = _RGB.fullmatch(s)
    if m:
        r, g, b, a, pct = m.groups()
        rgb = tuple(int(round(float(x))) for x in (r, g, b))
        if any(x > 255 for x in rgb):
            raise ValueError(f"Los canales RGB van de 0 a 255: {s!r}")
        alpha = 1.0 if a is None else float(a) / (100 if pct else 1)
        if alpha > 1:
            raise ValueError(f"El alpha va de 0 a 1 (o de 0% a 100%): {s!r}")
        return (*rgb, alpha)

    h = s[1:] if s.startswith("#") else s
    if len(h) in (3, 4):
        h = "".join(ch * 2 for ch in h)
    if len(h) not in (6, 8) or not re.fullmatch(r"[0-9a-f]+", h):
        raise ValueError(f"No pude interpretar el color: {s!r}")
    rgb = tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
    alpha = round(int(h[6:8], 16) / 255, 4) if len(h) == 8 else 1.0
    return (*rgb, alpha)


def resolve_colors(fg, bg):
    """Parsea frente y fondo y devuelve los RGB opacos que se ven en pantalla.

    Si el frente es translucido se mezcla sobre el fondo. Si el fondo es
    translucido no se puede saber que hay debajo, asi que se rechaza.
    """
    *fg_rgb, fg_a = parse_color(fg)
    *bg_rgb, bg_a = parse_color(bg)
    if bg_a < 1:
        raise ValueError(
            "El fondo tiene transparencia: pasá el color opaco que queda en pantalla."
        )
    blended = tuple(int(round(f * fg_a + b * (1 - fg_a))) for f, b in zip(fg_rgb, bg_rgb))
    return blended, tuple(bg_rgb)


def relative_luminance(rgb):
    """Luminancia relativa segun la definicion de WCAG 2.x."""
    def channel(c):
        c = c / 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (channel(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(c1, c2):
    l1, l2 = relative_luminance(c1), relative_luminance(c2)
    lighter, darker = max(l1, l2), min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def parse_size(text):
    """Tamano en px: numero finito y mayor que 0. Si no, ValueError."""
    size = float(text)
    if not math.isfinite(size) or size <= 0:
        raise ValueError(f"tamano invalido: {text!r} (tiene que ser un numero de px mayor que 0)")
    return size


def is_large_text(size_px, bold):
    """WCAG: 18pt = 24px normal, 14pt bold = 18.66px bold."""
    if size_px is None:
        return False
    return size_px >= 18.66 if bold else size_px >= 24


def fmt_ratio(ratio):
    """Trunca a 2 decimales: WCAG no redondea, asi que 4.497 tiene que verse 4.49."""
    return f"{math.floor(ratio * 100) / 100:.2f}"


def fmt_gap(threshold, ratio):
    """Lo que falta para el umbral, redondeado hacia arriba (nunca 0.00 si falla)."""
    return f"{max(math.ceil((threshold - ratio) * 100) / 100, 0.01):.2f}"


def report(fg, bg, size_px=None, bold=False):
    c1, c2 = resolve_colors(fg, bg)
    ratio = contrast_ratio(c1, c2)
    large = is_large_text(size_px, bold)

    def hexof(rgb):
        return "#{:02X}{:02X}{:02X}".format(*rgb)

    print(f"\n  {hexof(c1)} sobre {hexof(c2)}")
    if size_px:
        kind = "grande" if large else "normal"
        print(f"  Texto de {size_px}px{' bold' if bold else ''} -> cuenta como texto {kind}")
    print(f"  Ratio de contraste: {fmt_ratio(ratio)}:1\n")

    text_aa = 3.0 if large else 4.5
    text_aaa = 4.5 if large else 7.0

    checks = [
        (f"Texto AA (SC 1.4.3)", text_aa),
        (f"Texto AAA (SC 1.4.6)", text_aaa),
        ("Componentes UI / iconos / indicador de foco (SC 1.4.11)", 3.0),
    ]

    for label, threshold in checks:
        ok = ratio >= threshold
        mark = "PASA" if ok else "FALLA"
        gap = "" if ok else f"  (faltan {fmt_gap(threshold, ratio)} puntos)"
        print(f"  [{mark:5}] {label} — minimo {threshold}:1{gap}")

    print()
    if ratio < 3.0:
        print("  Veredicto: no cumple ningun umbral. S3 como minimo, S4 si es texto esencial.")
    elif ratio < text_aa:
        print("  Veredicto: sirve para componentes UI, NO para este texto. Violacion AA -> S3.")
    else:
        print("  Veredicto: cumple AA para este uso.")
    print()
    return ratio


def demo():
    print("Ejemplos de referencia (sin argumentos):")
    cases = [
        ("#8A8A8A", "#FFFFFF", 16, False),   # gris tipico sobre blanco
        ("#8A8A8A", "#2563EB", 16, False),   # gris sobre color de marca
        ("#767676", "#FFFFFF", 16, False),   # el gris mas claro que pasa AA
        ("#FFFFFF", "#2563EB", 16, False),   # blanco sobre azul
    ]
    for fg, bg, size, bold in cases:
        report(fg, bg, size, bold)


def main():
    args = [a for a in sys.argv[1:]]
    if not args:
        demo()
        return

    bold = "--bold" in args
    args = [a for a in args if a != "--bold"]

    size = None
    if "--size" in args:
        i = args.index("--size")
        try:
            size = parse_size(args[i + 1])
        except (IndexError, ValueError):
            print("--size necesita un numero de px mayor que 0")
            sys.exit(1)
        del args[i:i + 2]

    if len(args) != 2:
        print(__doc__)
        sys.exit(1)

    try:
        report(args[0], args[1], size, bold)
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
