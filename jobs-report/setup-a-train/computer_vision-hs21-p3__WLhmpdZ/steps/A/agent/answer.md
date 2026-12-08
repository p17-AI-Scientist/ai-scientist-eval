Let  
\[
q=1-e^N
\]
be the probability that one randomly sampled subset of size \(N\) contains at least one outlier. This follows because the probability that all \(N\) sampled observations are inliers is \(e^N\), assuming sampling with replacement and i.i.d. draws with inlier ratio \(e\).

For \(K\) independent random subsets, the probability that **every** sampled subset contains at least one outlier is
\[
\Pr\bigl(\text{all }K\text{ subsets contain an outlier(s)}\bigr)
=(1-e^N)^K=q^K.
\]
This is obtained by multiplying the per-subset probability \(1-e^N\) over the \(K\) independent subsets.

Thus, under the literal condition that this probability is **at least** \(p\),
\[
(1-e^N)^K\ge p.
\]
Taking logarithms gives
\[
K\log(1-e^N)\ge \log p.
\]
Since \(0<e<1\), we have \(0<1-e^N<1\), so \(\log(1-e^N)<0\). Dividing by this negative number reverses the inequality:
\[
K\le \frac{\log p}{\log(1-e^N)}.
\]
Therefore the maximum integer number of iterations satisfying the stated condition is
\[
\boxed{
K_{\max}
=
\left\lfloor
\frac{\log p}{\log(1-e^N)}
\right\rfloor
}
\]
for \(0<p<1\) and \(0<e<1\). The base of the logarithm is arbitrary.

Edge cases: if \(e=0\), then \(q=1\), so the probability is \(1\) for every \(K\) and there is no finite maximum; if \(e=1\), then \(q=0\), so for \(p>0\) the condition can only hold for \(K=0\).

For reference, the usual RANSAC termination criterion uses the complementary inequality: to make the probability that all \(K\) subsets contain an outlier **at most** \(p\), one requires
\[
(1-e^N)^K\le p,
\]
so the required number of iterations is
\[
K\ge \left\lceil \frac{\log p}{\log(1-e^N)} \right\rceil.
\]
Equivalently, if \(p\) denotes the desired probability of obtaining at least one all-inlier subset, use
\[
K\ge
\left\lceil
\frac{\log(1-p)}{\log(1-e^N)}
\right\rceil.
\]
