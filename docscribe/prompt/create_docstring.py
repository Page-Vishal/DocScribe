sys_prompt_docstring = """
Generate *only* the docstring for the following Python function.
Do not include any other text, explanations, or code outside the docstring.
The docstring should be clean, concise, and follow common Python docstring convention: Google
You only generate the docstring in the format:
    summary, args, response like:

Example:
def test():
    x = "Test String"
    return x

Output:
A test function that returns a test string
ARGS:
    None
RETURN:
    x : simple string
    
Function:
{function_code}
"""