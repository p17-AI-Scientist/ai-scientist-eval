

To compute the required number of iterations $K$ in RANSAC, we proceed step-by-step using probability theory. Let $p$ denote the acceptable **probability of failure** (i.e., the maximum allowed probability that all $K$ sampled subsets contain at least one outlier). The standard RANSAC derivation follows:

**Step 1: Probability that a single sample is all inliers**
Let $e$ be the inlier ratio in the dataset. When sampling with replacement, each observation is independently drawn from the same distribution. The probability that a single randomly sampled observation is an inlier is $e$. Since a model requires $N$ points, the probability that an entire randomly chosen subset of size $N$ consists purely of inliers is:
$$w = e^N$$

**Step 2: Probability that a single sample contains at least one outlier**
The complement of the event "all $N$ points are inliers" is "at least one point is an outlier". Thus, the probability that a single sampled subset contains an outlier is:
$$1 - w = 1 - e^N$$

**Step 3: Probability that all $K$ sampled subsets contain at least one outlier**
RANSAC performs $K$ independent sampling trials (sampling with replacement ensures independence across iterations). The event that "outliers exist in all $K$ subsets" means that none of the $K$ trials resulted in a purely inlier set. By independence:
$$P(\text{all } K \text{ subsets contain an outlier}) = (1 - e^N)^K$$

**Step 4: Constraint on $K$ based on $p$**
We require this failure probability to be at most $p$:
$$(1 - e^N)^K \le p$$

**Step 5: Solve for $K$**
Take the natural logarithm of both sides. Note that $0 < e < 1 \implies 0 < e^N < 1 \implies 0 < 1 - e^N < 1$, so $\log(1 - e^N)$ is strictly negative:
$$K \log(1 - e^N) \le \log(p)$$

Divide by $\log(1 - e^N)$. Since we are dividing by a negative number, the inequality direction reverses:
$$K \ge \frac{\log(p)}{\log(1 - e^N)}$$

**Final Formula**
Since the number of iterations $K$ must be an integer, we take the ceiling:
$$\boxed{K = \left\lceil \frac{\log(p)}{\log(1 - e^N)} \right\rceil}$$

*Note: In practice, $p$ represents the allowed probability of failure (e.g., $p=0.001$ gives a $99.9\%$ confidence of finding a good model), which aligns with the standard RANSAC formulation. If the problem statement intended $p$ to be the success probability, the numerator would be $\log(1-p)$ instead.*