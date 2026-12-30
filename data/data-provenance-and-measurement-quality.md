# Data provenance and measurement quality

Status: draft (not independently reviewed)

## Concepts

Describe units, acquisition, transformations, missing-value policy, consent or access restrictions and version lineage. Store raw observations separately from derived artifacts and retain audit metadata.

## Worked example

Log sensor calibration version, timestamp timezone and units, then derive a normalized feature file with input hashes rather than overwriting originals.

## Limitations and assumptions

A hash verifies file identity, not accuracy. Privacy, consent and licensing may prohibit distributing raw records.

## References

- https://www.nationalacademies.org/read/25303/chapter/4
