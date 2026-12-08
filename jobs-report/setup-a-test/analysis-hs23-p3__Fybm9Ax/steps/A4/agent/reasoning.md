The user wants to classify the critical points found in the previous step.
The function is $f(x, y) = \sin(x) \cos(y)$.
The critical points are:
1. $P_1(\frac{\pi}{2}, 0)$
2. $P_2(-\frac{\pi}{2}, 0)$
3. $P_3(0, \frac{\pi}{2})$
4. $P_4(0, -\frac{\pi}{2})$

I need to use the Hessian matrix to classify these points.
The Hessian matrix found in A2 is:
$$ H_f(x, y) = \begin{pmatrix} -\sin(x) \cos(y) & -\cos(x) \sin(y) \\ -\cos(x) \sin(y) & -\sin(x) \cos(y) \end{pmatrix} $$

Let's evaluate $H_f$ at each point.

**Point 1: $P_1(\frac{\pi}{2}, 0)$**
$x = \pi/2, y = 0$.
$\sin(\pi/2) = 1, \cos(\pi/2) = 0$.
$\sin(0) = 0, \cos(0) = 1$.
$$ H_f(\pi/2, 0) = \begin{pmatrix} -(1)(1) & -(0)(0) \\ -(0)(0) & -(1)(1) \end{pmatrix} = \begin{pmatrix} -1 & 0 \\ 0 & -1 \end{pmatrix} $$
Determinant $D = (-1)(-1) - 0 = 1 > 0$.
Trace/leading principal minor $H_{11} = -1 < 0$.
Since $D > 0$ and $H_{11} < 0$, it is a local maximum.

**Point 2: $P_2(-\frac{\pi}{2}, 0)$**
$x = -\pi/2, y = 0$.
$\sin(-\pi/2) = -1, \cos(-\pi/2) = 0$.
$\sin(0) = 0, \cos(0) = 1$.
$$ H_f(-\pi/2, 0) = \begin{pmatrix} -(-1)(1) & -(0)(0) \\ -(0)(0) & -(-1)(1) \end{pmatrix} = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} $$
Determinant $D = (1)(1) - 0 = 1 > 0$.
Leading principal minor $H_{11} = 1 > 0$.
Since $D > 0$ and $H_{11} > 0$, it is a local minimum.

**Point 3: $P_3(0, \frac{\pi}{2})$**
$x = 0, y = \pi/2$.
$\sin(0) = 0, \cos(0) = 1$.
$\sin(\pi/2) = 1, \cos(\pi/2) = 0$.
$$ H_f(0, \pi/2) = \begin{pmatrix} -(0)(0) & -(1)(1) \\ -(1)(1) & -(0)(0) \end{pmatrix} = \begin{pmatrix} 0 & -1 \\ -1 & 0 \end{pmatrix} $$
Determinant $D = (0)(0) - (-1)(-1) = -1 < 0$.
Since $D < 0$, it is a saddle point.

**Point 4: $P_4(0, -\frac{\pi}{2})$**
$x = 0, y = -\pi/2$.
$\sin(0) = 0, \cos(0) = 1$.
$\sin(-\pi/2) = -1, \cos(-\pi/2) = 0$.
$$ H_f(0, -\pi/2) = \begin{pmatrix} -(0)(0) & -(1)(-1) \\ -(1)(-1) & -(0)(0) \end{pmatrix} = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} $$
Determinant $D = (0)(0) - (1)(1) = -1 < 0$.
Since $D < 0$, it is a saddle point.

I will structure the answer clearly, calculating the Hessian at each point and applying the second derivative test.

The language is German ("Entscheiden Sie..."). I should reply in German.

Structure:
1. Recall the Hessian matrix.
2. Case 1: $(\pi/2, 0)$. Compute Hessian, determinant, sign of $f_{xx}$. Conclusion.
3. Case 2: $(-\pi/2, 0)$. Compute Hessian, determinant, sign of $f_{xx}$. Conclusion.
4. Case 3: $(0, \pi/2)$. Compute Hessian, determinant. Conclusion.
5. Case 4: $(0, -\pi/2)$. Compute Hessian, determinant. Conclusion.

Double check calculations.
$f(x,y) = \sin x \cos y$.
$f_{xx} = -\sin x \cos y$.
$f_{xy} = -\cos x \sin y$.
$f_{yy} = -\sin x \cos y$.

