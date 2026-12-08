We need answer only JSON. Need solve. Need determine false statement among options for ergodic Markov chain finite states, transition matrix Λ. Need exactly set correct options? Question asks which one statement is false. Could be single false. Need analyze.

Ergodic finite Markov chain: irreducible aperiodic positive recurrent, unique stationary distribution π with all π_x>0.

A) For every state x, lim_{N→∞} P(X_N=x) >0. Since ergodic, limit equals π_x>0 for all x (regardless initial? finite irreducible => π_x>0). True.

B) No row of Λ can contain the number 1. A row sum is 1; if a row contains number 1, then all other entries must be 0 (assuming nonnegative and row sums 1). That means a state transitions deterministically to itself (self-loop only). In an irreducible chain with finite >1 states, impossible. But if only one state? Ergodic Markov chain with finite number of states could be 1 state. Then row is [1], contains 1. The statement "No row can contain 1" would be false if one-state chain. But typical assume multiple states? Need decide. The options: B likely false? Wait ergodicity implies no absorbing states? If finite state and ergodic (irreducible aperiodic) with more than one state, no row can be e_i? Actually a row could contain 1 only if an entry 1, deterministic transition. If x has transition probability 1 to y. If y≠x, then x cannot return? Actually could return from y through chain, but row x has p_xy=1. If y≠x, then chain from x always goes to y. It can still be irreducible? From y eventually to x, then x to y. Stationary? Example two-state deterministic swap: Λ=[[0,1],[1,0]] row contains 1, irreducible but periodic (period 2), not ergodic. If self-loop x->x with prob 1, then x cannot go others if irreducible multiple; if one state okay. If row contains 1 at y and irreducible aperiodic? Suppose x->y deterministically. To return y→...→x positive. Period? x to y, then path y to x of length L. There may be cycles? Could aperiodic? x->y and y->x deterministic gives period 2. If path length L, x to x length L+1. But x's outgoing all to y, no other x cycle; period gcd of returns? Need possible. There is no self-loop at x. All return times from x are 1+ times from y to x. The gcd maybe? Could be 1 if there are paths from y to x of lengths 1 and 2. But y can have multiple. Example states x,y,z. x->y always. y->x p=1/2, y->z p=1/2, z->x p=1. Then row x contains 1, irreducible? x→y→z→x and y→x, aperiodic? Return times x: via y→x length2 prob; via y→z→x length3 prob; gcd(2,3)=1 aperiodic. So ergodic possible with row containing 1. Thus "No row can contain 1" is not generally true for ergodic. Hmm B likely false. But let's examine.

C) The stationary distribution of chain does not depend on X1. For ergodic chain, stationary distribution unique independent of initial distribution. True. Wording stationary distribution not depend on X1 yes.

D) If transition matrix is doubly-stochastic, stationary distribution uniform. For finite irreducible, uniform satisfies π=πΛ if columns sum to 1: (uniform Λ)_y = 1/n sum_x Λ_{xy}=1/n. Unique. True.

So B clearly false (as a general statement), likely answer B. But need watch option A: It says for every state x, lim P(X_N=x)>0. For ergodic chain, limit is stationary π_x >0. True. If initial? still converges to π independent.

B false. But maybe there is an issue if they assume state contains number 1 means row sum? Let's parse "No row of Λ can contain the number 1". In finite ergodic chain, rows are probability distributions; a row can have 1 only if deterministic, which can occur in an ergodic aperiodic chain? We constructed. But maybe textbook definition of ergodic Markov chain might include every state can reach every other in one step? No. Or perhaps by "ergodic" they require every row all positive? In some contexts "ergodic" may mean the transition matrix has all entries positive, which implies no row contains 1 (unless? if n=1). But standard probabilistic AI? Let's infer course. They ask false among statements. A is true due finite ergodic. B could be true if they rely on no row can contain 1 due ergodic? Wait if all states communicate and aperiodic, can a row be [0,1,0]? Our example is irreducible aperiodic, check transition matrix:
states 1=x,2=y,3=z
row x: y=1
row y: x=0.5, z=0.5
row z: x=1
This is irreducible. Period of state x? Return times: x->y->x length2; x->y->z->x length3. gcd(2,3)=1, aperiodic. Hence ergodic. So B false. Does row contain 1? Yes row x has 1. So B false.

Could any other option be false? C: stationary distribution does not depend on X1. Since ergodic, unique stationary independent of initial. True. D: If doubly stochastic then stationary distribution uniform. True for finite state irreducible. But wait if Λ doubly stochastic and chain ergodic, yes. True.

Question says "Which one of following statements is false?" So one false, B.

Need output JSON exactly.