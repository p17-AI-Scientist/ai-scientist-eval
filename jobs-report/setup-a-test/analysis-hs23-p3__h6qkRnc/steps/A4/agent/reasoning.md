The user wants me to answer Question A4 from an Analysis exam.

**Problem Context:**
Function $f: (-3, 3) \times (-3, 3) \to \mathbb{R}$ defined by $f(x, y) = \sin(x) \cos(y)$.

**Task:**
Determine for each critical point found in A3 whether it is a local minimum, local maximum, or saddle point.

**Recall Critical Points from A3:**
1. $P_1 = (\frac{\pi}{2}, 0)$
2. $P_2 = (-\frac{\pi}{2}, 0)$
3. $P_3 = (0, \frac{\pi}{2})$
4. $P_4 = (0, -\frac{\pi}{2})$

**Recall Hessian Matrix from A2:**
$H_f(x,y) = \begin{pmatrix} -\sin(x)\cos(y) & -\cos(x)\sin(y) \\ -\cos(x)\sin(y) & -\sin(x)\cos(y) \end{pmatrix}$

**Method:**
Use the Second Derivative Test.
Compute the determinant of the Hessian $D = \det(H_f) = f_{xx}f_{yy} - (f_{xy})^2$ and check the sign of $f_{xx}$ at each critical point.

1.  **If $D > 0$ and $f_{xx} < 0$:** Local Maximum.
2.  **If $D > 0$ and $f_{xx} > 0$:** Local Minimum.
3.  **If $D < 0$:** Saddle Point.
4.  **If $D = 0$:** Test fails (inconclusive).

Let's evaluate $D$ and $f_{xx}$ for each point.

**General form of $D$:**
$f_{xx} = -\sin(x)\cos(y)$
$f_{yy} = -\sin(x)\cos(y)$
$f_{xy} = -\cos(x)\sin(y)$

$D(x,y) = (-\sin(x)\cos(y))^2 - (-\cos(x)\sin(y))^2$
$D(x,y) = \sin^2(x)\cos^2(y) - \cos^2(x)\sin^2(y)$

At critical points:
Either $\cos(x)=0$ or $\cos(y)=0$.
Also $\sin(x)=0$ or $\sin(y)=0$.

Let's look at specific points.

**Point 1: $P_1 = (\frac{\pi}{2}, 0)$**
$x = \pi/2 \implies \sin(\pi/2) = 1, \cos(\pi/2) = 0$.
$y = 0 \implies \sin(0) = 0, \cos(0) = 1$.

$f_{xx} = -1 \cdot 1 = -1$
$f_{yy} = -1 \cdot 1 = -1$
$f_{xy} = -0 \cdot 0 = 0$

$D = (-1)(-1) - (0)^2 = 1 > 0$.
Since $D > 0$ and $f_{xx} < 0$, $P_1$ is a **local maximum**.
Value: $f(\pi/2, 0) = 1 \cdot 1 = 1$.

**Point 2: $P_2 = (-\frac{\pi}{2}, 0)$**
$x = -\pi/2 \implies \sin(-\pi/2) = -1, \cos(-\pi/2) = 0$.
$y = 0 \implies \sin(0) = 0, \cos(0) = 1$.

$f_{xx} = -(-1) \cdot 1 = 1$
$f_{yy} = 1$
$f_{xy} = 0$

$D = (1)(1) - 0 = 1 > 0$.
Since $D > 0$ and $f_{xx} > 0$, $P_2$ is a **local minimum**.
Value: $f(-\pi/2, 0) = -1 \cdot 1 = -1$.

**Point 3: $P_3 = (0, \frac{\pi}{2})$**
$x = 0 \implies \sin(0) = 0, \cos(0) = 1$.
$y = \pi/2 \implies \sin(\pi/2) = 1, \cos(\pi/2) = 0$.

$f_{xx} = -0 \cdot 0 = 0$
$f_{yy} = 0$
$f_{xy} = -1 \cdot 1 = -1$

