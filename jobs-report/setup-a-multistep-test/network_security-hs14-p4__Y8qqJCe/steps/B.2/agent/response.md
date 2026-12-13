

To calculate the average number of false alarms, we determine the expected number of legitimate flows and multiply that by the probability of a legitimate flow triggering an alarm.

1.  **Calculate the expected number of legitimate flows:**
    *   Total flows per day ($N$) = $10^7$.
    *   Probability of a flow being malicious ($P(M)$) = $10^{-6}$.
    *   Expected number of malicious flows = $10^7 \times 10^{-6} = 10$.
    *   Expected number of legitimate flows = Total flows - Malicious flows
        $$ E[\text{Legitimate}] = 10^7 - 10 = 9,999,990 $$

2.  **Calculate the expected number of false alarms:**
    *   A false alarm occurs when a legitimate flow raises an alarm.
    *   The probability of a legitimate flow raising an alarm (False Positive Rate) is given as $10^{-5}$.
    *   Expected False Alarms = $E[\text{Legitimate}] \times P(\text{Alarm} | \text{Legitimate})$.
    *   Expected False Alarms = $9,999,990 \times 10^{-5}$.
    *   Expected False Alarms = $99.9999$.

Rounding to the nearest integer, there are approximately **100** false alarms per day on average.