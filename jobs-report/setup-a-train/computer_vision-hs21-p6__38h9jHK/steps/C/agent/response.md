

### Step 1: Prior Knowledge (Initialization)
**Description:** Before processing any measurements, the filter requires an initial probabilistic belief about the system state and its uncertainty.
**Values Used:** $\hat{x}_{0|0}$ (initial state estimate), $P_{0|0}$ (initial covariance). At iteration $k=1$, these establish the baseline prior.
**Rigorous Reasoning:** The Kalman filter is a recursive Bayesian estimator that computes $p(x_k|y_{1:k})$ iteratively. Initialization defines the starting posterior distribution. While $\hat{x}_{0|0}$ and $P_{0|0}$ influence transient convergence speed, the filter's optimality emerges asymptotically. A well-chosen $P_{0|0}$ that reflects genuine initial uncertainty prevents the filter from overconfidently rejecting early valid measurements, ensuring stable initialization of the recursive estimation loop.

### Step 2: Prediction (Time Update)
**Description:** The filter projects the previous posterior forward in time using the system dynamics model to generate an a priori estimate before the current measurement $y_k$ is observed.
**Values Used:** Inputs: $\hat{x}_{k-1|k-1}$ and $P_{k-1|k-1}$. Outputs: $\hat{x}_{k|k-1}$ (predicted state) and $P_{k|k-1}$ (predicted uncertainty). The time index advances from $k-1$ to $k$.
**Rigorous Reasoning:** By propagating the mean and covariance through the linear state-transition equation, the filter accounts for known motion and process noise. The notation $P_{k|k-1}$ explicitly denotes uncertainty conditioned on information up to $k-1$ but evaluated at time $k$. This step inevitably increases uncertainty (positive semi-definite growth) due to process noise, expanding the confidence region. The predicted state $\hat{x}_{k|k-1}$ serves as the model-driven hypothesis that will later be corrected by $y_k$.

### Step 3: Update (Measurement Incorporation)
**Description:** The predicted state is compared with the new measurement $y_k$ to compute an innovation (residual), which is then weighted by the Kalman gain to correct the prediction.
**Values Used:** $\hat{x}_{k|k-1}$, $P_{k|k-1}$, and $y_k$. The innovation is $\nu_k = y_k - H\hat{x}_{k|k-1}$.
**Rigorous Reasoning:** This step resolves the conflict between model prediction and sensor observation. The Kalman gain $K_k$ is derived analytically to minimize the posterior error covariance, acting as an optimal confidence ratio between the predicted uncertainty $P_{k|k-1}$ and measurement noise covariance $R$. If $y_k$ is highly trusted (low $R$), $K_k$ upweights the innovation; if the prediction is more certain (large $P_{k|k-1}$), $K_k$ downweights it. This ensures a statistically optimal fusion of prior knowledge and empirical data.

### Step 4: Estimation (Posterior Computation)
**Description:** The filter computes the optimal a posteriori state estimate and its associated covariance by fusing the prediction and the updated innovation.
**Values Used:** $\hat{x}_{k|k} = \hat{x}_{k|k-1} + K_k \nu_k$, $P_{k|k} = (I - K_k H)P_{k|k-1}$. These represent the refined state and reduced uncertainty at step $k$.
**Rigorous Reasoning:** This step completes the Bayesian update $p(x_k|y_{1:k}) \propto p(y_k|x_k)p(x_k|y_{1:k-1})$, yielding the minimum mean square error (MMSE) estimate $\hat{x}_{k|k}$. Mathematically, $P_{k|k} \preceq P_{k|k-1}$ (in the positive semi-definite sense), rigorously proving that incorporating $y_k$ reduces uncertainty. The output $\hat{x}_{k|k}$ and $P_{k|k}$ constitute the filter's optimal estimate for the current time step and become the authoritative prior for the next iteration.

### Step 5: Progressing Time Step (Recursion)
**Description:** The time index is incremented, and the posterior from step $k$ is fed back into the prediction phase for step $k+1$, enabling continuous online processing.
**Values Used:** $\hat{x}_{k|k}$ and $P_{k|k}$ are carried forward as the baseline for the next cycle. The iteration index updates $k \leftarrow k+1$, transforming outputs into $\hat{x}_{k|k}$ and $P_{k|k}$ (which become $\hat{x}_{k+1|k}$ and $P_{k+1|k}$ after the next prediction).
**Rigorous Reasoning:** Real-time tracking demands a Markovian recursive structure that avoids reprocessing historical data $y_{1:k}$. By treating the current posterior as the prior for the next step, the filter maintains constant computational complexity $O(d^3)$ per iteration (where $d$ is the state dimension). This progression ensures causal, streaming estimation while preserving optimality under the assumptions of linearity, Gaussian noise, and known system dynamics.