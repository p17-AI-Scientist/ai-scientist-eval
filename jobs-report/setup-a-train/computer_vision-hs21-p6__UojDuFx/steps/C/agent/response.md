

### 1. Prior Knowledge (Initialization)
**Description:** At the onset of tracking ($k=0$), the filter is initialized with an initial state estimate $\hat{x}_{0|0}$ and an initial uncertainty covariance $P_{0|0}$. These values encode our prior belief about the system's state (e.g., initial position, velocity) and the confidence in that belief before any sensor data is collected.
**Values Used:** $\hat{x}_{0|0}$, $P_{0|0}$.
**Rigorous Reasoning:** The Kalman filter is a recursive Bayesian estimator. Initialization establishes the prior distribution $\mathcal{N}(\hat{x}_{0|0}, P_{0|0})$. If domain knowledge is precise, $P_{0|0}$ is set small; if uncertain, it is set large to allow the filter to rapidly adapt during early measurements. This step guarantees that the recursion has a well-defined starting point for subsequent Bayesian updates.

### 2. Prediction
**Description:** Using the system's dynamic model, the filter propagates the previous posterior estimate forward in time to obtain an a priori prediction for the current time step $k$. This step anticipates where the target should be based on motion dynamics before accounting for new observations.
**Values Used:** $\hat{x}_{k-1|k-1}$, $P_{k-1|k-1}$, $\hat{x}_{k|k-1}$, $P_{k|k-1}$.
**Rigorous Reasoning:** Under linear Gaussian assumptions, the state propagates via the state transition matrix $F$ and accumulates process noise covariance $Q$. The prediction yields $\hat{x}_{k|k-1} = F\hat{x}_{k-1|k-1}$ and $P_{k|k-1} = F P_{k-1|k-1} F^\top + Q$. Mathematically, this projects the probability density function forward, intentionally increasing uncertainty ($P_{k|k-1} \succeq P_{k-1|k-1}$) to account for unmodeled dynamics and process noise. This creates a predictive prior that will be fused with the next measurement.

### 3. Update
**Description:** The filter incorporates the new measurement $y_k$ to correct the predicted state. This step computes the innovation (measurement residual), calculates the optimal fusion weight (Kalman gain), and adjusts both the state estimate and its uncertainty accordingly.
**Values Used:** $\hat{x}_{k|k-1}$, $P_{k|k-1}$, $y_k$, $\hat{x}_{k|k}$, $P_{k|k}$.
**Rigorous Reasoning:** The innovation $\nu_k = y_k - H\hat{x}_{k|k-1}$ represents the discrepancy between the predicted observation and the actual measurement. The Kalman gain $K_k$ is derived to minimize the posterior error covariance, optimally weighting the prediction against the measurement based on their relative uncertainties ($P_{k|k-1}$ vs. measurement noise $R$). The correction step $\hat{x}_{k|k} = \hat{x}_{k|k-1} + K_k \nu_k$ and $P_{k|k} = (I - K_k H)P_{k|k-1}$ fuses the likelihood of $y_k$ with the predictive prior. This step guarantees that the posterior uncertainty is strictly reduced (or unchanged) in observable directions, producing a statistically optimal estimate under Gaussian assumptions.

### 4. Estimation
**Description:** The output of the update step yields the final a posteriori state estimate $\hat{x}_{k|k}$ and its updated uncertainty $P_{k|k}$. This represents the best linear unbiased estimate (BLUE) of the system state at time $k$ given all measurements $\{y_1, \dots, y_k\}$.
**Values Used:** $\hat{x}_{k|k}$, $P_{k|k}$.
**Rigorous Reasoning:** By construction, $\hat{x}_{k|k}$ minimizes the mean squared error (MSE) among all linear estimators. The covariance $P_{k|k}$ quantifies the remaining uncertainty after data assimilation and serves as the statistical guarantee of the estimate's reliability. In computer vision tracking, $\hat{x}_{k|k}$ directly provides the refined target position/velocity, while $P_{k|k}$ can be used to adaptively scale tracking windows or trigger failure recovery when uncertainty grows beyond acceptable bounds.

### 5. Progressing Time Step
**Description:** The algorithm increments the time index ($k \leftarrow k+1$) and prepares for the next measurement cycle. The a posteriori estimates from the current step become the prior inputs for the next iteration.
**Values Used:** $k$, $\hat{x}_{k|k}$, $P_{k|k}$.
**Rigorous Reasoning:** Recursive filtering relies on the Markov property: the future state depends only on the current state, not the entire history. By setting $\hat{x}_{k|k}$ as the effective $\hat{x}_{k+1|k}$ input for the next prediction step, the Kalman filter maintains a closed-loop recursive structure. This eliminates the need to store the full measurement sequence, ensuring $O(1)$ memory and computational complexity per frame while continuously refining the tracking trajectory as new video frames arrive.