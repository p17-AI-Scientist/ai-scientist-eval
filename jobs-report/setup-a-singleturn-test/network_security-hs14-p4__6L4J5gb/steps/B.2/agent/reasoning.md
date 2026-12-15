The user wants me to answer Question B.2 from a university "Network Security" exam.

Context provided:
- Total flows per day: $10^7$
- Probability of a flow being malicious ($P(M)$): $10^{-6}$
- Probability of alarm given malicious ($P(A|M)$): $1$
- Probability of alarm given legitimate ($P(A|L)$): $10^{-5}$

Question B.2 asks for the number of false alarms generated per day, on average.

A false alarm occurs when a *legitimate* flow raises an alarm.
First, I need to find the expected number of legitimate flows per day.
Expected number of flows = $10^7$.
Expected number of malicious flows = $10^7 \times 10^{-6} = 10$.
Expected number of legitimate flows = $10^7 - 10 = 9,999,990$. (Or just approximate as $10^7$ since $10$ is negligible, but exact is better).
Probability of a legitimate flow raising an alarm (false positive rate) = $10^{-5}$.
Expected number of false alarms = (Expected number of legitimate flows) $\times$ $10^{-5}$.
$= 10^7 \times (1 - 10^{-6}) \times 10^{-5}$
$= 10^2 \times (1 - 10^{-6}) = 100 \times 0.999999 = 99.9999$.
Approximately 100 false alarms per day.

Let's double check the exact wording.
"How many false alarms will be generated per day, on average?"
False alarm = False Positive.
Total flows = $N = 10^7$.
$P(\text{malicious}) = p_m = 10^{-6}$.
$P(\text{legitimate}) = p_l = 1 - 10^{-6}$.
$P(\text{alarm} | \text{legitimate}) = 10^{-5}$.
Expected false alarms = $N \times p_l \times P(\text{alarm} | \text{legitimate})$
$= 10^7 \times (1 - 10^{-6}) \times 10^{-5}$
$= 10^2 \times (1 - 10^{-6}) = 100 - 0.0001 = 99.9999$.
Rounding to the nearest integer or keeping it as ~100 is fine. I will state ~100.

Let's structure the answer carefully.
1. Define false alarm: An alarm raised by a legitimate (non-malicious) flow.
2. Calculate the expected number of legitimate flows per day.
   Total flows = $10^7$.
   Expected malicious flows = $10^7 \times 10^{-6} = 10$.
   Expected legitimate flows = $10^7 - 10 = 9,999,990$.
3. Calculate the expected number of false alarms.
   Probability of false alarm per legitimate flow = $10^{-5}$.
   Expected false alarms = $9,999,990 \times 10^{-5} = 99.9999 \approx 100$.
4. Conclude with the final answer.

The prompt says: "Write your complete answer to `/app/answers/B.2.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded."
I will just output the markdown content.

Let's draft it.
```markdown
To find the average number of false alarms per day, we first identify what constitutes a "false alarm" in this context: a false alarm occurs when a **legitimate** (non-malicious) flow triggers an alarm.

1. **Calculate the expected number of legitimate flows per day:**
   The total number of flows observed per day is $N = 10^7$.
   The probability that any given flow is malicious is $P(\text{malicious}) = 10^{-6}$.
   Therefore, the expected number of malicious flows is:
   $$10^7 \times 10^{-6} = 10 \text{ flows/day}.$$
   The expected number of legitimate flows is the remainder:
   $$10^7 - 10 = 9,999,990 \text{ flows/day}.$$
   (Since $10$ is negligible compared to $10^7$, we can also approximate the number of legitimate flows as $10^7$.)

2. **Calculate the expected number of false alarms:**
   We are given that the probability of a legitimate flow raising an alarm (the false positive rate) is $P(\text{alarm} | \text{legitimate}) = 10^{-5}$.
   Multiplying the expected number of legitimate flows by this probability gives the expected number of false alarms:
   $$9,999,990 \times 10^{-5} = 99.9999 \approx 100.$$

Thus, on average, **100 false alarms** will be generated per day.
```

Check calculations:
$10^7 \times 10^{-6} = 10$. Correct.
$10^7 - 10 = 9999990$. Correct.
$9999990 \times 10^{-5} = 99.9999$. Correct.
Approx 100. Correct.

Is there any nuance? "false alarms" = false positives. Yes.
The question says "How many false alarms will be generated per day, on average?"
Answer is 100.

I will format it exactly as requested.
"Write your complete answer to `/app/answers/B.2.md` in Markdown... Give rigorous reasoning..."
I will provide just the markdown text.
Done. 
Let's produce the output. 
One minor point: sometimes exam questions assume $N \approx$ legitimate flows, so $10^7 \times 10^{-5} = 100$. Both yield ~100. I'll stick with the precise calculation but note the approximation. It's rigorous either way.
All good.
Output matches the draft.✅
Proceeds. 
Self-Correction/Verification during thought:
Wait, is there any chance "false alarms" refers to alarms on malicious flows that are legitimate? No, false alarm strictly means alarm on non-malicious.
The math is straightforward.
$E[\text{False Alarms}] = N \times P(L) \times P(A|L) = 10^7 \times (1 - 10^{-6}) \times 10^{-5} \approx 100$.
I'll write it out clearly.
Done. 
Output matches response. 
Proceeds. 
[Output Generation] -> *Proceeds*
