import argparse
import os
from docscribe.core import process_file
from docscribe.llm_client.client import Settings

setting = Settings()

def main():
    parser = argparse.ArgumentParser(
        description="DocScribe: Auto-generate docstrings for your Python files using AI."
    )

    parser.add_argument(
        "--fname",
        type=str,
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

    # If no arguments were provided, show help and exit
    if not any([args.fname, args.make_md, args.apikeys]):
        parser.print_help()
        return

    if args.fname:
        # Process the file with the provided arguments
        if not os.path.isfile(args.fname):
            print(f"DocScribe: File not found -> {args.fname}")
            return
        try:
            process_file(file_path=args.fname, markdown=args.make_md)
        except RuntimeError as e:
            # Likely missing API keys
            print(str(e))
            return

    if args.apikeys:
        setting.validate_all()
        return


if __name__ == "__main__":
    main()
