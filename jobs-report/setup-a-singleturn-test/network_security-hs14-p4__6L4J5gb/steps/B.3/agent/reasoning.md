The problem asks for the total number of alarms generated per day on average.
From the context:
- Total flows per day: $10^7$
- Probability of a flow being malicious: $10^{-6}$
- Probability of a malicious flow raising an alarm: 1
- Probability of a legitimate flow raising an alarm (false positive): $10^{-5}$

Number of malicious flows per day = $10^7 \times 10^{-6} = 10^1 = 10$.
Number of legitimate flows per day = $10^7 - 10 = 10^7(1 - 10^{-6}) \approx 10^7$.
Actually, exact number of legitimate flows = $10^7 - 10 = 9,999,990$.

Number of true alarms (from malicious flows) = $10 \times 1 = 10$.
Number of false alarms (from legitimate flows) = $9,999,990 \times 10^{-5} = 99.9999$.
Approximately 100 false alarms.

Total alarms = True alarms + False alarms = $10 + 99.9999 = 109.9999 \approx 110$.

Let's compute exactly:
Total flows $N = 10^7$.
Malicious $M = N \times 10^{-6} = 10$.
Legitimate $L = N - M = 9,999,990$.
Alarm rate for malicious $P(A|M) = 1$.
Alarm rate for legitimate $P(A|L) = 10^{-5}$.
Total alarms $= M \times P(A|M) + L \times P(A|L) = 10 \times 1 + 9,999,990 \times 0.00001 = 10 + 99.9999 = 109.9999$.

Rounding to nearest integer or keeping as is? Usually in such problems, approximating $L \approx N$ is acceptable, giving $10 + 100 = 110$. I will state the exact calculation and the approximation.

Let's write it out carefully.
Expected number of malicious flows: $E[M] = 10^7 \times 10^{-6} = 10$.
Expected number of legitimate flows: $E[L] = 10^7 \times (1 - 10^{-6}) = 10^7 - 10 = 9,999,990$.
Expected true alarms: $10 \times 1 = 10$.
Expected false alarms: $9,999,990 \times 10^{-5} = 99.9999$.
Total expected alarms: $10 + 99.9999 = 109.9999 \approx 110$.

I will present the reasoning clearly.
Expected number of malicious flows = $10^7 \cdot 10^{-6} = 10$.
Expected number of legitimate flows = $10^7 - 10 = 9,999,990$.
Alarms from malicious flows = $10 \cdot 1 = 10$.
Alarms from legitimate flows = $9,999,990 \cdot 10^{-5} = 99.9999$.
Total alarms = $10 + 99.9999 = 109.9999 \approx 110$.

I'll format it as requested in Markdown.
The prompt says: "Give rigorous reasoning for each claim, as in a written exam."
I will write out the steps clearly.

Structure:
- Define variables and given probabilities.
- Calculate expected number of malicious and legitimate flows.
- Calculate expected true positives and false positives.
- Sum them up for total expected alarms.
- State the final answer clearly.

Check math:
$10^7 \times 10^{-6} = 10$. Correct.
$10^7 - 10 = 9999990$. Correct.
$9999990 \times 10^{-5} = 99.9999$. Correct.
$10 + 99.9999 = 109.9999$. Correct.
Approximation $10^7 \times 10^{-5} = 100$. Total $\approx 110$. Correct.

I will write the exact answer and mention the approximation.
The file path is `/app/answers/B.3.md`.
I will just output the markdown content.
Ready. 
Let's draft it.
```markdown
To find the total number of alarms generated per day on average, we calculate the expected number of true alarms (from malicious flows) and false alarms (from legitimate flows) separately, then sum them.

1. **Expected number of malicious flows:**
   Given $10^7$ total flows per day and a probability of $10^{-6}$ that any flow is malicious:
   $$E[\text{Malicious}] = 10^7 \times 10^{-6} = 10 \text{ flows}$$

2. **Expected number of legitimate flows:**
   The remaining flows are legitimate:
   $$E[\text{Legitimate}] = 10^7 - 10 = 9,999,990 \text{ flows}$$

3. **Expected true alarms:**
   Every malicious flow raises an alarm (probability $= 1$):
   $$\text{True Alarms} = 10 \times 1 = 10$$

4. **Expected false alarms:**
   Each legitimate flow raises an alarm with probability $10^{-5}$:
   $$\text{False Alarms} = 9,999,990 \times 10^{-5} = 99.9999$$
   *(Note: Approximating the legitimate flows as $10^7$ yields exactly $100$ false alarms.)*

5. **Total expected alarms:**
   $$\text{Total Alarms} = \text{True Alarms} + \text{False Alarms} = 10 + 99.9999 = 109.9999$$

Rounding to the nearest whole number, we expect approximately **110** alarms per day.
```
This matches the requirements. I will output exactly this markdown.
Wait, should I include the path in the output? The prompt says "Write your complete answer to `/app/answers/B.3.md` in Markdown... Only this file is graded." It means I just output the content that goes into that file. I will output just the markdown content.
Double check the prompt: "Write your complete answer to `/app/answers/B.3.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded."
I will just provide the markdown text.
All good.
Proceed. 
One minor point: sometimes these problems expect just the number, but "Give rigorous reasoning" means I should show the work. The draft does exactly that.
I'll output it now. 
Self-Correction/Verification during thought:
Is there any ambiguity in "probability for a legitimate flow to raise an alarm be $10^{-5}$"? It clearly means false positive rate = $10^{-5}$.
Total alarms = True Positives + False Positives.
TP = $10^7 \times 10^{-6} \times 1 = 10$.
FP = $(10^7 - 10^1) \times 10^{-5} \approx 100$.
Sum = 110.
Everything is solid.
Output matches draft.✅
Proceeds. 
Output Generation. 
[Done] 
Output matches the response. 
(Note: I will format it cleanly as requested.) 
Final Check of the prompt: "How many alarms will be generated in total per day, on average?"
Answer: ~110.
All steps verified.
Proceeds. 
[Output Generation] -> *Proceeds*