$D = (0)(0) - (-1)^2 = -1 < 0$.
Since $D < 0$, $P_3$ is a **saddle point**.
Value: $f(0, \pi/2) = 0 \cdot 0 = 0$.

**Point 4: $P_4 = (0, -\frac{\pi}{2})$**
$x = 0 \implies \sin(0) = 0, \cos(0) = 1$.
$y = -\pi/2 \implies \sin(-\pi/2) = -1, \cos(-\pi/2) = 0$.

$f_{xx} = -0 \cdot 0 = 0$
$f_{yy} = 0$
$f_{xy} = -1 \cdot (-1) = 1$

$D = (0)(0) - (1)^2 = -1 < 0$.
Since $D < 0$, $P_4$ is a **saddle point**.
Value: $f(0, -\pi/2) = 0 \cdot 0 = 0$.

**Conclusion:**
- $(\pi/2, 0)$: Local Maximum.
- $(-\pi/2, 0)$: Local Minimum.
- $(0, \pi/2)$: Saddle Point.
- $(0, -\pi/2)$: Saddle Point.

Structure the answer:
1. State the criteria (Hessian determinant test).
2. Evaluate Hessian determinant $D$ and second derivative $f_{xx}$ for each point.
3. Classify based on signs.
4. Summarize results.

Check constraints:
- Only file `/app/answers/A4.md` is graded.
- Markdown format.
- Rigorous reasoning.

Let's write it out.

Hessian Matrix $H_f(x,y)$ entries:
$f_{xx} = -\sin(x)\cos(y)$
$f_{yy} = -\sin(x)\cos(y)$
$f_{xy} = -\cos(x)\sin(y)$

Determinant $D(x,y) = f_{xx} f_{yy} - (f_{xy})^2 = \sin^2(x)\cos^2(y) - \cos^2(x)\sin^2(y)$.

Point $(\frac{\pi}{2}, 0)$:
$x=\pi/2, y=0$.
$f_{xx} = -1 \cdot 1 = -1$.
$D = 1^2 \cdot 1^2 - 0^2 = 1$.
$D > 0, f_{xx} < 0 \implies$ max.

Point $(-\frac{\pi}{2}, 0)$:
$x=-\pi/2, y=0$.
$f_{xx} = -(-1) \cdot 1 = 1$.
$D = (-1)^2 \cdot 1^2 - 0^2 = 1$.
$D > 0, f_{xx} > 0 \implies$ min.

Point $(0, \frac{\pi}{2})$:
$x=0, y=\pi/2$.
$f_{xx} = -0 \cdot 0 = 0$.
$D = 0 - 1^2 \cdot 1^2 = -1$.
$D < 0 \implies$ saddle.

Point $(0, -\frac{\pi}{2})$:
$x=0, y=-\pi/2$.
$f_{xx} = -0 \cdot 0 = 0$.
$D = 0 - 1^2 \cdot (-1)^2 = -1$.
$D < 0 \implies$ saddle.

The logic holds. I will format this cleanly in LaTeX within Markdown.

One small detail: The problem is in German ("Begründen Sie", "Finden Sie", "Entscheiden Sie"). The response should be in German as per the previous turn's style.

Translation check:
- Local maximum -> lokales Maximum
- Local minimum -> lokales Minimum
- Saddle point -> Sattelpunkt
- Hessian determinant -> Determinante der Hessschen Matrix / Diskriminante $D$

Drafting the response:
Wir untersuchen die kritischen Punkte mit dem Kriterium für lokale Extremwerte über die Hesssche Matrix. Sei $D(x,y) = \det(H_f(x,y)) = f_{xx}(x,y)f_{yy}(x,y) - f_{xy}(x,y)^2$.

Die Einträge der Hessschen Matrix sind:
$f_{xx} = -\sin(x)\cos(y)$
$f_{yy} = -\sin(x)\cos(y)$
$f_{xy} = -\cos(x)\sin(y)$

