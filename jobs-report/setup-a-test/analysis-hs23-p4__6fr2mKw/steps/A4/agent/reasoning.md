The user wants me to solve Question A4 of the exam.

**Problem Statement:**
Calculate the line integral $\int_\gamma F(s) \cdot d\vec{s}$ for the curve $\gamma: [0, 1] \to \mathbb{R}^3$ given by $\gamma(t) = (\frac{\pi}{2} \cos(100\pi t), e^{-t^2}, e^{t^2})$.

**Field $F$:**
$F(x, y, z) = \left( yz - \log(z^2 + 1)\sin(x), \quad xz, \quad xy + 3y + \frac{2z\cos(x)}{z^2 + 1} \right)$.

**Method:**
The line integral of a vector field is usually path-dependent. However, if the field is conservative, the integral depends only on the endpoints of the curve.
From Parts A1 and A2, we know that $F$ is *not* conservative.
However, in A2, we found a scalar $\lambda=3$ such that $H = F + \lambda G$ is conservative, where $G(x, y, z) = (0, z, 0)$.
This means $\int_\gamma F \cdot d\vec{s} = \int_\gamma (H - 3G) \cdot d\vec{s} = \int_\gamma H \cdot d\vec{s} - 3 \int_\gamma G \cdot d\vec{s}$.

We need to calculate the endpoints of $\gamma$.
$\gamma(t) = (x(t), y(t), z(t))$ with $x(t) = \frac{\pi}{2} \cos(100\pi t)$, $y(t) = e^{-t^2}$, $z(t) = e^{t^2}$.
Range $t \in [0, 1]$.
Start point $P_0 = \gamma(0) = (\frac{\pi}{2} \cos(0), e^0, e^0) = (\frac{\pi}{2}, 1, 1)$.
End point $P_1 = \gamma(1) = (\frac{\pi}{2} \cos(100\pi), e^{-1}, e^1) = (\frac{\pi}{2} \cdot 1, \frac{1}{e}, e) = (\frac{\pi}{2}, e^{-1}, e)$.

Let's check the curve path for $G$.
$G(x,y,z) = (0, z, 0)$.
$\int_\gamma G \cdot d\vec{s} = \int_0^1 G(\gamma(t)) \cdot \gamma'(t) dt$.
$\gamma'(t) = (x'(t), y'(t), z'(t))$.
$y'(t) = -2t e^{-t^2}$.
$z'(t) = 2t e^{t^2}$.
$G(\gamma(t)) = (0, z(t), 0) = (0, e^{t^2}, 0)$.
$G(\gamma(t)) \cdot \gamma'(t) = 0 \cdot x' + e^{t^2} \cdot (-2t e^{-t^2}) + 0 \cdot z' = -2t e^{t^2} e^{-t^2} = -2t$.
So, $\int_\gamma G \cdot d\vec{s} = \int_0^1 -2t \, dt = [-t^2]_0^1 = -1$.

Now we need to calculate $\int_\gamma H \cdot d\vec{s}$.
Since $H$ is conservative with potential $g(x,y,z) = xyz + 3yz + \cos(x)\log(z^2 + 1)$, we have:
$\int_\gamma H \cdot d\vec{s} = g(P_1) - g(P_0)$.

$P_0 = (\frac{\pi}{2}, 1, 1)$.
$g(P_0) = (\frac{\pi}{2})(1)(1) + 3(1)(1) + \cos(\frac{\pi}{2})\log(1^2 + 1)$
$g(P_0) = \frac{\pi}{2} + 3 + 0 \cdot \log(2) = \frac{\pi}{2} + 3$.

$P_1 = (\frac{\pi}{2}, e^{-1}, e)$.
$g(P_1) = (\frac{\pi}{2})(e^{-1})(e) + 3(e^{-1})(e) + \cos(\frac{\pi}{2})\log(e^2 + 1)$
$g(P_1) = \frac{\pi}{2}(1) + 3(1) + 0 = \frac{\pi}{2} + 3$.

So $g(P_1) - g(P_0) = (\frac{\pi}{2} + 3) - (\frac{\pi}{2} + 3) = 0$.

Thus, $\int_\gamma F \cdot d\vec{s} = 0 - 3(-1) = 3$.

Let's double check everything.
Field $F$:
$F_1 = yz - \log(z^2+1)\sin(x)$
$F_2 = xz$
$F_3 = xy + 3y + \frac{2z\cos(x)}{z^2+1}$

