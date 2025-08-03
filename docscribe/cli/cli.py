import argparse
from core import process_file
from llm_client.client import Settings

setting = Settings()

def main():
    parser = argparse.ArgumentParser(
        description="DocScribe: Auto-generate docstrings for your Python files using AI."
    )

    parser.add_argument(
        "--fname",
        type=str,
        default="tests/test_cli.py", # Remember to remove this
        help="Path to the Python file you want to process.",
    )

    parser.add_argument(
        "--make_md",    
        action="store_true",
        default=False,
        help="Make a Markdown file of the documentation",
    )

    parser.add_argument(
        "--apikeys",
        action="store_true",
        default=False,
        help="Validate the api keys for availability"
    )

    args = parser.parse_args()

    if args.fname:
        # Process the file with the provided arguments
        process_file(file_path=args.fname, markdown=args.make_md)

    if args.apikeys:
        setting.validate_all()
        return


if __name__ == "__main__":
    main()
