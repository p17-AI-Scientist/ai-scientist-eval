

## K-means Clustering: First Iteration Process

**Initialization:**
We are given 6 points and 2 initial centroids.
- Points: $P = \{p_1, \dots, p_6\}$
  - $p_1 = (3,1)$
  - $p_2 = (3,2)$
  - $p_3 = (4,1)$
  - $p_4 = (4,2)$
  - $p_5 = (1,3)$
  - $p_6 = (1,4)$
- Initial Centroids: $\mu_1 = (0,4)$, $\mu_2 = (3,3)$

The first iteration of K-means consists of two steps: **Assignment** and **Update**.

### Step 1: Assignment Step
In this step, each point $p_i$ is assigned to the cluster $k$ whose centroid $\mu_k$ is closest. We calculate the squared Euclidean distance $d^2(p, \mu) = (x_p - x_\mu)^2 + (y_p - y_\mu)^2$ for each point to both centroids.

**Distances to $\mu_1 = (0,4)$:**
- $d^2(p_1, \mu_1) = (3-0)^2 + (1-4)^2 = 9 + 9 = 18$
- $d^2(p_2, \mu_1) = (3-0)^2 + (2-4)^2 = 9 + 4 = 13$
- $d^2(p_3, \mu_1) = (4-0)^2 + (1-4)^2 = 16 + 9 = 25$
- $d^2(p_4, \mu_1) = (4-0)^2 + (2-4)^2 = 16 + 4 = 20$
- $d^2(p_5, \mu_1) = (1-0)^2 + (3-4)^2 = 1 + 1 = 2$
- $d^2(p_6, \mu_1) = (1-0)^2 + (4-4)^2 = 1 + 0 = 1$

**Distances to $\mu_2 = (3,3)$:**
- $d^2(p_1, \mu_2) = (3-3)^2 + (1-3)^2 = 0 + 4 = 4$
- $d^2(p_2, \mu_2) = (3-3)^2 + (2-3)^2 = 0 + 1 = 1$
- $d^2(p_3, \mu_2) = (4-3)^2 + (1-3)^2 = 1 + 4 = 5$
- $d^2(p_4, \mu_2) = (4-3)^2 + (2-3)^2 = 1 + 1 = 2$
- $d^2(p_5, \mu_2) = (1-3)^2 + (3-3)^2 = 4 + 0 = 4$
- $d^2(p_6, \mu_2) = (1-3)^2 + (4-3)^2 = 4 + 1 = 5$

**Assignment Decisions:**
Comparing distances for each point ($p_i$ is assigned to $\mu_k$ if $d^2(p_i, \mu_k)$ is minimal):
- $p_1(3,1)$: $18 > 4 \implies$ Assigned to Cluster 2
- $p_2(3,2)$: $13 > 1 \implies$ Assigned to Cluster 2
- $p_3(4,1)$: $25 > 5 \implies$ Assigned to Cluster 2
- $p_4(4,2)$: $20 > 2 \implies$ Assigned to Cluster 2
- $p_5(1,3)$: $2 < 4 \implies$ Assigned to Cluster 1
- $p_6(1,4)$: $1 < 5 \implies$ Assigned to Cluster 1

**Resulting Clusters ($S_k$):**
- $S_1 = \{p_5, p_6\} = \{(1,3), (1,4)\}$
- $S_2 = \{p_1, p_2, p_3, p_4\} = \{(3,1), (3,2), (4,1), (4,2)\}$

### Step 2: Update Step
In this step, we recalculate the centroids by computing the mean of the points assigned to each cluster. The new centroid $\mu_k'$ is defined as:
$$
\mu_k' = \frac{1}{|S_k|} \sum_{p \in S_k} p
$$

**Update for Cluster 1 ($S_1$):**
$$
\mu_1' = \text{mean}\{(1,3), (1,4)\} = \left( \frac{1+1}{2}, \frac{3+4}{2} \right) = (1, 3.5)
$$

**Update for Cluster 2 ($S_2$):**
$$
\mu_2' = \text{mean}\{(3,1), (3,2), (4,1), (4,2)\} = \left( \frac{3+3+4+4}{4}, \frac{1+2+1+2}{4} \right) = \left( \frac{14}{4}, \frac{6}{4} \right) = (3.5, 1.5)
$$

### Final State
After the first iteration, the updated centroids are:
- $\mu_1' = (1, 3.5)$
- $\mu_2' = (3.5, 1.5)$