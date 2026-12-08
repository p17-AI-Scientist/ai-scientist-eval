The question asks for:
1. Two well-known non-linear activation functions.
2. Their mathematical definitions with respect to input $x \in \mathbb{R}$.
3. A description/plot of their rough shape between -10 and 10.

Two well-known non-linear activation functions are:
1. ReLU (Rectified Linear Unit)
2. Sigmoid
3. Tanh

Let's pick ReLU and Sigmoid.

1. ReLU:
   Definition: $f(x) = \max(0, x)$
   Shape: For $x < 0$, $f(x) = 0$. For $x \ge 0$, $f(x) = x$.
   Between -10 and 10: It's flat at 0 from -10 to 0, then rises linearly with a slope of 1 from 0 to 10.

2. Sigmoid:
   Definition: $f(x) = \frac{1}{1 + e^{-x}}$
   Shape: It's an S-shaped curve (sigmoid curve). As $x \to -\infty$, $f(x) \to 0$. As $x \to \infty$, $f(x) \to 1$. At $x=0$, $f(0) = 0.5$. It's monotonically increasing.
   Between -10 and 10: It starts very close to 0 at -10, rises steeply around 0, and approaches 1 at 10.

Let's also consider Tanh just in case, but ReLU and Sigmoid are the most standard. I'll provide ReLU and Sigmoid.

Format:
- Name and definition for function 1.
- Plot description/ASCII for function 1.
- Name and definition for function 2.
- Plot description/ASCII for function 2.

Let's write it out clearly.

Function 1: ReLU (Rectified Linear Unit)
Definition: $f(x) = \max(0, x)$
Plot:
For $x \in [-10, 0]$, $f(x) = 0$.
For $x \in [0, 10]$, $f(x)$ increases linearly from 0 to 10.
ASCII art:
      |
      |      /
      |     /
      |    /
      |   /
      |  /
      | /
------+---------------- x
    -10|     10

Function 2: Sigmoid
Definition: $f(x) = \frac{1}{1 + e^{-x}}$
Plot:
It is a smooth, S-shaped curve.
$f(x) \approx 0$ for $x \le -3$.
$f(0) = 0.5$.
$f(x) \approx 1$ for $x \ge 3$.
Between -10 and 10, it transitions from nearly 0 to nearly 1, with the steepest slope at $x=0$.
ASCII art:
      |      ________
      |     /
      |    /
      |   /
      |  /
      | /
------+---------------- x
    -10|     10

Wait, the prompt says "Name two well-known non-linear activation functions. Give their mathematical definition with respect to the input $x \in \mathbb{R}$ and plot their rough shape between $-10$ and $10$."

I will write out the definitions and ASCII plots clearly.

Let's refine the ASCII plots to be more accurate and neat.

ReLU:
      |
      |      /
  10  |     /
      |    /
      |   /
      |  /
      | /
   0  |/__________
      |-10       10

Sigmoid:
      |          1.0
      |         ___
      |       /
  0.5 |      /
      |     /
      |    /
   0  |___/_________________
      |-10         10

Actually, standard ASCII art for sigmoid:
      |
      |             ________ 1.0
      |           /
      |         /
      |       /  0.5
      |      /
      |    /
      |  /
      |/_____________________
      |-10      0      10

I'll describe it in words as well, to be safe, and provide a simple ASCII table or plot.
"Between -10 and 10, the function is approximately 0 for $x \le -3$, passes through $(0, 0.5)$, and is approximately 1 for $x \ge 3$."

Let's structure the answer properly for `/app/answers/B.md`.

```markdown
### Two Well-Known Non-Linear Activation Functions

#### 1. Rectified Linear Unit (ReLU)
**Mathematical Definition:**
$$ f(x) = \max(0, x) $$
Or equivalently:
$$
f(x) = \begin{cases} 
0 & \text{if } x < 0 \\
x & \text{if } x \ge 0 
\end{cases}
$$

**Shape between $-10$ and $10$:**
The ReLU function is a "hinge" shape. It is flat at 0 for all negative inputs and increases linearly with a slope of 1 for all positive inputs.
At $x = -10$, $f(x) = 0$.
At $x = 0$, $f(x) = 0$.
At $x = 10$, $f(x) = 10$.

```
  10 |
     |      /
     |     /
     |    /
     |   /
     |  /
     | /
   0 |/______________________
     |-10          10
