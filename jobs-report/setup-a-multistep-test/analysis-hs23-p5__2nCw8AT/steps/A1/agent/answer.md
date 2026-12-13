**Problem 5 – A1**

We consider the first‑order linear ODE  

\[
y'(x)+x^{\alpha }\,y(x)=0 ,\qquad x\in(0,\infty),
\tag{1}
\]

where \(\alpha\in\mathbb R\) is a fixed parameter.  
All real‑valued solutions on \((0,\infty)\) are obtained by the standard integrating‑factor method.

---------------------------------------------------------------------

### 1.  Integrating factor  

For \(\alpha\neq -1\) we have  

\[
\int x^{\alpha}\,dx = \frac{x^{\alpha+1}}{\alpha+1}+C .
\]

Hence an integrating factor is  

\[
\mu (x)=\exp\!\Bigl(\int x^{\alpha}\,dx\Bigr)
      =\exp\!\Bigl(\frac{x^{\alpha+1}}{\alpha+1}\Bigr),\qquad 
      \alpha\neq-1 .
\tag{2}
\]

Multiplying (1) by \(\mu\) gives  

\[
\bigl(\mu y\bigr)'=0 .
\]

Therefore \(\mu(x)\,y(x)=C\) with an arbitrary constant \(C\in\mathbb R\), and solving for \(y\) yields  

\[
\boxed{\;
y(x)=C\exp\!\Bigl(-\frac{x^{\alpha+1}}{\alpha+1}\Bigr),\qquad 
\alpha\neq -1,\;x>0 .
\;}
\tag{3}
\]

When \(\alpha=-1\) the primitive in (2) is \(\int x^{-1}dx =\ln x\), so the integrating factor becomes  

\[
\mu (x)=e^{\ln x}=x .
\]

Equation (1) then reads  

\[
(xy)'=0\;\Longrightarrow\; xy = C,
\]

hence  

\[
\boxed{\;
y(x)=\frac{C}{x},\qquad \alpha=-1,\;x>0 .
\;}
\tag{4}
\]

---------------------------------------------------------------------

### 2.  Completeness of the solution set  

* **Trivial solution.**  The choice \(C=0\) in (3) or (4) gives the identically zero function, which satisfies (1) for every \(\alpha\).

* **Existence on \((0,\infty)\).**  
  The formulas (3) and (4) define smooth (hence real‑valued) functions on the whole open interval \((0,\infty)\). No further restrictions on the constant \(C\) arise, because the interval does not contain the singular point \(x=0\).

* **Uniqueness.**  
  The differential equation is linear with continuous coefficient \(x^{\alpha}\) on \((0,\infty)\). By the standard existence‑uniqueness theorem for first‑order linear ODEs, for every initial value \(y(x_0)=y_0\) with \(x_0>0\) there exists exactly one solution on \((0,\infty)\). The expressions (3)–(4) clearly realize this one‑to‑one correspondence between the initial value \(y(x_0)=C\,e^{-x_0^{\alpha+1}/(\alpha+1)}\) (or \(C/x_0\) when \(\alpha=-1\)) and the constant \(C\).

Consequently, the families (3) for \(\alpha\neq-1\) and (4) for \(\alpha=-1\) constitute **all** real‑valued solutions of (1) on \((0,\infty)\).

---------------------------------------------------------------------

### 3.  Short summary  

\[
\boxed{
\begin{aligned}
\alpha\neq-1 &: \quad y(x)=C\exp\!\Bigl(-\frac{x^{\alpha+1}}{\alpha+1}\Bigr), 
\\[4pt]
\alpha=-1   &: \quad y(x)=\frac{C}{x},
\qquad C\in\mathbb R .
\end{aligned}}
\]

These formulas give the complete solution set for every real parameter \(\alpha\). ∎
