ELECTRICITY BILL kWh VERIFICATION — SOP
=========================================

STEP 1 — Extract readings
  - Active Range START:  __________
  - Active Range END:    __________
  - CT multiplier (if incomer/CT meter): ×____ (default 1)

STEP 2 — Calculate actual consumption
  Actual kWh = (END − START) × CT

STEP 3 — Extract billed units
  - Single-rate (HS/LS) bill: use HS Units
  - TOU bill (Off-Peak/Peak/Standard): SUM all three
  Total Billed kWh =  __________

STEP 4 — Compare
  Difference = Actual − Billed
  Pass if |Difference| ≤ 2 kWh
  Fail if |Difference| > 2 kWh

STEP 5 — Arithmetic check (optional)
  For each energy line: Units × Rate = Amount ✓
  Sub Total + VAT = Total ✓

OUTPUT
  Site: __________
  Actual: ____ kWh | Billed: ____ kWh | Diff: ____ kWh
  Verdict: PASS / FAIL

NOTES
  - CT-metered incomers often use ×10 or ×250 scaling —
    confirm with utility. Compare ratio across months
    (billed ÷ raw diff should be stable).
  - Whole-number meter readings justify ±1–2 kWh tolerance.
