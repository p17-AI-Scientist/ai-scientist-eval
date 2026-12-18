# Answer to Question B.3: Average Number of Alarms per Day

Given:
- Average number of malicious flows per day, $E[\text{malicious flows}] = 10$
- Probability that a malicious flow raises an alarm, $P(\text{alarm} | \text{malicious}) = 1$
- Average number of false alarms per day, $E[\text{false alarms}] = 100$

The total number of alarms per day is the sum of true alarms and false alarms:

$$E[\text{total alarms}] = E[\text{true alarms}] + E[\text{false alarms}]$$

Since every malicious flow raises an alarm, the number of true alarms is equal to the number of malicious flows:

$$E[\text{true alarms}] = E[\text{malicious flows}] = 10$$

Therefore, the total number of alarms per day is:

$$E[\text{total alarms}] = 10 + 100 = 110$$

Thus, the average number of alarms generated per day is 110.