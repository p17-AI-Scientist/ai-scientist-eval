### Overview of the Kalman-filter steps

Let \(k\) index the time step at which the measurement \(y_k\) is taken. The filter maintains a Gaussian belief about the state,
\[
x_k \sim \mathcal N\!\left(\hat{x}_{k|k},P_{k|k}\right),
\]
where \(\hat{x}_{k|k}\) is the posterior mean after using \(y_k\), and \(P_{k|k}\) is its covariance. Before using \(y_k\), the filter has the prediction
\[
x_k \sim \mathcal N\!\left(\hat{x}_{k|k-1},P_{k|k-1}\right),
\]
where \(\hat{x}_{k|k-1}\) is the predicted state and \(P_{k|k-1}\) is the predicted uncertainty. The previous posterior is \(\hat{x}_{k-1|k-1},P_{k-1|k-1}\).

1. **Prior knowledge / initialization.**  
   At the initial time \(k=0\), specify the prior belief
   \[
   \hat{x}_{0|0},\qquad P_{0|0}.
   \]
   Here \(\hat{x}_{0|0}\) is the initial state estimate and \(P_{0|0}\) is its uncertainty. No measurement \(y_0\) need be involved if the prior is given directly.

2. **Prediction.**  
   Using the motion/process model and any known control input, propagate the previous posterior through time:
   \[
   (\hat{x}_{k-1|k-1},P_{k-1|k-1})
   \;\longrightarrow\;
   (\hat{x}_{k|k-1},P_{k|k-1}).
   \]
   The result \(\hat{x}_{k|k-1}\) is the estimate of the state at time \(k\) **before** seeing \(y_k\), and \(P_{k|k-1}\) is the corresponding predicted uncertainty. This step uses the previous estimate and the process-noise model, but not the new measurement \(y_k\).

3. **Measurement / update.**  
   The new measurement \(y_k\) is obtained. It is compared with the predicted measurement via the innovation
   \[
   \tilde y_k = y_k - H\hat{x}_{k|k-1},
   \]
   where \(H\) is the measurement model. The innovation covariance is
   \[
   S_k = H P_{k|k-1}H^\top + R,
   \]
   with measurement noise covariance \(R\). The Kalman gain is
   \[
   K_k = P_{k|k-1}H^\top S_k^{-1}.
   \]
   Thus the update step uses \(y_k\), the prediction \(\hat{x}_{k|k-1}\), and the uncertainty \(P_{k|k-1}\) to determine how much the measurement should correct the prediction.

4. **Estimation / posterior update.**  
   The corrected posterior estimate is
   \[
   \hat{x}_{k|k}
   =
   \hat{x}_{k|k-1}
   +
   K_k\bigl(y_k-H\hat{x}_{k|k-1}\bigr),
   \]
   and its covariance is
   \[
   P_{k|k}
   =
   (I-K_kH)P_{k|k-1}.
   \]
   Here \(\hat{x}_{k|k}\) is the final state estimate at time \(k\) after incorporating \(y_k\), and \(P_{k|k}\) is the remaining uncertainty. This posterior is more certain than the prediction whenever the measurement is informative.

5. **Progressing to the next time step.**  
   Output the posterior estimate \((\hat{x}_{k|k},P_{k|k})\), then increment
   \[
   k \leftarrow k+1.
   \]
   The posterior at time \(k\) becomes the previous estimate for the next prediction:
   \[
   (\hat{x}_{k|k},P_{k|k})
   \quad\text{is used as}\quad
   (\hat{x}_{(k+1)-1|(k+1)-1},P_{(k+1)-1|(k+1)-1}).
   \]
   The filter then repeats prediction with the new measurement \(y_{k+1}\).

In summary, the cycle is:
\[
\boxed{
\text{prior }(\hat{x}_{0|0},P_{0|0})
\;\to\;
\text{predict }(\hat{x}_{k|k-1},P_{k|k-1})
\;\to\;
\text{update with }y_k
\;\to\;
\text{posterior }(\hat{x}_{k|k},P_{k|k})
\;\to\;
k\leftarrow k+1
}
\]
The prediction uses the previous posterior and process model; the update uses the new measurement \(y_k\) and prediction covariance \(P_{k|k-1}\); the estimation step produces the posterior state and uncertainty; and progressing increments \(k\) and recycles the posterior as the next prior.
