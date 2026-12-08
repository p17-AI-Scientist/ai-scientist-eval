# Final AdaBoost prediction function

Assume each weak classifier outputs a binary label in \(\{-1,+1\}\):

\[
h_m(x)\in\{-1,+1\},
\]

and let \(\alpha_m\ge 0\) be the weight assigned to classifier \(h_m\) after the final boosting iteration. The final AdaBoost classifier is the weighted majority vote

\[
\boxed{
H(x)=\operatorname{sign}\!\left(\sum_{m=1}^{M}\alpha_m h_m(x)\right)
}
\]

where

\[
\operatorname{sign}(z)=
\begin{cases}
+1, & z>0,\\[2pt]
-1, & z<0.
\end{cases}
\]

Thus each classifier votes for a class with strength \(\alpha_m\), and the final prediction is the sign of the weighted sum of all votes. If the original labels are \(\{0,1\}\), one maps them to \(\{-1,+1\}\) before applying this formula and maps the result back afterward.
