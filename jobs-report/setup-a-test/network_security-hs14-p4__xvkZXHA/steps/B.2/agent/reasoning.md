The user wants the solution to Question B.2 from a Network Security exam.

**Question B.2:**
- Total flows per day: $N = 10^7$
- Probability of a flow being malicious: $P(M) = 10^{-6}$
- Probability of a flow being legitimate: $P(L) = 1 - P(M) = 1 - 10^{-6}$
- Probability of a malicious flow raising an alarm (True Positive Rate): $P(A|M) = 1$
- Probability of a legitimate flow raising an alarm (False Positive Rate): $P(A|L) = 10^{-5}$
- Goal: Find the expected number of false alarms per day.

**Reasoning:**
1. A false alarm occurs when a legitimate flow raises an alarm.
2. Number of legitimate flows $L_{count} \approx N \times P(L) = 10^7 \times (1 - 10^{-6})$.
   - Actually, the expected number of legitimate flows is $N \times (1 - P(M))$.
   - Since $10^{-6}$ is small compared to 1, $1 - 10^{-6} \approx 1$.
   - $10^7 \times (1 - 10^{-6}) = 10^7 - 10 = 9,999,990$.
3. The expected number of false alarms is the expected number of legitimate flows multiplied by the probability that a legitimate flow raises an alarm.
   - $E[\text{False Alarms}] = E[L_{count}] \times P(A|L)$
   - $E[\text{False Alarms}] = N \times (1 - P(M)) \times P(A|L)$
   - $E[\text{False Alarms}] = 10^7 \times (1 - 10^{-6}) \times 10^{-5}$
4. Calculation:
   - $10^7 \times 10^{-5} = 10^2 = 100$
   - $(1 - 10^{-6}) \approx 1$
   - So, $100 \times 1 = 100$.
   - More precisely: $100 \times (0.999999) = 99.9999$.
   - Rounding to nearest integer is usually expected in these contexts, or just keeping the scientific notation.
   - Given the approximations usually implicit in such exam problems (where $10^{-6}$ is negligible compared to 1), the answer is 100.

Let's write down the steps clearly.
1. Define events: $M$ = malicious, $L$ = legitimate, $A$ = alarm.
2. We need $E[\text{False Alarms}]$.
3. False alarms correspond to $L \cap A$.
4. Probability of $L$ is $1 - 10^{-6}$.
5. Probability of $A$ given $L$ is $10^{-5}$.
6. Expected number of legitimate flows is $10^7 \times (1 - 10^{-6})$.
7. Expected number of false alarms is (Expected number of legitimate flows) $\times$ (False positive rate).
8. $10^7 \times (1 - 10^{-6}) \times 10^{-5} \approx 10^7 \times 1 \times 10^{-5} = 100$.

The exact calculation:
$10^7 \times (1 - 0.000001) \times 0.00001$
$= 10,000,000 \times 0.999999 \times 0.00001$
$= 9,999,990 \times 0.00001$
$= 99.9999$

Rounding to the nearest integer gives 100. In the context of "dream accuracies" and order of magnitude numbers, 100 is the intended answer.

Let's format the output as requested.
File: `/app/answers/B.2.md`
Content: Markdown with reasoning.

**Drafting the response:**
**Answer:** 100 false alarms per day.

**Reasoning:**
A false alarm is generated when a legitimate flow triggers the IDS alarm. To find the expected number of false alarms, we first determine the expected number of legitimate flows and then apply the false positive rate.

1.  **Calculate the number of legitimate flows:**
    Let $N$ be the total number of flows ($10^7$).
    Let $P(M)$ be the probability a flow is malicious ($10^{-6}$).
    The probability a flow is legitimate, $P(L)$, is $1 - P(M) = 1 - 10^{-6}$.
    
    The expected number of legitimate flows is:
    $$ E[L] = N \times P(L) = 10^7 \times (1 - 10^{-6}) = 10^7 - 10 = 9,999,990 $$

2.  **Calculate the expected number of false alarms:**
    Let $P(A|L)$ be the probability of an alarm given a legitimate flow ($10^{-5}$).
    
    The expected number of false alarms ($E[FA]$) is:
    $$ E[FA] = E[L] \times P(A|L) $$
    $$ E[FA] = 9,999,990 \times 10^{-5} $$
    $$ E[FA] = 99.9999 $$

Rounding to the nearest whole number, there are approximately **100** false alarms per day. (Note: Since $10^{-6}$ is negligible compared to 1, one could also approximate $E[L] \approx N$, leading to $10^7 \times 10^{-5} = 100$).

Double check constraints: "Write your complete answer to `/app/answers/B.2.md`... Give rigorous reasoning".

I will output the Markdown content.

One small detail: The prompt asks for the content of the file. I should provide just the content.

Structure:
**Answer:** ...
**Reasoning:** ...

Final check of the math.
$10^7$ flows.
$10^{-6}$ malicious -> $10$ malicious flows.
$1 - 10^{-6}$ legitimate -> $10^7 - 10$ legitimate flows.
False positive rate $10^{-5}$.
False alarms = $(10^7 - 10) \times 10^{-5} = 100 - 0.0001 = 99.9999$.
Rounding to 100 is correct.

Also, the prompt mentions "IDS vendors dream of accuracies like this". This implies standard simplified probability models where $P(M)$ is small enough that $N(1-P(M)) \approx N$.
$10^7 \times 10^{-5} = 100$.
This confirms the expected answer is 100.

I will write the solution now.
