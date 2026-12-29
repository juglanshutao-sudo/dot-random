# P27 · independent numerical / algorithmic review (Dot root)

- Candidate: 0.1.1; entry SHA-256 `3c97accc414ed2d3bf5f4c593202ba7af129bad433041bf92df9ca8b1b7beae5`.
- Result: **PASS**.
- Scope: independent oracle generated separately from author tests. Model/oracle evidence is not alone proof of browser UX or real-world applicability; batch browser checks are separate.
- Test script: `exploration-check.cjs`.

```text
300 independent W3C-ratio/feasibility cases; 210 paired repairs; HSL RGB displacement larger in 109 of these
```

Also rechecked the corrected real browser flow (`empty-check.py P27`): clearing seed, running the experiment, and observing that export remains disabled, then explicitly entering zero and rerunning and verifying export becomes enabled. No page errors. PASS.
