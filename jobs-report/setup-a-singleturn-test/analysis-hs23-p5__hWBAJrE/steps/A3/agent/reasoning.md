The user wants me to solve Question A3 from an exam problem.
The differential equation is $y' + y/x = \sin(x)$.
I need to find all solutions $y: (0, \infty) \to \mathbb{R}$ and determine which ones are bounded.

Let's solve the linear first-order ODE: $y' + \frac{1}{x} y = \sin(x)$.
Integrating factor: $\mu(x) = \exp\left( \int \frac{1}{x} dx \right) = \exp(\ln x) = x$ for $x > 0$.
Multiply the ODE by $x$:
$x y' + y = x \sin(x)$
$(x y)' = x \sin(x)$
Integrate both sides with respect to $x$:
$x y = \int x \sin(x) dx$
Use integration by parts: $\int u dv = uv - \int v du$.
Let $u = x$, $dv = \sin(x) dx$. Then $du = dx$, $v = -\cos(x)$.
$\int x \sin(x) dx = -x \cos(x) - \int (-\cos(x)) dx = -x \cos(x) + \sin(x) + C$.
So, $x y = -x \cos(x) + \sin(x) + C$.
$y(x) = -\cos(x) + \frac{\sin(x)}{x} + \frac{C}{x}$.

This is the general solution for $x > 0$.

Now, check which solutions are bounded on $(0, \infty)$.
$y(x) = -\cos(x) + \frac{\sin(x) + C}{x}$.
As $x \to \infty$, $\cos(x)$ oscillates between -1 and 1, so it is bounded.
$\frac{\sin(x) + C}{x} \to 0$ as $x \to \infty$, so it is bounded.
Thus, for any $C \in \mathbb{R}$, $y(x)$ is bounded on $[1, \infty)$.
What about near $x \to 0^+$?
$\lim_{x \to 0^+} y(x) = \lim_{x \to 0^+} \left( -\cos(x) + \frac{\sin(x) + C}{x} \right)$.
$-\cos(x) \to -1$.
$\frac{\sin(x)}{x} \to 1$.
$\frac{C}{x} \to \pm \infty$ if $C \neq 0$.
So for $y(x)$ to be bounded on $(0, \infty)$, we must have $C = 0$.
If $C = 0$, $y(x) = -\cos(x) + \frac{\sin(x)}{x}$.
As $x \to 0^+$, $y(x) \to -1 + 1 = 0$.
As $x \to \infty$, $y(x)$ is bounded.
So the only bounded solution is $y(x) = -\cos(x) + \frac{\sin(x)}{x}$, corresponding to $C=0$.

Let's double check.
ODE: $y' + y/x = \sin x$.
$y = -\cos x + \frac{\sin x}{x}$.
$y' = \sin x + \frac{x \cos x - \sin x}{x^2} = \sin x + \frac{\cos x}{x} - \frac{\sin x}{x^2}$.
$y/x = -\frac{\cos x}{x} + \frac{\sin x}{x^2}$.
$y' + y/x = \sin x + \frac{\cos x}{x} - \frac{\sin x}{x^2} - \frac{\cos x}{x} + \frac{\sin x}{x^2} = \sin x$. Correct.
Boundedness:
$|-\cos x| \le 1$.
$|\frac{\sin x}{x}| \le \frac{1}{x}$. On $(0, 1)$, $1/x$ is unbounded, but combined with $-\cos x$, limit is 0.
Actually, for $C=0$, $y(x) = -\cos x + \frac{\sin x}{x}$.
As $x \to 0^+$, $y(x) \to 0$. So bounded near 0.
As $x \to \infty$, $|y(x)| \le 1 + 1/x \le 2$. So bounded near $\infty$.
Thus $y(x)$ is bounded on $(0, \infty)$.
If $C \neq 0$, $\lim_{x \to 0^+} |y(x)| = \infty$, so unbounded.

So the bounded solution is unique: $y(x) = \frac{\sin x}{x} - \cos x$.

The question asks for:
1. Find solutions $(0, \infty) \to \mathbb{R}$.
2. Which are bounded?

I will write out the solution clearly in Markdown.
Structure:
- State the integrating factor.
- Solve for the general solution.
- Analyze boundedness near $0$ and $\infty$.
- Conclude the general solution and the specific bounded one.

