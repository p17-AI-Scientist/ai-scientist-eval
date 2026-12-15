**Answer to Question A2**

The differential equation  

\[
y'+x^{\alpha}y=0 ,\qquad x\in(0,\infty),\;\alpha\in\mathbb R,
\]

has the explicit family of real solutions (obtained in part A1)

\[
\boxed{
\begin{aligned}
\alpha\neq -1 &: \quad y(x)=C\,
\exp\!\Bigl(-\frac{x^{\alpha+1}}{\alpha+1}\Bigr), \qquad C\in\mathbb R,\\[4pt]
\alpha =-1 &: \quad y(x)=C\,x^{-1},\qquad C\in\mathbb R .
\end{aligned}}
\]

We ask for which values of the parameter \(\alpha\) there exists a **bounded, non‑trivial** solution
\(y:(0,\infty)\to\mathbb R\).

--------------------------------------------------------------------

### 1.  The case \(\alpha\neq -1\)

Write \(\beta:=\alpha+1\). Then  

\[
y(x)=C\exp\!\Bigl(-\frac{x^{\beta}}{\beta}\Bigr).
\]

*Behaviour as \(x\to\infty\).*  

- If \(\beta>0\) (\(\alpha>-1\)), then \(x^{\beta}\to\infty\) and
  \(-x^{\beta}/\beta\to -\infty\); hence \(\exp(-x^{\beta}/\beta)\to0\).
- If \(\beta<0\) (\(\alpha<-1\)), then \(x^{\beta}=x^{-\lvert\beta\rvert}\to0\) and
  \(-x^{\beta}/\beta\to0\); consequently \(\exp(-x^{\beta}/\beta)\to1\).

In both sub‑cases the function is bounded for large \(x\) (by \(|C|\) or by
\(|C|/2\), say).

*Behaviour as \(x\to0^{+}\).*  

- For \(\beta>0\) (\(\alpha>-1\)) we have \(x^{\beta}\to0\), thus
  \(-x^{\beta}/\beta\to0\) and \(\exp(-x^{\beta}/\beta)\to1\). The solution
  tends to the finite limit \(C\); consequently it is bounded near \(0\).
- For \(\beta<0\) (\(\alpha<-1\)) we have \(x^{\beta}=x^{-\lvert\beta\rvert}\to\infty\).
  Because \(\beta<0\),

  \[
  -\frac{x^{\beta}}{\beta}= -\frac{x^{-\lvert\beta\rvert}}{\beta}
  =\frac{x^{-\lvert\beta\rvert}}{|\beta|}\longrightarrow +\infty .
  \]

  Hence \(\exp(-x^{\beta}/\beta)\to\infty\); any non‑zero constant \(C\) makes
  \(|y(x)|\) blow up as \(x\downarrow0\). No bounded non‑trivial solution
  exists in this sub‑case.

Thus a bounded non‑trivial solution exists **iff** \(\beta>0\), i.e.

\[
\boxed{\alpha>-1 } .
\]

--------------------------------------------------------------------

### 2.  The case \(\alpha=-1\)

Here the general solution is \(y(x)=C\,x^{-1}\).

- As \(x\to0^{+}\), \(x^{-1}\to\infty\);
- As \(x\to\infty\), \(x^{-1}\to0\).

Hence every non‑zero solution is unbounded near the left endpoint of the
interval. No bounded non‑trivial solution exists when \(\alpha=-1\).

--------------------------------------------------------------------

### 3.  Conclusion

A bounded, non‑trivial solution \(y:(0,\infty)\to\mathbb R\) of the differential
equation \(y'+x^{\alpha}y=0\) exists **exactly for the parameters**

\[
\boxed{\alpha>-1}.
\]

For any \(\alpha>-1\) one may take, for instance, the solution

\[
y(x)=\exp\!\Bigl(-\frac{x^{\alpha+1}}{\alpha+1}\Bigr)
\]

(which is bounded by \(1\) on \((0,\infty)\)). For \(\alpha\le -1\) every
non‑trivial solution is unbounded either as \(x\downarrow0\) or as
\(x\to\infty\). ∎
