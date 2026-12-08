Let \(p=10^{-6}\) be the probability that a flow is malicious, and let \(q=10^{-5}\) be the probability that a legitimate flow alarms. We are given
\[
P(\text{alarm}\mid \text{malicious})=1,\qquad
P(\text{alarm}\mid \text{legitimate})=q.
\]

By Bayes' rule, the probability that an alarm is false is
\[
P(\text{legitimate}\mid \text{alarm})
=
\frac{P(\text{alarm}\mid \text{legitimate})P(\text{legitimate})}
{P(\text{alarm}\mid \text{legitimate})P(\text{legitimate})
+P(\text{alarm}\mid \text{malicious})P(\text{malicious})}.
\]
Thus
\[
P(\text{false alarm}\mid \text{alarm})
=
\frac{q(1-p)}
{q(1-p)+1\cdot p}
=
\frac{10^{-5}(1-10^{-6})}
{10^{-5}(1-10^{-6})+10^{-6}}.
\]

Multiplying numerator and denominator by \(10^6\),
\[
P(\text{false alarm}\mid \text{alarm})
=
\frac{10(1-10^{-6})}
{10(1-10^{-6})+1}
=
\frac{9.99999}{10.99999}
=
\frac{999999}{1099999}.
\]

Therefore
\[
P(\text{false alarm}\mid \text{alarm})
=
\frac{999999}{1099999}
\approx 0.9090908264.
\]

So the probability that an alarm is false is approximately
\[
\boxed{0.9091 \approx 90.91\%}.
\]

Equivalently, using the expected counts from B.2 and B.3,
\[
\frac{99.9999}{109.9999}
=
\frac{999999}{1099999}
\approx 90.91\%.
\]

Thus about **\(90.9\%\) of alarms are false**, despite the apparently very low false-positive rate per legitimate flow: the enormous number of legitimate flows dominates the small number of malicious flows.
