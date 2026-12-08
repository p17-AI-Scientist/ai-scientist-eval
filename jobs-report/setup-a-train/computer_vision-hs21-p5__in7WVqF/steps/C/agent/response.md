

```markdown
## Question C: First Iteration of K-means Clustering

**Given:**
- **Dataset ($\mathcal{X}$):**
  - $P_1 = (3,1)$
  - $P_2 = (3,2)$
  - $P_3 = (4,1)$
  - $P_4 = (4,2)$
  - $P_5 = (1,3)$
  - $P_6 = (1,4)$
- **Initial Centroids ($\mathcal{C}^{(0)}$):**
  - $\mu_1 = (0,4)$
  - $\mu_2 = (3,3)$
- **Number of Clusters:** $K=2$

**Process:**
The first iteration consists of two steps: the **Assignment Step** and the **Update Step**.

### 1. Assignment Step
We assign each point to the cluster with the nearest centroid. We calculate the squared Euclidean distance $d^2(\mathbf{x}, \mu_k) = \|\mathbf{x} - \mu_k\|^2$ for each point to both centroids.

**Calculations:**

1.  **Point $P_1(3,1)$:**
    -   $d^2(P_1, \mu_1) = (3-0)^2 + (1-4)^2 = 3^2 + (-3)^2 = 9 + 9 = 18$
    -   $d^2(P_1, \mu_2) = (3-3)^2 + (1-3)^2 = 0^2 + (-2)^2 = 0 + 4 = 4$
    -   Since $4 < 18$, assign $P_1$ to **Cluster 2**.

2.  **Point $P_2(3,2)$:**
    -   $d^2(P_2, \mu_1) = (3-0)^2 + (2-4)^2 = 3^2 + (-2)^2 = 9 + 4 = 13$
    -   $d^2(P_2, \mu_2) = (3-3)^2 + (2-3)^2 = 0^2 + (-1)^2 = 0 + 1 = 1$
    -   Since $1 < 13$, assign $P_2$ to **Cluster 2**.

3.  **Point $P_3(4,1)$:**
    -   $d^2(P_3, \mu_1) = (4-0)^2 + (1-4)^2 = 4^2 + (-3)^2 = 16 + 9 = 25$
    -   $d^2(P_3, \mu_2) = (4-3)^2 + (1-3)^2 = 1^2 + (-2)^2 = 1 + 4 = 5$
    -   Since $5 < 25$, assign $P_3$ to **Cluster 2**.

4.  **Point $P_4(4,2)$:**
    -   $d^2(P_4, \mu_1) = (4-0)^2 + (2-4)^2 = 4^2 + (-2)^2 = 16 + 4 = 20$
    -   $d^2(P_4, \mu_2) = (4-3)^2 + (2-3)^2 = 1^2 + (-1)^2 = 1 + 1 = 2$
    -   Since $2 < 20$, assign $P_4$ to **Cluster 2**.

5.  **Point $P_5(1,3)$:**
    -   $d^2(P_5, \mu_1) = (1-0)^2 + (3-4)^2 = 1^2 + (-1)^2 = 1 + 1 = 2$
    -   $d^2(P_5, \mu_2) = (1-3)^2 + (3-3)^2 = (-2)^2 + 0^2 = 4 + 0 = 4$
    -   Since $2 < 4$, assign $P_5$ to **Cluster 1**.

6.  **Point $P_6(1,4)$:**
    -   $d^2(P_6, \mu_1) = (1-0)^2 + (4-4)^2 = 1^2 + 0^2 = 1 + 0 = 1$
    -   $d^2(P_6, \mu_2) = (1-3)^2 + (4-3)^2 = (-2)^2 + 1^2 = 4 + 1 = 5$
    -   Since $1 < 5$, assign $P_6$ to **Cluster 1**.

**Cluster Memberships:**
-   $\text{Cluster}_1 = \{ (1,3), (1,4) \}$
-   $\text{Cluster}_2 = \{ (3,1), (3,2), (4,1), (4,2) \}$

### 2. Update Step
We calculate the new centroids $\mu_k^{(1)}$ by taking the mean of the coordinates of all points assigned to each cluster.

**Calculations:**

1.  **New Centroid $\mu_1^{(1)}$ for Cluster 1:**
    $$
    \mu_1^{(1)} = \frac{1}{2} \left( (1,3) + (1,4) \right) = \left( \frac{1+1}{2}, \frac{3+4}{2} \right) = (1, 3.5)
    $$

2.  **New Centroid $\mu_2^{(1)}$ for Cluster 2:**
    $$
    \mu_2^{(1)} = \frac{1}{4} \left( (3,1) + (3,2) + (4,1) + (4,2) \right)
    $$
    $$
    x\text{-component}: \frac{3+3+4+4}{4} = \frac{14}{4} = 3.5
    $$
    $$
    y\text{-component}: \frac{1+2+1+2}{4} = \frac{6}{4} = 1.5
    $$
    $$
    \mu_2^{(1)} = (3.5, 1.5)
    $$

### Final Result
The updated centroids for the next iteration are:
-   $\mu_1^{(1)} = (1, 3.5)$
-   $\mu_2^{(1)} = (3.5, 1.5)$
```