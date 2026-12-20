# ELE261 PatchCore — measured run 2026-12-17
Data: complete MVTec AD metal_nut (local prepared package, native 700x700): train 220 defect-free, test 115 (22 good, 93 defective: bent25 color22 flip23 scratch23), 93 masks.
Config: WideResNet50-2 layer2+layer3, resize256/crop224, 3x3 patch agg, greedy coreset 1% (172,480 -> 1,725 patches x1536), k=1, reweight9, sigma4, CPU.
Baseline: Image AUROC 1.0000, Pixel AUROC 0.9846, PRO@0.30 0.9108, infer 1598.4 ms/img. Train 25.4 min, eval 3m38s.
Enhanced (CLAHE clip2.0 8x8 LAB-L + Gaussian5x5 native): Image AUROC 0.9985, Pixel AUROC 0.9822, PRO 0.8977, infer 975.9 ms/img.
Scope honesty: measured run = 1 complete category (metal_nut) both preprocessing arms. 42-category suite built/counted; not all 42 evaluated.
Artifacts: ~/workspace/ip_project/patchcore_run/artifacts_baseline|artifacts_enhanced (results.json/csv, memory_bank.pt, predictions/maps), logs train/eval_*.log