Potential $g$ derived in A3 for $H = F + 3G$ ($G=(0,z,0)$).
$H = F_1 \hat{i} + (F_2+3z) \hat{j} + F_3 \hat{k}$.
$H_1 = yz - \log(z^2+1)\sin(x)$
$H_2 = xz + 3z$
$H_3 = xy + 3y + \frac{2z\cos(x)}{z^2+1}$

Check $\nabla g$:
$g = xyz + 3yz + \cos(x)\log(z^2+1)$.
$\partial_x g = yz - \sin(x)\log(z^2+1) = H_1$. Correct.
$\partial_y g = xz + 3z = H_2$. Correct.
$\partial_z g = xy + 3y + \cos(x) \frac{2z}{z^2+1} = H_3$. Correct.

Potential $g$ is correct.
Potential difference:
Start: $t=0$. $x=\pi/2, y=1, z=1$.
End: $t=1$. $x=\pi/2, y=e^{-1}, z=e$.
$x$ coordinate is constant $\pi/2$ for both points.
$g(\pi/2, y, z) = (\pi/2)yz + 3yz + \cos(\pi/2)\log(z^2+1) = (\pi/2 + 3)yz$.
$g(P_0) = (\pi/2 + 3)(1)(1) = \pi/2 + 3$.
$g(P_1) = (\pi/2 + 3)(e^{-1})(e) = \pi/2 + 3$.
Difference is 0. Correct.

Integral of $G$:
$G = (0, z, 0)$.
$\gamma(t) = (\dots, e^{-t^2}, e^{t^2})$.
$dy = -2t e^{-t^2} dt$.
$G \cdot \gamma' dt = z dy = e^{t^2} (-2t e^{-t^2}) dt = -2t dt$.
$\int_0^1 -2t dt = -1$.
Correct.

Result: $\int F = \int H - 3 \int G = 0 - 3(-1) = 3$.

Structure of the answer:
1.  Define $G$ and express $F = H - 3G$.
2.  Decompose the integral $\int_\gamma F = \int_\gamma H - 3 \int_\gamma G$.
3.  Calculate endpoints of $\gamma$.
4.  Evaluate $\int_\gamma H$ using potential $g$ (from A3).
5.  Evaluate $\int_\gamma G$ directly by line integral calculation.
6.  Sum up the results.

Let's write down the solution steps clearly.

$\gamma(t) = (\frac{\pi}{2} \cos(100\pi t), e^{-t^2}, e^{t^2})$ for $t \in [0, 1]$.
$\gamma(0) = (\frac{\pi}{2}, 1, 1)$.
$\gamma(1) = (\frac{\pi}{2}, e^{-1}, e)$.

$H$ is conservative with potential $g(x, y, z) = xyz + 3yz + \cos(x)\log(z^2 + 1)$.
$\int_\gamma H \cdot d\vec{s} = g(\gamma(1)) - g(\gamma(0))$.
$g(\gamma(0)) = \frac{\pi}{2} \cdot 1 \cdot 1 + 3 \cdot 1 \cdot 1 + 0 = \frac{\pi}{2} + 3$.
$g(\gamma(1)) = \frac{\pi}{2} \cdot e^{-1} \cdot e + 3 \cdot e^{-1} \cdot e + 0 = \frac{\pi}{2} + 3$.
Integral is 0.

$G(x,y,z) = (0, z, 0)$.
$\int_\gamma G \cdot d\vec{s} = \int_0^1 G(\gamma(t)) \cdot \gamma'(t) dt$.
$G(\gamma(t)) = (0, e^{t^2}, 0)$.
$\gamma'(t) = (x'(t), -2t e^{-t^2}, 2t e^{t^2})$.
Dot product: $0 + e^{t^2}(-2t e^{-t^2}) + 0 = -2t$.
Integral $\int_0^1 -2t dt = -1$.

Total integral: $0 - 3(-1) = 3$.

The logic is sound. I will write it out in German as requested by the context ("Analysis" exam).

Note: The prompt asks for the answer in `/app/answers/A4.md`.
The text should be rigorous.

Steps:
1. Introduce decomposition $F = H - 3G$.
2. State linearity of integrals.
3. Compute endpoints.
4. Compute $\int H$ via potential.
5. Compute $\int G$ via direct integration.
6. Final sum.

Check details again.
$\gamma(t) = (\frac{\pi \cos(100\pi t)}{2}, \dots)$.
$x(0) = \frac{\pi}{2}$.
$x(1) = \frac{\pi}{2} \cos(100\pi) = \frac{\pi}{2}$.
$y(0) = 1$.
$y(1) = e^{-1}$.
$z(0) = 1$.
$z(1) = e$.
$g = xyz + 3yz + \cos(x)\log(z^2+1)$.
$g(\pi/2, 1, 1) = \pi/2 + 3 + 0$.
$g(\pi/2, 1/e, e) = (\pi/2)(1/e)(e) + 3(1/e)(e) + 0 = \pi/2 + 3$.
Calculation is robust.