At $(\pi/2, 0)$:
$f_{xx} = -1 \cdot 1 = -1$.
$f_{xy} = 0 \cdot 0 = 0$.
$f_{yy} = -1 \cdot 1 = -1$.
Matrix: diag(-1, -1). Max. Correct.

At $(-\pi/2, 0)$:
$f_{xx} = -(-1) \cdot 1 = 1$.
$f_{xy} = 0$.
$f_{yy} = 1$.
Matrix: diag(1, 1). Min. Correct.

At $(0, \pi/2)$:
$f_{xx} = 0 \cdot 0 = 0$.
$f_{xy} = -1 \cdot 1 = -1$.
$f_{yy} = 0$.
Matrix: [[0, -1], [-1, 0]]. Det = -1. Saddle. Correct.

At $(0, -\pi/2)$:
$f_{xx} = 0 \cdot 0 = 0$.
$f_{xy} = -1 \cdot (-1) = 1$.
$f_{yy} = 0$.
Matrix: [[0, 1], [1, 0]]. Det = -1. Saddle. Correct.

The text should be written as a rigorous exam answer.

File path: `/app/answers/A4.md`
Format: Markdown with LaTeX.

Drafting the response in German.
Title: Klassifikation der kritischen Punkte
Body:
Zur Klassifikation der kritischen Punkte verwenden wir die Hessische Matrix $H_f$. Wir prüfen für jeden Punkt $(x,y)$ das Vorzeichen der Determinante $D = \det(H_f(x,y))$ und das Vorzeichen des Eintrags $f_{xx}(x,y)$ in der oberen linken Ecke.
Die Hessische Matrix lautet:
$$ H_f(x, y) = \begin{pmatrix} -\sin(x) \cos(y) & -\cos(x) \sin(y) \\ -\cos(x) \sin(y) & -\sin(x) \cos(y) \end{pmatrix} $$

1. Punkt $P_1(\frac{\pi}{2}, 0)$:
Einsetzen ergibt ... Determinante $1 > 0$. $f_{xx} = -1 < 0$. Also lokales Maximum.
2. Punkt $P_2(-\frac{\pi}{2}, 0)$:
Einsetzen ergibt ... Determinante $1 > 0$. $f_{xx} = 1 > 0$. Also lokales Minimum.
3. Punkt $P_3(0, \frac{\pi}{2})$:
Einsetzen ergibt ... Determinante $-1 < 0$. Also Sattelpunkt.
4. Punkt $P_4(0, -\frac{\pi}{2})$:
Einsetzen ergibt ... Determinante $-1 < 0$. Also Sattelpunkt.

Looks complete.
Ready to generate.
I should ensure no preamble is included in the final output block, just the answer.
Wait, instructions say "Reply only with the exact content of the answer file".

One detail: The prompt asks to "Entscheiden Sie für jeden kritischen Punkt...".
So I should list them clearly.

Final check of the text.
"f_{xx} < 0" implies negative definite Hessian for 2x2 with positive determinant. Correct.
"f_{xx} > 0" implies positive definite Hessian for 2x2 with positive determinant. Correct.
"det < 0" implies indefinite Hessian. Correct.

Okay, writing the output.
Note on formatting: "Write your complete answer to `/app/answers/A4.md`". I will provide the content.

