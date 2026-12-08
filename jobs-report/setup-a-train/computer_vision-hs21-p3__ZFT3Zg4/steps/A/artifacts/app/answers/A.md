Let \(e\) be the inlier ratio, so a randomly drawn observation is  
- an inlier with probability \(e\),
- an outlier with probability \(1-e\).

A model is fitted from a random subset of size \(N\). Assuming sampling with replacement, the draws are independent, so the probability that all \(N\) observations in one sampled subset are inliers is

\[
e^N.
\]

Therefore, the probability that one sampled subset contains at least one outlier is

\[
q := 1-e^N.
\]

For \(K\) independently sampled subsets, the probability that **every** subset contains at least one outlier is

\[
P_K = q^K = (1-e^N)^K.
\]

We require

\[
P_K \ge p.
\]

Thus

\[
(1-e^N)^K \ge p.
\]

Taking logarithms gives

\[
K \ln(1-e^N) \ge \ln p.
\]

Since \(0<1-e^N<1\) whenever \(0<e<1\), we have \(\ln(1-e^N)<0\). Dividing by this negative number reverses the inequality:

\[
K \le \frac{\ln p}{\ln(1-e^N)}.
\]

Hence the maximum integer number of iterations satisfying the stated condition is

\[
\boxed{
K_{\max}
=
\left\lfloor
\frac{\ln p}{\ln(1-e^N)}
\right\rfloor
}
\]

for \(0<p<1\) and \(0<e<1\). Any logarithmic base gives the same value.

For example, if \(p=0.001\), the condition is that the probability that all \(K\) sampled subsets are contaminated is at least \(0.001\), so one uses

\[
K_{\max}
=
\left\lfloor
\frac{\ln(0.001)}{\ln(1-e^N)}
\right\rfloor.
\]

Equivalently,

\[
K_{\max}
=
\max\left\{K\in\mathbb N_0 : (1-e^N)^K\ge p\right\}.
\]

For completeness, the usual RANSAC design criterion is the complementary one: if one wants the probability that all \(K\) samples are contaminated to be at most \(p\), then

\[
(1-e^N)^K \le p
\quad\Longrightarrow\quad
K_{\min}
=
\left\lceil
\frac{\ln p}{\ln(1-e^N)}
\right\rceil.
\]

Equivalently, if \(p_{\text{success}}\) is the desired probability of obtaining at least one outlier-free subset, then

\[
K_{\min}
=
\left\lceil
\frac{\ln(1-p_{\text{success}})}{\ln(1-e^N)}
\right\rceil.
\]

Edge cases: if \(e=0\), every sample is contaminated and there is no finite maximum; if \(e=1\), no sample contains an outlier, so the stated event has probability \(0\) for \(K\ge 1\).
