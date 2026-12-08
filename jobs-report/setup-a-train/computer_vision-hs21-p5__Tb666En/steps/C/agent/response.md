

### First Iteration of K-means Clustering

**Input Data:**
*   **Points ($P$):** $P_1(3,1), P_2(3,2), P_3(4,1), P_4(4,2), P_5(1,3), P_6(1,4)$
*   **Initial Centroids ($C$):** $C_1 = (0,4)$, $C_2 = (3,3)$
*   **Number of Clusters ($k$):** 2

The first iteration of K-means consists of two main steps: **Assignment** (calculating distances and assigning points to the nearest centroid) and **Update** (recalculating the centroid of each cluster).

---

### Step 1: Assignment
For each point $P_i$, we calculate the squared Euclidean distance to each centroid $C_j$:
$$ d(P_i, C_j) = (x_i - x_j)^2 + (y_i - y_j)^2 $$
Points are assigned to the cluster with the smallest distance.

**Calculations:**

*   **$P_1(3,1)$:**
    *   $d(P_1, C_1) = (3-0)^2 + (1-4)^2 = 9 + 9 = 18$
    *   $d(P_1, C_2) = (3-3)^2 + (1-3)^2 = 0 + 4 = 4$
    *   **Assignment:** $P_1 \in C_2$ (since $4 < 18$)

*   **$P_2(3,2)$:**
    *   $d(P_2, C_1) = (3-0)^2 + (2-4)^2 = 9 + 4 = 13$
    *   $d(P_2, C_2) = (3-3)^2 + (2-3)^2 = 0 + 1 = 1$
    *   **Assignment:** $P_2 \in C_2$ (since $1 < 13$)

*   **$P_3(4,1)$:**
    *   $d(P_3, C_1) = (4-0)^2 + (1-4)^2 = 16 + 9 = 25$
    *   $d(P_3, C_2) = (4-3)^2 + (1-3)^2 = 1 + 4 = 5$
    *   **Assignment:** $P_3 \in C_2$ (since $5 < 25$)

*   **$P_4(4,2)$:**
    *   $d(P_4, C_1) = (4-0)^2 + (2-4)^2 = 16 + 4 = 20$
    *   $d(P_4, C_2) = (4-3)^2 + (2-3)^2 = 1 + 1 = 2$
    *   **Assignment:** $P_4 \in C_2$ (since $2 < 20$)

*   **$P_5(1,3)$:**
    *   $d(P_5, C_1) = (1-0)^2 + (3-4)^2 = 1 + 1 = 2$
    *   $d(P_5, C_2) = (1-3)^2 + (3-3)^2 = 4 + 0 = 4$
    *   **Assignment:** $P_5 \in C_1$ (since $2 < 4$)

*   **$P_6(1,4)$:**
    *   $d(P_6, C_1) = (1-0)^2 + (4-4)^2 = 1 + 0 = 1$
    *   $d(P_6, C_2) = (1-3)^2 + (4-3)^2 = 4 + 1 = 5$
    *   **Assignment:** $P_6 \in C_1$ (since $1 < 5$)

**Resulting Clusters:**
*   **Cluster 1 ($S_1$):** $\{P_5, P_6\} = \{(1,3), (1,4)\}$
*   **Cluster 2 ($S_2$):** $\{P_1, P_2, P_3, P_4\} = \{(3,1), (3,2), (4,1), (4,2)\}$

---

### Step 2: Update
The new centroids are calculated as the arithmetic mean of the coordinates of the points assigned to each cluster.

**New Centroid $C_1'$:**
$$ C_1' = \text{mean}(S_1) = \left( \frac{1+1}{2}, \frac{3+4}{2} \right) = (1, 3.5) $$

**New Centroid $C_2'$:**
$$ C_2' = \text{mean}(S_2) = \left( \frac{3+3+4+4}{4}, \frac{1+2+1+2}{4} \right) = \left( \frac{14}{4}, \frac{6}{4} \right) = (3.5, 1.5) $$

---

### Final Result
After the first iteration, the cluster assignments and new centroids are:
*   **Cluster 1:** Points $\{(1,3), (1,4)\}$, New Centroid $(1, 3.5)$
*   **Cluster 2:** Points $\{(3,1), (3,2), (4,1), (4,2)\}$, New Centroid $(3.5, 1.5)$