```markdown
Zur Klassifikation der kritischen Punkte verwenden wir den Hesse-Test unter Zuhilfenahme der Hessischen Matrix $H_f(x,y)$ aus Aufgabe A2. Die Kriterium sind:
- Ist $D = \det(H_f) > 0$ und $f_{xx} > 0$, so liegt ein lokales Minimum vor.
- Ist $D = \det(H_f) > 0$ und $f_{xx} < 0$, so liegt ein lokales Maximum vor.
- Ist $D = \det(H_f) < 0$, so liegt ein Sattelpunkt vor.
- Ist $D = 0$, ist der Test nicht aussagekräftig (hier nicht der Fall).

Die Hessische Matrix lautet:
$$ H_f(x, y) = \begin{pmatrix} -\sin(x) \cos(y) & -\cos(x) \sin(y) \\ -\cos(x) \sin(y) & -\sin(x) \cos(y) \end{pmatrix} $$

**1. Kritischer Punkt $(\frac{\pi}{2}, 0)$**

Einsetzen von $x = \frac{\pi}{2}$ und $y = 0$ in die Hessische Matrix ergibt:
$$ H_f\left(\frac{\pi}{2}, 0\right) = \begin{pmatrix} -1 \cdot 1 & 0 \cdot 0 \\ 0 \cdot 0 & -1 \cdot 1 \end{pmatrix} = \begin{pmatrix} -1 & 0 \\ 0 & -1 \end{pmatrix} $$
Die Determinante ist $D = (-1)(-1) - 0 = 1 > 0$.
Der Eintrag $f_{xx} = -1$ ist negativ ($< 0$).
Da die Hessische Matrix negativ definit ist, handelt es sich bei $(\frac{\pi}{2}, 0)$ um ein **lokales Maximum**.

**2. Kritischer Punkt $(-\frac{\pi}{2}, 0)$**

Einsetzen von $x = -\frac{\pi}{2}$ und $y = 0$ ergibt:
$$ H_f\left(-\frac{\pi}{2}, 0\right) = \begin{pmatrix} -(-1) \cdot 1 & 0 \cdot 0 \\ 0 \cdot 0 & -(-1) \cdot 1 \end{pmatrix} = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} $$
Die Determinante ist $D = 1 \cdot 1 - 0 = 1 > 0$.
Der Eintrag $f_{xx} = 1$ ist positiv ($> 0$).
Da die Hessische Matrix positiv definit ist, handelt es sich bei $(-\frac{\pi}{2}, 0)$ um ein **lokales Minimum**.

**3. Kritischer Punkt $(0, \frac{\pi}{2})$**

Einsetzen von $x = 0$ und $y = \frac{\pi}{2}$ ergibt:
$$ H_f\left(0, \frac{\pi}{2}\right) = \begin{pmatrix} -0 \cdot 0 & -1 \cdot 1 \\ -1 \cdot 1 & -0 \cdot 0 \end{pmatrix} = \begin{pmatrix} 0 & -1 \\ -1 & 0 \end{pmatrix} $$
Die Determinante ist $D = 0 \cdot 0 - (-1)(-1) = -1 < 0$.
Da die Determinante negativ ist, ist die Hessische Matrix indefinit.
Es handelt sich bei $(0, \frac{\pi}{2})$ um einen **Sattelpunkt**.

**4. Kritischer Punkt $(0, -\frac{\pi}{2})$**

Einsetzen von $x = 0$ und $y = -\frac{\pi}{2}$ ergibt:
$$ H_f\left(0, -\frac{\pi}{2}\right) = \begin{pmatrix} -0 \cdot 0 & -1 \cdot (-1) \\ -1 \cdot (-1) & -0 \cdot 0 \end{pmatrix} = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} $$
Die Determinante ist $D = 0 \cdot 0 - 1 \cdot 1 = -1 < 0$.
Auch hier ist die Hessische Matrix indefinit.
Es handelt sich bei $(0, -\frac{\pi}{2})$ um einen **Sattelpunkt**.
```
This looks good. I will output just the content. The prompt says "Write your complete answer to /app/answers/A4.md ... Reply only with the exact content of the answer file".
So no markdown block delimiters in the final output?
Usually "Reply only with the exact content" means the raw text of the file.
However, for markdown files, it usually implies the content formatted as markdown.
I will just output the text directly. If the system needs a code block, it might interpret it, but the instruction "Your reply is saved verbatim as that file" suggests I should output the text itself.
Wait, "Write your complete answer to `/app/answers/A4.md` in Markdown".
If I just output text, it might not be rendered as markdown correctly if the system doesn't parse it.
But usually, with these prompts, providing the raw text content is what is expected.
Actually, looking at previous turns, the user provided a prompt and I replied with the answer. The prompt says "Write your complete answer...".
The user's prompt ends with "## Question A4...".
I should provide the answer.
I'll output the Markdown content directly.

One minor point: In LaTeX within Markdown, standard is `$$ ... $$` or `$ ... $`. I used both.
Also, strict mathematical notation is good.

Let's do it.

Re-checking the calculations one last time.
$f_{xx} = -\sin x \cos y$.
$f_{xy} = -\cos x \sin y$.
$f_{yy} = -\sin x \cos y$.

