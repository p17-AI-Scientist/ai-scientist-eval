### Kalman filter steps

Assume the linear Gaussian model
\[
x_k=F_{k-1}x_{k-1}+w_{k-1},\qquad w_{k-1}\sim\mathcal N(0,Q_{k-1}),
\]
\[
y_k=H_kx_k+v_k,\qquad v_k\sim\mathcal N(0,R_k).
\]
The Kalman filter alternates between predicting the state and correcting it with the measurement \(y_k\).

1. **Prior knowledge.**  
   Before processing the \(k\)-th measurement \(y_k\), the filter has the previous posterior estimate
   \[
   \hat{x}_{k-1|k-1}
   \]
   and its uncertainty
   \[
   P_{k-1|k-1}.
   \]
   It also has the motion model \((F,Q)\), the measurement model \((H,R)\), and the measurement \(y_k\) is not yet used. This is the information carried over from the previous time step.

2. **Prediction.**  
   Using the motion model, the filter predicts the state at time \(k\):
   \[
   \hat{x}_{k|k-1}=F_{k-1}\hat{x}_{k-1|k-1}+\cdots,
   \]
   and its uncertainty
   \[
   P_{k|k-1}=F_{k-1}P_{k-1|k-1}F_{k-1}^T+Q_{k-1}.
   \]
   Here \(\hat{x}_{k|k-1}\) is the prior state estimate before seeing \(y_k\), and \(P_{k|k-1}\) is the corresponding predicted uncertainty. The prediction step does not use the measurement \(y_k\).

3. **Update.**  
   The new measurement \(y_k\) is compared with the predicted measurement \(H_k\hat{x}_{k|k-1}\). The filter computes the innovation
   \[
   y_k-H_k\hat{x}_{k|k-1},
   \]
   and the Kalman gain \(K_k\), which weights how much the new measurement should correct the prediction. This step uses
   \[
   \hat{x}_{k|k-1},\quad P_{k|k-1},\quad y_k,\quad H_k,\quad R_k.
   \]

4. **Estimation.**  
   After the update, the corrected posterior estimate is
   \[
   \hat{x}_{k|k}
   =\hat{x}_{k|k-1}+K_k\bigl(y_k-H_k\hat{x}_{k|k-1}\bigr),
   \]
   with posterior uncertainty
   \[
   P_{k|k}=(I-K_kH_k)P_{k|k-1}.
   \]
   Thus \(\hat{x}_{k|k}\) is the best estimate of the state at time \(k\) after using measurement \(y_k\), and \(P_{k|k}\) is its uncertainty.

5. **Progressing the time step.**  
   To move to the next measurement, set
   \[
   \hat{x}_{k-1|k-1}\leftarrow \hat{x}_{k|k},\qquad
   P_{k-1|k-1}\leftarrow P_{k|k},
   \]
   and increment \(k\leftarrow k+1\). Then repeat prediction, update, and estimation using the next measurement \(y_{k+1}\).

In short: \(\hat{x}_{k-1|k-1},P_{k-1|k-1}\) are the prior carried from the previous step; prediction produces \(\hat{x}_{k|k-1},P_{k|k-1}\); the measurement \(y_k\) is used in the update; estimation produces \(\hat{x}_{k|k},P_{k|k}\); and advancing the time step makes this posterior the prior for the next iteration.
