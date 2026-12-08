We need answer A4 only. Need classify critical points using Hessian. Need rigorous. Let's compute Hessian at points:
H = [[-sin x cos y, -cos x sin y],[-cos x sin y, -sin x cos y]].

At (π/2,0): sin=1 cos=1 => H=[[-1,0],[0,-1]] negative definite => local max. Function value 1.

At (-π/2,0): sin=-1 cos=1 => H=[[1,0],[0,1]] positive definite => local min. value -1.

At (0, π/2): sin0=0 cos0=1, sinπ/2=1 cosπ/2=0. H=[[0,0],[0,0]]? First -sin x cos y =0. off -cos x sin y = -1*1=-1? Wait formula H = [[-sin x cos y, -cos x sin y],[-cos x sin y, -sin x cos y]]. At (0,π/2): -sin x cos y =0; -cos x sin y = -1*1=-1. H = [[0,-1],[-1,0]]? But f_yy = -sin x cos y=0. Yes indefinite? Eigenvalues ±1, since [[0,-1],[-1,0]] trace 0 det -1 <0. indefinite => saddle. Need verify derivative? Wait f_y = -sin x sin y. At x=0 f_y=0. yes.

At (0,-π/2): sin y=-1, H=[[0,1],[1,0]] indefinite => saddle.

But let's be careful: At (0,±π/2), Hessian indefinite, saddle. We can also reason by local behavior f= sin x cos y near (0,π/2), cos y ≈ -(y-π/2), f≈ -sin x (y-π/2) ~ -x v, sign changes. Good.

Need produce exact content A4.md in Markdown. Should include Hessian and classification. The instructions: answer file. We must reply only content. German. Include determinant test.

Need note H at points. At (π/2,0): f_xx=-1, det 1 >0, f_xx<0 => local max. At (-π/2,0): f_xx = 1 >0 => local min. At (0,±π/2): det =? H determinant = (0)(0) - (±? off)^2 = -1 <0 => saddle. Good.

Let's craft concise rigorous.

Use notation v = y - π/2 maybe optional. The Hessian test: If det H>0 and f_xx<0 max, f_xx>0 min; if det<0 saddle. Since smooth and nondegenerate critical points. For degenerate? Here not degenerate at those? det<0 nondegenerate saddle. Fine.

Need mention H at each. Maybe include values.

At (π/2,0): H = [[-1,0],[0,-1]].

At (-π/2,0): H = [[1,0],[0,1]].

At (0,π/2): H = [[0,-1],[-1,0]], det -1.

At (0,-π/2): H = [[0,1],[1,0]], det -1.

Classification.

Need be careful local maximum vs global? The question local. Could mention f values but not necessary. At (π/2,0), f=1, maximum because sin x≤1 cos y≤1? Actually in domain sin x can equal1 at π/2, cos y=1 at0, value1 maximum globally since product max <=1? Product could sin x=1 cos=1 gives1 max, but sin x negative cos negative? cos y positive in (-π/2,π/2) includes y=0 and endpoints not included but cos positive. In our domain, sin x max1, cos y max1, so value1 global max. At (-π/2,0), value -1 and maybe global min? f can be -1 only; yes. But local enough.

Need output only A4.md content. Use LaTeX. final.