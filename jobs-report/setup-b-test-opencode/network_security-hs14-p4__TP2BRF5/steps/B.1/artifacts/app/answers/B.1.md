# Question B.1 (0.5 points)

**How many malicious flows are there per day, on average?**

---

The IDS observes

- total number of flows per day: \(N = 10^{7}\)
- probability that a given flow is malicious: \(p_{m}=10^{-6}\)

The expected (average) number of malicious flows \(E[M]\) is given by the linearity of expectation for a binomial process:

\[E[M] = N \times p_{m}\]

Substituting the values:

\[E[M] = 10^{7} \times 10^{-6} = 10^{1} = 10\]

Therefore, on average **10 malicious flows occur each day**.

---

*The calculation assumes each flow’s maliciousness is an independent Bernoulli trial with the stated probability.*