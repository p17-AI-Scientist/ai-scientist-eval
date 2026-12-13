**Problem 5 – A4**

We must solve the initial‑value problem  

\[
y'(x)+y(x)=x^{3},\qquad y(1)=1 ,\qquad x\in(0,\infty).
\tag{1}
\]

---------------------------------------------------------------------

### 1.  Integrating factor  

The equation is linear with constant coefficient \(p(x)=1\).  
An integrating factor is  

\[
\mu (x)=e^{\int 1\,dx}=e^{x},\qquad x>0 .
\]

Multiplying (1) by \(\mu\) gives  

\[
e^{x}y'(x)+e^{x}y(x)=(e^{x}y(x))' = x^{3}e^{x}.
\tag{2}
\]

---------------------------------------------------------------------

### 2.  Integration  

Integrate (2) from an arbitrary point to \(x\):

\[
e^{x}y(x)=\int x^{3}e^{x}\,dx + C ,\qquad C\in\mathbb R .
\tag{3}
\]

The integral is computed by repeated integration by parts (or by the known formula  
\(\displaystyle\int x^{n}e^{x}dx = e^{x}\sum_{k=0}^{n}(-1)^{k}\frac{n!}{(n-k)!}x^{\,n-k}\)).  
For \(n=3\),

\[
\int x^{3}e^{x}dx
   = e^{x}\bigl(x^{3}-3x^{2}+6x-6\bigr)+C_{1}.
\]

Inserting this into (3) (absorbing the constant \(C_{1}\) into the overall constant \(C\)) we obtain  

\[
e^{x}y(x)=e^{x}\bigl(x^{3}-3x^{2}+6x-6\bigr)+C .
\]

Dividing by \(e^{x}\) yields the **general solution**

\[
\boxed{\,y(x)=x^{3}-3x^{2}+6x-6+ C\,e^{-x},\qquad x>0,\;C\in\mathbb R .\,}
\tag{4}
\]

---------------------------------------------------------------------

### 3.  Use the initial condition  

Impose \(y(1)=1\):

\[
1 = 1^{3}-3\cdot1^{2}+6\cdot1-6 + C e^{-1}
  = (1-3+6-6) + C e^{-1}
  = -2 + C e^{-1}.
\]

Hence  

\[
C e^{-1}=3\;\Longrightarrow\; C = 3e .
\]

---------------------------------------------------------------------

### 4.  Particular solution  

Substituting \(C=3e\) into (4) gives the unique solution of the initial‑value problem:

\[
\boxed{\,y(x)=x^{3}-3x^{2}+6x-6+3e^{\,1-x},\qquad x\in(0,\infty).\,}
\]

One may verify directly that

* \(y'(x)+y(x)=x^{3}\) holds for all \(x>0\), and  
* \(y(1)=1\) because \(1-3+6-6+3e^{0}= -2+3 =1\).

Thus the problem is solved. ∎
