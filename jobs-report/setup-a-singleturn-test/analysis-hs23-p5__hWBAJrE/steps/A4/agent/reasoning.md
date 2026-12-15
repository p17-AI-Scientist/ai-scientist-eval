The user wants me to solve Question A4 from a university "Analysis" exam.
The problem asks for the solution $(0, \infty) \to \mathbb{R}$ of the initial value problem $y' + y = x^3, y(1) = 1$.

Let's solve the differential equation $y' + y = x^3$.
This is a first-order linear ordinary differential equation of the form $y' + p(x)y = q(x)$, where $p(x) = 1$ and $q(x) = x^3$.

The integrating factor is $\mu(x) = e^{\int p(x) dx} = e^{\int 1 dx} = e^x$.

Multiply the ODE by $\mu(x)$:
$e^x y' + e^x y = x^3 e^x$
$(e^x y)' = x^3 e^x$

Integrate both sides with respect to $x$:
$e^x y = \int x^3 e^x dx$

Let's compute the integral $\int x^3 e^x dx$ using integration by parts.
Let $I_n = \int x^n e^x dx$.
$I_n = x^n e^x - n \int x^{n-1} e^x dx = x^n e^x - n I_{n-1}$.

For $n=3$:
$I_3 = x^3 e^x - 3 I_2$
$I_2 = x^2 e^x - 2 I_1$
$I_1 = x e^x - 1 I_0$
$I_0 = \int e^x dx = e^x$

Substitute back:
$I_1 = x e^x - e^x$
$I_2 = x^2 e^x - 2(x e^x - e^x) = x^2 e^x - 2x e^x + 2e^x$
$I_3 = x^3 e^x - 3(x^2 e^x - 2x e^x + 2e^x) = x^3 e^x - 3x^2 e^x + 6x e^x - 6e^x$
$I_3 = e^x(x^3 - 3x^2 + 6x - 6)$

So, $e^x y = e^x(x^3 - 3x^2 + 6x - 6) + C$
$y(x) = x^3 - 3x^2 + 6x - 6 + C e^{-x}$

Now apply the initial condition $y(1) = 1$:
$1 = 1^3 - 3(1)^2 + 6(1) - 6 + C e^{-1}$
$1 = 1 - 3 + 6 - 6 + C e^{-1}$
$1 = -2 + C e^{-1}$
$3 = C e^{-1}$
$C = 3e$

Substitute $C$ back into the general solution:
$y(x) = x^3 - 3x^2 + 6x - 6 + 3e \cdot e^{-x}$
$y(x) = x^3 - 3x^2 + 6x - 6 + 3e^{1-x}$

Let's double check.
$y'(x) = 3x^2 - 6x + 6 - 3e^{1-x}$
$y' + y = (3x^2 - 6x + 6 - 3e^{1-x}) + (x^3 - 3x^2 + 6x - 6 + 3e^{1-x}) = x^3$. Correct.
$y(1) = 1 - 3 + 6 - 6 + 3e^0 = -2 + 3 = 1$. Correct.

The domain is $(0, \infty)$, which is satisfied.

The format should be Markdown, written to `/app/answers/A4.md`.
I will write out the steps clearly as in an exam.

Step 1: Write the ODE.
Step 2: Find integrating factor.
Step 3: Integrate.
Step 4: Solve for C using initial value.
Step 5: State final solution.

Let's write it down carefully.

Differentialgleichung: $y' + y = x^3$.
Integrierender Faktor: $e^{\int 1 dx} = e^x$.
Multiplizieren mit $e^x$:
$(e^x y)' = x^3 e^x$.
Integration beider Seiten:
$e^x y = \int x^3 e^x dx$.
Partielle Integration für $\int x^3 e^x dx$:
$= x^3 e^x - 3 \int x^2 e^x dx$
$= x^3 e^x - 3(x^2 e^x - 2 \int x e^x dx)$
$= x^3 e^x - 3(x^2 e^x - 2(x e^x - \int e^x dx))$
$= x^3 e^x - 3x^2 e^x + 6x e^x - 6e^x + C$
$= e^x(x^3 - 3x^2 + 6x - 6) + C$.

Also:
$y(x) = x^3 - 3x^2 + 6x - 6 + C e^{-x}$.

Anfangswertbedingung $y(1) = 1$:
$1 = 1 - 3 + 6 - 6 + C e^{-1}$
$1 = -2 + C e^{-1}$
$3 = C e^{-1} \implies C = 3e$.

