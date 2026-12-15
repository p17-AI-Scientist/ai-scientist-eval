

To determine the average number of false alarms generated per day, we must calculate the expected number of legitimate flows that incorrectly trigger an alarm (i.e., false positives).

1. **Expected number of legitimate flows per day:**
   The total number of observed flows is $N = 10^7$.
   The probability that a flow is malicious is $P(\text{malicious}) = 10^{-6}$.
   Therefore, the expected number of malicious flows is:
   $$10^7 \times 10^{-6} = 10 \text{ flows/day}.$$
   The expected number of legitimate flows is the total minus the malicious ones:
   $$10^7 - 10 = 9,999,990 \text{ flows/day}.$$
   *(Note: Since $10$ is negligible relative to $10^7$, approximating the legitimate flows as $10^7$ is standard and introduces no meaningful error.)*

2. **Expected number of false alarms:**
   A false alarm occurs when a legitimate flow raises an alarm. The probability of this happening is given as $P(\text{alarm} \mid \text{legitimate}) = 10^{-5}$.
   Multiplying the expected number of legitimate flows by this false positive rate yields:
   $$9,999,990 \times 10^{-5} = 99.9999 \approx 100.$$

**Answer:** On average, **100 false alarms** will be generated per day.