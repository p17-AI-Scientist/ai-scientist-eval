We need answer F. Need determine correctness.

1 HOG rotation invariant? HOG based on oriented gradients, typically not rotation invariant; hist bins change under rotation. False. Though HOG can be made? Standard HOG not rotation invariant. False.

2 Hungarian algorithm can match candidate regions between frames based on similarity scores pairwise. Yes, Hungarian solves assignment maximizing/minimizing total cost. True.

3 Track by detection, do we not need to know type of object beforehand? Tracking-by-detection uses object detector; detector typically trained for object type/class. But maybe in MOT, can track generic detections without knowing class? Statement: "To track by detection, we do not need to know the type of the object to be tracked beforehand." In tracking-by-detection, detection is class-specific usually; but tracking algorithm itself may not need type, just detections. However if detector gives bounding boxes for all classes, tracker can track regardless. Need judge exam intent. The question likely from lecture: tracking by detection does not require object type? Let's reason. Tracking by detection: run object detector in each frame and associate detections. The detector must know what object (e.g., pedestrian) to detect. So you do need to know type to train detector. But perhaps "track by detection" in context of multiple object tracking can use generic object proposals? Hmm.

Let's parse statement: "To track by detection, we do not need to know the type of the object to be tracked beforehand." In object tracking, methods: kernel tracking, silhouette, feature. Tracking by detection often uses a detector trained for specific object class. Thus false. But some formulations: "Tracking by detection" can track any object if a detector is available, but you need detector for class. The statement says "do not need to know the type" - likely false because detector needs type. Need decide.

Let's search memory: Computer vision exam question maybe from lecture on tracking. "To track by detection, we do not need to know the type of the object to be tracked beforehand." In tracking-by-detection, you train a detector for object class, so you need to know object type. But maybe "tracking by detection" means detect objects in every frame and link them; the linking does not use object type, only appearance/motion; but detection itself requires class. If using generic object detector, not type. The phrase "type of object to be tracked beforehand" implies if it's a car vs person, detector needs know. So false.

Answer JSON: {"answers":{"1":"False","2":"True","3":"False"}}

Need exact file content only.