# Grain Classification and Confidence Calibration

Which model best identifies grain varieties from RGB images, and how closely do its confidence scores match its accuracy? We compared six architectures over ten training epochs using AdamW and cosine annealing.

**ConvNeXt achieved the highest validation accuracy (88.9%) and macro-F1 (0.884).** EfficientNetV2 finished 1.6 percentage points behind on accuracy but had the lowest expected calibration error (0.038). That makes it worth evaluating alongside ConvNeXt if predictions below a confidence threshold go to manual review.

[Explore the model comparison](rsult-last.ipynb) · [Project index](https://github.com/lllllllllLLLLLR/lllllllllLLLLLR#projects-by-research-area) · Feb 2026 source files · GitHub, Oct 2026

![Six architectures compared across classification and calibration metrics. The heatmap uses normalized scores.](docs/figures/calibration.png)

_Six architectures compared across classification and calibration metrics. The heatmap uses normalized scores._ [Notebook · cell 53](rsult-last.ipynb)

## What to check

Average calibration error can hide mistakes near a review threshold. Compare error rates at the same fraction of images sent for review before choosing a model.

Run the metadata check below before working with the original images. The reported metrics come from archived training runs.

## Audit the inventory without the images

Run `python3 audit_metadata.py --remote` to stream the [metadata](grain-challenge/data/Grain-Data-RGB.csv) from a pinned GitHub commit. Omit `--remote` for the checkout copy. Both paths use the Python standard library. The inventory contains **26,882 unique grain IDs**, eight varieties and two acquisition years (13,611 in 2020 and 13,271 in 2021).

The CSV contains filenames and labels only. The original image archive could not be verified at its old hosting address. Training below requires an authorized copy of the NPZ files. The audit checks inventory integrity and cannot confirm the training split.

## Validation results at epoch 10

| Model | Accuracy | Macro-F1 | Calibration error ↓ |
|---|---:|---:|---:|
| ConvNeXt | 88.9% | 0.884 | 0.047 |
| EfficientNetV2 | 87.3% | 0.868 | 0.038 |
| ViT_RGB | 87.2% | 0.868 | 0.066 |
| Swin_Transformer | 87.1% | 0.866 | 0.052 |
| ResNet_Spectral | 85.9% | 0.853 | 0.045 |
| APSNet_V2 | 85.3% | 0.847 | 0.052 |

These figures come from the saved training logs in [the benchmark notebook](rsult-last.ipynb). They describe one validation run. Performance on an independent test set remains unverified.

## Explore the experiments

- Inspect the [RGB data loader](grain-challenge/src/read_grain_rgb_data.ipynb) and [sample metadata](grain-challenge/data/Grain-Data-RGB.csv).
- Open [the benchmark](rsult-last.ipynb) to compare learning curves, confusion matrices and per-class errors.
- See the [team report](grain-challenge/report/AI_Creation_Challenge%20_raport.pdf) for the original challenge design.

## Run locally

Use a fresh Python environment. Install the dependencies with `python -m pip install -r requirements.txt`. Set `DATASET_URL` to an authorized ZIP download link or put `Grain-Data-RGB.zip` in `./data/`. Review the [dataset script](grain-challenge/download_dataset.sh) and run it with `bash grain-challenge/download_dataset.sh "$DATASET_URL"` to obtain the image files.

Start Jupyter in the repository root and open [the notebook](rsult-last.ipynb). The loader accepts both flat and nested `data/Grain-Data-RGB` archives. To reuse an existing extraction, set `GRAIN_DATA_DIR` to the directory containing the NPZ files before launching Jupyter.

The saved results use the original file order. The local loader sorts filenames for deterministic input, which can change the split. Full retraining is pending.

**Repository snapshot** · October 2026
