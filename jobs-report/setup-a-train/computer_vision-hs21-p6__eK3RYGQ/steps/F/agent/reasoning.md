We need answer F.json only. Need judge statements. Need produce exact JSON. Need reason.

1 HOG rotation invariant? HOG is not rotation invariant generally, gradient orientation bins change under rotation; only maybe with orientation normalization? Standard HOG not rotation invariant. False.

2 Hungarian Algorithm can be used to match candidate regions between two frames based on similarity scores between each pair. True: assignment problem, bipartite matching maximizing/minimizing costs.

3 To track by detection, we do not need to know type of object to be tracked beforehand. Tracking-by-detection uses object detector. If generic? Need know object type/category to train detector? Statement says "we do not need to know the type of the object to be tracked beforehand." Is it true? In tracking by detection, if detector is trained for particular class, need know type. But could use generic objectness detector? Hmm. The exam likely expects False: tracking-by-detection requires object detector; need know type? Let's parse. "To track by detection, we do not need to know the type of the object to be tracked beforehand." Tracking by detection: detect object in each frame, then associate. A detector usually is specific to object class (pedestrian, car), so need know type. However there are class-agnostic detectors? But conventional statement likely false: we do need to know what object we're tracking to choose detector / train. Let's answer False.

Need output JSON.