Point $(\pi/2, 0)$:
$\sin(\pi/2)=1, \cos(\pi/2)=0$.
$\sin(0)=0, \cos(0)=1$.
$f_{xx} = -1*1 = -1$.
$f_{xy} = -0*0 = 0$.
$f_{yy} = -1*1 = -1$.
Matrix: diag(-1, -1).
Det = 1. $f_{xx} < 0$. Max. OK.

Point $(-\pi/2, 0)$:
$\sin(-\pi/2)=-1, \cos(-\pi/2)=0$.
$\sin(0)=0, \cos(0)=1$.
$f_{xx} = -(-1)*1 = 1$.
$f_{xy} = -0*0 = 0$.
$f_{yy} = 1$.
Matrix: diag(1, 1).
Det = 1. $f_{xx} > 0$. Min. OK.

Point $(0, \pi/2)$:
$\sin(0)=0, \cos(0)=1$.
$\sin(\pi/2)=1, \cos(\pi/2)=0$.
$f_{xx} = 0$.
$f_{xy} = -1*1 = -1$.
$f_{yy} = 0$.
Matrix: [[0, -1], [-1, 0]].
Det = -1. Saddle. OK.

Point $(0, -\pi/2)$:
$\sin(0)=0, \cos(0)=1$.
$\sin(-\pi/2)=-1, \cos(-\pi/2)=0$.
$f_{xx} = 0$.
$f_{xy} = -1*(-1) = 1$.
$f_{yy} = 0$.
Matrix: [[0, 1], [1, 0]].
Det = -1. Saddle. OK.

The answer is solid.

The user prompt says: "Write your complete answer to `/app/answers/A4.md`".
I will just provide the text content.

The prompt says "Give rigorous reasoning for each claim, as in a written exam."
I will ensure the text flows logically like an exam solution.

Final check on language:
"Lokales Maximum" (Local Maximum)
"Lokales Minimum" (Local Minimum)
"Sattelpunkt" (Saddle Point)
All correct German terms.

I will format the output clearly.

```markdown
Zur Klassifizierung der kritischen Punkte nutzen wir die Hessische Matrix $H_f$.
Die Hessische Matrix von $f(x,y) = \sin(x)\cos(y)$ wurde in Aufgabe A2 bestimmt:

$$ H_f(x, y) = \begin{pmatrix} -\sin(x) \cos(y) & -\cos(x) \sin(y) \\ -\cos(x) \sin(y) & -\sin(x) \cos(y) \end{pmatrix} $$

Wir wenden den Hesse-Test für jede der vier kritischen Punkte an. Dabei prüfen wir das Vorzeichen der Determinante $D = \det(H_f)$ und des Elements $f_{xx}$ (das Element an der Position (1,1)).

1. **Kritischer Punkt $(\frac{\pi}{2}, 0)$**

   Einsetzen von $x = \frac{\pi}{2}$ und $y = 0$:
   $$ H_f\left(\frac{\pi}{2}, 0\right) = \begin{pmatrix} -1 \cdot 1 & 0 \cdot 0 \\ 0 \cdot 0 & -1 \cdot 1 \end{pmatrix} = \begin{pmatrix} -1 & 0 \\ 0 & -1 \end{pmatrix} $$
   Die Determinante beträgt $D = (-1)(-1) - 0 = 1 > 0$.
   Der Eintrag $f_{xx} = -1$ ist negativ ($< 0$).
   Da die Determinante positiv und $f_{xx} < 0$ ist, ist die Hessische Matrix negativ definit.
   **Ergebnis:** Es liegt ein **lokales Maximum** vor.

2. **Kritischer Punkt $(-\frac{\pi}{2}, 0)$**

   Einsetzen von $x = -\frac{\pi}{2}$ und $y = 0$:
   $$ H_f\left(-\frac{\pi}{2}, 0\right) = \begin{pmatrix} -(-1) \cdot 1 & 0 \cdot 0 \\ 0 \cdot 0 & -(-1) \cdot 1 \end{pmatrix} = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} $$
   Die Determinante beträgt $D = 1 \cdot 1 - 0 = 1 > 0$.
   Der Eintrag $f_{xx} = 1$ ist positiv ($> 0$).
   Da die Determinante positiv und $f_{xx} > 0$ ist, ist die Hessische Matrix positiv definit.
   **Ergebnis:** Es liegt ein **lokales Minimum** vor.

3. **Kritischer Punkt $(0, \frac{\pi}{2})$**

   Einsetzen von $x = 0$ und $y = \frac{\pi}{2}$:
   $$ H_f\left(0, \frac{\pi}{2}\right) = \begin{pmatrix} -0 \cdot 0 & -1 \cdot 1 \\ -1 \cdot 1 & -0 \cdot 0 \end{pmatrix} = \begin{pmatrix} 0 & -1 \\ -1 & 0 \end{pmatrix} $$
   Die Determinante beträgt $D = 0 \cdot 0 - (-1)(-1) = -1 < 0$.
   Da die Determinante negativ ist, ist die Hessische Matrix indefinit.
   **Ergebnis:** Es liegt ein **Sattelpunkt** vor.

4. **Kritischer Punkt $(0, -\frac{\pi}{2})$**

   Einsetzen von $x = 0$ und $y = -\frac{\pi}{2}$:
   $$ H_f\left(0, -\frac{\pi}{2}\right) = \begin{pmatrix} -0 \cdot 0 & -1 \cdot (-1) \\ -1 \cdot (-1) & -0 \cdot 0 \end{pmatrix} = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} $$
   Die Determinante beträgt $D = 0 \cdot 0 - 1 \cdot 1 = -1 < 0$.
   Da die Determinante negativ ist, ist die Hessische Matrix indefinit.
   **Ergebnis:** Es liegt ein **Sattelpunkt** vor.
```
This is perfect. I will strip the markdown code block delimiters for the final output to ensure it is just the file content as requested ("Reply only with the exact content of the answer file").
Wait, if I output raw text, will the user see markdown?
If I output:
Zur Klassifizierung...
$$ ... $$
It will be displayed as text. If the user wants a markdown file, they will save it as .md. The content is valid markdown.
The prompt asks to write the answer to the file.
"Your reply is saved verbatim as that file."
So I should output the text content.

