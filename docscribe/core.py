from typing import Optional
import ast, astor

from docscribe.models.docstring_adder import DocstringAdder

# Main function to process file
def process_file(
    file_path: Optional[str] , markdown: Optional[bool] = False
):
    with open(file_path, 'r', encoding='utf-8') as f:
        source_code = f.read()

    tree = ast.parse(source_code)
    DocstringAdder().visit(tree)
    new_code = astor.to_source(tree)

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(new_code)
    print(f"Docstrings added to {file_path}")

if __name__ == "__main__":

    file_path = "dscribe.py"
    process_file(file_path, markdown=False)