Die Determinante berechnet sich zu:
$D(x,y) = \sin^2(x)\cos^2(y) - \cos^2(x)\sin^2(y)$

Wir prüfen nun jeden der in Aufgabe A3 gefundenen kritischen Punkte:

1. $P_1 = (\frac{\pi}{2}, 0)$:
   $x=\frac{\pi}{2}, y=0 \implies \sin(x)=1, \cos(x)=0, \sin(y)=0, \cos(y)=1$.
   $f_{xx} = -1\cdot 1 = -1$
   $D = 1^2 \cdot 1^2 - 0 = 1$
   Da $D > 0$ und $f_{xx} < 0$, liegt hier ein **lokales Maximum** vor.

2. $P_2 = (-\frac{\pi}{2}, 0)$:
   $x=-\frac{\pi}{2}, y=0 \implies \sin(x)=-1, \cos(x)=0, \sin(y)=0, \cos(y)=1$.
   $f_{xx} = -(-1)\cdot 1 = 1$
   $D = (-1)^2 \cdot 1^2 - 0 = 1$
   Da $D > 0$ und $f_{xx} > 0$, liegt hier ein **lokales Minimum** vor.

3. $P_3 = (0, \frac{\pi}{2})$:
   $x=0, y=\frac{\pi}{2} \implies \sin(x)=0, \cos(x)=1, \sin(y)=1, \cos(y)=0$.
   $f_{xx} = -0\cdot 0 = 0$
   $D = 0 - 1^2 \cdot 1^2 = -1$
   Da $D < 0$, liegt hier ein **Sattelpunkt** vor.

4. $P_4 = (0, -\frac{\pi}{2})$:
   $x=0, y=-\frac{\pi}{2} \implies \sin(x)=0, \cos(x)=1, \sin(y)=-1, \cos(y)=0$.
   $f_{xx} = -0\cdot 0 = 0$
   $D = 0 - 1^2 \cdot (-1)^2 = -1$
   Da $D < 0$, liegt hier ein **Sattelpunkt** vor.

Final check of the question phrasing "Entscheiden Sie für jeden kritischen Punkt...".
The list covers all four points. The reasoning is rigorous.

One check on notation:
Is it better to calculate D directly or evaluate at points? Both are fine. Evaluating at points is clearer for the reader to follow the logic for each specific point.
$f_{xy}^2$ is always non-negative, so subtracting it reduces the value.
$\sin^2(x)\cos^2(y) \le 1$.
$\cos^2(x)\sin^2(y) \le 1$.
At $P_1$: $\sin^2(x)=1, \cos^2(y)=1 \implies 1$. Term 2 is 0. Result 1. Correct.
At $P_3$: $\sin^2(x)=0 \implies$ Term 1 is 0. Term 2 is $1 \cdot 1 = 1$. Result -1. Correct.

Everything seems solid. I will generate the markdown content now.
The file path is `/app/answers/A4.md`.
Language: German.
Format: Markdown with LaTeX.

Content structure:
- Introduction of the Hessian test criteria.
- Application to the four points.
- Conclusion summary.

