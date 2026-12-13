**Problem 5 – A3**

We have to solve  

\[
y'(x)+\frac{1}{x}\,y(x)=\sin x ,\qquad x\in(0,\infty) ,
\tag{1}
\]

and to decide which of the obtained solutions are bounded on the whole interval \((0,\infty)\).

---------------------------------------------------------------------

### 1.  Solving the linear ODE  

Equation (1) is linear with the coefficient \(p(x)=1/x\).  
An integrating factor is  

\[
\mu (x)=\exp\!\Bigl(\int \frac{1}{x}\,dx\Bigr)=\exp(\ln x)=x ,\qquad x>0 .
\]

Multiplying (1) by \(\mu\) gives  

\[
x\,y'(x)+y(x)=x\sin x\;\Longrightarrow\;(x\,y(x))'=x\sin x .
\tag{2}
\]

Integrating (2) we obtain  

\[
x\,y(x)=\int x\sin x\,dx + C ,
\]

where \(C\in\mathbb R\) is an arbitrary constant.  
Using integration by parts,

\[
\int x\sin x\,dx =-x\cos x+\int\cos x\,dx=-x\cos x+\sin x .
\]

Hence  

\[
x\,y(x)=-x\cos x+\sin x + C ,
\]

and solving for \(y\),

\[
\boxed{ \; y(x)= -\cos x + \frac{\sin x}{x}+ \frac{C}{x},\qquad x>0,\; C\in\mathbb R .\;}
\tag{3}
\]

Equation (3) indeed satisfies (1) for any constant \(C\).

---------------------------------------------------------------------

### 2.  Boundedness of the solutions  

A solution is **bounded** on \((0,\infty)\) iff it remains finite as \(x\to0^{+}\) **and** as \(x\to\infty\).

---------------------------------------------------------------------

#### 2.1 Behaviour as \(x\to\infty\)

\[
\begin{aligned}
|y(x)|
&\le |\cos x| + \Bigl|\frac{\sin x}{x}\Bigr| + \Bigl|\frac{C}{x}\Bigr|
\\[2pt]
&\le 1 + \frac{1}{x} + \frac{|C|}{x}\; \xrightarrow[x\to\infty]{} 1 .
\end{aligned}
\]

Thus **every** solution (3) is bounded for large \(x\); the term \(-\cos x\) alone already guarantees a uniform bound \(|y(x)|\le 1+|C|/x+1/x\).

---------------------------------------------------------------------

#### 2.2 Behaviour as \(x\to0^{+}\)

We use the Taylor expansions  

\[
\sin x = x -\frac{x^{3}}{6}+O(x^{5}),\qquad 
\cos x = 1-\frac{x^{2}}{2}+O(x^{4}) .
\]

Consequently  

\[
\frac{\sin x}{x}=1-\frac{x^{2}}{6}+O(x^{4}),\qquad
-\cos x = -1+\frac{x^{2}}{2}+O(x^{4}),
\]

and their sum satisfies  

\[
-\cos x+\frac{\sin x}{x}= \frac{x^{2}}{3}+O(x^{4})\quad (x\to0^{+}) .
\tag{4}
\]

Therefore, from (3),

\[
y(x)=\frac{C}{x}+ \frac{x^{2}}{3}+O(x^{4}) .
\]

* If \(C\neq 0\) the term \(C/x\) diverges like \(1/x\); the solution is **unbounded** near \(0\).

* If \(C=0\) the singular term disappears and (4) shows that  

\[
\lim_{x\to0^{+}}y(x)=0 ,
\]

so the solution stays finite (in fact tends to \(0\)). Hence it is bounded on a neighbourhood of \(0\).

---------------------------------------------------------------------

### 3.  Summary  

*General solution* of the differential equation  

\[
y'+\frac{1}{x}y=\sin x
\]

on \((0,\infty)\) is  

\[
\boxed{\,y(x)= -\cos x+\frac{\sin x}{x}+ \frac{C}{x},\qquad C\in\mathbb R .\,}
\]

*Bounded solutions* are precisely those for which the integration constant vanishes:

\[
\boxed{\,y_{\text{bounded}}(x)= -\cos x+\frac{\sin x}{x},\qquad x\in(0,\infty).\,}
\]

All other solutions (i.e. with \(C\neq0\)) blow up like \(C/x\) as \(x\downarrow0\) and are therefore unbounded on \((0,\infty)\). ∎
