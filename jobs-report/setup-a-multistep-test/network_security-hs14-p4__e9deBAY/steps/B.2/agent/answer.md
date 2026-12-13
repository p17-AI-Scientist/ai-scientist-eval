The average number of false alarms per day can be calculated using the given probabilities and the total number of flows.

Given:
- Total number of flows per day, \( N = 10^7 \)
- Probability of a legitimate flow raising an alarm (false positive), \( P(\text{false alarm}) = 10^{-5} \)
- Probability of any flow being malicious, \( P(\text{malicious}) = 10^{-6} \)
- Probability that a malicious flow raises an alarm, \( P(\text{alarm} | \text{malicious}) = 1 \)

First, calculate the number of legitimate flows:
\[ N_{\text{legitimate}} = N \times (1 - P(\text{malicious})) \]
\[ N_{\text{legitimate}} = 10^7 \times (1 - 10^{-6}) \]
\[ N_{\text{legitimate}} \approx 10^7 \]

Next, calculate the expected number of false alarms:
\[ \text{False alarms} = N_{\text{legitimate}} \times P(\text{false alarm}) \]
\[ \text{False alarms} = 10^7 \times 10^{-5} \]
\[ \text{False alarms} = 100 \]

Therefore, there will be on average \( 100 \) false alarms per day.