One detail on $P_3$ and $P_4$:
$P_3 = (0, \pi/2)$. $f(0, \pi/2) = 0$.
Along x-axis ($y=\pi/2$), $f(x, \pi/2) = \sin(x)\cdot 0 = 0$.
Along y-axis ($x=0$), $f(0, y) = \sin(0)\cos(y) = 0$.
Wait, looking at the graph...
$f(x,y) = \sin(x)\cos(y)$.
At $(0, \pi/2)$:
$f(x, \pi/2) = \sin(x) \cos(\pi/2) = 0$.
$f(0, y) = \sin(0) \cos(y) = 0$.
Along $y=x$, $f(x,x) = \sin(x)\cos(x) = 0.5 \sin(2x)$. Near 0, this looks like $x$.
It's clearly a saddle point since the function is 0 on the axes intersecting here, but changes sign.
Wait, along $y=\pi/2$, $f$ is identically 0. Along $x=0$, $f$ is identically 0.
Is that right?
$f(x,y) = \sin(x)\cos(y)$.
If $x=0$, $\sin(0)=0$, so $f=0$.
If $y=\pi/2$, $\cos(\pi/2)=0$, so $f=0$.
So the function vanishes on the union of the x-axis and the line $y=\pi/2$.
Near $(0, \pi/2)$:
Take $(\epsilon, \pi/2 + \epsilon)$.
$f = \sin(\epsilon) \cos(\pi/2 + \epsilon) \approx \epsilon \cdot (-\sin(\epsilon)) \approx -\epsilon^2 < 0$.
Take $(\epsilon, \pi/2 - \epsilon)$.
$f = \sin(\epsilon) \cos(\pi/2 - \epsilon) \approx \epsilon \cdot \sin(\epsilon) \approx \epsilon^2 > 0$.
Yes, saddle point. The Hessian test confirms this ($D < 0$). The fact that $f_{xx}=0$ is consistent with a saddle point where the "curvature" in one direction is zero (along the line $y=\pi/2$), but the mixed derivative indicates the saddle structure. Specifically, the eigenvalues of the Hessian are $\lambda_1 = -1, \lambda_2 = 1$. One positive, one negative eigenvalue $\implies$ saddle.

Calculation for $P_3$ Hessian eigenvalues:
Matrix $\begin{pmatrix} 0 & -1 \\ -1 & 0 \end{pmatrix}$.
Char eq: $\lambda^2 - 1 = 0 \implies \lambda = \pm 1$.
Confirmed.

Calculation for $P_1$ Hessian eigenvalues:
Matrix $\begin{pmatrix} -1 & 0 \\ 0 & -1 \end{pmatrix}$.
Eigenvalues -1, -1. Max. Confirmed.

Calculation for $P_2$ Hessian eigenvalues:
Matrix $\begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$.
Eigenvalues 1, 1. Min. Confirmed.

Ready to write. The request asks for the answer file content only. I will provide the markdown text.
The prompt says "You answer exam questions... Your reply is saved verbatim as that file."
So I should output the markdown content directly.

Wait, I should check if the user wants the file path or just the content.
"Write your complete answer to `/app/answers/A4.md`... Your reply is saved verbatim as that file."
This implies I act as the system generating the file content. I will provide the text that goes into the file.

The prompt is:
"## How to submit
Write your complete answer to `/app/answers/A4.md` ... Your reply is saved verbatim as that file."

So the output should be the Markdown content.

One detail: $P_3$ and $P_4$ are $y$-centers.
$f_{xx} = 0$ means the curvature along the x-direction is zero (inflection point along the curve $y=const=\pm \pi/2$).
The saddle nature comes from the y-direction curvature interacting with the x-cross term?
Actually $f_{yy} = 0$ too.
$H = \begin{pmatrix} 0 & -1 \\ -1 & 0 \end{pmatrix}$.
The quadratic form is $-2xy$.
This is a saddle.

Okay, writing the solution.

Final check of the points coordinates from A3.
A3 results:
$(\pi/2, 0)$, $(-\pi/2, 0)$, $(0, \pi/2)$, $(0, -\pi/2)$.
All correct.

I will formulate the response now.
The language is German.
Math in LaTeX.
Reasoning included.

Steps:
1. Define Hessian and Determinant criteria.
2. Compute $D$ and $f_{xx}$ for each point.
3. Conclude classification.

Answer text:
Wir verwenden den Zweiten-Ableitungs-Test (Hessische Matrix), um die Art der kritischen Punkte zu bestimmen.
Sei $D(x, y) = \det(H_f(x, y))$.

Die Einträge der Hessschen Matrix $H_f$ sind:
$f_{xx} = -\sin(x)\cos(y)$
$f_{yy} = -\sin(x)\cos(y)$
$f_{xy} = -\cos(x)\sin(y)$

