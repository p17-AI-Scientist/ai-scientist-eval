The user wants me to answer Question B.1 from a university "Network Security" exam.

**Topic:** Firewalls, IDS and NAT Traversal
**Question B:** IDS
**Problem context:**
- Total flows per day ($N$): $10^7$
- Probability of malicious flow ($P(M)$): $10^{-6}$
- Probability of alarm given malicious flow ($P(A|M)$): $1$
- Probability of alarm given legitimate flow ($P(A|\neg M)$): $10^{-5}$

**Question B.1:** How many malicious flows are there per day, on average?

**Calculation:**
Expected number of malicious flows = Total flows $\times$ Probability of being malicious
$E[\text{Malicious}] = 10^7 \times 10^{-6}$
$E[\text{Malicious}] = 10^1 = 10$

**Structure of the answer:**
- State the given values.
- State the formula for expected value.
- Perform the multiplication.
- State the final result.
- Format as Markdown in `/app/answers/B.1.md`.

**Drafting the response:**
Given:
Total number of flows per day ($N$) = $10^7$
Probability that a flow is malicious ($P(\text{Malicious})$) = $10^{-6}$

To find the average number of malicious flows per day, we calculate the expected value:
$$ \text{Expected Malicious Flows} = N \times P(\text{Malicious}) $$
$$ \text{Expected Malicious Flows} = 10^7 \times 10^{-6} $$
$$ \text{Expected Malicious Flows} = 10^{(7-6)} $$
$$ \text{Expected Malicious Flows} = 10^1 = 10 $$

Therefore, there are 10 malicious flows per day on average.

**Refining for "rigorous reasoning":**
The problem asks for the expected number (average) of malicious flows. Let $X$ be the random variable representing the number of malicious flows in a day. Since each of the $N = 10^7$ flows is independent (implied by the probability assignment for "any flow") and has a probability $p = 10^{-6}$ of being malicious, $X$ follows a Binomial distribution $B(N, p)$. The expected value of a Binomial distribution is $E[X] = Np$.

$E[X] = 10^7 \times 10^{-6} = 10$.

The answer is 10.

**File path:** `/app/answers/B.1.md`
**Content:**
Based on the problem description, we are given the following parameters:
- Total number of flows per day ($N$): $10^7$
- Probability that a specific flow is malicious ($P(\text{Malicious})$): $10^{-6}$

To determine the average (expected) number of malicious flows per day, we multiply the total number of flows by the probability of a flow being malicious.

$$ \text{Average Malicious Flows} = N \times P(\text{Malicious}) $$
$$ \text{Average Malicious Flows} = 10^7 \times 10^{-6} $$
$$ \text{Average Malicious Flows} = 10^{(7-6)} $$
$$ \text{Average Malicious Flows} = 10^1 = 10 $$

There are **10** malicious flows per day on average.

Looks good. I will output the Markdown content.

One detail: The prompt asks me to write the answer to `/app/answers/B.1.md`. Since I cannot actually write files, I must provide the content that *would* be written to that file, formatted as the user requested ("Reply only with the exact content of the answer file..."). Wait, the prompt says "You answer exam questions... Your reply is saved verbatim as that file." This implies I should just output the text content.

Let's double check the prompt instructions: "Write your complete answer to `/app/answers/B.1.md` in Markdown... Give rigorous reasoning... Only this file is graded."

The user prompt says: "Reply only with the exact content of the answer file that the instructions ask for".

So I will output the Markdown text.

**Calculation check:**
$10^7 \times 10^{-6} = 10$. Correct.

**Final Answer Construction:**
$$ \text{Average Malicious Flows} = \text{Total Flows} \times P(\text{Malicious}) $$
$$ = 10^7 \times 10^{-6} $$
$$ = 10 $$

Answer: 10.

I will formulate the text now.

Given:
- Total flows per day ($N$): $10^7$
- Probability a flow is malicious ($P(M)$): $10^{-6}$

The expected number of malicious flows is the product of the total number of flows and the probability of any given flow being malicious.

$$ E[\text{Malicious Flows}] = N \times P(M) $$
$$ E[\text{Malicious Flows}] = 10^7 \times 10^{-6} $$
$$ E[\text{Malicious Flows}] = 10^{7-6} = 10^1 = 10 $$

There are 10 malicious flows per day on average.

I will present this clearly.

One minor thing: The prompt context mentions "sets of related packets". This doesn't change the probability logic, just defines the unit of analysis.

Final check of the question: "How many malicious flows are there per day, on average?"
Yes, just the number.

Ready.
