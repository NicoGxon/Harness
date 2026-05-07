# Feature [ID]: [Feature Name]

## Metadata
- **State:** [pending | in_progress | review | done]
- **Creation Date:** [YYYY-MM-DD]
- **Closing Date:** [YYYY-MM-DD or N/A]
- **Tester Iterations:** 0
- **Coder Iterations:** 0

---

## 1. Definition and Requirements (Filled by @orchestrator — Phase 1)

- **Description:** [What exactly this feature does and its objective in the system]
- **Acceptance Criteria:**
  - [ ] [Condition 1]
  - [ ] [Condition 2]
- **Hexagonal Layer:** [domain / application / infrastructure / interfaces — where it fits]
- **Expected files to create/modify:**
  - `app/...`
  - `tests/...`

---

## 2. TESTER PLAN — For @tester (Phase 2)

> **ACCESS: Only @tester and @orchestrator. @coder DOES NOT read this section.**

### Functionalities to Cover with Tests
- [ ] [Functionality 1]
- [ ] [Functionality 2]

### Happy Paths
- [Description of the correct flow]

### Expected Error Cases
- [What invalid inputs it must handle]
- [What exceptions it must throw and when]

### Edge Cases
- [Empty, null, extreme values]

### Exact Scope — What NOT to Test
- [What falls outside this PR/feature]

---

## 3. CODER PLAN — For @coder (Phase 4, updated with approved tests)

> **ACCESS: Only @coder and @orchestrator. @tester DOES NOT read this section.**

### What to Implement
- [List of functions/classes to create]

### Expected Signatures
```python
# Interface/signature of each expected function or class
def function_name(param: type) -> return_type:
    ...
```

### Technical Constraints
- Allowed libraries: [list]
- Patterns to follow: [reference to docs/arquitectura_hexagonal.md]
- Required environment variables: [if applicable]

### Tests Validated by the User (copied from Plan A)
```python
# Content of the tests that this code must make pass
# (copied here by the @orchestrator, there is no access to tests/ for @coder)
```

### Orchestrator Notes
- [Additional clarifications about the tests if needed]

---

## 4. REVIEWER PLAN — For @reviewer (Phase 6, built by @orchestrator)

> **ACCESS: Only @reviewer and @orchestrator.**

### Test Execution Report
```
Result of: bash scripts/check.sh
[Paste full pytest output here]

Tests passed: [N]
Tests failed: [N]
```

### Files Created/Modified by @coder
- `app/...` — [brief description]
- `app/...` — [brief description]

### Implementation Decisions of the @coder
- [What was decided and why]

### Assumptions of the @coder
- [What was assumed that was not specified]

---

## 5. Implementation Log (Updated upon completion)

*This section details the reality of the code once programmed.*

### Entities and Functions
- **File:** `app/path/file.py`
  - **`function_name(param: type) -> return_type`**
    - **Responsibility:** [What it does]
    - **Dependencies:** [Who it calls]

### Final Verification
- **@reviewer Verdict:** [APPROVED | MINOR_FIX | MAJOR_FIX]
- **Total tester iterations:** [N]
- **Total coder iterations:** [N]
- **Result of check():** [Description]

## 6. Log of Decisions and Blockers
- **Technical Decisions:** [e.g.: "In-memory SQLite was used for integration tests because..."]
- **Issues Found:** [e.g.: "Circular dependency conflict between X and Y. Resolved by moving Z to domain/ports/"]