Die Determinante berechnet sich zu:
$D(x, y) = f_{xx} f_{yy} - (f_{xy})^2 = \sin^2(x)\cos^2(y) - \cos^2(x)\sin^2(y)$.

**Kriterien:**
- Ist $D > 0$ und $f_{xx} > 0$, so liegt ein lokales Minimum vor.
- Ist $D > 0$ und $f_{xx} < 0$, so liegt ein lokales Maximum vor.
- Ist $D < 0$, so liegt ein Sattelpunkt vor.

Wir untersuchen nun die vier kritischen Punkte:

1. **Punkt $P_1 = (\frac{\pi}{2}, 0)$**
   Hier gilt $\sin(\frac{\pi}{2})=1, \cos(\frac{\pi}{2})=0$ und $\sin(0)=0, \cos(0)=1$.
   Einsetzen in die Ableitungen:
   $f_{xx} = -1 \cdot 1 = -1$
   $D = 1^2 \cdot 1^2 - 0 = 1$
   Da $D > 0$ und $f_{xx} < 0$, ist $P_1$ ein **lokales Maximum**.

2. **Punkt $P_2 = (-\frac{\pi}{2}, 0)$**
   Hier gilt $\sin(-\frac{\pi}{2})=-1, \cos(-\frac{\pi}{2})=0$ und $\sin(0)=0, \cos(0)=1$.
   Einsetzen in die Ableitungen:
   $f_{xx} = -(-1) \cdot 1 = 1$
   $D = (-1)^2 \cdot 1^2 - 0 = 1$
   Da $D > 0$ und $f_{xx} > 0$, ist $P_2$ ein **lokales Minimum**.

3. **Punkt $P_3 = (0, \frac{\pi}{2})$**
   Hier gilt $\sin(0)=0, \cos(0)=1$ und $\sin(\frac{\pi}{2})=1, \cos(\frac{\pi}{2})=0$.
   Einsetzen in die Ableitungen:
   $f_{xx} = -0 \cdot 0 = 0$
   $D = 0 - 1^2 \cdot 1^2 = -1$
   Da $D < 0$, ist $P_3$ ein **Sattelpunkt**.

4. **Punkt $P_4 = (0, -\frac{\pi}{2})$**
   Hier gilt $\sin(0)=0, \cos(0)=1$ und $\sin(-\frac{\pi}{2})=-1, \cos(-\frac{\pi}{2})=0$.
   Einsetzen in die Ableitungen:
   $f_{xx} = -0 \cdot 0 = 0$
   $D = 0 - 1^2 \cdot (-1)^2 = -1$
   Da $D < 0$, ist $P_4$ ein **Sattelpunkt**.

**Zusammenfassung:**
- $(\frac{\pi}{2}, 0)$: Lokales Maximum
- $(-\frac{\pi}{2}, 0)$: Lokales Minimum
- $(0, \frac{\pi}{2})$: Sattelpunkt
- $(0, -\frac{\pi}{2})$: Sattelpunkt

Looks good. Use LaTeX for math. Ensure Markdown formatting.
The prompt asks to "Write your complete answer to...". The model output *is* the file content.

One minor point: The user prompt says "Problem 3 (8 points)" then "Question A1", "A2", "A3", "A4". The current request is A4. I should provide just the answer to A4.

Final check on the file path provided in the prompt: `/app/answers/A4.md`.
I will output the Markdown content.

One detail: $D(x,y)$ calculation.
$f_{xx} = -\sin x \cos y$
$f_{yy} = -\sin x \cos y$
$f_{xy} = -\cos x \sin y$
$D = (-\sin x \cos y)(-\sin x \cos y) - (-\cos x \sin y)^2 = \sin^2 x \cos^2 y - \cos^2 x \sin^2 y$.
This is correct.

Point $P_1(\pi/2, 0)$:
$\sin(\pi/2)=1, \cos(\pi/2)=0$.
$\sin(0)=0, \cos(0)=1$.
$f_{xx} = -1 \cdot 1 = -1$.
$D = 1 \cdot 1 - 0 = 1$. Correct.

