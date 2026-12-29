# P18 · independent numerical / algorithmic review (Dot root)

- Candidate: 0.1.1; entry SHA-256 `d2497d0cb146fe86fd6a9d74dfbc688d47d8b001ca67859b3846eae92515b846`.
- Result: **PASS**.
- Scope: independent oracle generated separately from author tests. Model/oracle evidence is not alone proof of browser UX or real-world applicability; batch browser checks are separate.
- Test script: `exploration-check.cjs`.

```text
5 independent covariance and Monte Carlo cases plus cancellation/bounds passed
```

Actual browser regression (`empty-check.py P18`): blank lower limit rejected and CSV export disabled; explicit zero allowed, no stale output. PASS.
