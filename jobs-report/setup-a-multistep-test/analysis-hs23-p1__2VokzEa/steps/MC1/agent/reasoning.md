We need to answer which subset of R^2 is compact. Let's examine each.

Compact in R^2 means closed and bounded (Heine-Borel). Evaluate each.

A) {(x,y) | y ≥ 0}. This is half-plane including boundary. Unbounded in x and y (y can go arbitrarily large, but bounded below). Not bounded, so not compact.

B) {(x,y) | x ∈ [-1,1], y ∈ [-e^x, e^x]}. x bounded between -1 and 1. For each x, y bounded between -e^x and e^x. e^x ranges from e^{-1} ~0.3679 to e^{1}~2.718. So overall y bounded between -e^1 and e^1 = [-e, e]. So set is bounded rectangle with varying top/bottom but still closed? The description includes x in closed interval [-1,1] and y bounds inclusive. The set includes the boundary because y ∈ [-e^x, e^x]. e^x is continuous. The set is closed (preimage of closed interval under continuous map?). Indeed it's the region defined by inequalities with continuous functions, closed. Bounded and closed => compact.

C) Open unit disk x^2 + y^2 < 1. Bounded but not closed (missing boundary circle). Not compact.

D) {(t, arctan(t)) | t ∈ R}. This is graph of continuous function arctan defined on all real line. As t → ±∞, arctan → ±π/2, so set is unbounded in x direction (t). So not bounded, not compact.

Thus only B is compact.

Answer JSON: {"selected": ["B"]}

Make sure to match format exactly.