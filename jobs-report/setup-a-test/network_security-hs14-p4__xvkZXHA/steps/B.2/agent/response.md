

**Answer:** 100 false alarms per day.

**Reasoning:**

A false alarm occurs when a legitimate flow triggers the Intrusion Detection System (IDS). To calculate the expected number of false alarms, we determine the expected number of legitimate flows and multiply that by the probability of a false positive.

1.  **Calculate the number of legitimate flows:**
    Let $N$ be the total number of flows per day, $N = 10^7$.
    Let $P(\text{Malicious})$ be the probability a flow is malicious, $P(\text{Malicious}) = 10^{-6}$.
    The probability a flow is legitimate, $P(\text{Legitimate})$, is the complement:
    $$ P(\text{Legitimate}) = 1 - P(\text{Malicious}) = 1 - 10^{-6} $$

    The expected number of legitimate flows is:
    $$ E[\text{Legitimate Flows}] = N \times P(\text{Legitimate}) $$
    $$ E[\text{Legitimate Flows}] = 10^7 \times (1 - 10^{-6}) $$
    $$ E[\text{Legitimate Flows}] = 10^7 - 10 = 9,999,990 $$

2.  **Calculate the expected number of false alarms:**
    Let $P(\text{Alarm} | \text{Legitimate})$ be the probability that a legitimate flow raises an alarm (the false positive rate).
    $$ P(\text{Alarm} | \text{Legitimate}) = 10^{-5} $$

    The expected number of false alarms ($E[\text{False Alarms}]$) is the expected number of legitimate flows multiplied by the false positive rate:
    $$ E[\text{False Alarms}] = E[\text{Legitimate Flows}] \times P(\text{Alarm} | \text{Legitimate}) $$
    $$ E[\text{False Alarms}] = 9,999,990 \times 10^{-5} $$
    $$ E[\text{False Alarms}] = 99.9999 $$

Rounding to the nearest integer, there are **100** false alarms generated per day. (Note: Since $10^{-6}$ is negligible relative to 1, it is standard to approximate the number of legitimate flows as $N$, yielding $10^7 \times 10^{-5} = 100$).