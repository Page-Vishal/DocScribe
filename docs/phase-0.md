# DocScribe : Docstring Generator

## Phase-0: CLI Foundation (Terminal Usage)
In this initial phase, the primary focus is to establish a simple and functional Command-Line Interface (CLI) framework that will serve as the foundation for future enhancements.

### Features:
- Basic CLI setup with argument parsing
- Accepts input file name to process.
- Provides a flag to generate Markdown documentation.

### CLI Usage Example:
```bash
docscribe --fname <file_name.py> --make_md
```
### Available CLI Arguments:
| Argument    | Description                                                       |
| ----------- | ----------------------------------------------------------------- |
| `--fname`   | Specifies the input Python file for documentation generation.     |
| `--make_md` | Enables the generation of documentation as a Markdown `.md` file. |
