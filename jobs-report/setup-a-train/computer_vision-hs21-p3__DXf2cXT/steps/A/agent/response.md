

Here is the complete answer formatted as requested:

```markdown
# Model Fitting: RANSAC Iteration Bound Derivation

## Notation and Setup
- Let $N$ be the minimum number of points required to fit the model.
- Let $e$ be the inlier ratio, i.e., the probability that a randomly selected observation is an inlier ($0 < e < 1$).
- Let $K$ be the total number of iterations (random subsets sampled).
- Let $p$ be the given probability threshold.
- Sampling is performed independently with replacement.

## Step-by-Step Derivation

### Step 1: Probability that a single subset consists entirely of inliers
Since each point is sampled independently with replacement, the probability that a single point is an inlier is $e$. For a subset of size $N$, the probability that all $N$ selected points are inliers is:
$$
P_{\text{all inliers}} = e^N
$$

### Step 2: Probability that a single subset contains at least one outlier
This is the complement of the event in Step 1:
$$
P_{\text{at least one outlier}} = 1 - P_{\text{all inliers}} = 1 - e^N
$$

### Step 3: Probability that all $K$ sampled subsets contain at least one outlier
Because sampling is done with replacement, each of the $K$ iterations constitutes an independent Bernoulli trial. The probability that the condition "contains at least one outlier" holds simultaneously for all $K$ trials is the product of their individual probabilities:
$$
P_{\text{all subsets have outlier}} = \left(1 - e^N\right)^K
$$

### Step 4: Enforce the probability constraint and solve for $K$
We are given that we require this joint probability to be at least $p$:
$$
\left(1 - e^N\right)^K \ge p
$$
Taking the logarithm (natural or base-10, the base does not change the inequality direction as long as it is $>1$) on both sides:
$$
\log\left(\left(1 - e^N\right)^K\right) \ge \log p
$$
$$
K \cdot \log(1 - e^N) \ge \log p
$$
Observe that $0 < e < 1 \implies 0 < e^N < 1 \implies 0 < 1 - e^N < 1$. Therefore, $\log(1 - e^N) < 0$. Dividing both sides by $\log(1 - e^N)$ reverses the inequality:
$$
K \le \frac{\log p}{\log(1 - e^N)}
$$

### Step 5: Maximum Integer Iterations
Since $K$ must be a non-negative integer, we take the floor of the right-hand side to obtain the maximum number of iterations satisfying the condition:
$$
K_{\max} = \left\lfloor \frac{\log p}{\log(1 - e^N)} \right\rfloor
$$

## Final Formula
The maximum number of iterations $K$ such that with probability at least $p$ all sampled subsets contain at least one outlier is:
$$
\boxed{K_{\max} = \left\lfloor \frac{\log p}{\log(1 - e^N)} \right\rfloor}
$$

---
*Note on Convention:* In standard RANSAC literature, $p$ is often defined as the desired *confidence level* for finding at least one all-inlier model (typically $p \approx 0.99$). In that complementary formulation, the success probability is $1 - (1-e^N)^K \ge p$, which yields $K \ge \frac{\log(1-p)}{\log(1-e^N)}$. The derivation above strictly follows the wording of the problem, where $p$ represents the lower bound on the probability that *every* sampled subset contains an outlier.
```