
Remember to remove default from [here](./docscribe/cli/cli.py) in --fname

pip install -e .

docscribe/
├── docscribe/
│   ├── __init__.py
│   ├── cli.py              # CLI Interface
│   ├── core.py             # Main logic orchestration
│   ├── parser.py           # AST parsing utilities
│   ├── generator.py        # AI calls (OpenAI or local LLM)
│   ├── inserter.py         # In-place code editing logic
│   ├── utils.py            # Helpers
├── tests/
│   ├── test_parser.py
│   ├── test_generator.py
│   ├── test_inserter.py
├── README.md
├── pyproject.toml
└── main.py                 # Entry point (optional)
