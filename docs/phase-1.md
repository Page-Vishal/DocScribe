# DocScribe : Core Docstring Generator

### 1. Function Docstring Generation

* Automatically generates docstrings for all **functions and methods** within the provided Python file.

> Generates a predefined string as the docstring

### 2. CLI Interface to Process Files

* Extends Phase-0 CLI to perform actual documentation generation.
* Usage Example:

  ```bash
  docscribe --fname <file_name.py> --make_md
  ```
* The tool will process the file, add appropriate docstrings, and generate a Markdown documentation file if `--make_md` is provided.

### 4. Handles Single File at a Time

* Initially, DocScribe will focus on processing **one file per run**.
* Batch or directory-level processing will be scoped for later phases.

---