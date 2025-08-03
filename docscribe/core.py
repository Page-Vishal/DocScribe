from typing import Optional
import ast
import astor  # Install via: pip install astor
import sys

class DocstringAdder(ast.NodeTransformer):
    def visit_FunctionDef(self, node):
        # If the function doesn't have a docstring, add one
        if not ast.get_docstring(node):
            docstring_node = ast.Expr(value=ast.Constant(value="TODO: Add docstring"))
            node.body.insert(0, docstring_node)
        self.generic_visit(node)  # Process nested functions if any
        return node

# Main function to process file
def process_file(
    file_path: Optional[str] = "tests/test_cli.py", markdown: Optional[bool] = False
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
