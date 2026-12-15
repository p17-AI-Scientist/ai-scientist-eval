# Answer to Question B.3

**Problem recap**
- Total flows per day: $10^{7}$
- Probability a flow is malicious: $10^{-6}$
- Probability a malicious flow raises an alarm: $1$ (every malicious flow triggers an alarm)
- Probability a legitimate flow raises an alarm (false positive): $10^{-5}$

**Goal**: Compute the expected (average) total number of alarms generated per day.

**Derivation**

A flow can generate an alarm in two mutually exclusive ways:
1. It is *malicious* (probability $p_{\text{mal}} = 10^{-6}$) and always raises an alarm.
2. It is *legitimate* (probability $1 - p_{\text{mal}}$) and raises a false alarm with probability $p_{\text{fp}} = 10^{-5}$.

The expected number of alarms for each case is obtained by linearity of expectation:
\[
E[\text{alarms}] = N \times \big( p_{\text{mal}} \times 1 \; + \; (1 - p_{\text{mal}}) \times p_{\text{fp}} \big)
\]
where $N = 10^{7}$ is the total number of flows.

Plugging in the numbers (using Python to avoid rounding errors):
```python
N = 10**7
p_mal = 1e-6
p_fp = 1e-5
expected_total = N * (p_mal + (1 - p_mal) * p_fp)
print(expected_total)  # 109.9999…
```
The calculation yields:
- Expected malicious alarms: $10^{7} \times 10^{-6} = 10$
- Expected false alarms: $10^{7} \times (1-10^{-6}) \times 10^{-5} = 99.9999\dots$
- **Total expected alarms**: $10 + 99.9999\dots \approx 110$.

**Result**

$$\boxed{\text{Average total alarms per day } \approx 110}$$

The value is slightly less than $110$ (by $0.0001$) due to the negligible factor $(1-10^{-6})$, but for practical purposes we report it as $110$ alarms per day.