Point $P_2(-\pi/2, 0)$:
$\sin(-\pi/2)=-1$.
$f_{xx} = -(-1) \cdot 1 = 1$.
$D = (-1)^2 \cdot 1 - 0 = 1$. Correct.

Point $P_3(0, \pi/2)$:
$\sin(0)=0, \cos(0)=1$.
$\sin(\pi/2)=1, \cos(\pi/2)=0$.
$f_{xx} = 0$.
$D = 0 - (1 \cdot 1)^2 = -1$. Correct.

Point $P_4(0, -\pi/2)$:
$\sin(-\pi/2)=-1, \cos(-\pi/2)=0$.
$f_{xx} = 0$.
$D = 0 - (1 \cdot -1)^2 = -1$. Correct.

The solution is robust. I will write it out now.
I'll maintain the rigorous style requested.

"Entscheiden Sie für jeden kritischen Punkt... ob es sich um ein lokales Minimum, ein lokales Maximum oder einen Sattelpunkt handelt."
The output should address each point specifically.

The question asks for the "complete answer". I will include the Hessian evaluation steps clearly.
I'll use `\begin{pmatrix}` etc for matrices.

Double check: "Write your complete answer to `/app/answers/A4.md`".
Since I cannot create files, I will provide the content that should be in that file.

Is there any ambiguity about "Problem 3"? No, the context is clear.
I'm ready.

One nice touch: mention that since $f \in C^2$, the Hessian is symmetric, so $f_{xy} = f_{yx}$. (Already established in A2/A3, but good for rigor).
The determinant calculation is $f_{xx}f_{yy} - (f_{xy})^2$.

I will output the markdown now.
The response should be purely the file content.

