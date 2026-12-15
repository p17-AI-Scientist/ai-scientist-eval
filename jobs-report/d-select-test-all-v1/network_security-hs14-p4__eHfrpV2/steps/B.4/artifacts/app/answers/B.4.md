# Answer to Question B.4

**Problem recap**
- Probability a flow is malicious: $p_{\text{mal}} = 10^{-6}$
- Probability a malicious flow raises an alarm: $1$ (certain)
- Probability a legitimate (non‑malicious) flow raises an alarm (false positive): $p_{\text{fp}} = 10^{-5}$

**Goal**: Compute the probability that a triggered alarm is false, i.e. $P(\text{legitimate}\mid\text{alarm})$.

### Derivation
1. Joint probability of legitimate flow and alarm: $(1-p_{\text{mal}})\times p_{\text{fp}}$.
2. Probability an alarm occurs: $p_{\text{mal}}\times 1 + (1-p_{\text{mal}})\times p_{\text{fp}}$.
3. Conditional probability:
$$
P(\text{false}\mid\text{alarm}) = \frac{(1-p_{\text{mal}})p_{\text{fp}}}{p_{\text{mal}} + (1-p_{\text{mal}})p_{\text{fp}}}.
$$

### Numerical evaluation (Python)
```python
p_mal = 1e-6
p_fp = 1e-5
prob = ((1-p_mal)*p_fp) / (p_mal + (1-p_mal)*p_fp)
print(prob)  # 0.9090908264462058
```
The exact fraction is $\frac{999\,999}{1\,099\,999}\approx0.9090908$.

### Result
$$
\boxed{ \approx 0.91 \text{ (about } 91\% \text{)} }
$$