$G = (0, z, 0)$.
$\int y \, dz + z \, dy$? No, it's $\int G \cdot d\mathbf{s} = \int 0 \, dx + z \, dy + 0 \, dz = \int z \, dy$.
$z = e^{t^2}, y = e^{-t^2} \implies dy = -2t e^{-t^2} dt$.
$z dy = e^{t^2} (-2t e^{-t^2}) dt = -2t dt$.
$\int_0^1 -2t dt = -1$.
Calculation is robust.

Final result: 3.

Drafting the response.
Title: Berechnung des Wegintegrals
Start with defining $H$ and $G$ relationship.
$F = H - 3G$.
Linearity $\int F = \int H - 3 \int G$.
Compute endpoints of $\gamma$.
Show $\int_\gamma H = 0$.
Show $\int_\gamma G = -1$.
Combine results.

Is there any ambiguity in $G$? "Sei $G: \mathbb{R}^3 \to \mathbb{R}^3$ das Vektorfeld $G(x, y, z) = (0, z, 0)$." Yes, it's clear.
Is there any domain issue? $\log(z^2+1)$ is defined for all $z$. $z^2+1 \ge 1 > 0$.
All good.

One detail: The prompt for A4 says "Finden Sie ein Potential $g$ für $H$" in A3.
So referencing $g$ from A3 is expected.

Final check on the question text: "Berechnen Sie das Wegintegral ... für $\gamma: [0, 1] \to \mathbb{R}^3, \gamma(t) = (\pi \cos(100\pi t)/2, e^{-t^2}, e^{t^2})$."
Everything matches.

Ready to generate output.
I will format it in Markdown with LaTeX.

The answer file is `/app/answers/A4.md`.
I should provide the content of that file.

Content:
Um das Wegintegral $\int_\gamma F \cdot d\vec{s}$ zu berechnen, nutzen wir die Ergebnisse aus den vorangegangenen Aufgaben.

Es sei $G(x, y, z) = (0, z, 0)$. Aus Aufgabe A2 wissen wir, dass für $\lambda = 3$ das Vektorfeld $H = F + 3G$ konservativ ist. Daraus folgt für $F$:
$$F = H - 3G.$$
Aufgrund der Linearität des Wegintegrals gilt:
$$\int_\gamma F \cdot d\vec{s} = \int_\gamma H \cdot d\vec{s} - 3 \int_\gamma G \cdot d\vec{s}.$$

**1. Berechnung von $\int_\gamma H \cdot d\vec{s}$**

Das Vektorfeld $H$ ist konservativ. Aus Aufgabe A3 kennen wir ein Potential $g: \mathbb{R}^3 \to \mathbb{R}$ für $H$:
$$g(x, y, z) = xyz + 3yz + \cos(x)\log(z^2 + 1).$$
Das Fundamentaltheorem der Pfadintegrale besagt:
$$\int_\gamma H \cdot d\vec{s} = g(\gamma(1)) - g(\gamma(0)).$$

Wir berechnen die Endpunkte des Weges $\gamma(t) = \left(\frac{\pi}{2} \cos(100\pi t), \, e^{-t^2}, \, e^{t^2}\right)$ für $t \in [0, 1]$.
*   Startpunkt bei $t=0$:
    $$\gamma(0) = \left(\frac{\pi}{2} \cos(0), \, e^0, \, e^0\right) = \left(\frac{\pi}{2}, \, 1, \, 1\right).$$
*   Endpunkt bei $t=1$:
    $$\gamma(1) = \left(\frac{\pi}{2} \cos(100\pi), \, e^{-1}, \, e^1\right) = \left(\frac{\pi}{2}, \, e^{-1}, \, e\right).$$

Nun setzen wir diese Punkte in das Potential $g$ ein. Beachten Sie, dass $\cos(\frac{\pi}{2}) = 0$.
$$g(\gamma(0)) = g\left(\frac{\pi}{2}, 1, 1\right) = \frac{\pi}{2} \cdot 1 \cdot 1 + 3 \cdot 1 \cdot 1 + 0 \cdot \log(2) = \frac{\pi}{2} + 3.$$
$$g(\gamma(1)) = g\left(\frac{\pi}{2}, e^{-1}, e\right) = \frac{\pi}{2} \cdot e^{-1} \cdot e + 3 \cdot e^{-1} \cdot e + 0 \cdot \log(e^2 + 1) = \frac{\pi}{2} + 3.$$

