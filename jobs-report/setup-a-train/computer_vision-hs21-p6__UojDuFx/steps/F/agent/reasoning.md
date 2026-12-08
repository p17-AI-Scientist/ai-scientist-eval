The user wants me to answer three true/false statements for a Computer Vision exam question.
Statement 1: Histogram of Oriented Gradients (HOG) is a rotation invariant feature descriptor.
- HOG is typically not rotation invariant. It computes gradients in a fixed image coordinate system. To achieve rotation invariance, one must first rotate the image or find the dominant orientation and align the descriptor to it. Standard HOG is not inherently rotation invariant. So False.

Statement 2: Hungarian Algorithm can be used to match candidate regions between two frames based on similarity scores between each pair.
- The Hungarian Algorithm solves the assignment problem, finding a minimum weight matching in a bipartite graph. In tracking, it is commonly used to assign detections in frame $t$ to tracked objects in frame $t-1$ based on costs (negative similarities or distances). So True.

Statement 3: To track by detection, we do not need to know the type of the object to be tracked beforehand.
- "Track by detection" means using an object detector in each frame and then associating the detections across frames. If you don't know the type of the object beforehand, you can't train or choose the right detector (e.g., pedestrian detector, car detector, generic object detector like DPM or CNN-based detector). If you use a generic detector, maybe, but typically "track by detection" implies a detector trained for a specific object class. Actually, standard track-by-detection requires a classifier/detector for the target class. You definitely need to know the type to build the detector. So False.

Let's double check.
1) HOG rotation invariance: False. HOG is orientation-biased to the image coordinates.
2) Hungarian algorithm for matching: True. It's the standard bipartite matching algorithm for tracking.
3) Track by detection without knowing object type: False. You need a detector trained for that object type.

Format: JSON object `{"answers": {"1": "False", "2": "True", "3": "False"}}`
Check scoring: correct=1, blank=0, wrong=-1.
I will output the JSON.
Let's verify HOG rotation invariance. Dalal and Triggs HOG descriptor is not rotation invariant. It assumes a fixed orientation. To make it rotation invariant, one computes dominant orientation and rotates the window, but the standard descriptor is not. So False.
Hungarian algorithm: True. It's used for optimal assignment in multi-object tracking.
Track by detection: False. It requires a detector, which needs training on a specific object class.

All seem solid.
Output matches requested format.
JSON:
```json
{"answers": {"1": "False", "2": "True", "3": "False"}}
```
Done. 
I will generate just the JSON content as requested.
Wait, the prompt says "Write your answers to `/app/answers/F.json` as a JSON object that maps each item label to the choice you pick, in this shape (leave an item out to leave it blank): `{"answers": {"<label>": "<choice>"}}`"
I will provide exactly that.
Check labels: 1), 2), 3) or "1", "2", "3". I'll use "1", "2", "3".
Everything is correct.
Proceeding. 
Output matches exactly. 
Final Answer Generation. 
(Self-Correction/Refinement during thought)
Is there any nuance to "track by detection"? Sometimes people use a generic detector (like R-CNN trained on COCO) to detect any object, but the statement says "do not need to know the type of the object to be tracked beforehand." If you don't know the type, you can't define the detector's output class or train it. So it's generally False in standard CV curriculum.
HOG: Definitely False.
Hungarian: Definitely True.
Track by detection: False.
JSON structure: `{"answers": {"1": "False", "2": "True", "3": "False"}}`
Matches instructions.
Ready. 
Output matches. 
Proceeds. 
[Output Generation] -> `{"answers": {"1": "False", "2": "True", "3": "False"}}` (formatted as JSON)
All good. 
I will produce the exact JSON string. 
Done. 
(Self-Correction/Verification during generation prep)
Wait, the prompt says: `{"answers": {"<label>": "<choice>"}}`. I will follow that exactly.
Labels: "1", "2", "3". Choices: "True", "False".
Everything is consistent.
Output matches.
Done. 
Proceeds. 
[Final Check]
1) HOG is not rotation invariant. False.
2) Hungarian is used for bipartite matching in tracking. True.
3) Track by detection requires a detector, which requires knowing the object type. False.
JSON: `{"answers": {"1": "False", "2": "True", "3": "False"}}`
Correct. 
Output matches request.
Done. 
[Output Generation] (Proceeds)
