# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 3

## Question B.2 (0.5 points)

How many false alarms will be generated per day, on average?

## How to submit

Write your complete answer to `/app/answers/B.2.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 3

# Answer to Question B.2

**Problem recap**
- Total flows per day: $10^{7}$
- Probability a flow is malicious: $10^{-6}$
- Probability a malicious flow raises an alarm: $1$ (all malicious flows trigger an alarm)
- Probability a legitimate (non‑malicious) flow raises an alarm (false positive): $10^{-5}$

**Goal**: Compute the expected (average) number of *false* alarms generated per day.

**Derivation**

A false alarm occurs when a flow is *legitimate* **and** it raises an alarm.  For each individual flow the probability of this event is
\[
P(\text{legitimate})\times P(\text{alarm}\mid\text{legitimate})
= (1-10^{-6})\times 10^{-5}.
\]
Using linearity of expectation, the expected number of false alarms in a day is the total number of flows multiplied by that per‑flow probability:
\[
E[\text{false alarms}] = 10^{7}\times (1-10^{-6})\times 10^{-5}.
\]
Evaluating the expression with Python (to avoid any rounding mistakes):
```python
flows = 10**7
p_mal = 1e-6
p_fp = 1e-5
expected_false = flows * (1 - p_mal) * p_fp
print(expected_false)  # → 99.9999…
```
The calculation yields **approximately $100$ false alarms per day**.

**Result**

$$\boxed{\text{Average false alarms per day }\approx 100}$$

This value is the expected count; the actual daily number will vary around 100 due to randomness, but on average the IDS will generate about one hundred false alarms each day.

## Earlier part 4

## Question B.3 (0.5 points)

How many alarms will be generated in total per day, on average?

## How to submit

Write your complete answer to `/app/answers/B.3.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 4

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
