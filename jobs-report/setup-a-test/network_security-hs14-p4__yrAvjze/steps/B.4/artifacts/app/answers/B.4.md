The probability that an alarm is false is the conditional probability that a flow is legitimate given that an alarm was raised:

\[
P(\text{false alarm}\mid \text{alarm})
= \frac{P(\text{alarm}\mid \text{legitimate})P(\text{legitimate})}{P(\text{alarm})}.
\]

Using the expected counts from the previous parts:

- Expected true alarms: \(10\)
- Expected false alarms: \(99.9999\)
- Expected total alarms: \(10+99.9999=109.9999\)

Therefore,

\[
P(\text{alarm is false})
= \frac{99.9999}{109.9999}
= \frac{999999}{1099999}
\approx 0.909090826.
\]

Thus, approximately

\[
\boxed{90.91\%}
\]

of alarms are false alarms. Equivalently, the probability that an alarm is false is about

\[
\boxed{0.9091}.
\]

This illustrates the base-rate problem: even with a very low false-positive rate, the large number of legitimate flows means that most alarms are false.