Somit ist:
$$\int_\gamma H \cdot d\vec{s} = g(\gamma(1)) - g(\gamma(0)) = \left(\frac{\pi}{2} + 3\right) - \left(\frac{\pi}{2} + 3\right) = 0.$$

**2. Berechnung von $\int_\gamma G \cdot d\vec{s}$**

Das Vektorfeld ist $G(x, y, z) = (0, z, 0)$. Das Wegintegral berechnet sich durch:
$$\int_\gamma G \cdot d\vec{s} = \int_0^1 G(\gamma(t)) \cdot \gamma'(t) \, dt.$$
Die Ableitung von $\gamma$ ist:
$$\gamma'(t) = \left(-50\pi \sin(100\pi t), \, -2t e^{-t^2}, \, 2t e^{t^2}\right).$$
Der Wert des Vektorfeldes entlang des Weges ist:
$$G(\gamma(t)) = (0, \, e^{t^2}, \, 0).$$
Das Skalarprodukt ist:
$$G(\gamma(t)) \cdot \gamma'(t) = 0 \cdot (\dots) + e^{t^2} \cdot (-2t e^{-t^2}) + 0 \cdot (\dots) = -2t.$$
Integration ergibt:
$$\int_\gamma G \cdot d\vec{s} = \int_0^1 -2t \, dt = \left[ -t^2 \right]_0^1 = -1.$$

**3. Endergebnis**

Zusammengefasst erhalten wir für das gesuchte Integral:
$$\int_\gamma F \cdot d\vec{s} = 0 - 3(-1) = 3.$$

Das Wegintegral ist also 3.

The response seems complete and correct. I will put it in the code block.
Wait, I should check the prompt format. "Write your complete answer to `/app/answers/A4.md`".
The user just asks for the content. I will provide the content.

One final check.
$F_2 = xz$. $H_2 = xz + 3z$.
$G_2 = z$.
$H = F + 3G \implies H_2 = F_2 + 3G_2 = xz + 3z$. Correct.
The sign in the integral decomposition.
$\int F = \int (H - 3G) = \int H - 3 \int G$. Correct.
Calculation of $\int G = -1$.
Final result $0 - 3(-1) = 3$. Correct.

Double check the derivative of $\cos(100\pi t/2)$?
It's $(\pi/2) \cos(100\pi t)$.
Derivative is $(\pi/2) (-\sin(100\pi t)) \cdot 100\pi = -50\pi^2 \sin(\dots)$.
Wait, $G_1 = 0$. So $x'(t)$ is irrelevant for the dot product with $G$.
$G_1 \cdot x' + G_2 \cdot y' + G_3 \cdot z'$.
$0 + z \cdot y' + 0$.
$y' = -2t e^{-t^2}$.
$z = e^{t^2}$.
Product $-2t$.
Integral $\int_0^1 -2t dt = -1$.
Correct.

The path $\gamma$ has "wiggles" because of the $100\pi$ term in the cosine.
Does it matter? No, because $F$ is decomposed into a conservative part $H$ and a non-conservative part $G$ whose integral is easy.
Wait, is $G$ conservative?
$\nabla \times G = (-1, 0, 0) \neq 0$. So $G$ is not conservative.
However, $\int G \cdot d\vec{s}$ depends on the path for $G$.
We calculated it explicitly as $\int_0^1 -2t dt$. This is the correct definition of the line integral.
We did *not* use a potential for $G$.
We used potential for $H$.
This is the correct procedure. The path shape (wiggles in x) affects the value of $\int F$, but we handle that by splitting the field.
The path integral for $H$ is path-independent (only endpoints matter).
The path integral for $G$ is path-dependent, so we integrate along $\gamma$ explicitly.
Since we did integrate along $\gamma$ explicitly for $G$, the wiggles in $x$ don't matter (as $G_1=0$).
So the logic holds.

Final sanity check on the potential $g$.
$g = xyz + 3yz + \cos(x)\log(z^2+1)$.
$H = \nabla g$.
$\int H = g(end) - g(start)$.
Correct.

Is there any branch cut for $\log$?
$\log(z^2+1)$ for real $z$. $z^2+1 \ge 1$. Always positive. No branch cut issues.
Standard real logarithm.

Okay, everything looks solid.

Structure of the answer file content:
Header with problem statement? No, just the solution.
Start with "Um das Wegintegral ... zu berechnen...".
Step 1: Decomposition.
Step 2: Points.
Step 3: Integral H.
Step 4: Integral G.
Step 5: Sum.

I will write it out now.
