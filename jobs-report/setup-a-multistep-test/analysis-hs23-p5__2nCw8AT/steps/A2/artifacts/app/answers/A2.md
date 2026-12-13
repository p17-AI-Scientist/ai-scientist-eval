**Problem 5 – A2**

We look for a **non‑trivial** solution \(y:(0,\infty)\to\mathbb R\) of  

\[
y'(x)+x^{\alpha }\,y(x)=0\tag{1}
\]

that remains **bounded** on the whole interval \((0,\infty)\).

---------------------------------------------------------------------

### 1.  General solutions (recap)

From A1 we have  

\[
\boxed{
y(x)=
\begin{cases}
C\displaystyle\exp\!\Bigl(-\frac{x^{\alpha+1}}{\alpha+1}\Bigr), & \alpha\neq-1,\\[8pt]
\dfrac{C}{x}, & \alpha=-1,
\end{cases}
\qquad C\in\mathbb R.}
\tag{2}
\]

The constant \(C=0\) gives the trivial solution; we therefore consider \(C\neq0\).

---------------------------------------------------------------------

### 2.  Behaviour of the solutions

#### (a)  The case \(\alpha\neq-1\)

Write the exponent as  

\[
-\frac{x^{\alpha+1}}{\alpha+1}= 
\begin{cases}
-\dfrac{1}{\alpha+1}\,x^{\alpha+1}, & \alpha+1>0,\\[6pt]
-\dfrac{1}{\alpha+1}\,x^{\alpha+1}, & \alpha+1<0 .
\end{cases}
\]

*If \(\alpha+1>0\) (i.e. \(\alpha>-1\)):*

*   As \(x\to\infty\), \(x^{\alpha+1}\to\infty\); the factor \(-1/(\alpha+1)<0\) makes the exponent tend to \(-\infty\). Hence  

    \[
    y(x)=C\,e^{-\frac{x^{\alpha+1}}{\alpha+1}}\longrightarrow 0 .
    \]

*   As \(x\downarrow0\), \(x^{\alpha+1}\to0\); the exponent tends to \(0\) and  

    \[
    y(x)\longrightarrow C .
    \]

Thus for \(\alpha>-1\) the solution stays between \(\min\{0,C\}\) and \(\max\{0,C\}\); it is bounded on \((0,\infty)\).

*If \(\alpha+1<0\) (i.e. \(\alpha<-1\)):*

*   When \(x\downarrow0\) we have \(x^{\alpha+1}=x^{-(|\alpha+1|)}\to\infty\). Because \(\alpha+1<0\),

    \[
    -\frac{x^{\alpha+1}}{\alpha+1}= \frac{x^{\alpha+1}}{|\alpha+1|}>0,
    \]

    and the exponent blows up to \(+\infty\). Consequently  

    \[
    |y(x)|=|C|\,e^{\frac{x^{\alpha+1}}{|\alpha+1|}}\longrightarrow\infty
    \qquad(x\downarrow0).
    \]

Hence the solution is **unbounded near \(0\)**.  

Therefore no bounded non‑trivial solution exists for \(\alpha<-1\).

#### (b)  The case \(\alpha=-1\)

Equation (2) gives \(y(x)=C/x\). Clearly  

\[
\lim_{x\downarrow0}\frac{C}{x}= \pm\infty ,
\]

so the function is unbounded on any neighbourhood of \(0\). Thus \(\alpha=-1\) does not admit a bounded non‑trivial solution.

---------------------------------------------------------------------

### 3.  Conclusion

A bounded non‑trivial solution exists **iff** the exponent in (2) is negative for large \(x\) **and** does not cause a blow‑up at \(0\). This happens precisely when  

\[
\boxed{\;\alpha>-1\;}
\]

with the corresponding family  

\[
y(x)=C\exp\!\Bigl(-\frac{x^{\alpha+1}}{\alpha+1}\Bigr),\qquad C\neq0 .
\]

For \(\alpha\le -1\) every non‑trivial solution is unbounded (either at \(0\) or at \(\infty\)).

∎