Lösung:
$y(x) = x^3 - 3x^2 + 6x - 6 + 3e \cdot e^{-x} = x^3 - 3x^2 + 6x - 6 + 3e^{1-x}$.

Check if any specific formatting is needed. "Give rigorous reasoning for each claim, as in a written exam."
So I'll present it as a formal proof/solution.

Let's quickly review the integration by parts to be absolutely sure.
$\int x^3 e^x dx$
$u = x^3, dv = e^x dx \implies du = 3x^2 dx, v = e^x$
$= x^3 e^x - \int 3x^2 e^x dx$
$u = 3x^2, dv = e^x dx \implies du = 6x dx, v = e^x$
$= x^3 e^x - (3x^2 e^x - \int 6x e^x dx)$
$u = 6x, dv = e^x dx \implies du = 6 dx, v = e^x$
$= x^3 e^x - 3x^2 e^x + 6x e^x - \int 6 e^x dx$
$= x^3 e^x - 3x^2 e^x + 6x e^x - 6e^x + C$
$= e^x(x^3 - 3x^2 + 6x - 6) + C$.
Correct.

Initial condition:
$y(1) = 1^3 - 3(1)^2 + 6(1) - 6 + C e^{-1} = 1 - 3 + 6 - 6 + C/e = -2 + C/e$.
Set equal to 1:
$-2 + C/e = 1 \implies C/e = 3 \implies C = 3e$.
Correct.

Final answer:
$y(x) = x^3 - 3x^2 + 6x - 6 + 3e^{1-x}$.

Everything seems solid. I will generate the markdown content now.
No extra fluff, just the solution.
I'll use LaTeX for math.
The prompt says "Write your complete answer to `/app/answers/A4.md` in Markdown".
I will output exactly that.
Wait, since I can't write to files, I will just output the text that goes into the file, as instructed: "Your reply is saved verbatim as that file."
So I'll just provide the markdown content.

```markdown
Zur Lösung der linearen Differentialgleichung erster Ordnung
$$y' + y = x^3$$
bestimmen wir zunächst den integrierenden Faktor. Da $p(x) = 1$ ist, ergibt sich
$$\mu(x) = e^{\int 1 \, dx} = e^x.$$

Multiplizieren wir die Differentialgleichung mit $\mu(x) = e^x$, so lässt sich die linke Seite als Ableitung eines Produkts schreiben:
$$e^x y' + e^x y = x^3 e^x \iff (e^x y)' = x^3 e^x.$$

Nun integrieren wir beide Seiten nach $x$:
$$e^x y = \int x^3 e^x \, dx.$$

Das Integral auf der rechten Seite berechnen wir durch wiederholte partielle Integration:
\begin{align*}
\int x^3 e^x \, dx &= x^3 e^x - 3 \int x^2 e^x \, dx \\
&= x^3 e^x - 3 \left( x^2 e^x - 2 \int x e^x \, dx \right) \\
&= x^3 e^x - 3x^2 e^x + 6 \int x e^x \, dx \\
&= x^3 e^x - 3x^2 e^x + 6 \left( x e^x - \int e^x \, dx \right) \\
&= x^3 e^x - 3x^2 e^x + 6x e^x - 6e^x + C \\
&= e^x (x^3 - 3x^2 + 6x - 6) + C,
\end{align*}
wobei $C \in \mathbb{R}$ eine Integrationskonstante ist.

Daraus folgt für die allgemeine Lösung:
$$y(x) = x^3 - 3x^2 + 6x - 6 + C e^{-x}.$$

Um die Konstante $C$ mittels der Anfangsbedingung $y(1) = 1$ zu bestimmen, setzen wir $x = 1$ ein:
$$1 = 1^3 - 3(1)^2 + 6(1) - 6 + C e^{-1}$$
$$1 = 1 - 3 + 6 - 6 + C e^{-1}$$
$$1 = -2 + C e^{-1}.$$

Daraus erhalten wir:
$$C e^{-1} = 3 \iff C = 3e.$$

Einsetzen von $C$ in die allgemeine Lösung ergibt die eindeutige Lösung des Anfangswertproblems:
$$y(x) = x^3 - 3x^2 + 6x - 6 + 3e \cdot e^{-x} = x^3 - 3x^2 + 6x - 6 + 3e^{1-x}.$$
```
This looks perfect. I will output it exactly.
One minor check: the problem says "Finden Sie die Lösung $(0, \infty) \to \mathbb{R}$ des Anfangswertproblems...". The derived solution is defined on all of $\mathbb{R}$, so it's certainly defined on $(0, \infty)$.
The reasoning is rigorous.
I'm ready.