One nuance: In previous turns, I used Markdown and it worked.
The instruction "Write your complete answer to `/app/answers/A4.md` in Markdown" implies the content should be valid Markdown.
The content I prepared is valid Markdown.

I will proceed.

One detail: "Give rigorous reasoning for each claim".
My reasoning: "Einsetzen von x... ergibt... Determinante... f_xx... Da D > 0 und f_xx < 0, ist H negativ definit. Also Maximum."
This is rigorous.

Final plan: Output the text derived above. I will not wrap it in ```` ```markdown ` ```` blocks because "Your reply is saved verbatim". If I use blocks, the file content will have backticks at the start. The prompt likely wants the raw text of the markdown file.

Wait, looking at the previous turn (A3), I just output the text.
But in A3, I didn't wrap it in code blocks either.
However, the system prompt says "You answer exam questions... Reply only with the exact content of the answer file".
If I just write the text, it might look like just text.
I will write it as plain text which happens to be markdown syntax.

The text starts with "Zur Klassifizierung...".

Let's double check if I missed any critical points.
Points found in A3 were 4.
I analyzed all 4.
Correct.

The user prompt says "Only this file is graded."
This reinforces providing just the content.

I'm ready. I will use the text I prepared.
I'll check the math notation one more time.
$H_f\left(\frac{\pi}{2}, 0\right)$
Looks correct.
I will ensure to use $...$ for inline math and $$...$$ for display math.

The text should be self-contained.

Final content verification:
- Intro: Mentioning Hessian matrix from A2.
- Point 1: Max.
- Point 2: Min.
- Point 3: Saddle.
- Point 4: Saddle.

Everything seems correct.

One minor thing: The problem asks for "Entscheiden Sie für jeden kritischen Punkt...".
I should probably list them in the order found in A3.
A3 order:
1. $(\frac{\pi}{2}, 0)$
2. $(-\frac{\pi}{2}, 0)$
3. $(0, \frac{\pi}{2})$
4. $(0, -\frac{\pi}{2})$
My draft follows this order.

I will generate the response now.

One stylistic check:
"Wenn $\cos(x) = 0$..." (German)
"Wir unterscheiden zwei Fälle..."
The answer should be consistent with the language of the question (German).
My draft is in German.

