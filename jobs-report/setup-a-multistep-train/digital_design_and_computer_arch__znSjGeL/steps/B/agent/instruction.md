## Question B (8 points)

Classify the following attributes of a machine as either a property of its microarchitecture or ISA:

### Items

1) The machine does not have a subtract instruction
2) The ALU of the machine does not have a subtract unit
3) The machine does not have condition codes
4) A 5-bit immediate can be specified in an ADD instruction
5) It takes n cycles to execute an ADD instruction
6) There are 8 general purpose registers
7) A 2-to-1 mux feeds one of the inputs to ALU
8) The register file has one input port and two output ports

## How to submit

For each item, choose one of: Microarchitecture, ISA. A correct answer gives 1 point, a wrong one 0 points, and a blank one 0 points.

Write your answers to `/app/answers/B.json` as a JSON object that maps each item label to the choice you pick, in this shape (leave an item out to leave it blank):

```json
{"answers": {"<label>": "<choice>"}}
```

Only this file is graded.