```markdown
Wir entscheiden über die Art der kritischen Punkte anhand der Hesseschen Matrix und des Zweiten-Ableitungs-Tests.

Aus Aufgabe A2 ist die Hessesche Matrix von $f$ gegeben durch:
$$
H_f(x,y) = \begin{pmatrix} 
-\sin(x)\cos(y) & -\cos(x)\sin(y) \\ 
-\cos(x)\sin(y) & -\sin(x)\cos(y) 
\end{pmatrix}.
$$

Die Determinante der Hesseschen Matrix (oft als Diskriminante $D$ bezeichnet) berechnet sich zu:
$$
D(x,y) = \det(H_f(x,y)) = \left(-\sin(x)\cos(y)\right)^2 - \left(-\cos(x)\sin(y)\right)^2 = \sin^2(x)\cos^2(y) - \cos^2(x)\sin^2(y).
$$

Wir wenden nun die folgenden Kriterien auf die in Aufgabe A3 bestimmten kritischen Punkte an:
\begin{itemize}
    \item Ist $D(x,y) > 0$ und $f_{xx}(x,y) > 0$, so liegt ein lokales Minimum vor.
    \item Ist $D(x,y) > 0$ und $f_{xx}(x,y) < 0$, so liegt ein lokales Maximum vor.
    \item Ist $D(x,y) < 0$, so liegt ein Sattelpunkt vor.
\end{itemize}

Wir untersuchen die vier Punkte einzeln:

**1. Kritischer Punkt $P_1 = (\frac{\pi}{2}, 0)$**
Für $x = \frac{\pi}{2}$ und $y = 0$ gilt: $\sin(\frac{\pi}{2})=1, \cos(\frac{\pi}{2})=0$ und $\sin(0)=0, \cos(0)=1$.
Die Einträge der Hesseschen Matrix sind:
$$ f_{xx} = -1 \cdot 1 = -1, \quad f_{yy} = -1 \cdot 1 = -1, \quad f_{xy} = -0 \cdot 0 = 0. $$
Die Determinante beträgt $D = (-1)(-1) - 0^2 = 1$.
Da $D > 0$ und $f_{xx} < 0$, liegt hier ein **lokales Maximum** vor.

**2. Kritischer Punkt $P_2 = (-\frac{\pi}{2}, 0)$**
Für $x = -\frac{\pi}{2}$ und $y = 0$ gilt: $\sin(-\frac{\pi}{2})=-1, \cos(-\frac{\pi}{2})=0$ und $\sin(0)=0, \cos(0)=1$.
Die Einträge der Hesseschen Matrix sind:
$$ f_{xx} = -(-1) \cdot 1 = 1, \quad f_{yy} = 1, \quad f_{xy} = 0. $$
Die Determinante beträgt $D = (1)(1) - 0 = 1$.
Da $D > 0$ und $f_{xx} > 0$, liegt hier ein **lokales Minimum** vor.

**3. Kritischer Punkt $P_3 = (0, \frac{\pi}{2})$**
Für $x = 0$ und $y = \frac{\pi}{2}$ gilt: $\sin(0)=0, \cos(0)=1$ und $\sin(\frac{\pi}{2})=1, \cos(\frac{\pi}{2})=0$.
Die Einträge der Hesseschen Matrix sind:
$$ f_{xx} = -0 \cdot 0 = 0, \quad f_{yy} = 0, \quad f_{xy} = -1 \cdot 1 = -1. $$
Die Determinante beträgt $D = 0 \cdot 0 - (-1)^2 = -1$.
Da $D < 0$, liegt hier ein **Sattelpunkt** vor.

**4. Kritischer Punkt $P_4 = (0, -\frac{\pi}{2})$**
Für $x = 0$ und $y = -\frac{\pi}{2}$ gilt: $\sin(0)=0, \cos(0)=1$ und $\sin(-\frac{\pi}{2})=-1, \cos(-\frac{\pi}{2})=0$.
Die Einträge der Hesseschen Matrix sind:
$$ f_{xx} = -0 \cdot 0 = 0, \quad f_{yy} = 0, \quad f_{xy} = -1 \cdot (-1) = 1. $$
Die Determinante beträgt $D = 0 \cdot 0 - 1^2 = -1$.
Da $D < 0$, liegt hier ein **Sattelpunkt** vor.

**Ergebnis:**
\begin{itemize}
    \item $(\frac{\pi}{2}, 0)$: Lokales Maximum
    \item $(-\frac{\pi}{2}, 0)$: Lokales Minimum
    \item $(0, \frac{\pi}{2})$: Sattelpunkt
    \item $(0, -\frac{\pi}{2})$: Sattelpunkt
\end{itemize}
```
This looks perfect. I will remove the markdown list if standard text is preferred, but lists are good for structure.
I'll use standard text with bold headings to ensure compatibility if lists are risky, but markdown lists are standard. The prompt says "Markdown ... is fine".

The prompt asks for "exact content of the answer file".
I will produce the block above.

One final check on the file path. The user said "How to submit: Write your complete answer to `/app/answers/A4.md`... Your reply is saved verbatim as that file."
This means my entire response will be the content of A4.md.

Wait, usually there's a preamble in the instructions like "Here is the content:" but the prompt says "Reply only with the exact content...".
So I will start directly with the text.

I'll format the Hessian matrix using standard LaTeX.
I will ensure the math is clear.

One thought: The prompt mentions "Answer exam questions".
I will ensure the tone is formal and academic.

The text in A3 was:
"Die Menge der kritischen Punkte von $f$ ist: $\{ (\pi/2, 0), (-\pi/2, 0), (0, \pi/2), (0, -\pi/2) \}$."
I will reference these points.

The plan is solid. I will execute.

One tiny thing: $f_{xy}$ calculation for $P_4$:
$x=0 \implies \cos(0)=1$.
$y=-\pi/2 \implies \sin(-\pi/2)=-1$.
$f_{xy} = - \cos(x) \sin(y) = - (1) (-1) = 1$.
This is correct.
In the matrix, $f_{xy} = f_{yx}$.
$D = f_{xx}f_{yy} - f_{xy}^2 = 0 - 1^2 = -1$.
Correct.

The response is ready.