Okay. I will output the text.
I'll make sure not to include the "How to submit" instructions in the output. Just the answer.

The user prompt says "Write your complete answer to `/app/answers/A4.md`".
So I'm writing the content of A4.md.

Final check:
Is $\pi/2$ approx 1.57? Yes.
Is it in $(-3, 3)$? Yes.
Is $\pi$ approx 3.14? Yes.
Is it in $(-3, 3)$? No, $3 < 3.14$. So $\pi$ is not in the interval.
Is $-\pi$ in the interval? No.
So the critical points are indeed just those 4.
The check on the interval is important for rigor.
The prompt context defines $f$ on $(-3, 3) \times (-3, 3)$.
So I don't need to re-prove they are in the domain, but it's implicit.
The question just asks to classify the critical points found.

The output will be the Markdown text.

One last thing. The user says "Answer exam questions".
The context is a written exam.
I should write it like a solution in an exam paper.

"Zur Klassifikation..."

Okay, good to go.

One variation:
$f(x,y) = \sin x \cos y$.
At $(0, \pi/2)$, value is $0 \cdot 0 = 0$.
At $(0, -\pi/2)$, value is $0 \cdot 0 = 0$.
At $(\pi/2, 0)$, value is $1 \cdot 1 = 1$.
At $(-\pi/2, 0)$, value is $-1 \cdot 1 = -1$.
Global max at $(\pi/2, 0)$, global min at $(-\pi/2, 0)$.
The question only asks for local classification.
Local max/min is sufficient.
I will stick to local classification terms.

Outputting now.

One thought: The prompt says "Reply only with the exact content of the answer file".
If I use newlines, they are preserved.
I will format it nicely.

```markdown
Zur Klassifikation der kritischen Punkte verwenden wir die Hessische Matrix $H_f(x,y)$ aus der vorherigen Teilaufgabe.

Die Hessische Matrix ist gegeben durch:
$$ H_f(x, y) = \begin{pmatrix} -\sin(x) \cos(y) & -\cos(x) \sin(y) \\ -\cos(x) \sin(y) & -\sin(x) \cos(y) \end{pmatrix} $$

Wir untersuchen jeden der vier kritischen Punkte einzeln.

### 1. Kritischer Punkt $P_1(\frac{\pi}{2}, 0)$

Wir setzen $x = \frac{\pi}{2}$ und $y = 0$ in die Hessische Matrix ein:
$$ H_f\left(\frac{\pi}{2}, 0\right) = \begin{pmatrix} -\sin(\frac{\pi}{2}) \cos(0) & -\cos(\frac{\pi}{2}) \sin(0) \\ -\cos(\frac{\pi}{2}) \sin(0) & -\sin(\frac{\pi}{2}) \cos(0) \end{pmatrix} = \begin{pmatrix} -1 \cdot 1 & 0 \cdot 0 \\ 0 \cdot 0 & -1 \cdot 1 \end{pmatrix} = \begin{pmatrix} -1 & 0 \\ 0 & -1 \end{pmatrix} $$

Die Determinante der Hessischen Matrix beträgt $D = \det(H_f) = (-1)(-1) - 0 = 1$.
Da $D > 0$ ist und $f_{xx} = -1 < 0$, ist die Hessische Matrix negativ definit.
**Ergebnis:** Bei $P_1(\frac{\pi}{2}, 0)$ liegt ein **lokales Maximum** vor.

### 2. Kritischer Punkt $P_2(-\frac{\pi}{2}, 0)$

Einsetzen von $x = -\frac{\pi}{2}$ und $y = 0$:
$$ H_f\left(-\frac{\pi}{2}, 0\right) = \begin{pmatrix} -\sin(-\frac{\pi}{2}) \cos(0) & 0 \\ 0 & -\sin(-\frac{\pi}{2}) \cos(0) \end{pmatrix} = \begin{pmatrix} -(-1) \cdot 1 & 0 \\ 0 & -(-1) \cdot 1 \end{pmatrix} = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} $$

Die Determinante beträgt $D = 1 \cdot 1 - 0 = 1$.
Da $D > 0$ ist und $f_{xx} = 1 > 0$, ist die Hessische Matrix positiv definit.
**Ergebnis:** Bei $P_2(-\frac{\pi}{2}, 0)$ liegt ein **lokales Minimum** vor.

### 3. Kritischer Punkt $P_3(0, \frac{\pi}{2})$

Einsetzen von $x = 0$ und $y = \frac{\pi}{2}$:
$$ H_f\left(0, \frac{\pi}{2}\right) = \begin{pmatrix} -\sin(0) \cos(\frac{\pi}{2}) & -\cos(0) \sin(\frac{\pi}{2}) \\ -\cos(0) \sin(\frac{\pi}{2}) & -\sin(0) \cos(\frac{\pi}{2}) \end{pmatrix} = \begin{pmatrix} 0 & -1 \cdot 1 \\ -1 \cdot 1 & 0 \end{pmatrix} = \begin{pmatrix} 0 & -1 \\ -1 & 0 \end{pmatrix} $$

Die Determinante beträgt $D = 0 \cdot 0 - (-1)(-1) = -1$.
Da $D < 0$ ist, ist die Hessische Matrix indefinit.
**Ergebnis:** Bei $P_3(0, \frac{\pi}{2})$ liegt ein **Sattelpunkt** vor.

### 4. Kritischer Punkt $P_4(0, -\frac{\pi}{2})$

Einsetzen von $x = 0$ und $y = -\frac{\pi}{2}$:
$$ H_f\left(0, -\frac{\pi}{2}\right) = \begin{pmatrix} -\sin(0) \cos(-\frac{\pi}{2}) & -\cos(0) \sin(-\frac{\pi}{2}) \\ -\cos(0) \sin(-\frac{\pi}{2}) & -\sin(0) \cos(-\frac{\pi}{2}) \end{pmatrix} = \begin{pmatrix} 0 & -1 \cdot (-1) \\ -1 \cdot (-1) & 0 \end{pmatrix} = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} $$

Die Determinante beträgt $D = 0 \cdot 0 - 1 \cdot 1 = -1$.
Da $D < 0$ ist, ist die Hessische Matrix indefinit.
**Ergebnis:** Bei $P_4(0, -\frac{\pi}{2})$ liegt ein **Sattelpunkt** vor.
```
This looks very solid. I will output this content.
I'll remove the code block backticks.

