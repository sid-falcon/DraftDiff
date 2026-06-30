# Image Diff Visualizer (WIP)

Work-in-progress script that compares two images (binarized via thresholding)
and highlights added, deleted, and modified regions:

- Green = added content
- Red = deleted content
- Teal/yellow = modified/ambiguous regions (iteratively grown via dilation)

## Status

🚧 Not finished. Paths are currently hardcoded for local testing, and there's
commented-out experimental code left in for reference (pixel-loop diffing,
Canny edges, raw cv2 display window).

## Setup

```bash
pip install -r requirements.txt
```

## Usage

Currently expects two images at hardcoded paths inside the script — update
`img1`/`img2` paths before running:

```bash
python test_notfinal.py
```

## TODO

- [ ] Replace hardcoded paths with CLI args
- [ ] Decide whether `torch` import is needed
- [ ] Clean up commented-out experimental blocks once finalized
