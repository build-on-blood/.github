# Misses log — root causes, not apologies

Every defect that reaches the main branch gets one line here with its
root-cause class. When a class repeats, it graduates into a blocking check in
the preflight harness (or the relevant automation) — a lesson that stays prose
will be missed again.

Classes:
- UNRUN-CHECKER — filed/merged without running the destination's own checker first
- INFERRED-CAUSE — stated a cause from a name/summary instead of the raw output
- STALE-SOURCE — repeated a claim from a state file or old read without re-verifying
- SECONDHAND-RELAY — relayed another report as fact before firsthand verification
- DIFF-FROM-TITLE — described a change from its title or framing instead of the diff itself

## Log

<!-- Add entries as: - YYYY-MM-DD — what happened, in one line. Class: X. Graduated: what gate now catches it. -->
