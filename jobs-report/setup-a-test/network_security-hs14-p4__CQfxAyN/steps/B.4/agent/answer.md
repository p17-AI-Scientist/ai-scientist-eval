An alarm is false if it was raised by a legitimate flow. By Bayes' rule / conditional probability,

\[
P(\text{false}\mid \text{alarm})
=
\frac{\mathbb{E}[\text{false alarms}]}
{\mathbb{E}[\text{total alarms}]}.
\]

From B.2 and B.3:

\[
\mathbb{E}[\text{false alarms}] = 99.9999,
\qquad
\mathbb{E}[\text{total alarms}] = 109.9999.
\]

Thus

\[
P(\text{false}\mid \text{alarm})
=
\frac{99.9999}{109.9999}
=
\frac{999999}{1099999}
\approx 0.909090826.
\]

So the probability that an alarm is false is approximately

\[
\boxed{0.9091 \approx 90.91\%}.
\]

Equivalently,

\[
P(\text{false}\mid \text{alarm})
= 1 - \frac{10}{109.9999}
\approx 1 - 0.09090917
= 0.90909083.
\]

Despite the very low false-positive rate per legitimate flow (\(10^{-5}\)), the enormous number of legitimate flows means that about **91% of all alarms are false**.
