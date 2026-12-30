# Power and sample size planning

Status: draft (not independently reviewed)

## Concepts

Power is the probability of rejecting the null under a specified alternative and design. It depends on effect size, variance, test threshold, sample size and assumptions. Choose a meaningful effect before collecting data, and assess sensitivity across plausible values.

## Worked example

For a unit-variance normal mean with known variance, compare two-sided z-test rejection at n=25 and n=100 when true mean is 0.3. [Seeded power simulation](../simulations/power_ztest.py) illustrates the expected increase.

## Limitations and assumptions

The model assumes independent Gaussian draws and known variance. Post-hoc observed power is not a substitute for confidence intervals or design evaluation.

## Exercise

Run the simulation with different alternative means and compare with nominal alpha at mean zero.

## References

- https://itl.nist.gov/div898/handbook/pri/section1/pri11.htm