Let's write it down step-by-step.
Equation: $y' + \frac{1}{x}y = \sin(x)$.
Integrating factor $I(x) = e^{\int (1/x) dx} = x$ for $x>0$.
Multiply by $x$: $(xy)' = x \sin x$.
Integrate: $xy = \int x \sin x dx = \sin x - x \cos x + C$.
General solution: $y(x) = \frac{\sin x}{x} - \cos x + \frac{C}{x}$.
Boundedness:
As $x \to \infty$, $|y(x)| \le 1 + 1/|x| + |C|/|x| \le 2 + |C|$, so bounded at infinity.
As $x \to 0^+$, $y(x) \sim -1 + \frac{1+C}{x}$.
For boundedness at 0, we need $1+C = 0 \Rightarrow C = -1$.
Wait! Let me re-evaluate the limit at 0.
$y(x) = \frac{\sin x}{x} - \cos x + \frac{C}{x}$.
As $x \to 0^+$, $\frac{\sin x}{x} \to 1$. $-\cos x \to -1$.
So $y(x) \to 1 - 1 + \lim_{x\to 0^+} \frac{C}{x} = \lim_{x\to 0^+} \frac{C}{x}$.
This limit is 0 if $C=0$, and $\pm \infty$ if $C \neq 0$.
So $C$ must be $0$.
Let's check my previous calculation:
$\int x \sin x dx$.
$u=x, dv=\sin x dx \Rightarrow du=dx, v=-\cos x$.
$\int x \sin x dx = -x \cos x - \int (-\cos x) dx = -x \cos x + \sin x + C$.
So $xy = -x \cos x + \sin x + C$.
$y = -\cos x + \frac{\sin x}{x} + \frac{C}{x}$.
Yes, this is correct.
Limit $x \to 0$: $-\cos x \to -1$. $\frac{\sin x}{x} \to 1$.
So $y(x) \to -1 + 1 + \lim \frac{C}{x} = \lim \frac{C}{x}$.
Thus $C=0$ for boundedness.
My manual check was correct.

Let's double check integration by parts sign.
$\int x \sin x dx$.
Derivative of $x \sin x$? No.
$\frac{d}{dx}(-x \cos x + \sin x) = -\cos x + x \sin x + \cos x = x \sin x$. Correct.
So $xy = \sin x - x \cos x + C$.
$y = \frac{\sin x}{x} - \cos x + \frac{C}{x}$.
Limit $x \to 0$: $\frac{\sin x}{x} \to 1$. $-\cos x \to -1$. Sum $\to 0$.
So for $C=0$, $y(0^+) = 0$. Bounded.
For $C \neq 0$, $C/x \to \infty$. Unbounded.

So the general solution is $y(x) = \frac{\sin x}{x} - \cos x + \frac{C}{x}$ for $C \in \mathbb{R}$.
The only bounded solution is for $C=0$, i.e., $y(x) = \frac{\sin x}{x} - \cos x$.

Wait, is there any subtlety about "beschränkt" (bounded)?
Bounded on $(0, \infty)$ means $\exists M > 0$ such that $|y(x)| \le M$ for all $x \in (0, \infty)$.
For $C=0$, $|y(x)| \le |\frac{\sin x}{x}| + |\cos x| \le 1 + 1 = 2$ for $x \ge 1$.
For $x \in (0, 1)$, $y(x)$ is continuous and has a finite limit as $x \to 0^+$, so it is bounded on $(0, 1]$.
Thus $y(x)$ is bounded on $(0, \infty)$.
For $C \neq 0$, $\lim_{x \to 0^+} y(x) = \infty$, so unbounded.
Everything is solid.

I will formulate the response in German, as the problem is in German.
"Finden Sie die Lösungen ... Welche dieser Lösungen sind beschränkt?"
I will write:
Allgemeine Lösung: $y(x) = \frac{\sin x}{x} - \cos x + \frac{C}{x}$, $C \in \mathbb{R}$.
Beschränkte Lösung: $C=0 \implies y(x) = \frac{\sin x}{x} - \cos x$.

