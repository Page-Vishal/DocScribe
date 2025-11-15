# import sys
# import os

# ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
# sys.path.insert(0, ROOT)


from docscribe import docscribe


docscribe('tests/test_docstr.py', markdown=False)
