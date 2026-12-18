---
name: Bayesian linear regression weight vector prediction
description: In Bayesian linear regression, predictions are not made with a single deterministic weight vector but by integrating over the weight posterior.
type: reference
category: basic_information
keywords:
  - "Bayesian linear regression"
  - "weight posterior integration"
  - "deterministic weight vector false"
  - "prediction uncertainty"
  - "weight vector"
  - "Bayesian prediction"
usage_scenarios:
  - "Answering exam questions on Bayesian regression"
  - "Explaining weight uncertainty in predictions"
---
In Bayesian linear regression, using a single deterministic weight vector $w$ for a test point prediction $y^*$ is **false**.

**Why:** Bayesian inference treats the weights as random variables with a posterior distribution; predictions are obtained by integrating over this distribution, not by plugging in a point estimate.

**How to apply:** When discussing Bayesian predictions, emphasize that the predictive distribution accounts for weight uncertainty rather than using a fixed $w$.
