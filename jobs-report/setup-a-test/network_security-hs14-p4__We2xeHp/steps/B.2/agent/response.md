

# Question B.2

**Answer:**
On average, there are **99.9999** (approximately **100**) false alarms per day.

**Reasoning:**
A false alarm occurs when a legitimate (non-malicious) flow triggers an alarm. To determine the expected number of false alarms, we calculate the number of legitimate flows and multiply that by the false positive rate.

1.  **Determine the number of legitimate flows:**
    *   The total number of flows per day is $10^7$.
    *   The expected number of malicious flows is $10$ (calculated as $10^7 \times 10^{-6}$).
    *   Therefore, the expected number of legitimate flows is the total minus the malicious flows:
        $$ N_{\text{legit}} = 10^7 - 10 = 9,999,990 $$

2.  **Calculate the expected false alarms:**
    *   The problem states that the probability of a legitimate flow raising an alarm is $10^{-5}$.
    *   The expected number of false alarms is the product of the number of legitimate flows and this probability:
        $$ E[\text{False Alarms}] = 9,999,990 \times 10^{-5} $$
        $$ E[\text{False Alarms}] = 99.9999 $$

Rounding to the nearest whole number, there are approximately **100** false alarms generated per day. Note that this significantly exceeds the 10 actual malicious flows, illustrating the impact of false positives in intrusion detection systems.