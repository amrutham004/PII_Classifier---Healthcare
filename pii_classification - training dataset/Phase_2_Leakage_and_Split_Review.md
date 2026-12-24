# Phase 2 leakage and split review

This split is a proposed evaluation design. Partition assignments refer to the current examples CSV, in record order after the header. Source SHA-256 is `e5f5fa046e737112b07196066a7e3fc4b55b2adcc20e7a7fbbfd139e9cebe446`.

## Why the original group grew

The original rule links all source originals that share a case-folded spelling and applies those links transitively. There are 171 shared case-folded spellings. The largest connected component has 139 original names, 7,616 examples and 50 category values including Unresolved. The remaining 3,925 examples cannot accommodate a balanced split if the entire component is held intact. Putting it in training leaves Employment Information and Indirect Personal Identifier absent from both holdouts.

Example chain: `aadhaar_number` → `a` → `appointment_date` → `dt` → `payment_date` → `p` → `passport_number`.

## Proposed split

1. Lowercase with Unicode case folding and remove non-alphanumeric separators for spelling comparisons. Reserve all spellings owned by more than one original in a separate diagnostic pool. This reserves 981 examples across 167 normalized spellings. The pool shares original concepts with the primary split and is for ambiguity diagnostics, so it cannot serve as an independent generalisation test.
2. Keep each original and its blank-description copies together. Join original groups when they share the same case-folded description after whitespace normalization. Nine descriptions required grouping.
3. Assign groups using category-aware allocation with a 70/15/15 row target and seed 42. Digital Activity Information has two remaining independent groups, assigned to training and test. This leaves validation at 52 categories.
4. Verify zero overlap in original names, normalized spellings, non-empty normalized descriptions and split groups across the three partitions. Exclude Unresolved from primary category scores and track it as ambiguity separately.

| Partition | Rows | Described | Blank | With taxonomy label | Categories | Groups |
|---|---:|---:|---:|---:|---:|---:|
| train | 7276 | 3638 | 3638 | 7216 | 53 | 473 |
| validation | 1556 | 778 | 778 | 1538 | 52 | 114 |
| test | 1728 | 864 | 864 | 1718 | 53 | 115 |

## Limits before training

The allocation uses all candidate metadata, including records with unresolved eligibility, historical label conflicts and type flags. Category availability in the manifest means that a taxonomy label exists. Training eligibility and suitability for scoring still depend on source review. After eligibility decisions, filter or rebuild, recheck overlap under the actual model preprocessing, and freeze the final test set. Nearly identical paraphrases and semantic overlap require source review beyond exact normalized comparisons.

Twenty-six categories have only one independent test group among rows with a taxonomy label. Report this support alongside per-category scores. Fit text preprocessing and any rebalancing on training rows only. Use original names, group IDs, review flags, and derived protection labels for provenance and evaluation bookkeeping. Model features must be available at inference.