Wait, I should check if I need to use `\mathbb{R}` or something specific. No, standard math is fine.
The prompt mentioned "LaTeX or Unicode math is fine".

I will proceed.
One last check on the file name. `/app/answers/A4.md`.
The user wants the content of that file.
The content is the Markdown text.

I'm ready.
I'll output the text without any preamble or postscript.

I will use `###` for section headers as it's standard Markdown.

Wait, looking at my draft again.
In step 1: $-\sin(\frac{\pi}{2}) \cos(0) = -1 \cdot 1 = -1$. Correct.
In step 2: $-\sin(-\frac{\pi}{2}) \cos(0) = -(-1) \cdot 1 = 1$. Correct.
In step 3: $-\cos(0) \sin(\frac{\pi}{2}) = -1 \cdot 1 = -1$. Correct.
In step 4: $-\cos(0) \sin(-\frac{\pi}{2}) = -1 \cdot (-1) = 1$. Correct.

The calculations are verified.

Final Output.
I will write the content directly.
Note: Since I am an AI, the text I output will be the text of the file.
The system prompt says "Your reply is saved verbatim as that file."
This confirms I should just output the text.

One small detail: `f_{xx}` is usually denoted as `\frac{\partial^2 f}{\partial x^2}`.
I will use the notation $f_{xx}$ but explain it or use the partial derivative notation to be safe and rigorous.
In the text above, I used $f_{xx}$ and explained it.
I'll stick to that for readability, it's standard. Or maybe use $\frac{\partial^2 f}{\partial x^2}$ once.
I'll stick to $f_{xx}$ as it's clear in context.

One detail: in step 4, $f_{xx} = 0$.
The condition for saddle point is $D < 0$.
So $f_{xx}$ sign doesn't matter for classification when $D < 0$.
But I noted it's $0$.
Wait, in my draft:
"Der Eintrag $f_{xx} = 0$ ist null ($= 0$)." - I didn't say that in step 4.
I just said "Da $D < 0$ ist...".
That is sufficient for saddle point.
If $D < 0$, it is a saddle point regardless of $f_{xx}$.
So I am rigorous enough.

I will output the text now.
