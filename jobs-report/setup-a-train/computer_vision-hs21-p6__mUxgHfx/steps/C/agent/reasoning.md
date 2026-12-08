We need answer C. Need exact content to save as file? User asks describe overview each step Kalman filter. Need produce Markdown. Need be rigorous, include prior knowledge, prediction, update, estimation, progressing time. Define notation. They say \hat{x}_{k-1|k-1} denotes system state estimation before k-th measurement y_k. Hmm usually after k-1 measurement. P_{k|k-1} corresponding uncertainty. Steps include prior knowledge, prediction, update, estimation, progressing time step. Omit details of prediction and update. Explain values used during each step in terms \hat{x}, P, k, y if applicable.

Need answer only Markdown content. Need maybe clarify notation. Let's craft concise but rigorous. Need mention at step k, prior knowledge from previous posterior estimate \hat{x}_{k-1|k-1} and P_{k-1|k-1}. Prediction uses process model: \hat{x}_{k|k-1}=A \hat{x}_{k-1|k-1}+B u_{k-1}; P_{k|k-1}=A P_{k-1|k-1}A^T+Q. Then measurement y_k arrives, innovation y_k-H \hat{x}_{k|k-1}. Update Kalman gain K_k=P_{k|k-1}H^T(H P_{k|k-1}H^T+R)^{-1}; estimation posterior \hat{x}_{k|k}=\hat{x}_{k|k-1}+K_k(y_k-H\hat{x}_{k|k-1}); P_{k|k}=(I-K_kH)P_{k|k-1}. Progress k->k+1 set previous posterior as new prior for next. Mention initial prior \hat{x}_{0|0}, P_{0|0}. The wording "before kth measurement y_k" maybe they denote \hat{x}_{k-1|k-1} as state estimation before kth measurement? Actually "Let \hat{x}_{k-1|k-1} denotes the system state estimation before the k-th measurement y_k. P_{k|k-1} is corresponding uncertainty." Need use their notation. Might say it is posterior after y_{k-1}, i.e., prior information available just before y_k is processed (after prediction). Hmm.

Need answer question: overview of each step. They list prior knowledge, prediction, update, estimation, progressing time step. We can organize numbered.

Potential issue: "You can omit details of prediction and update step." So don't need equations? But explaining values used. However rigorous include equations for clarity. Could say details omitted but state inputs/outputs.

Need maybe mention "estimation" as posterior update? They distinguish update and estimation? In Kalman filter: prediction (time update) and correction (measurement update) yields estimation. They want steps include prior knowledge, prediction, update, estimation, progressing time step. Need map:
- Prior knowledge: have \hat{x}_{k-1|k-1}, P_{k-1|k-1}, plus motion model and measurement model.
- Prediction: compute predicted state \hat{x}_{k|k-1} and predicted covariance P_{k|k-1} from prior.
- Update: measurement y_k used to compute Kalman gain K_k and innovation; corrects prediction.
- Estimation: resulting posterior \hat{x}_{k|k}, P_{k|k}.
- Progressing time: increment k, set \hat{x}_{k|k} and P_{k|k} as prior for next step; wait for y_{k+1}.

Maybe distinguish "before kth measurement" the prior estimate \hat{x}_{k|k-1}, while \hat{x}_{k-1|k-1} is previous posterior. The problem says \hat{x}_{k-1|k-1} denotes estimation before kth measurement y_k (probably after last update). We'll be consistent: "available before measurement y_k" includes previous posterior, then prediction gives \hat{x}_{k|k-1}. Need not overthink.

Need output only file content. Use Markdown with LaTeX. Desired oververbosity 5. Answer around 500-800 words? Need rigorous.

Let's craft final.

Need be careful not to include extra outside answer. final only content.

Potential include assumptions linear Gaussian:
x_k=A x_{k-1}+B u_{k-1}+w, w~N(0,Q)
y_k=H x_k+v, v~N(0,R)
Mention values.

Let's produce with headings and list.