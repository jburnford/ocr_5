# ocr_5: raw OCR text

Machine-read text (Chandra 2) of the first eight editions of the *Encyclopaedia Britannica*, 1771–1860, with the
supplements of 1801 and 1824, read from the page images of the National Library of Scotland's
[*Encyclopaedia Britannica 1768–1860*](https://data.nls.uk/data/digitised-collections/encyclopaedia-britannica/) dataset.

163 volumes, 126,966 page images. One copy of each edition is included: the 1771 first edition rather than its
1773 reprint, and one copy each of the 1797 third edition and the 1824 supplement.

This is raw OCR, uncorrected, as the model produced it. It is a data repository: research projects cite and display
passages from these files. The parsed, article-by-article corpus built from it is the
[Britannica wiki](https://jimclifford.ca/britannica-wiki/). The landing page for all the OCR repositories is
[jimclifford.ca/ocr](https://jimclifford.ca/ocr/).

## Layout

| Path | What |
|---|---|
| `manifest/volumes.tsv` | One row per volume: NLS identifier, title, date, edition (`group` is the NLS code, EB.1 to EB.16), volume, alphabetical range, pages, OCR settings, licence, and the path of its text |
| `text/<volume_id>/<volume_id>.md` | The whole volume as one Markdown file. Tables are HTML `<table>` elements |
| `text/<volume_id>/<volume_id>_metadata.json` | The run's record for the volume, including `page_image_order`: the NLS image id of every page, in order |
| `scripts/build_britannica_release.py` | Builds this tree from the OCR output folders |

**Page markers.** Each page opens with a line of the form `<!-- page 12 | image 192263434.3.jpg -->`: the page's
position in the volume (from 1, in the order of the NLS METS file) and the NLS image it was read from. Running
heads and folios were kept, so printed page numbers and catchwords appear in the text.

## Citing a passage

Cite the printed work by edition, volume and page as usual, and point to the OCR text at a fixed commit, so that
line numbers never move:

    https://raw.githubusercontent.com/jburnford/ocr_5/<commit>/text/<volume_id>/<volume_id>.md

with the page marker and the line range. The files are not edited in place: corrections, if any, come as new commits.

## OCR

Chandra 2 (`datalab-to/chandra-ocr-2`), layout prompt, headers and footers kept, page images fed directly (no PDF),
served by vLLM on H100 GPUs of the Nibi cluster (Digital Research Alliance of Canada). Every page of every volume
was read. Known limits of the model: long-s and ligatures are usually but not always normalised; rows of tables can
slip; plates are described in image alt text rather than included; blank pages may be empty or, rarely, filled with
invented text.

## Licences

- **CC0 1.0**: the OCR text is dedicated to the public domain under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
  The printed works are out of copyright: the National Library of Scotland marks the volumes to 1853 as public
  domain and those of 1854–1860 "No Known Copyright".

Please credit the National Library of Scotland for the page images.

## Contact

Jim Clifford, HGIS Lab, University of Saskatchewan.
