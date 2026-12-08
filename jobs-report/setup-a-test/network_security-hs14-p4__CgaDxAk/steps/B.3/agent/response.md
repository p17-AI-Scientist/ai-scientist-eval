

There are approximately **110** alarms generated per day on average.

**Reasoning:**
The total expected number of alarms is the sum of the expected number of true alarms (malicious flows detected) and the expected number of false alarms (legitimate flows triggering an alarm).

1.  **True Alarms:**
    From the analysis in Question B.1, the expected number of malicious flows per day is $10$. Given that the probability of a malicious flow raising an alarm is $1$ (perfect detection):
    $$ E[\text{True Alarms}] = E[\text{Malicious Flows}] \times P(\text{Alarm} \mid \text{Malicious}) = 10 \times 1 = 10 $$

2.  **False Alarms:**
    From the analysis in Question B.2, the expected number of legitimate flows is $10^7 - 10 = 9,999,990$. Given a false positive rate of $10^{-5}$:
    $$ E[\text{False Alarms}] = E[\text{Legitimate Flows}] \times P(\text{Alarm} \mid \text{Legitimate}) = 9,999,990 \times 10^{-5} = 99.9999 $$

3.  **Total Alarms:**
    Summing the two components:
    $$ E[\text{Total Alarms}] = E[\text{True Alarms}] + E[\text{False Alarms}] $$
    $$ E[\text{Total Alarms}] = 10 + 99.9999 = 109.9999 $$

Rounding to the nearest integer, the system generates approximately **110** alarms per day.