Let's draft the response.
Lineare Differentialgleichung erster Ordnung: $y' + \frac{1}{x}y = \sin(x)$.
Integrierender Faktor: $\mu(x) = \exp\left(\int \frac{1}{x} \,dx\right) = x$ für $x > 0$.
Multiplikation der DGL mit $x$:
$$x y' + y = x \sin(x) \implies (x y)' = x \sin(x)$$
Integration beider Seiten:
$$x y(x) = \int x \sin(x) \,dx$$
Partielle Integration mit $u = x$ und $dv = \sin(x) \,dx$ (also $du = dx$ und $v = -\cos(x)$):
$$\int x \sin(x) \,dx = -x \cos(x) - \int (-\cos(x)) \,dx = -x \cos(x) + \sin(x) + C$$
Somit gilt:
$$x y(x) = \sin(x) - x \cos(x) + C$$
Und für die allgemeine Lösung auf $(0, \infty)$:
$$y(x) = \frac{\sin(x)}{x} - \cos(x) + \frac{C}{x}, \quad C \in \mathbb{R}$$

Beschränktheit:
Wir untersuchen das Verhalten für $x \to 0^+$ und $x \to \infty$.
Für $x \to \infty$:
$|\cos(x)| \le 1$ und $\left|\frac{\sin(x) + C}{x}\right| \le \frac{1 + |C|}{x}$.
Für hinreichend großes $x$ ist die Lösung also beschränkt.
Für $x \to 0^+$:
Es gilt $\lim_{x \to 0^+} \frac{\sin(x)}{x} = 1$ und $\lim_{x \to 0^+} \cos(x) = 1$.
Daher ist $\lim_{x \to 0^+} y(x) = 1 - 1 + \lim_{x \to 0^+} \frac{C}{x} = \lim_{x \to 0^+} \frac{C}{x}$.
Dieser Grenzwert ist genau dann endlich, wenn $C = 0$. In diesem Fall ist $\lim_{x \to 0^+} y(x) = 0$.
Für $C \neq 0$ strebt $|y(x)|$ gegen unendlich, d.h. die Lösung ist bei $0$ nicht beschränkt.
Folglich ist die einzige beschränkte Lösung diejenige mit $C = 0$:
$$y(x) = \frac{\sin(x)}{x} - \cos(x)$$

Check if I missed anything.
The problem statement: "Finden Sie die Lösungen $(0, \infty) \to \mathbb{R}$ der Differentialgleichung $y' + y/x = \sin(x)$. Welche dieser Lösungen sind beschränkt?"
Everything matches.
I will produce the final output.
Format: Markdown.
Language: German (as the problem is in German).
Content: Rigorous reasoning.

One minor point: $\lim_{x\to 0^+} \frac{\sin x}{x} = 1$ is standard.
The reasoning is complete.
I will write it out exactly.
No extra fluff.
Done. 
Let's review the prompt to ensure no specific formatting constraints other than Markdown.
"Write your complete answer to `/app/answers/A3.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded."

I will generate the markdown text.
Structure:
- Heading for Question A3.
- Step 1: General solution.
- Step 2: Boundedness analysis.
- Conclusion.
All math in LaTeX.
Ready. 
Self-Correction/Verification during thought:
Is $\int \frac{1}{x} dx = \ln x$ for $x>0$? Yes.
Is $(xy)' = xy' + y$? Yes.
Is $\int x \sin x dx = \sin x - x \cos x + C$? Yes.
Derivative of $\sin x - x \cos x$: $\cos x - (\cos x - x \sin x) = x \sin x$. Correct.
So $y = \frac{\sin x}{x} - \cos x + \frac{C}{x}$. Correct.
Limit at 0: $\frac{\sin x}{x} \to 1$, $-\cos x \to -1$. Sum $\to 0$. Plus $C/x$.
So $C=0$ for boundedness. Correct.
Limit at infinity: $-\cos x$ is bounded, $\frac{\sin x}{x} \to 0$, $\frac{C}{x} \to 0$. So bounded for all $C$ at infinity.
Thus only $C=0$ works on the whole $(0, \infty)$. Correct.

