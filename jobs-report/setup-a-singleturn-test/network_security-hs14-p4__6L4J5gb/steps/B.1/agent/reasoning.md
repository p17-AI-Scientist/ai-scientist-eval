The problem asks for the number of malicious flows per day, on average.
Given:
Total flows per day = $10^7$
Probability of a flow being malicious = $10^{-6}$
Expected number of malicious flows = Total flows $\times$ Probability of malicious
$= 10^7 \times 10^{-6} = 10^1 = 10$.

Let's double check.
Total flows = $10^7$.
P(malicious) = $10^{-6}$.
Expected malicious flows = $10^7 \times 10^{-6} = 10$.

The question asks for "How many malicious flows are there per day, on average?"
So the answer is 10.
I should write it in Markdown format as requested.
Provide rigorous reasoning:
Let $N$ be the total number of flows per day, $N = 10^7$.
Let $p_m$ be the probability that a flow is malicious, $p_m = 10^{-6}$.
The expected number of malicious flows per day is $N \times p_m = 10^7 \times 10^{-6} = 10$.

Format: `/app/answers/B.1.md`
I will just output the content of the file.
Content:
The total number of flows observed per day is $N = 10^7$.
The probability that any given flow is malicious is $P(\text{malicious}) = 10^{-6}$.
Assuming the classification of each flow is independent, the expected number of malicious flows per day is the product of the total number of flows and the probability of a flow being malicious:
$$ E[\text{malicious flows}] = N \times P(\text{malicious}) = 10^7 \times 10^{-6} = 10^1 = 10. $$
Thus, on average, there are 10 malicious flows per day.
This matches the requirement.
Ready. 
I will produce the exact content for `/app/answers/B.1.md`.
No extra text. Just the markdown.
Check constraints: "Write your complete answer to `/app/answers/B.1.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded."
I will output just the markdown content.
Done. 
Let's write it out carefully.
"The total number of flows per day is $10^7$.
The probability that any specific flow is malicious is $10^{-6}$.
By linearity of expectation (or simply the definition of expected value for a binomial distribution), the expected number of malicious flows per day is:
$$ \text{Expected malicious flows} = (\text{Total flows}) \times P(\text{malicious}) = 10^7 \times 10^{-6} = 10. $$
Therefore, on average, there are 10 malicious flows per day."
Looks solid.
I will produce exactly this.
One minor point: The prompt says "Write your complete answer to `/app/answers/B.1.md`...". I will just provide the text that goes into that file.
Done. 
Output matches response. 
Proceed. 
(Self-Correction/Verification during thought)
Is there any trick? "10^7 flows... probability 10^-6... expected value = 10". Straightforward.
The question B.1 is worth 0.5 points.
I'll format it nicely.
Done. 
Output generation. 
[Output matches the final drafted text]
```markdown
The total number of flows observed per day is $N = 10^7$.
The probability that any given flow is malicious is $P(\text{malicious}) = 10^{-6}$.

Assuming the malicious nature of each flow is an independent Bernoulli trial, the number of malicious flows per day follows a binomial distribution $B(N, p)$. The expected value (mean) of a binomial distribution is given by $N \times p$.

Therefore, the expected number of malicious flows per day is:
$$ E[\text{malicious flows}] = N \times P(\text{malicious}) = 10^7 \times 10^{-6} = 10^1 = 10. $$

Thus, on average, there are **10** malicious flows per day.
```
Wait, should I include the markdown backticks? The prompt says "Write your complete answer to `/app/answers/B.1.md` in Markdown". Usually, I just output the raw text. I will output the raw text without markdown code blocks to be safe, or just the markdown content itself. I'll stick to raw markdown text.
Actually, it's safer to just output the text directly.
Let's review the exact prompt: "Write your complete answer to `/app/answers/B.1.md` in Markdown (LaTeX or Unicode math is fine)."
I will output just the markdown content.
Done. 
Proceeds. 
[Final Check]
Total flows: $10^7$
P(malicious): $10^{-6}$
Expected = $10^7 \times 10^{-6} = 10$.
Reasoning is clear and rigorous.
Matches request.
Output matches. 
Ready. 
[Output Generation] -> *Proceeds*
