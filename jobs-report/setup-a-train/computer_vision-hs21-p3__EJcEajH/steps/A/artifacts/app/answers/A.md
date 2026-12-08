Let \(e\in(0,1)\) be the inlier ratio, and let each RANSAC sample be a subset of size \(N\), drawn with replacement. Thus observations in a sample are independent, and different samples are also assumed independent.

For one random subset of size \(N\),
\[
\Pr(\text{all }N\text{ points are inliers})=e^N.
\]
Therefore,
\[
\Pr(\text{the subset contains at least one outlier})=1-e^N.
\]
Let
\[
q=1-e^N.
\]
The event that **every one of the first \(K\) random subsets contains at least one outlier** has probability
\[
\Pr(E_K)=q^K=(1-e^N)^K,
\]
because the \(K\) subsets are independent.

We want this probability to be at least \(p\):
\[
(1-e^N)^K\ge p.
\]
Since \(0<1-e^N<1\), taking logarithms reverses the inequality:
\[
K\log(1-e^N)\ge \log p
\quad\Longrightarrow\quad
K\le \frac{\log p}{\log(1-e^N)}.
\]
Hence the maximum integer number of iterations is
\[
\boxed{K_{\max}
=
\left\lfloor
\frac{\log p}{\log(1-e^N)}
\right\rfloor }.
\]
Equivalently, using natural logarithms,
\[
\boxed{
K_{\max}
=
\left\lfloor
\frac{\ln p}{\ln(1-e^N)}
\right\rfloor }.
\]
For example, with \(p=0.001\),
\[
K_{\max}
=
\left\lfloor
\frac{\ln(0.001)}{\ln(1-e^N)}
\right\rfloor.
\]

If instead one uses the common RANSAC convention where \(p\) denotes the allowed failure probability, i.e. we require
\[
\Pr(\text{all }K\text{ samples contain an outlier})\le p,
\]
then the required minimum number of iterations is
\[
K_{\min}
=
\left\lceil
\frac{\ln p}{\ln(1-e^N)}
\right\rceil.
\]
The question as worded asks for “probability at least \(p\)” that every sampled subset is contaminated, so the corresponding maximum is the floor formula above.
