# Answer to Question B.2 (0.5 points)

## Question
How many false alarms will be generated per day, on average?

## Answer

To determine the average number of false alarms generated per day, we need to consider the probability of legitimate flows and the probability that a legitimate flow raises an alarm.

Given:
- Total number of flows per day, $10^7$.
- Probability of any flow being malicious, $10^{-6}$.
- Probability of any flow being legitimate, $1 - 10^{-6}$.
- Probability for a legitimate flow to raise an alarm, $10^{-5}$.

The average number of false alarms per day can be calculated as follows:

$$\text{Average false alarms} = \text{Total flows} \times \text{Probability of legitimate flow} \times \text{Probability of false alarm}$$}

Substituting the given values:

$$\text{Average false alarms} = 10^7 \times (1 - 10^{-6}) \times 10^{-5}$$}

$$\text{Average false alarms} \approx 10^7 \times 1 \times 10^{-5} = 10^2 = 100$$}

Therefore, there are on average $\boxed{100}$ false alarms generated per day.