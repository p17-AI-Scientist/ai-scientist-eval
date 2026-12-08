

**Prior Knowledge**  
*Description:* The Kalman filter is initialized by encoding an initial Bayesian belief about the system state before any measurements are observed. This step establishes the starting point for the recursive estimation process. In practice, this often comes from domain knowledge, manual initialization, or a preliminary calibration.  
*Values used:* The initial state estimate $\hat{x}_{0|0}$ and the initial uncertainty matrix $P_{0|0}$ are specified. A large $P_{0|0}$ indicates low confidence in the initial guess, causing the filter to rely heavily on early measurements. These values serve as the base case for the recursion at $k=0$.

**Prediction**  
*Description:* This step propagates the current belief forward in time to the current time index $k$, based on the system's dynamic model. It accounts for the evolution of the state and the accumulation of process noise, effectively forecasting where the state should be before incorporating new sensor data.  
*Values used:* Takes the posterior from the previous step, $\hat{x}_{k-1|k-1}$ and $P_{k-1|k-1}$, and applies the state transition model to compute the predicted state $\hat{x}_{k|k-1}$ and the predicted uncertainty $P_{k|k-1}$. The uncertainty $P_{k|k-1}$ is strictly larger than $P_{k-1|k-1}$ (in the positive semi-definite sense) due to the addition of process noise covariance. This predicted pair forms the *prior* for the measurement update.

**Update**  
*Description:* The update step fuses the predicted state with the actual sensor observation $y_k$ to correct the forecast. It acts as a Bayesian correction that weighs the reliability of the prediction against the reliability of the measurement. Intuitively, it computes the residual (innovation) between the predicted observation and $y_k$, then adjusts $\hat{x}_{k|k-1}$ proportionally to the confidence in the measurement versus the prediction.  
*Values used:* Consumes the predicted state $\hat{x}_{k|k-1}$, predicted uncertainty $P_{k|k-1}$, and the new measurement $y_k$. Through the correction mechanism (implicitly governed by the Kalman gain, which is a function of $P_{k|k-1}$ and measurement noise), it produces a refined state and covariance. The measurement $y_k$ directly pulls the estimate toward the observed data, with the magnitude of correction modulated by $P_{k|k-1}$.

**Estimation**  
*Description:* This step outputs the optimal posterior estimate for time step $k$. It represents the minimum mean-squared error (MMSE) estimate given all information up to and including $y_k$. The uncertainty is reduced compared to the prediction, reflecting the information gain from the measurement.  
*Values used:* Yields the updated state $\hat{x}_{k|k}$ and updated uncertainty $P_{k|k}$. By construction, $P_{k|k} \preceq P_{k|k-1}$, confirming that uncertainty monotonically decreases after assimilating $y_k$. This $\hat{x}_{k|k}$ and $P_{k|k}$ constitute the final, most accurate representation of the system at time $k$ and are the outputs used for control, visualization, or further decision-making.

**Progressing Time Step**  
*Description:* The Kalman filter is inherently recursive. This step advances the algorithm to prepare for the next measurement cycle. It simply re-indexes the outputs of the estimation step to become the inputs of the next prediction step, maintaining the loop continuity.  
*Values used:* The time index is incremented ($k \leftarrow k+1$). The current posterior becomes the previous posterior for the next cycle: $\hat{x}_{k|k}$ is reassigned as $\hat{x}_{(k+1)-1|(k+1)-1}$ and $P_{k|k}$ as $P_{(k+1)-1|(k+1)-1}$. The system then awaits the next measurement $y_{k+1}$, and the predict-update cycle repeats indefinitely.