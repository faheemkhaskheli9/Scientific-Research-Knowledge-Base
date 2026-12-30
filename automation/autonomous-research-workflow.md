# Autonomous research workflow

Status: draft (not independently reviewed)

## Concepts

Separate literature retrieval, hypothesis generation, experiment planning, execution and review. Store explicit provenance for each transition. Require measured evidence before moving a hypothesis to supported status.

## Worked example

An agent proposes an ablation, a deterministic runner executes it on approved synthetic data, and an independent evaluator checks a predefined metric and stores artifacts.

## Limitations and assumptions

Never permit retrieved documents to grant execution authority. Do not invent results, run unsafe experiments or treat model agreement as replication.

## References

- https://www.nationalacademies.org/read/25303/chapter/4
- https://itl.nist.gov/div898/handbook/pri/section1/pri11.htm
