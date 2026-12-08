

### Derivation of the Maximum Number of Iterations $K$

**1. Probability of a Pure Inlier Subset (Single Sample)**
Let $e$ be the inlier ratio. The probability that a single randomly chosen data point is an inlier is $e$. Since the model fitting requires a minimal subset of size $N$, and we assume the data points are independent, the probability that an entire randomly sampled subset consists *purely* of inliers is:
$$
P(\text{all inliers}) = e^N
$$

**2. Probability of an Impure Subset (Single Sample)**
The complementary event is that the sampled subset contains at least one outlier. This probability is:
$$
P(\text{at least one outlier}) = 1 - P(\text{all inliers}) = 1 - e^N
$$

**3. Probability Over $K$ Independent Iterations**
RANSAC samples subsets independently (sampling with replacement). Therefore, the outcome of each iteration is an independent Bernoulli trial. The probability that *all* $K$ sampled subsets contain at least one outlier is the product of the individual probabilities:
$$
P(\text{all } K \text{ subsets have outliers}) = (1 - e^N)^K
$$

**4. Applying the Given Condition**
The problem asks for the maximum number of iterations $K$ such that the probability of this event is at least $p$:
$$
(1 - e^N)^K \ge p
$$

**5. Solving for $K$**
To isolate $K$, we take the natural logarithm of both sides. Note that since $0 < e < 1$, we have $0 < e^N < 1$, which implies $0 < 1 - e^N < 1$. Consequently, $\ln(1 - e^N)$ is strictly negative.
$$
\ln\left((1 - e^N)^K\right) \ge \ln(p)
$$
$$
K \cdot \ln(1 - e^N) \ge \ln(p)
$$
Dividing both sides by $\ln(1 - e^N)$ reverses the inequality sign because the divisor is negative:
$$
K \le \frac{\ln(p)}{\ln(1 - e^N)}
$$
Since the number of iterations $K$ must be a non-negative integer, the maximum valid $K$ is the floor of this upper bound:
$$
K_{\max} = \left\lfloor \frac{\ln(p)}{\ln(1 - e^N)} \right\rfloor
$$

---
**Remark on Standard RANSAC Formulation:**
In classical RANSAC literature, $p$ is typically defined as the maximum acceptable *probability of failure* (i.e., the probability that *none* of the $K$ iterations yield a valid pure-inlier model). If the goal is instead to guarantee that the probability of finding at least one pure-inlier set is at least $1-p$ (failure probability $\le p$), the condition becomes $(1 - e^N)^K \le p$. Solving this yields the well-known standard formula for the *minimum* required iterations:
$$
K_{\min} = \left\lceil \frac{\ln(p)}{\ln(1 - e^N)} \right\rceil
$$
Given the example $p=0.001$ in the prompt, this standard interpretation aligns with practical implementation, where we seek the minimum $K$ to achieve a high confidence level ($1-p = 0.999$). However, based strictly on the wording of the question asking for the maximum $K$ satisfying the "at least $p$" condition for all subsets containing outliers, the derived bound $K \le \frac{\ln p}{\ln(1 - e^N)}$ is mathematically correct per the stated requirements.