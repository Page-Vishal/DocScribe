import ast
import astor

from docscribe.llm_client.client import Settings
from docscribe.prompt.create_docstring import sys_prompt_docstring

client, model, _ = Settings().get_llm()

class DocstringAdder(ast.NodeTransformer):
    def visit_FunctionDef(self, node):
        if not ast.get_docstring(node):
            # Get function signature + body
            func_code = astor.to_source(node)

            # Call LLM to generate docstring
            docstring = self.generate_docstring(func_code)

            # Insert AI-generated docstring
            docstring_node = ast.Expr(value=ast.Constant(value=docstring))
            node.body.insert(0, docstring_node)

        self.generic_visit(node)
        return node
    
    def generate_docstring(self, func_code: str) -> str:
        # Ensure an API client is configured before attempting a call
        if client is None:
            raise RuntimeError(
                "DocScribe: No API client configured. Set one of OPENAI_API_KEY, GEMINI_API_KEY, or GROQ_API_KEY in your environment or .env file and retry."
            )

        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": sys_prompt_docstring.format(function_code=func_code)},
                {"role": "user", "content": func_code}
            ],
            temperature=0.1
        )
        return "\n" + str(response.choices[0].message.content) + "\n"