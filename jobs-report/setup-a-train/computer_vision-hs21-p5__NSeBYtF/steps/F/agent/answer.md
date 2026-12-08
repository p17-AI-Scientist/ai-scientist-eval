## Question F: Final AdaBoost prediction function

In AdaBoost for binary classification, each weak classifier is
\[
h_m(x)\in\{-1,+1\},
\]
and it is assigned a weight \(\alpha_m\) determined by its weighted training error. After \(M\) iterations, the final strong classifier is the sign of the weighted vote of all weak classifiers:

\[
\boxed{
H(x)
=
\operatorname{sign}\!\left(
\sum_{m=1}^{M}\alpha_m h_m(x)
\right)
}
\]

where
\[
\operatorname{sign}(z)=
\begin{cases}
+1, & z\ge 0,\\
-1, & z<0.
\end{cases}
\]
The choice at \(z=0\) is a tie-breaking convention; equivalently one may use \(z>0\) for \(+1\).

If the two classes are denoted by \(1\) and \(0\) instead of \(+1\) and \(-1\), the same rule can be written as
\[
H(x)=
\begin{cases}
1, & \displaystyle\sum_{m=1}^{M}\alpha_m h_m(x)\ge 0,\\[1ex]
0, & \displaystyle\sum_{m=1}^{M}\alpha_m h_m(x)<0,
\end{cases}
\]
with each \(h_m(x)\in\{0,1\}\), or after converting labels to \(\{-1,+1\}\). In the standard AdaBoost formulation, the final prediction is therefore the weighted majority vote of the weak classifiers.
