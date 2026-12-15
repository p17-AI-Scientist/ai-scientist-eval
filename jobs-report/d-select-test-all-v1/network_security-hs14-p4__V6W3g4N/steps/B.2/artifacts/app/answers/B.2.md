# Answer to Question B.2

## Definitions

- Let $N = 10^7$ be the total number of flows observed per day.
- Let $p_{\text{mal}} = 10^{-6}$ be the probability that any flow is malicious.
- Let $p_{\text{leg}} = 1 - p_{\text{mal}} = 1 - 10^{-6}$ be the probability that any flow is legitimate.
- Let $P(\text{alarm} \mid \text{legitimate}) = 10^{-5}$ be the false positive rate.

A **false alarm** (false positive) occurs when a legitimate flow raises an alarm.

## Solution

Define indicator random variables $A_i$ for each flow $i \in \{1, 2, \dots, N\}$, where $A_i = 1$ if flow $i$ generates a false alarm and $0$ otherwise.

For each flow $i$:

$$\mathbb{P}(A_i = 1) = \mathbb{P}(\text{flow } i \text{ is legitimate}) \cdot \mathbb{P}(\text{alarm} \mid \text{legitimate})$$

$$\mathbb{P}(A_i = 1) = (1 - 10^{-6}) \times 10^{-5}$$

The total number of false alarms is $F = \sum_{i=1}^{N} A_i$. By linearity of expectation:

$$\mathbb{E}[F] = \sum_{i=1}^{N} \mathbb{E}[A_i] = N \cdot (1 - 10^{-6}) \cdot 10^{-5}$$

$$\mathbb{E}[F] = 10^7 \times (1 - 10^{-6}) \times 10^{-5}$$

$$\mathbb{E}[F] = 10^7 \times 10^{-5} - 10^7 \times 10^{-6} \times 10^{-5}$$

$$\mathbb{E}[F] = 100 - 10 \times 10^{-5}$$

$$\mathbb{E}[F] = 100 - 0.0001 = 99.9999$$

**Answer: On average, there are $99.9999 \approx 100$ false alarms per day.**
