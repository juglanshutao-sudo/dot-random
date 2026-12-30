# P379 字节合词试验场
Toy byte-level BPE on original synthetic en/zh/mixed with UTF8 byte baseline, not GPT tokenizer. 256 initial byte IDs; pair adjacent count overlaps, max frequency / integer tuple tie, merge nonoverlap left-to-right, stop freq<2; no normalization, pretokenization or sentence crossing. Apply ordered merges to new heldout; token bytes reconstruct exact Unicode. 16 train, 8 heldout generated sequentially from seeded LCG; shared template words and distinct sentence-ending IDs0–23, no duplicate complete sentence; not domain generalization. Count IDs, added expanded byte payload only, no claim compression ratio, speed, real tokenizer or model quota.
## Demand & verified references
- [Sennrich et al ACL2016](https://aclanthology.org/P16-1162/): subword training addresses open vocabulary/rare words.
- [HF BPE lesson](https://huggingface.co/learn/llm-course/en/chapter6/5): frequent pair selection and byte-level vocabulary.
- [RFC3629](https://www.rfc-editor.org/rfc/rfc3629.html): UTF8 bytes and reversibility.
## V0–V3
V0 red tests; V1 train, encode/decode; V2 visual token counts and raw export; V3 144 cases 12 seeds×3 profiles×4 budgets(0/8/24/48), Python independent Counter-based training and exact heldout reconstruction. Raw evidence/experiment.json.gz + originalSHA; node experiment.cjs; python oracle.py. Actual aggregated results:
en 0 n 12 train byte/token 4658 4658 heldout byte/token 2400 2400 mean vocab 256 mean added payload bytes 0
en 8 n 12 train byte/token 4658 3115 heldout byte/token 2400 1690 mean vocab 264 mean added payload bytes 20.5
en 24 n 12 train byte/token 4658 1543 heldout byte/token 2400 1057 mean vocab 280 mean added payload bytes 86.91666666666667
en 48 n 12 train byte/token 4658 670 heldout byte/token 2400 592 mean vocab 303.25 mean added payload bytes 278.9166666666667
zh 0 n 12 train byte/token 5484 5484 heldout byte/token 2748 2748 mean vocab 256 mean added payload bytes 0
zh 8 n 12 train byte/token 5484 3710 heldout byte/token 2748 1896 mean vocab 264 mean added payload bytes 20.75
zh 24 n 12 train byte/token 5484 1904 heldout byte/token 2748 1133 mean vocab 280 mean added payload bytes 85.91666666666667
zh 48 n 12 train byte/token 5484 774 heldout byte/token 2748 558 mean vocab 304 mean added payload bytes 255.75
mixed 0 n 12 train byte/token 6612 6612 heldout byte/token 3341 3341 mean vocab 256 mean added payload bytes 0
mixed 8 n 12 train byte/token 6612 5152 heldout byte/token 3341 2626 mean vocab 264 mean added payload bytes 25.333333333333332
mixed 24 n 12 train byte/token 6612 3619 heldout byte/token 3341 2014 mean vocab 280 mean added payload bytes 76.83333333333333
mixed 48 n 12 train byte/token 6612 2144 heldout byte/token 3341 1395 mean vocab 304 mean added payload bytes 170.83333333333334
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
