The user wants me to answer Question B from a Computer Vision exam.
The question asks for:
1. Two well-known non-linear activation functions.
2. Their mathematical definition with respect to input $x \in \mathbb{R}$.
3. A description, table, or ASCII art of their rough shape between -10 and 10.

I need to output the answer to `/app/answers/B.md`.
The format should be Markdown.
The reasoning should be rigorous.

Let's pick two common activation functions:
1. ReLU (Rectified Linear Unit)
2. Sigmoid (Logistic function)
Alternatively, Tanh could be used. I'll stick with ReLU and Sigmoid as they are very standard. Or maybe ReLU and Tanh since Tanh is also very common in CV/ML. Let's do ReLU and Sigmoid.

1. **ReLU (Rectified Linear Unit)**
   - Definition: $f(x) = \max(0, x)$
   - Shape:
     - For $x < 0$, $f(x) = 0$.
     - For $x \ge 0$, $f(x) = x$.
     - It looks like a "hinge" or a "V" shape that is flattened at 0 for negative inputs and grows linearly with slope 1 for positive inputs.

2. **Sigmoid (Logistic Function)**
   - Definition: $f(x) = \frac{1}{1 + e^{-x}}$
   - Shape:
     - It is an "S" shape (sigmoidal).
     - As $x \to -\infty$, $f(x) \to 0$.
     - As $x \to +\infty$, $f(x) \to 1$.
     - At $x = 0$, $f(x) = 0.5$.
     - Between -10 and 10, it transitions smoothly from near 0 to near 1. Specifically, at -10 it's very close to 0, at 10 it's very close to 1.

Let's structure the answer for `/app/answers/B.md`.

**Activation Function 1: ReLU (Rectified Linear Unit)**
*   **Mathematical Definition:**
    $$ f(x) = \max(0, x) $$
*   **Shape Description:**
    The function is non-linear. For inputs $x < 0$, the output is flat at 0. For inputs $x \ge 0$, the output increases linearly with a slope of 1 ($f(x) = x$). The graph looks like a straight line along the x-axis for negative values and a 45-degree diagonal line for positive values.
*   **ASCII Art / Table:**
    Roughly:
    x = -10 -> y = 0
    ...
    x = 0 -> y = 0
    ...
    x = 10 -> y = 10

    ASCII:
          /
         /
        /
       /
      /
     /
    /___________________
   0

**Activation Function 2: Sigmoid**
*   **Mathematical Definition:**
    $$ f(x) = \frac{1}{1 + e^{-x}} $$
*   **Shape Description:**
    The function produces a smooth, S-shaped curve. The output is bounded between 0 and 1. At $x=0$, $f(x)=0.5$. As $x$ becomes large and positive, $f(x)$ approaches 1 asymptotically. As $x$ becomes large and negative, $f(x)$ approaches 0 asymptotically. Between -10 and 10, it transitions from nearly 0 to nearly 1.
*   **ASCII Art / Table:**
    x = -10 -> y ≈ 0.000045
    x = 0 -> y = 0.5
    x = 10 -> y ≈ 0.99995

    ASCII:
          ___________
         /
        /
       /
      /
     /
    /
   /
  /
 /
/
___________________________

Let's refine the ASCII art to look better or just provide a description and a small table of values as requested by the prompt ("describe the shape in words, or give a table of values or ASCII art"). I will provide both description and ASCII art for clarity.

**Drafting the content:**

### 1. Rectified Linear Unit (ReLU)

**Definition:**
The mathematical definition of the ReLU function for an input $x \in \mathbb{R}$ is:
$$ \text{ReLU}(x) = \max(0, x) $$

**Shape Description:**
ReLU is a piecewise linear function. For all negative inputs ($x < 0$), the output is exactly 0. For all non-negative inputs ($x \ge 0$), the output is equal to the input ($y = x$). The graph resembles a "kinked" line that is flat on the x-axis for negative values and then rises linearly at a 45-degree angle for positive values.

**Rough Plot (ASCII Art):**
```text
  y
  ^
  |       /
10|      /
  |     /
  |    /
  |   /
  |  /
  | /
  |/___________________> x
 -10  0
```

### 2. Sigmoid Function (Logistic Function)

**Definition:**
The mathematical definition of the Sigmoid function for an input $x \in \mathbb{R}$ is:
$$ \sigma(x) = \frac{1}{1 + e^{-x}} $$

**Shape Description:**
The Sigmoid function produces a smooth, "S-shaped" curve (sigmoid curve). It is non-linear and monotonic increasing. The output is bounded within the interval $(0, 1)$. Specifically, at the origin ($x=0$), the output is $0.5$. As $x$ approaches $-\infty$, the output asymptotically approaches 0. As $x$ approaches $+\infty$, the output asymptotically approaches 1. Between -10 and 10, the function transitions smoothly from values very close to 0 to values very close to 1.

**Rough Plot (ASCII Art):**
```text
  y
  ^
1.0|          _______
   |        /
   |       /
   |      /
0.5|-----/-------------
   |    /
   |   /
   |  /
 0 | /
   |/___________________> x
  -10 0            10
```

This looks complete and rigorous. I will write this into the file content.

Wait, I should check if there are other constraints. "Give rigorous reasoning for each claim". Since this is a definition and description task, the reasoning is implicit in the standard definitions and properties of these functions. I will state the definitions clearly and explain the behavior based on the math.

For ReLU:
Reasoning for shape: The $\max(0, x)$ operator clips any negative value to 0, explaining the flat line at 0. For $x > 0$, the maximum is $x$, explaining the linear growth.

For Sigmoid:
Reasoning for shape: The exponential function $e^{-x}$ grows rapidly for negative $x$ (making denominator large, fraction small) and shrinks to 0 for positive $x$ (making denominator close to 1, fraction close to 1). This creates the saturation at 0 and 1.

I will formulate the final response.

One detail: The prompt asks to write the answer to `/app/answers/B.md`. Since I am simulating the exam taker, I just output the content that should go into that file.

Let's do ReLU and Tanh as well? No, the prompt asks for *two*. ReLU and Sigmoid are the most standard "well-known" ones. I'll stick with those.

Final check of the ASCII art.
ReLU:
   |
   |      /
   |     /
   |    /
   |   /
   |  /
   | /
___|/________
   0

Sigmoid:
   |        __
   |      /
   |     /
___|____/_______
   |   /
   |  /
   | /
   |/
   |

Looks acceptable.

Structure:
# Question B

## 1. Rectified Linear Unit (ReLU)
...
## 2. Sigmoid Function
...

This matches the request.

One minor point: "Give rigorous reasoning for each claim".
Claim: ReLU is defined as max(0, x).
Claim: ReLU shape is flat then linear.
Reasoning: If x
