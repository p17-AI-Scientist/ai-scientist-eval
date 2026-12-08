We need answer only content file. Need solve max pooling. Image 4x4, kernel2 stride2 no pad -> output 2x2. Partition non-overlap 2x2 blocks:
Top-left: [[1,5],[9,0]] max 9.
Top-right: [[3,2],[1,4]] max 4.
Bottom-left: [[5,1],[3,4]] max 5? entries 5,1,3,4 max5.
Bottom-right: [[7,3],[3,2]] max7.
Output [[9,4],[5,7]]. Need rigorous reasoning. Final with markdown.