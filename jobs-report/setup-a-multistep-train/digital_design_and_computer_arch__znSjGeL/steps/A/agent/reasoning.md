We must output the content of /app/answers/A.md, containing answer in markdown. Provide explanation of difference between microarchitecture and ISA levels, and what info compiler needs about microarchitecture.

Will include definitions, transformation hierarchy: algorithm -> high-level language -> ISA -> microarchitecture -> circuit -> transistors, etc.

Explain that ISA abstracts away implementation details: instruction set, registers, memory model, etc. Microarchitecture describes how ISA is implemented: pipelines, functional units, data path, hazards, cache, branch predictor, execution units, etc.

Compiler needs to know ISA (instruction set, encoding, registers, calling convention) and certain microarchitectural details for performance: pipeline depth, latencies, issue width, register file size, number of rename registers, load/store buffer sizes, etc. For correctness, only ISA-level info is needed. But to generate optimal code, need microarchitectural details like pipeline hazards, branch prediction penalties, cache hierarchy, instruction latencies, atomicity, memory model etc. Also need to know things like alignment constraints, endianness, calling conventions.

Will give rigorous reasoning.

Write in markdown with sections.

Provide bullet points. Provide citations maybe. Let's craft.

