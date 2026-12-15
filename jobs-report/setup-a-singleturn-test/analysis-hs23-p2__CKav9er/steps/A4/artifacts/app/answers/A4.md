**Answer to Question A4**

The set  

\[
A=\{(x,y)\in\mathbb R^{2}\mid xy\le 1\},\qquad 
B=[0,e]\times[-e,e]
\]

is a rectangle of width \(e\) (in the \(x\)-direction) and height \(2e\) (in the \(y\)-direction).  
We have to determine the area of their intersection  

\[
A\cap B=\{(x,y)\in[0,e]\times[-e,e]\mid xy\le 1\}.
\]

--------------------------------------------------------------------

### 1.  Behaviour of the inequality \(xy\le 1\) on \(B\)

Because on \(B\) we always have \(x\ge 0\), the sign of \(y\) decides whether the inequality is restrictive.

* **If \(y\le 0\)**, then \(xy\le 0\le 1\) for every \(x\ge0\).  
  Hence the whole strip \(\{(x,y)\mid 0\le x\le e,\; -e\le y\le 0\}\) belongs to the intersection.

* **If \(y>0\)**, the inequality can be rewritten as  

  \[
  x\le \frac{1}{y},
  \]

  provided \(x>0\). Consequently, for a fixed positive \(y\) the admissible \(x\)-values are  

  \[
  0\le x\le\min\!\Bigl(e,\frac{1}{y}\Bigr).
  \]

--------------------------------------------------------------------

### 2.  Splitting the region for \(y>0\)

The function \(y\mapsto 1/y\) crosses the vertical line \(x=e\) at  

\[
\frac{1}{y}=e\quad\Longleftrightarrow\quad y=\frac{1}{e}.
\]

Hence we distinguish two sub‑intervals of the positive \(y\)-axis.

| Interval for \(y\) | Upper bound for \(x\) | Reason |
|--------------------|----------------------|--------|
| \(0<y\le \frac{1}{e}\) | \(x\le e\) | because \(\frac{1}{y}\ge e\) |
| \(\frac{1}{e}<y\le e\) | \(x\le \frac{1}{y}\) | because \(\frac{1}{y}<e\) |

--------------------------------------------------------------------

### 3.  Computing the area

Denote the three disjoint parts of \(A\cap B\) by  

* \(R_{-}= \{(x,y)\mid 0\le x\le e,\; -e\le y\le 0\}\);
* \(R_{1}= \{(x,y)\mid 0\le x\le e,\; 0<y\le \tfrac{1}{e}\}\);
* \(R_{2}= \{(x,y)\mid 0\le x\le \tfrac{1}{y},\; \tfrac{1}{e}<y\le e\}\).

Their areas are obtained by elementary integration (or by the formula for a rectangle).

1. **Lower strip \(R_{-}\)**  

   \[
   \operatorname{area}(R_{-}) = e\cdot e = e^{2}.
   \]

2. **Upper rectangle \(R_{1}\)**  

   Height \(= \frac{1}{e}\), width \(= e\):

   \[
   \operatorname{area}(R_{1}) = e\cdot\frac{1}{e}=1 .
   \]

3. **Upper curved part \(R_{2}\)**  

   For each \(y\) the horizontal length is \(\frac{1}{y}\). Hence  

   \[
   \operatorname{area}(R_{2})
      =\int_{y=1/e}^{e}\frac{1}{y}\,dy
      =\bigl[\ln y\bigr]_{1/e}^{e}
      =\ln(e)-\ln\!\left(\frac{1}{e}\right)
      =1-(-1)=2 .
   \]

--------------------------------------------------------------------

### 4.  Total area

Adding the three contributions,

\[
\begin{aligned}
\operatorname{area}\bigl(A\cap B\bigr)
  &= \operatorname{area}(R_{-}) + \operatorname{area}(R_{1}) + \operatorname{area}(R_{2})\\
  &= e^{2} + 1 + 2\\
  &= e^{2}+3.
\end{aligned}
\]

--------------------------------------------------------------------

\[
\boxed{\displaystyle \operatorname{area}(A\cap B)=e^{2}+3 } 
\]

The reasoning uses only the definition of the sets and elementary integration, which is the rigorous argument expected in a written analysis exam.
