# Installation and packaging validation

This checklist validates packaging behavior separately from model quality. A successful export does not prove that a particular AI follows every instruction.

| ID | Test | Expected result | Status |
|---|---|---|---|
| PKG-01 | Run `python tools/pelajar.py profiles` | Lists supported profiles | Implemented; runtime check pending |
| PKG-02 | Run `python tools/pelajar.py check --strict` | Confirms master and all modules exist | Implemented; runtime check pending |
| PKG-03 | Export `core` profile | Produces master-only UTF-8 prompt | Implemented; runtime check pending |
| PKG-04 | Export `complete` profile | Includes all modules in a single prompt | Implemented; runtime check pending |
| PKG-05 | Export selected modules | Includes only selected valid modules | Implemented; runtime check pending |
| PKG-06 | Request unknown module | Exits with a clear error | Implemented; runtime check pending |
| PKG-07 | Generate Ollama Modelfile | Includes FROM and SYSTEM sections | Implemented; runtime check pending |
| PKG-08 | Run without network after clone | Export works using local files only | Implemented; runtime check pending |
| PKG-09 | Apply to hosted chat/API/local UI | Follow target runtime's instruction priority and context limits | Requires target-runtime test |

Record OS, Python version, command, exit code, and output when executing these tests. Do not mark runtime tests passed without actual execution.
