# PageGuide research poster

Prepared for the Workshop on Evaluation of Interactive Agents at NeurIPS 2026.

- **pageguide-poster.pdf** — one-page vector PDF, 610 × 850 mm, ready for printing.
- **pageguide-poster.pptx** — one-slide PowerPoint with editable text, boxes, connectors, and diagrams.
- **pageguide-poster.svg** — editable vector source; opens in Inkscape, Illustrator, and browsers.
- **pageguide-poster-preview.png** — preview for quick review.
- **PRESENTER_NOTES.md** — a short pitch, a two-minute walkthrough, and likely audience questions.
- **SOURCE_NOTES.md** — source links and claim checks.
- **tools/build_poster.py** — rebuilds the SVG and PowerPoint using Python 3.13, python-pptx, and Pillow.

## Printing

Print the supplied PDF at **100% / actual size**, portrait, 61 cm wide × 85 cm high. Avoid automatic scaling to a different paper size. All important content is inset from the edges. The PDF uses vector text and diagrams; the preview PNG is for review.

The official NeurIPS 2026 poster instructions specify 61 × 85 cm portrait for workshop posters. The workshop website currently lists no additional poster dimensions or required poster template. Checked October 17, 2026. Recheck organizer announcements before ordering a print.

## Editing

Open the PPTX in PowerPoint and edit its native elements. The PDF was generated from the matching SVG; edits to the PPTX do not automatically update it. After editing in PowerPoint, export a new PDF and retain the custom slide dimensions. The SVG can also be edited independently.

Section 1 now uses the real Figure 1 and Find/Guide example images from pageguide.github.io, plus a screenshot of the PageGuide Terminal demo (pageguide.github.io/pageguide), all stored in assets/. The header includes the Auburn University and University of Virginia logos from the PageGuide project's assets, retaining their original colors and proportions. The logos are embedded in all poster formats and are separately selectable pictures in PowerPoint.

To rebuild the original files:

```sh
python3.13 tools/build_poster.py
rsvg-convert -f pdf -o pageguide-poster.pdf pageguide-poster.svg
rsvg-convert -w 1220 -h 1700 -o pageguide-poster-preview.png pageguide-poster.svg
```
