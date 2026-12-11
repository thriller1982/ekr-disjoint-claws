# Bounded diagnostic runs

All three scripts exited successfully using Python 3.14 on 2026-12-11. The scripts use the Python standard library. Run them from the package root.

```text
python -B checks/verify_fhk_p3_exact_orbit_counts.py
Exact actual rank instances through m=8: 299189 independent sets

python -B checks/verify_claw_completion_and_thresholds.py
PASS: 18335 real trace completion and local monotonicity checks

python -B checks/audit_critical_cases.py
Smallest mixed triangle: star=24, envelope=19, I_q=6, I_q+1=11, W=2, w1=1
PASS: 96 critical claw instances, 128 triangle envelopes
PASS: 3384 circle profiles and 120240 admissible arcs for m <= 32
```

The first program checks exact orbit and completion counts, inverse-compression witnesses and sample shifted families. The second checks the completion formula and local monotonicity for equal and unequal claws through six components. The third checks the proxy top layer, the star differences, the triangle envelopes, and the circular matching profiles. The uniform arguments are in the [preprint](../PREPRINT.md).
