# Question B.1 – Expected number of malicious flows

The IDS observes \(10^{7}\) flows per day.
The probability that any individual flow is malicious is \(10^{-6}\).

The expected number \(E\) of malicious flows in a day is obtained by the linearity of expectation:

\[
E = N \times p = 10^{7} \times 10^{-6} = 10.
\]

Thus, on average **10 malicious flows** are present each day.
