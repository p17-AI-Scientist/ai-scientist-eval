The average number of total alarms per day can be calculated by summing the average number of true alarms (alarms for malicious flows) and the average number of false alarms (alarms for legitimate flows).

From Question B.1, we know:
- Average number of malicious flows per day, \( E_{\text{malicious}} = 10 \)
- Probability that a malicious flow raises an alarm, \( P(\text{alarm} | \text{malicious}) = 1 \)

Thus, the average number of true alarms is:
\[ \text{True alarms} = E_{\text{malicious}} \times P(\text{alarm} | \text{malicious}) \]
\[ \text{True alarms} = 10 \times 1 \]
\[ \text{True alarms} = 10 \]

From Question B.2, we know:
- Average number of false alarms per day, \( \text{False alarms} = 100 \)

Therefore, the average number of total alarms per day is:
\[ \text{Total alarms} = \text{True alarms} + \text{False alarms} \]
\[ \text{Total alarms} = 10 + 100 \]
\[ \text{Total alarms} = 110 \]

Thus, there will be on average \( 110 \) alarms generated in total per day.
