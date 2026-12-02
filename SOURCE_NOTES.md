# Sources and verification

Checked October 17, 2026.

## Poster specifications

- Official conference instructions: https://neurips.cc/Conferences/2026/PosterInstructions
  - Workshop poster dimensions: 61 cm wide × 85 cm high; portrait.
- Workshop website: https://eval-interactive-agents-workshop.github.io/
  - Evaluation of Interactive Agents, NeurIPS 2026, Atlanta, December 13, 2026.
  - No separate poster size or poster template was found on this page.

## Paper

Tin Nguyen, Thang T. Truong, Runtao Zhou, Trung Bui, Chirag Agarwal, and Anh Totti Nguyen. *PageGuide: Browser extension to assist users in navigating a webpage and locating information.* arXiv:2604.23772v5, September 12, 2026.

- PDF: https://arxiv.org/pdf/2604.23772
- Version-specific HTML: https://arxiv.org/html/2604.23772v5
- Project: https://pageguide.github.io/

## University logo assets

- Auburn University: https://github.com/pageguide/pageguide.github.io/blob/main/logos/auburn_logo.png
  - Git blob SHA: `ac295ed6ffb1f54fb644114cee142c90a2a3b02b`
- University of Virginia: https://github.com/pageguide/pageguide.github.io/blob/main/logos/uva_logo.png
  - Git blob SHA: `45342de495f42143a7b2f480b1ccd108330399f6`
- Reused the logos distributed with the PageGuide project; original PNGs stored in `assets/`. No recoloring, cropping, or aspect-ratio changes.
- Official identity references: https://ocm.auburn.edu/brand-center/logos/ and https://brand.virginia.edu/design-assets/logos/university-logos

## Claim map

| Poster content | Source |
| --- | --- |
| Author order and affiliations | PDF page 1 |
| Find and Guide behavior | Sections 3.1, 3.4, 3.5 |
| Page-element index and intent routing | Sections 3.2–3.3 |
| Text and annotated screenshot evidence | Section 3.5 |
| River, parking, and Rec Center examples | Paper figures and project-page images in `assets/` |
| 92 participants, eight tasks, within-subject comparison | Section 5.2, Figure 4 |
| Highlights/references enabled vs. disabled | Section 5.2 |
| Overall verification accuracy: 65% to 77% | Section 5.3, Figure 5 |
| Overall verification time: 73s to 67s | Section 5.3, Figure 5 |
| Find verification accuracy: 53% to 62% | Section 5.3 |
| Guide verification accuracy: 76% to 88% | Section 5.3 |
| Overall p < .01, mixed-effects models | Section 5.3 |
| Student sample and controlled setting | Section 5.2 |
| Highlight persistence and variable time benefit | Section 6 |

## Interpretation choices

- The poster reports human verification accuracy, not autonomous agent success or model answer accuracy.
- The accuracy changes are labeled in percentage points.
- The six-second reduction is calculated from displayed rounded overall times. The paper's fitted time effect is 5.6 seconds.
- The overall significance statement does not imply significance for each mode or evidence subgroup.
- The paper's reported subgroup verification times do not reconcile straightforwardly with the overall times. The poster uses the repeated overall results in the abstract and Figure 5 and omits subgroup time comparisons. Raw data would be needed to resolve the discrepancy.
- The visual examples are paper figures and project-page images, not redrawn schematics.
- The poster avoids claiming the interface eliminates hallucinations or guarantees faithful evidence.

## File checks

- Single-page PDF; physical size 1729.13 × 2409.45 points (610 × 850 mm).
- SVG and PPTX share the same generated geometry and text.
- Text widths checked against Arial font metrics; boxes checked against the canvas bounds.
- PNG preview visually reviewed for overlap, clipping, and hierarchy.
- PowerPoint reopened with python-pptx to confirm dimensions and editability. Rendering in PowerPoint may vary slightly with font substitution; the supplied PDF is the printing master.
