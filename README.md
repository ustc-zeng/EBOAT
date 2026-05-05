# EBOAT Project Page

Static project page for:

> **EBOAT: Error-Bounded Adaptive Tessellation of Singularities for Real-Time Catmull-Clark Subdivision Surfaces Rendering**
> Yajun Zeng, Yang Lu, Cong Chen, Ruicheng Xiong, Ligang Liu.
> *Computer Graphics Forum (Eurographics 2026)*, Volume 45, Number 2.

## Layout

```
EBOAT_website/
├── index.html          # main page (Story → Method → Results)
├── style.css           # stylesheet
├── extract_figures.py  # rebuild images/ from paper1227_CRC.pdf
├── images/             # figures cropped from the paper
└── files/              # paper / supplementary / slides PDFs (drop in)
```

## Figure assets

`images/` is populated automatically from `paper1227_CRC.pdf` by
`extract_figures.py` (uses PyMuPDF + Pillow). Re-run after editing the
bounding boxes:

```powershell
python extract_figures.py
```

Output figures used by the page:

| File | Source | Role |
|---|---|---|
| `teaser.png` | Figure 1, p.1 | Teaser |
| `fig2_cases.png` | Figure 2, p.4 | Story — singularity cases |
| `fig3_pipeline.png` | Figure 3, p.4 | Method — 4-stage pipeline |
| `fig4_cer.png` | Figure 4, p.5 | Method — CER ring buffer |
| `fig6_depth.png` | Figure 6, p.8 | Results — depth estimation |
| `fig7_frames.png` | Figure 7, p.9 | Results — frame times |
| `fig8_breakdown.png` | Figure 8, p.10 | Results — stage breakdown |
| `fig9_errmap.png` | Figure 9, p.10 | Results — error maps |
| `fig11_trex.png` | Figure 11, p.11 | Results — pixel-accurate T-Rex |

## Files to add

Drop these into `files/` so the Downloads links resolve:

- `EBOAT_paper.pdf`
- `EBOAT_supplementary.pdf`
- `EBOAT_slides.pdf` (optional)

## Local preview

```powershell
python -m http.server 8000
```

Open <http://localhost:8000/>.
