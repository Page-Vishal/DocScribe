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

def add_docstrings(file_path, dry_run=False):
    with open(file_path, 'r', encoding='utf-8') as f:
        source_code = f.read()

    tree = ast.parse(source_code)
    DocstringAdder().visit(tree)
    new_code = astor.to_source(tree)

    if dry_run:
        print(new_code)
    else:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_code)
        print(f"Docstrings added to {file_path}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python docstring_adder.py <filename.py> [--dry-run]")
        sys.exit(1)

    file_path = sys.argv[1]
    dry_run = "--dry-run" in sys.argv
    add_docstrings(file_path, dry_run=dry_run)
