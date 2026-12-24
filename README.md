# ele261-patchcore-casting

Software project by Ammar Abdelfattah — AI Engineer.

---

<p align="center"><img src="https://raw.githubusercontent.com/marbdalftah72-spec/ele261-patchcore-casting/main/assets/logo.svg" alt="PatchCore industrial defect detection logo" width="160"></p>

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Computer Vision](https://img.shields.io/badge/Computer%20Vision-0b2239?style=flat&logo=opencv&logoColor=white)
![Anomaly Detection](https://img.shields.io/badge/Anomaly%20Detection-0e7490?style=flat&logo=github&logoColor=white)

## Industrial defect detection with PatchCore

PatchCore anomaly detection for industrial visual inspection (ELE 261 Image
Processing), trained on defect-free images only and scored by
nearest-neighbour distance to a coreset memory bank. Full write-up:
[`docs/PROJECT_OVERVIEW.md`](docs/PROJECT_OVERVIEW.md); measured numbers:
[`RESULTS_measured.md`](RESULTS_measured.md).

### Method

- Backbone features: WideResNet50-2, layer2 + layer3.
- Locally aware patch features: 3x3 patch aggregation.
- Memory bank: greedy coreset keeping 1% of healthy patch features.
- Scoring: nearest-neighbour anomaly score per patch, producing an
  image-level score and a pixel-level anomaly map.
- Preprocessing arms compared: baseline vs. enhanced (CLAHE clip 2.0, 8x8
  tiles, LAB L-channel, plus Gaussian 5x5 at native resolution).

### Measured run (2026-12-17, MVTec AD metal_nut)

Complete category at native 700x700: 220 defect-free training images; 115
test images (22 good, 93 defective: bent 25, color 22, flip 23, scratch 23)
with 93 masks. Configuration: resize 256 / crop 224, coreset 172,480 to
1,725 patches x 1536, k=1, reweight 9, sigma 4, CPU.

| Arm | Image AUROC | Pixel AUROC | PRO@0.30 | Inference |
| --- | ---: | ---: | ---: | ---: |
| Baseline | 1.0000 | 0.9846 | 0.9108 | 1598.4 ms/img |
| Enhanced (CLAHE + Gaussian) | 0.9985 | 0.9822 | 0.8977 | 975.9 ms/img |

Baseline training took 25.4 min and evaluation 3m38s. Enhancement reduced
inference time in this run but did not improve AUROC or PRO over the
baseline — the effect is measured, not assumed.

### Scope, stated plainly

- The measured run covers one complete category (metal_nut) under both
  preprocessing arms; the scores above describe that category, not the
  whole suite.
- A wider suite was built and counted across 6 benchmarks (MVTec AD, VisA,
  KolektorSDD2, BTAD, MPDD, MVTec LOCO AD): 42 categories, 27,049 images,
  7,611 mask files. Not all 42 categories have been evaluated yet, and no
  result is claimed for them.
- Healthy-only training split in the unified manifest: 19,138 training,
  4,078 validation, 3,833 final test images.

### Visual guide

![Cover panel titled Industrial Defect Detection with PatchCore, with real sample panels shown as original, enhanced, and ground-truth mask](https://raw.githubusercontent.com/marbdalftah72-spec/ele261-patchcore-casting/main/01_cover.png)

![Pipeline diagram: six benchmark sources unified into one manifest, defect-free training split, baseline vs enhanced preprocessing, PatchCore memory bank, image score and anomaly map outputs](https://raw.githubusercontent.com/marbdalftah72-spec/ele261-patchcore-casting/main/02_pipeline.png)

![Dataset breakdown table for MVTec AD, VisA, KolektorSDD2, BTAD, MPDD, and MVTec LOCO AD totalling 42 categories, 27,049 images, and 7,611 mask files](https://raw.githubusercontent.com/marbdalftah72-spec/ele261-patchcore-casting/main/03_dataset.png)

![PatchCore method panel: WideResNet50-2 layer2 and layer3 features, 3x3 patch aggregation, greedy coreset keeping 1% of the healthy memory bank, nearest-neighbour anomaly scoring](https://raw.githubusercontent.com/marbdalftah72-spec/ele261-patchcore-casting/main/04_method.png)

Text descriptions of every panel: [`alt_text.txt`](alt_text.txt).
`make_images.py` regenerates the four panels.
