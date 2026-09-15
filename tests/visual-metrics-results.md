> **Round 1 Baseline:** The results in this document were generated from screenshots of outputs produced using the original tiered simplification prompts before the current prompt refinement. They are retained as baseline visual-analysis evidence and should not be overwritten. Visual-analysis results for outputs generated using the refined prompts should be recorded separately as Round 2 evidence for comparison.
# Visual Metrics Results

## Purpose

This document records the quantitative visual-analysis results produced using pyaesthetics for the webpage simplification testing framework.

The analysis compares the Original webpage with Level 1, Level 2, and Level 3 simplified outputs for datasets A1–E1.

A total of 20 screenshots were analysed successfully.

## Method

Visual analysis was performed using pyaesthetics with the `complete` analysis method.

For each dataset, four screenshots were analysed:

- Original
- Level 1
- Level 2
- Level 3

The main visual metrics selected for reporting are:

- Visual Complexity (`VC_quadTree`)
- Gradient-based Visual Complexity (`VC_gradient`)
- Symmetry (`Symmetry_QTD`)
- Text-to-Image Ratio (`text2image_ratio`)
- RMS Contrast (`contrast_rms`)
- Saturation (`saturation`)
- Line Ratio (`linesRatio`)
- Number of Images (`Number_of_Images`)

These metrics are treated as supporting quantitative evidence. They are not used independently to determine whether a simplified webpage passes or fails the overall evaluation.

## Results

| Dataset | Version | VC QuadTree | VC Gradient | Symmetry | Text/Image Ratio | RMS Contrast | Saturation | Line Ratio | Images |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A1 | Original | 0.7852 | 32.3206 | 0.7662 | 0.9391 | 0.3529 | 0.1678 | 0.4295 | 315 |
| A1 | L1 | 0.5391 | 21.8348 | 0.7536 | 0.2865 | 0.2954 | 0.0656 | 0.5154 | 116 |
| A1 | L2 | 0.8047 | 46.1089 | 0.8195 | 0.8836 | 0.3821 | 0.3087 | 0.3955 | 156 |
| A1 | L3 | 0.8125 | 46.6807 | 0.7212 | 0.9569 | 0.3508 | 0.1372 | 0.6101 | 263 |
| B1 | Original | 0.8281 | 44.3548 | 0.8910 | 0.7510 | 0.3020 | 0.0750 | 0.3813 | 526 |
| B1 | L1 | 0.6133 | 24.2571 | 0.8790 | 0.8892 | 0.2912 | 0.0774 | 0.4352 | 109 |
| B1 | L2 | 0.5938 | 40.0759 | 0.6184 | 0.5545 | 0.3067 | 0.0717 | 0.4878 | 205 |
| B1 | L3 | 0.6992 | 57.2094 | 0.6369 | 0.4960 | 0.3160 | 0.0756 | 0.6220 | 273 |
| C1 | Original | 0.8984 | 54.0397 | 0.8522 | 0.6853 | 0.3563 | 0.1696 | 0.5773 | 248 |
| C1 | L1 | 0.8398 | 47.6579 | 0.7814 | 0.9575 | 0.3537 | 0.1695 | 0.5933 | 234 |
| C1 | L2 | 0.8633 | 48.0506 | 0.7783 | 0.6165 | 0.3279 | 0.1160 | 0.5670 | 229 |
| C1 | L3 | 0.8945 | 55.3661 | 0.8384 | 0.6136 | 0.3567 | 0.1719 | 0.5945 | 269 |
| D1 | Original | 0.6836 | 29.5654 | 0.6322 | 0.6824 | 0.2992 | 0.0820 | 0.5104 | 278 |
| D1 | L1 | 0.6211 | 29.0486 | 0.7547 | 0.8447 | 0.3195 | 0.1740 | 0.4253 | 162 |
| D1 | L2 | 0.7500 | 36.1370 | 0.7500 | 0.9495 | 0.2981 | 0.0791 | 0.4430 | 287 |
| D1 | L3 | 0.5078 | 28.7574 | 0.4923 | 0.6636 | 0.2974 | 0.0727 | 0.4234 | 126 |
| E1 | Original | 0.9609 | 39.9064 | 0.9756 | 0.4783 | 0.3754 | 0.2207 | 0.3729 | 318 |
| E1 | L1 | 0.4375 | 26.9399 | 0.5893 | 0.4493 | 0.2963 | 0.0683 | 0.3192 | 168 |
| E1 | L2 | 0.4961 | 31.5013 | 0.5827 | 0.5408 | 0.2972 | 0.0706 | 0.4426 | 186 |
| E1 | L3 | 0.5664 | 40.9309 | 0.4966 | 0.5233 | 0.3037 | 0.0724 | 0.5514 | 237 |

## Initial Findings

The pyaesthetics analysis successfully processed all 20 screenshots.

Visual complexity was reduced substantially in several simplified outputs. In particular, Level 1 produced lower `VC_quadTree` scores than the Original for A1, B1, C1, D1, and E1.

However, the visual metrics did not follow a perfectly consistent Level 1 < Level 2 < Level 3 < Original ordering across all datasets.

For example, A1 Level 2 and Level 3 produced higher visual-complexity scores than the Original, while D1 Level 3 produced the lowest `VC_quadTree` score within that dataset.

The number of detected image regions also varied substantially across simplification levels. This indicates that simplification can change not only language but also the visual and structural composition of the webpage.

Symmetry, contrast, saturation, text-to-image ratio, and line ratio also varied across datasets and simplification levels.

These results show that visual simplification cannot be evaluated using a single metric or a fixed numerical ordering alone.

## Interpretation

The visual results provide supporting quantitative evidence for evaluating the effect of the tiered simplification prompts.

Level 1 generally reduced visual complexity, but lower visual complexity alone does not demonstrate successful simplification.

For example, a webpage may obtain a lower visual-complexity score because content, visual elements, or structure have been removed. Therefore, the pyaesthetics results must be interpreted together with semantic-preservation, structural-integrity, readability, and expert-evaluation evidence.

Metrics such as symmetry, text-to-image ratio, contrast, saturation, and line ratio should also not be interpreted as having a universally ideal higher or lower value.

Comparisons within the same dataset are more meaningful than comparisons between unrelated webpages because the screenshots differ in content, layout, and page length.

The pyaesthetics analysis is therefore used as supporting quantitative evidence rather than as an independent pass/fail classifier.

## Limitations

The screenshots have different webpage lengths and layouts. Some pyaesthetics metrics may therefore be affected by screenshot dimensions and total page content.

Comparisons within the same dataset are more meaningful than direct comparisons between unrelated webpages.

Some self-similarity metrics returned `NaN` values for certain screenshots. These values were not used as primary evaluation metrics.

Visual metrics do not directly measure aphasia accessibility and should be interpreted together with semantic-preservation and expert qualitative evaluation.