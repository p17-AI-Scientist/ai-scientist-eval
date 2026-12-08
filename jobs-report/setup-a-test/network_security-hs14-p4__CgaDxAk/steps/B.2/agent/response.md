

There are approximately **100** false alarms per day on average (exact expected value: $99.9999$).

**Reasoning:**
A false alarm occurs when a legitimate (non-malicious) flow triggers an alarm. To find the expected number of false alarms, we first determine the expected number of legitimate flows per day:
$$
\begin{aligned}
E[\text{legitimate flows}] &= \text{Total Flows} \times P(\text{legitimate}) \\
&= 10^7 \times (1 - 10^{-6}) \\
&= 10^7 - 10 = 9,999,990
\end{aligned}
$$
Next, we multiply the expected number of legitimate flows by the false positive rate (the probability that a legitimate flow raises an alarm):
$$
\begin{aligned}
E[\text{false alarms}] &= E[\text{legitimate flows}] \times P(\text{alarm} \mid \text{legitimate}) \\
&= 9,999,990 \times 10^{-5} \\
&= 99.9999
\end{aligned}
$$
Since the number of flows must be an integer in any single day, this expected value indicates that on average, roughly **100** false alarms will be generated daily. (In most practical analyses, the $10$ malicious flows are negligible compared to $10^7$, yielding the direct approximation $10^7 \times 10^{-5} = 100$.)