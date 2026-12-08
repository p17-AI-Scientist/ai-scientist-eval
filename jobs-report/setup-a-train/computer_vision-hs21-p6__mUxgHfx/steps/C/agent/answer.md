## Kalman filter steps

Assume the linear Gaussian model
\[
x_k=A x_{k-1}+B u_{k-1}+w_{k-1},\qquad w_{k-1}\sim\mathcal N(0,Q),
\]
\[
y_k=H x_k+v_k,\qquad v_k\sim\mathcal N(0,R).
\]
Here \(\hat{x}_{k-1|k-1}\) and \(P_{k-1|k-1}\) are the posterior estimate and covariance after processing measurement \(y_{k-1}\), i.e. the information available before the \(k\)-th measurement is processed.

1. **Prior knowledge.**  
   At the beginning of step \(k\), we know the previous state estimate \(\hat{x}_{k-1|k-1}\) and its uncertainty \(P_{k-1|k-1}\). We also know the motion model \((A,B,Q)\), the measurement model \((H,R)\), and the control input \(u_{k-1}\) if one exists.

2. **Prediction / time update.**  
   Using the motion model, we predict the state and covariance at time \(k\) before seeing \(y_k\):
   \[
   \hat{x}_{k|k-1}=A\hat{x}_{k-1|k-1}+Bu_{k-1},
   \]
   \[
   P_{k|k-1}=AP_{k-1|k-1}A^T+Q.
   \]
   The predicted state \(\hat{x}_{k|k-1}\) is the best estimate before measurement \(y_k\), and \(P_{k|k-1}\) is its uncertainty.

3. **Measurement update.**  
   The new measurement \(y_k\) is compared with the predicted measurement \(H\hat{x}_{k|k-1}\). The innovation is
   \[
   \tilde y_k=y_k-H\hat{x}_{k|k-1}.
   \]
   The Kalman gain
   \[
   K_k=P_{k|k-1}H^T\left(HP_{k|k-1}H^T+R\right)^{-1}
   \]
   determines how much the prediction should be corrected by the measurement. Thus \(y_k\) enters the filter at this step.

4. **Estimation / correction.**  
   The corrected posterior estimate and covariance are
   \[
   \hat{x}_{k|k}=\hat{x}_{k|k-1}+K_k\tilde y_k,
   \]
   \[
   P_{k|k}=(I-K_kH)P_{k|k-1}.
   \]
   Here \(\hat{x}_{k|k}\) is the final state estimate at time \(k\) after using \(y_k\), and \(P_{k|k}\) is its remaining uncertainty. This posterior combines the prediction with the measurement.

5. **Progressing the time step.**  
   Set
   \[
   k\leftarrow k+1,
   \qquad
   \hat{x}_{k-1|k-1}\leftarrow \hat{x}_{k|k},
   \qquad
   P_{k-1|k-1}\leftarrow P_{k|k}.
   \]
   Then wait for the next measurement \(y_{k+1}\) and repeat the prediction–update cycle. In this way the posterior at time \(k\) becomes the prior for the next time step.

In summary, the filter alternates between **prediction** using the motion model and **correction** using the measurement. The state estimate is \(\hat{x}\), its uncertainty is \(P\), the time index is \(k\), and the measurement \(y_k\) is used only in the update/correction step.
