# Computational reproducibility

Status: draft (not independently reviewed)

## Concepts

Separate rerunning an analysis with its original inputs and methods from testing a finding using independent data or experiments. Record code revision, environment, seeds, input hashes and outputs.

## Worked example

Save a locked environment, dataset checksum and one command that regenerates a reported table. Run on a clean checkout and compare outputs.

## Limitations and assumptions

Matching results do not establish correctness. Some hardware or parallel computations are nondeterministic; document tolerances.

## References

- https://www.nationalacademies.org/read/25303/chapter/4
- https://www.nationalacademies.org/read/25303/chapter/8
