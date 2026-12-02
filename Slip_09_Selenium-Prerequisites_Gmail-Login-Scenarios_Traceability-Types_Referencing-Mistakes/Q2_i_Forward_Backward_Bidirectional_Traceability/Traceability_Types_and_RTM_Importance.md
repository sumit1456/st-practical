# Traceability – Forward, Backward and Bi-directional

| Type | Direction | Meaning | Purpose / Example |
|---|---|---|---|
| **Forward traceability** | Requirements → Test cases | Each requirement is mapped to the test cases that verify it | Ensures **every requirement is covered** by tests. e.g. REQ-01 "Register Patient" → TC_REG_01, TC_REG_02 |
| **Backward (reverse) traceability** | Test cases → Requirements | Each test case is traced back to the requirement it validates | Ensures **no unnecessary/extra test cases** (no gold-plating); every test has a purpose. e.g. TC_APT_05 → REQ-02 |
| **Bi-directional traceability** | Both ways | Combination of forward and backward tracing | Complete coverage and impact analysis in both directions; defects can also be traced to requirements |

```
Requirement  <------------>  Test Case  <------------>  Defect
        (forward ->)   (<- backward)
```

## Importance of RTM in ensuring requirement coverage
- Shows which requirements have test cases and which are **not covered** (coverage % = mapped ÷ total × 100).
- Helps identify **gaps** early so that new test cases can be written.
- Supports **impact analysis** – when a requirement changes, the affected test cases are known immediately.
- Tracks **test execution status** and defects per requirement (progress reporting).
- Avoids redundant/orphan test cases.
- Gives stakeholders confidence and is evidence for audits and sign-off.