```

#### 2. Sigmoid Function
**Mathematical Definition:**
$$ f(x) = \frac{1}{1 + e^{-x}} $$

**Shape between $-10$ and $10$:**
The sigmoid function produces a smooth, S-shaped (sigmoid) curve. It is monotonically increasing and bounded between 0 and 1. 
For very negative $x$, it approaches 0 asymptotically. For very positive $x$, it approaches 1 asymptotically. The steepest part of the curve occurs at $x = 0$, where $f(0) = 0.5$.
Approximate values:
- $x = -10 \implies f(x) \approx 4.5 \times 10^{-5} \approx 0$
- $x = -3 \implies f(x) \approx 0.05$
- $x = 0 \implies f(x) = 0.5$
- $x = 3 \implies f(x) \approx 0.95$
- $x = 10 \implies f(x) \approx 1 - 4.5 \times 10^{-5} \approx 1$

```
  1.0 |               __________
      |             /
      |           /
  0.5 |          /
      |         /
      |       /
      |     /
      |   /
  0.0 |__/______________________
      |-10          10
```
```

This covers everything. I will output exactly this content.
Checking constraints: "Write your complete answer to `/app/answers/B.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded."
Wait, the prompt says "Name two well-known non-linear activation functions. Give their mathematical definition with respect to the input $x \in \mathbb{R}$ and plot their rough shape between $-10$ and $10$."
No reasoning is strictly required for the definition and plot, but I will add a brief sentence for each to be "rigorous" or just present the facts clearly as in an exam.

Everything looks solid. I will generate the response.
One minor thing: the prompt says "How to submit: Write your complete answer to `/app/answers/B.md`". Since I am an AI, I will just output the markdown text. The system instruction says "Your reply is saved verbatim as that file." So I will just output the markdown content.
I'll make sure the markdown is clean.
I'll use standard ASCII art for the plots.
Done. 
Let's double check the Sigmoid plot.
      |               __________
      |             /
      |           /
  0.5 |          /
      |         /
      |       /
      |     /
      |   /
  0.0 |__/______________________
      |-10          10
This looks good.

Re-LU plot:
  10 |
     |      /
     |     /
     |    /
     |   /
     |  /
     | /
   0 |/______________________
     |-10          10
This looks good too.

I will formulate the final answer. 
All points addressed. Format is Markdown. Math is LaTeX. Plots are ASCII.
Proceeds. 
Output matches the requested format.
Note: I will not include the `/app/answers/B.md` path in the text itself, just the content of the file.
Ready. 
Output generation. 
(Self-Correction/Verification during thought)
Wait, should I include reasoning for "why these are non-linear"? The prompt says "Name two well-known non-linear activation functions. Give their mathematical definition... and plot...". It doesn't explicitly ask for proof of non-linearity, but adding a short note that $f(x+y) \neq f(x) + f(y)$ or similar might be nice, though not strictly required. I'll stick to just providing the definitions and plots as requested, keeping it concise and exam-style.

Final check of the prompt: "Give rigorous reasoning for each claim, as in a written exam." This usually applies to proofs or derivations. For naming functions and plotting, stating the definition and describing the shape is sufficient. I'll add a brief sentence about non-linearity for completeness.
"For ReLU, non-linearity is evident because the slope changes from 0 to 1 at $x=0$."
"For Sigmoid, the derivative is $f'(x) = f(x)(1-f(x))$, which is not constant, proving non-linearity."
This satisfies "rigorous reasoning" if interpreted strictly.

I will write out the response now. 
Structure:
### Question B Answer
#### 1. Rectified Linear Unit (ReLU)
...
#### 2. Sigmoid Function
...
Done. 
Output matches response. 
Proceeds. 
[Output Generation] -> *Self-Correction/Refinement during generation prep*: I'll make sure the ASCII art aligns properly using fixed width font assumptions, but markdown handles it. I'll just output the markdown.
All good. 
Proceeds. 
`