The output will be just the markdown content.
I will write it carefully.
All steps are clear.
Proceeding. 
Output matches the response. 
One detail: "Finden Sie die Lösungen ... Welche dieser Lösungen sind beschränkt?"
I will explicitly state the set of all solutions and then the bounded subset.
Everything is good. 
Generating response. 
[Done] 
Output Generation. 
(Note: I will write the response in German as requested by the context, but the prompt doesn't strictly enforce language, German is natural here.)
Actually, the prompt is in English but the problem is in German. I'll stick to German for the math solution as it's an exam problem in German.
Wait, the prompt says "You answer exam questions." and the problem is in German. I will provide the answer in German.
Let's draft it.
```markdown
## Lösung zu A3

Gegeben ist die lineare Differentialgleichung erster Ordnung
$$ y' + \frac{1}{x} y = \sin(x), \quad x \in (0, \infty). $$

**1. Allgemeine Lösung**
Wir bestimmen den integrierenden Faktor $\mu(x)$:
$$ \mu(x) = \exp\left( \int \frac{1}{x} \,dx \right) = \exp(\ln x) = x, \quad \text{da } x > 0. $$
Multiplikation der DGL mit $x$ ergibt:
$$ x y' + y = x \sin(x) \implies (x y)' = x \sin(x). $$
Integration beider Seiten nach $x$:
$$ x y(x) = \int x \sin(x) \,dx. $$
Zur Berechnung des Integrals wenden wir partielle Integration an mit $u = x$ und $dv = \sin(x)\,dx$ (folglich $du = dx$ und $v = -\cos(x)$):
$$ \int x \sin(x) \,dx = -x \cos(x) - \int (-\cos(x)) \,dx = -x \cos(x) + \sin(x) + C, $$
wobei $C \in \mathbb{R}$ eine Integrationskonstante ist.
Daraus folgt für $x y(x)$:
$$ x y(x) = \sin(x) - x \cos(x) + C. $$
Durch Division durch $x$ erhalten wir die allgemeine Lösung auf $(0, \infty)$:
$$ y(x) = \frac{\sin(x)}{x} - \cos(x) + \frac{C}{x}, \quad C \in \mathbb{R}. $$

**2. Beschränkte Lösungen**
Wir untersuchen das Verhalten von $y(x)$ an den Rändern des Definitionsbereichs $(0, \infty)$.

*Für $x \to \infty$:*
Der Term $-\cos(x)$ ist beschränkt ($|\cos(x)| \le 1$). Die Terme $\frac{\sin(x)}{x}$ und $\frac{C}{x}$ gehen gegen $0$, sind also ebenfalls beschränkt. Daher ist jede Lösung für hinreichend große $x$ beschränkt.

*Für $x \to 0^+$:*
Es gilt $\lim_{x \to 0^+} \frac{\sin(x)}{x} = 1$ und $\lim_{x \to 0^+} \cos(x) = 1$. Somit verhält sich die Lösung im Grenzwert wie:
$$ \lim_{x \to 0^+} y(x) = 1 - 1 + \lim_{x \to 0^+} \frac{C}{x} = \lim_{x \to 0^+} \frac{C}{x}. $$
Dieser Grenzwert ist genau dann endlich, wenn $C = 0$. In diesem Fall ist $\lim_{x \to 0^+} y(x) = 0$.
Für $C \neq 0$ strebt $|y(x)|$ gegen unendlich, d. h. die Lösung ist auf ganz $(0, \infty)$ nicht beschränkt.

Zusammenfassend ist die einzige beschränkte Lösung diejenige mit $C = 0$:
$$ y(x) = \frac{\sin(x)}{x} - \cos(x). $$
```
This looks perfect. Matches all requirements. I will output this exactly.
One minor thing: The prompt asks for "answers/A3.md". I will just provide the markdown content as instructed.
The prompt says: "Reply only with the exact content of the answer file that the instructions ask for".
So I will output just the markdown text.
Done. 
Let's double check integration by parts sign one last time.
$\int x \sin x dx$. $u=x, dv=\sin x dx \implies du=dx, v=-\cos x$.
$uv - \int v du = -x \cos x - \int (-\cos x) dx = -x \cos x + \sin x$. Correct.
Everything is correct.
Proceeds. 
Output matches response. 
[Final Check]
Question: Find solutions and bounded ones.
Answer gives general solution with C, then identifies C=0 for boundedness.
Reasoning is rigorous.
Format is Markdown.
Language is German.
Ready. 
Output Generation. 
(Self-Correction/Refinement during drafting)
I should make sure the markdown doesn't have any extra text outside the block if the prompt says "Reply only with the exact content". I will just output the markdown.
All good. 
Proceeds. 
[Output Generation] -> *Proceeds*
