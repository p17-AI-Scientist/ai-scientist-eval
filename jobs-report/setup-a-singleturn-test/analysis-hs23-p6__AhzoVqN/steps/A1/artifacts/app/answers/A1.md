# Problem 6 – A1  

**Function**  
\[
f(x,y)=e^{\sin x+y^{2}},\qquad (x,y)\in\mathbb R^{2}.
\]

We compute the Taylor polynomial of total degree 3 of \(f\) at the point \((0,0)\).

--------------------------------------------------------------------

### 1.  Expansion of the exponent  

The elementary series (valid for all real \(x\)) are  

\[
\sin x = x-\frac{x^{3}}{6}+O(x^{5}),\qquad 
e^{z}=1+z+\frac{z^{2}}{2}+\frac{z^{3}}{6}+O(z^{4}).
\]

Hence, up to terms of total degree 3,
\[
\sin x + y^{2}= x + y^{2} -\frac{x^{3}}{6}+O\bigl(\|(x,y)\|^{4}\bigr).
\]
Denote
\[
A:=x+y^{2}-\frac{x^{3}}{6}.
\]

--------------------------------------------------------------------

### 2.  Insert the expansion into the exponential  

Using the series of \(e^{z}\) we obtain  

\[
\begin{aligned}
f(x,y)&=e^{A}=1+A+\frac{A^{2}}{2}+\frac{A^{3}}{6}+O\bigl(\|(x,y)\|^{4}\bigr).
\end{aligned}
\]

We now expand each term and keep only monomials whose total degree
\(\le 3\).

--------------------------------------------------------------------

#### (i)  Linear term  

\[
A = x + y^{2} -\frac{x^{3}}{6}.
\]
The part \(-\frac{x^{3}}{6}\) already has degree 3 and will be treated together
with the cubic contribution from \(\frac{A^{3}}{6}\).

--------------------------------------------------------------------

#### (ii)  Quadratic term  

\[
\frac{A^{2}}{2}= \frac{1}{2}\bigl(x+y^{2}\bigr)^{2}+O(\text{deg}\ge 4)
          =\frac{1}{2}x^{2}+x\,y^{2}+O(\text{deg}\ge 4),
\]
because the mixed products involving \(-\frac{x^{3}}{6}\) are of degree
\(\ge 4\).

--------------------------------------------------------------------

#### (iii)  Cubic term  

Only the pure cube of the linear part contributes a term of degree 3:
\[
\frac{A^{3}}{6}= \frac{1}{6}x^{3}+O(\text{deg}\ge 4).
\]

--------------------------------------------------------------------

### 3.  Collect terms up to degree 3  

Adding the constant term \(1\) and the contributions listed above:

\[
\begin{aligned}
T_{3}(x,y) &= 1 
            +\bigl(x+y^{2}\bigr)                      &&\text{(linear)}\\
           &\quad+\frac{1}{2}x^{2}+x\,y^{2}          &&\text{(quadratic)}\\
           &\quad-\frac{x^{3}}{6}+\frac{x^{3}}{6}    &&\text{(cubic from }A\text{ and }A^{3})\\[2mm]
           &= 1 + x + y^{2} + \frac{1}{2}x^{2}+x\,y^{2}.
\end{aligned}
\]

The \(x^{3}\)-terms cancel exactly, so there is **no** pure \(x^{3}\) term
in the third‑order polynomial.

--------------------------------------------------------------------

### 4.  Result  

The third‑order Taylor polynomial of \(f(x,y)=e^{\sin x+y^{2}}\) at the
origin \((0,0)\) is  

\[
\boxed{\,T_{3}(x,y)= 1 + x + y^{2} + \frac{1}{2}x^{2}+x\,y^{2}\, }.
\]

All monomials have total degree \(\le 3\); the remainder satisfies  

\[
f(x,y)-T_{3}(x,y)=O\bigl(\|(x,y)\|^{4}\bigr),
\]
which confirms that the displayed polynomial is indeed the third
Taylor polynomial.
