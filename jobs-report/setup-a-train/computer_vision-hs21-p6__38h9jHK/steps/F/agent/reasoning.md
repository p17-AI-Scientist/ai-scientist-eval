The user wants me to answer three True/False questions about computer vision concepts.
I need to output the answers in a specific JSON format to `/app/answers/F.json`.

Let's evaluate each statement:

1) Histogram of Oriented Gradients (HOG) is a rotation invariant feature descriptor.
- HOG computes histograms of gradient orientations in localized portions of an image. By itself, standard HOG is *not* rotation invariant. It is sensitive to image rotation. To make it rotation invariant, one typically uses rotation-invariant neighborhoods or computes HOG on rotated versions of the image, but the base descriptor is not inherently rotation invariant. So the statement is False.

2) Hungarian Algorithm can be used to match candidate regions between two frames based on similarity scores between each pair.
- The Hungarian algorithm is an efficient algorithm for solving the linear assignment problem. In object tracking (e.g., in the Track-by-Detection framework), it is commonly used to associate detections in frame $t$ with tracks from frame $t-1$ by minimizing the total cost (or maximizing similarity) between them. So the statement is True.

3) To track by detection, we do not need to know the type of the object to be tracked beforehand.
- Track-by-detection typically involves using a generic object detector (like HOG+SVM or CNN-based detectors) that can detect instances of a specific object category (e.g., pedestrians, cars). However, to use a detector, you generally need to know the object type (class) to select the appropriate detector, or use a generic detector that works for multiple classes. But strictly speaking, track-by-detection *does* require knowing the object type to run the corresponding detector, unlike tracking-by-learning (where you learn a specific appearance from the first frame). Wait, let's think about this. In track-by-detection, you detect objects in every frame using a pre-trained detector. The detector must be trained for a specific object class (or a few classes). So you *do* need to know the type of the object beforehand to choose the right detector. Alternatively, if you use a general object detector (like YOLO or Faster R-CNN with many classes), you still need to specify which class to track. So the statement "we do not need to know the type of the object to be tracked beforehand" is False. Actually, some might argue that generic detectors don't require *specific* training for the target, but they still require knowing the *type* (e.g., "person", "car") to filter detections. Let's verify standard CV textbook definitions. Track-by-detection relies on an object detector. The detector is trained on specific classes. Therefore, you must know the object class beforehand. So False.

Let's double check statement 3. Some sources say track-by-detection requires a strong detector for the object type. If you don't know the type, you can't use a specific detector. So False is correct.

Let's double check statement 1. HOG is not rotation invariant. Correct. False.
Let's double check statement 2. Hungarian algorithm for association. True.

So:
1) False
2) True
3) False

Format required:
```json
{"answers": {"1": "False", "2": "True", "3": "False"}}
```

Wait, the prompt says: `{"answers": {"<label>": "<choice>"}}`
I will follow exactly.

Let's verify HOG rotation invariance. HOG features are calculated over cells and blocks. They are not rotation invariant. There are rotation-invariant variants like ROHOG, but standard HOG is not. So False.
Hungarian algorithm: Yes, standard for bipartite matching in tracking. True.
Track-by-detection: Requires a detector trained on the target class. So you need to know the object type. False.

All seem solid.
I will generate the JSON.
Check format: `{"answers": {"1": "False", "2": "True", "3": "False"}}`
Matches requirement.
Proceed. 
One minor point: sometimes "track by detection" implies using a generic detector that doesn't need *per-target* training, but it still needs to know the *category*. The statement says "type of the object", which implies category. So False is safe.
Another interpretation: Maybe it means you don't need to know the exact instance, just the class? But it says "type". I'll stick with False.
Actually, in some contexts, track-by-detection vs track-by-learning: track-by-learning learns the specific instance appearance from the first frame, so it adapts to that specific object. Track-by-detection uses a pre-trained classifier, so it needs to know the class/type. Thus, statement 3 is False.

Final check of the JSON structure:
```json
{"answers": {"1": "False", "2": "True", "3": "False"}}
```
Ready. 
Output matches request.✅
I will produce the JSON string. 
Note: I'll make sure there's no extra text, just the JSON as requested. The prompt says "Write your answers to `/app/answers/F.json` as a JSON object... Only this file is graded." I will output just the JSON.
Wait, the prompt says "For each item, choose one of: True, False."
I will use "True" and "False".
All good. 
Proceed. 
Output Generation. 
`{"answers": {"1": "False", "2": "True", "3": "False"}}`
Done. 
Self-Correction/Verification during thought:
Could 3 be True? Some might argue that with modern general object detectors (like Mask R-CNN), you don't need to know the exact type beforehand because the detector detects everything? But you still have to pick a class to track. In classic tracking by detection (e.g., HOG+SVM for pedestrians), you definitely need to know it's a pedestrian. So False is robust.
Could 1 be True? HOG is often criticized for lack of rotation invariance. So False is robust.
Could 2 be True? Hungarian algorithm is exactly for assignment/matching based on cost/similarity matrices. True is robust.
I'm confident.
Output matches. 
Proceeds. 
[Output Generation] -> JSON string. 
(Note: I will wrap it in markdown code block as per usual, but the prompt says "Write your answers to `/app/answers/F.json` as a JSON object...". I will just provide the raw JSON or markdown JSON. The prompt says "Only this file is graded." so I will just output the JSON.)
Actually, to be safe, I'll output just the JSON text.
Let's verify format: `{"answers": {"1": "False", "2": "True", "3": "False"}}`
Done. 
Proceeds. 
[Final Check]
1) HOG rotation invariant? False.
2) Hungarian for matching? True.
3) Track by detection need object type? False.
JSON matches.
Output matches request.
Done. 
(Self-Correction/Refinement during thought)
Wait, statement 3: "To track by detection, we do not need to know the type of the object to be tracked beforehand."
In some literature, "track-by-detection" is contrasted with "tracking-by-learning" (or appearance learning). Tracking-by-learning learns the specific target from the first frame, so it can track *any* object type without prior knowledge of its class. Track-by-detection relies on a detector that *is* trained for a specific class, so you *do* need to know the class/type. Therefore, the statement is False. This is a standard distinction in tracking courses.
All good.
Output matches. 
Proceeds. 
`{"answers": {"1": "False", "2": "True", "3": "False"}}`
Done. 
[Output Generation] -> *Proceeds*
