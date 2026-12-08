## Question F — Final AdaBoost prediction function

For a binary classification problem, encode the class labels as
\[
y\in\{-1,+1\}.
\]
Let \(h_m(x)\in\{-1,+1\}\) be the prediction of the \(m\)-th weak classifier and let \(\alpha_m\) be its corresponding weight learned by AdaBoost, for \(m=1,\dots,M\).

AdaBoost combines the weak classifiers by a weighted majority vote. The final prediction function is
\[
\boxed{
H(x)=\operatorname{sign}\!\left(\sum_{m=1}^{M}\alpha_m h_m(x)\right)
}
\]
where
\[
\operatorname{sign}(z)=
\begin{cases}
+1, & z>0,\\
-1, & z<0.
\end{cases}
\]
Thus the predicted class is \(+1\) if the weighted vote is positive and \(-1\) if it is negative.

Equivalently, if the weak classifiers output labels in \(\{0,1\}\), then one first maps them to \(\{-1,+1\}\) via \(2h_m(x)-1\), giving
\[
H(x)=\operatorname{sign}\!\left(\sum_{m=1}^{M}\alpha_m\bigl(2h_m(x)-1\bigr)\right).
\]

The weights are typically
\[
\alpha_m=\frac{1}{2}\ln\!\left(\frac{1-\varepsilon_m}{\varepsilon_m}\right),
\]
where \(\varepsilon_m\) is the weighted error of the \(m\)-th weak classifier, so classifiers with lower error receive larger weight in the final decision.
