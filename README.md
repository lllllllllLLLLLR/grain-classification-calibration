# Grain Classification Challenge — CNN & Phase-1 Submission

Code and results for the M1 *Creation of an AI Challenge* course. The
practical project was a Phase-1 grain-variety classification challenge on
RGB image data.

## Highlights

- `rsult-last.ipynb` — end-to-end results notebook (CNN training curves,
  confusion matrices, per-class metrics).
- `grain-challenge/` — group Phase-1 submission: data loading
  (`src/read_grain_rgb_data.ipynb`), dataset download script, and the
  project report (`grain-challenge/report/AI_Creation_Challenge _raport.pdf`).
- The group explored CNN baselines, spectral pooling and (as later
  reference) DARTS-style neural architecture search; reference papers and
  lecture slides are intentionally not tracked.

## Quick start

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
bash grain-challenge/download_dataset.sh   # fetches the grain RGB .npz data
jupyter lab rsult-last.ipynb
```

## Layout

```
rsult-last.ipynb                # consolidated results notebook
grain-challenge/
├── README.md                   # group submission readme
├── download_dataset.sh
├── requirements.txt
├── src/
│   ├── README.ipynb
│   └── read_grain_rgb_data.ipynb
├── data/
│   └── Grain-Data-RGB.csv      # small metadata CSV (2.4 MB)
└── report/
    ├── AI_Creation_Challenge _raport.pdf
    └── *.png                   # report figures
```

## Notes

- Group coursework for the M1 AI Challenge class.
- Lecture slides (Lecture 1 / Lecture 2 PDFs) and the SOTA reading folders
  (`SOTA on Algorithms/`, `Sota/`, `2:27Sota/`) are excluded — they are
  reference papers, not code.
- The full grain image dataset (`.npz` files) is downloaded via
  `download_dataset.sh` and is not versioned.
