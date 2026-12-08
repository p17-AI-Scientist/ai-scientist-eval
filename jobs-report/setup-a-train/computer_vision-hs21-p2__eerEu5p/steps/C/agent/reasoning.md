We need answer only file content. Need solve max pooling. Image 4x4, kernel 2 stride 2 no padding partitions non-overlap 2x2 quadrants. Compute max:
Top-left rows1-2 cols1-2: [[1,5],[9,0]] max 9.
Top-right rows1-2 cols3-4: [[3,2],[1,4]] max 4.
Bottom-left rows3-4 cols1-2: [[5,1],[3,4]] max 5.
Bottom-right rows3-4 cols3-4: [[7,3],[3,2]] max 7.
Output 2x2 [[9,4],[5,7]]. Need rigorous reasoning. Provide markdown.