"""Extract figure regions from paper1227_CRC.pdf into images/.

Strategy: render the relevant pages at high DPI, then crop predefined
bounding boxes (in PDF point space) for each named figure.

Bounding boxes were tuned to a CGF two-column layout (page size ~595x842 pt).
"""

from pathlib import Path
import fitz  # PyMuPDF

PDF = Path(r"E:\Zeng\个人材料\EG2026\paper1227_CRC.pdf")
OUT = Path(r"E:\Zeng\个人材料\EG2026\EBOAT_website\images")
OUT.mkdir(parents=True, exist_ok=True)

DPI = 300
ZOOM = DPI / 72.0
MAT = fitz.Matrix(ZOOM, ZOOM)

# Each entry: name, page_index (0-based), clip_rect_in_points (x0, y0, x1, y1)
# y grows downward, origin top-left.
FIGURES = [
    # All bboxes target the figure image ONLY (no figure caption, no body text).
    # Captions are written in the HTML.
    #
    # Teaser (Figure 1) — page 1
    ("teaser",        0, (35,  270, 560, 388)),
    # Figure 2 — preprocessing cases — left col, page 4
    ("fig2_cases",    3, (40,  395, 295, 530)),
    # Figure 3 — pipeline (a-d) — right col, page 4
    ("fig3_pipeline", 3, (300, 240, 560, 380)),
    # Figure 4 — CER ring buffer — left col, page 5
    ("fig4_cer",      4, (40,  178, 295, 295)),
    # Figure 6 — depth bar+line chart — left col, page 8
    ("fig6_depth",    7, (35,  78,  295, 210)),
    # Figure 7 — frame-time bar charts (2 rows x 4 cols) — full width, page 9
    ("fig7_frames",   8, (40,  78,  560, 305)),
    # Figure 8 — breakdown stacks (a)+(b) — left col, page 10
    ("fig8_breakdown",9, (35,  78,  295, 410)),
    # Figure 9 — error maps under tolerances — right col, page 10
    ("fig9_errmap",   9, (300, 78,  560, 215)),
    # Figure 11 — pixel-accurate T-Rex multi-panel — right col, page 11
    ("fig11_trex",    10,(300, 78,  560, 205)),
]


def main() -> None:
    doc = fitz.open(PDF)
    for name, page_idx, rect in FIGURES:
        page = doc[page_idx]
        clip = fitz.Rect(*rect)
        pix = page.get_pixmap(matrix=MAT, clip=clip, alpha=False)
        out = OUT / f"{name}.png"
        pix.save(out)
        print(f"  -> {out.name}  ({pix.width}x{pix.height})")
    doc.close()


if __name__ == "__main__":
    main()
