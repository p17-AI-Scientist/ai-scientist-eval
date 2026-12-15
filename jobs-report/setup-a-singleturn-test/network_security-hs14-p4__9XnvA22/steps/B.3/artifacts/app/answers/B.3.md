To determine the total number of alarms generated per day, on average, we need to consider both the true alarms (from malicious flows) and the false alarms (from legitimate flows).

1. **True Alarms**: From Question B.1, we know there are \(10^7 \times 10^{-6} = 10\) malicious flows per day. Since all malicious flows raise an alarm, there are 10 true alarms per day.

2. **False Alarms**: From Question B.2, we know there are \(10^7 \times 10^{-5} = 100\) false alarms per day.

Adding these together gives the total number of alarms:

\[
10 \text{ (true alarms)} + 100 \text{ (false alarms)} = 110 \text{ alarms}
\]

So, the total number of alarms generated per day, on average, is:

\[
\boxed{110}
\]
