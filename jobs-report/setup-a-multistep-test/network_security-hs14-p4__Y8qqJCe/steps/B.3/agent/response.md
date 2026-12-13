

To find the average total number of alarms generated per day, we sum the expected number of true alarms (alarms triggered by malicious flows) and the expected number of false alarms (alarms triggered by legitimate flows).

**1. Expected True Alarms:**
From Question B.1, the expected number of malicious flows per day is:
$$ E[\text{Malicious}] = 10^7 \times 10^{-6} = 10 $$
Since the problem states that the probability of a malicious flow raising an alarm is $1$, every malicious flow will trigger an alarm:
$$ E[\text{True Alarms}] = 10 \times 1 = 10 $$

**2. Expected False Alarms:**
The expected number of legitimate flows is the total number of flows minus the expected malicious flows:
$$ E[\text{Legitimate}] = 10^7 - 10 = 9,999,990 $$
The false positive rate (probability that a legitimate flow raises an alarm) is given as $10^{-5}$. Therefore:
$$ E[\text{False Alarms}] = 9,999,990 \times 10^{-5} = 99.9999 $$

**3. Total Expected Alarms:**
The total average number of alarms is the sum of true and false alarms:
$$ E[\text{Total Alarms}] = E[\text{True Alarms}] + E[\text{False Alarms}] $$
$$ E[\text{Total Alarms}] = 10 + 99.9999 = 109.9999 $$

Rounding to the nearest whole number, the IDS will generate approximately **110 alarms** per day on average.