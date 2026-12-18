# Question B.3 – Expected total number of alarms per day

The IDS processes $10^{7}$ flows each day.  A flow can be **malicious** (always raises an alarm) or **legitimate** (raises an alarm only as a false positive).  Using the parameters from the exam scenario:

- Probability a flow is malicious: $p_{\text{mal}} = 10^{-6}$
- Probability a legitimate flow raises an alarm (false positive): $p_{\text{FP}} = 10^{-5}$

## 1. Expected malicious flows (and alarms)
\[
E[\text{malicious}] = 10^{7} \times 10^{-6} = 10
\]
Since every malicious flow generates an alarm, the expected number of **true alarms** is also $10$.

## 2. Expected legitimate flows
\[
E[\text{legitimate}] = 10^{7} - E[\text{malicious}] = 10^{7} - 10 = 9{,}999{,}990
\]
## 3. Expected false alarms
\[
E[\text{false alarms}] = E[\text{legitimate}] \times p_{\text{FP}}
= (10^{7} - 10) \times 10^{-5}
= 100 - 0.0001 \approx 100
\]
(The subtraction of $0.0001$ is negligible for practical purposes.)

## 4. Total expected alarms
\[
E[\text{total alarms}] = E[\text{true alarms}] + E[\text{false alarms}]
= 10 + (100 - 0.0001)
= 110 - 0.0001 \approx 110
\]

### Result
On average, the IDS will generate **about 110 alarms per day** (≈ 10 true alarms from malicious flows and ≈ 100 false alarms from legitimate flows).
