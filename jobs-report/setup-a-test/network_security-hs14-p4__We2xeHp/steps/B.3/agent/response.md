

**Answer:**
On average, a total of **109.9999** (approximately **110**) alarms are generated per day.

**Reasoning:**
The total number of alarms generated per day is the sum of alarms triggered by malicious flows (true positives) and alarms triggered by legitimate flows (false positives). By the linearity of expectation, the expected total is simply the sum of the expected values for each component.

1. **Alarms from Malicious Flows (True Positives):**
   From Question B.1, the expected number of malicious flows is $10^7 \times 10^{-6} = 10$. Since the probability of a malicious flow raising an alarm is $1$, all malicious flows will trigger an alarm:
   $$ E[\text{Alarms}_{\text{malicious}}] = 10 \times 1 = 10 $$

2. **Alarms from Legitimate Flows (False Positives):**
   From Question B.2, the expected number of legitimate flows is $10^7 - 10 = 9,999,990$. With a false positive probability of $10^{-5}$, the expected alarms from legitimate traffic are:
   $$ E[\text{Alarms}_{\text{legitimate}}] = 9,999,990 \times 10^{-5} = 99.9999 $$

3. **Total Average Alarms:**
   Summing the expected values for both categories:
   $$ E[\text{Total Alarms}] = E[\text{Alarms}_{\text{malicious}}] + E[\text{Alarms}_{\text{legitimate}}] $$
   $$ E[\text{Total Alarms}] = 10 + 99.9999 = 109.9999 $$

Therefore, on average, approximately **110** alarms will be generated per day. This result demonstrates a fundamental challenge in network security: when the base rate of malicious activity is extremely low, even a small false positive rate can produce a volume of alerts that dwarfs the number of actual threats.