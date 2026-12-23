# Industrial Defect Detection with PatchCore — Project Overview

![PatchCore Inspection logo](../assets/logo.svg)

PatchCore anomaly detection for industrial visual inspection (ELE 261 Image Processing), trained on defect-free images only and scored by nearest-neighbour distance to a coreset memory bank.

## Method

- Backbone features: WideResNet50-2, layer2 + layer3.
- Locally aware patch features: 3x3 patch aggregation.
- Memory bank: greedy coreset keeping 1% of healthy patch features.
- Scoring: nearest-neighbour anomaly score per patch, producing an image-level score and a pixel-level anomaly map.
- Preprocessing arms compared: baseline vs. enhanced (CLAHE clip 2.0, 8x8 tiles, LAB L-channel, plus Gaussian 5x5 at native resolution).

## Measured run (2026-12-17, MVTec AD metal_nut)

Complete category at native 700x700: 220 defect-free training images; 115 test images (22 good, 93 defective: bent 25, color 22, flip 23, scratch 23) with 93 masks. Configuration: resize 256 / crop 224, coreset 172,480 to 1,725 patches x 1536, k=1, reweight 9, sigma 4, CPU.

| Arm | Image AUROC | Pixel AUROC | PRO@0.30 | Inference |
| --- | ---: | ---: | ---: | ---: |
| Baseline | 1.0000 | 0.9846 | 0.9108 | 1598.4 ms/img |
| Enhanced (CLAHE + Gaussian) | 0.9985 | 0.9822 | 0.8977 | 975.9 ms/img |

Training took 25.4 min and evaluation 3m38s for the baseline arm. Full numbers: [RESULTS_measured.md](../RESULTS_measured.md).

## Scope, stated plainly

- The measured run covers one complete category (metal_nut) under both preprocessing arms.
- A wider suite was built and counted across 6 benchmarks (MVTec AD, VisA, KolektorSDD2, BTAD, MPDD, MVTec LOCO AD): 42 categories, 27,049 images, 7,611 mask files. Not all 42 categories have been evaluated yet, and no result is claimed for them.
- Healthy-only training split in the unified manifest: 19,138 training, 4,078 validation, 3,833 final test images.

## Visual guide

- [01_cover.png](../01_cover.png) — cover panel with real sample panels (original, enhanced, ground-truth mask).
- [02_pipeline.png](../02_pipeline.png) — pipeline from unified manifest to image score and anomaly map.
- [03_dataset.png](../03_dataset.png) — dataset breakdown across the 6 benchmarks.
- [04_method.png](../04_method.png) — method panel: features, patch aggregation, coreset, scoring.
- Text descriptions of every panel: [alt_text.txt](../alt_text.txt).

## Evaluation metrics

Image AUROC (image-level detection), Pixel AUROC (localisation), and AUPRO / PRO@0.30 (per-region overlap), reported per preprocessing arm so the effect of enhancement is measured rather than assumed. In the measured metal_nut run, enhancement reduced inference time but did not improve AUROC or PRO over the baseline.
