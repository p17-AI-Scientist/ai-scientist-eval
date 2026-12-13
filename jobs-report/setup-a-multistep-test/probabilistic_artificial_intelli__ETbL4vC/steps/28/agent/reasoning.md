We need find false statement.

Given: ergodic Markov chain with finite number of states. Ergodic means irreducible and aperiodic, plus positive recurrent (finite state ensures). Stationary distribution unique, all states positive stationary probabilities.

Option A: For every state x, lim_{N→∞} P(X_N = x) > 0. In ergodic chain, the distribution converges to stationary distribution independent of initial state. Since stationary distribution has positive probability for each state (since chain is irreducible, stationary distribution has all entries >0). So limit >0 indeed. So A is true.

Option B: No row of Λ can contain the number 1. Means no row where an entry equals 1. In a transition matrix, a row can be all zeros except a 1 at some column meaning deterministic transition. Is that possible in ergodic chain? Ergodic requires irreducible, aperiodic, every state reachable from any other. If a row has a 1 at column j, then from that state you always go to j. That could be okay but would still be irreducible? If from state i you go deterministically to j, you can still reach other states from j eventually. However, you cannot leave i except to j, that's fine. But does this violate aperiodicity? Might create period 1? Not necessarily.

But consider any row containing 1 means that state is deterministic. Could still be ergodic. Example: two states with transition matrix [[0,1],[1,0]] each row has 0 and 1 only; this chain is periodic (period 2) not ergodic; but could have a row with 1 and still be aperiodic? Example: three states where from state 1 always go to 2, from 2 go to 3, from 3 go to 1 with some randomness? Yet row with 1 doesn't necessarily break aperiodicity. However ergodicity requires aperiodic, maybe deterministic transitions can produce period >1 but could also have self-loop? Row with 1 at diagonal (self-loop) gives period 1 and could be aperiodic. Eg: state 1 transitions to itself with prob1, other states maybe connect. But then chain not irreducible because state 1 cannot be left. So not irreducible.

Thus any row with a 1 either leads to self-loop making absorbing (not irreducible) or deterministic to other state, perhaps still irreducible if other states can go back; but if row i always goes to j, then i cannot be visited again after leaving? Actually can be visited again via other transitions. Example: states A,B with matrix [[0,1],[0.5,0.5]]. Row A has 0,1 (deterministic to B). From B can go to A with prob0.5. This chain is irreducible (both reachable) and aperiodic? Let's check period of A: possible return lengths? A->B->A (2 steps) also A->B->B->A (3 steps) because B may stay. So GCD includes 2 and 3 -> period 1, aperiodic. So ergodic. Row contains 1 (A row). So statement B "No row can contain the number 1" is false. Because such row can exist.

Option C: stationary distribution does not depend on X1. Correct: stationary distribution is unique, independent of initial distribution. So true.

Option D: If transition matrix is doubly stochastic, stationary distribution is uniform. For finite irreducible chain, uniform distribution is stationary for doubly stochastic matrix. True.

Thus false option is B.

Answer JSON with selected ["B"].

