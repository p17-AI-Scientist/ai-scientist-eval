# Question B.1 – Expected number of malicious flows

The IDS observes \(10^{7}\) distinct flows per day.
The probability that a given flow is malicious is \(10^{-6}\).

The expected number \(E\) of malicious flows per day is the product of the total number of trials and the success probability (the definition of the expectation of a Binomial distribution):

\[
E = 10^{7} \times 10^{-6} = 10.
\]

Thus, on average **10 malicious flows occur each day**.
