# Author   : Martin Užák <uzak+git@mailbox.org>
# Creation : 2021-04-28 09:39

"""
pytest autocompletion for ZSH. Prints test files, classes and functions
(as pytest node ids) found recursively under the current directory.
"""

import ast
import os

SKIP_DIRS = {'node_modules', '__pycache__'}


def is_test_file(name):
    return name.endswith('.py') and (name.startswith('test_') or name.endswith('_test.py'))


def find_test_files(root='.'):
    for dirpath, dirs, files in os.walk(root):
        # skip hidden dirs, virtualenvs and junk
        dirs[:] = [d for d in dirs if not d.startswith('.') and d not in SKIP_DIRS
                   and not os.path.exists(os.path.join(dirpath, d, 'pyvenv.cfg'))]
        for f in files:
            if is_test_file(f):
                yield os.path.relpath(os.path.join(dirpath, f), root)


def node_ids(nodes, prefix):
    for n in nodes:
        if isinstance(n, ast.ClassDef) and n.name.startswith('Test'):
            yield f'{prefix}::{n.name}'
            yield from node_ids(n.body, f'{prefix}::{n.name}')
        elif isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name.startswith('test'):
            yield f'{prefix}::{n.name}'


def parse_file(path):
    yield path
    try:
        with open(path, 'rb') as f:
            tree = ast.parse(f.read())
    except (SyntaxError, ValueError, OSError):
        return
    yield from node_ids(tree.body, path)


if __name__ == '__main__':
    for path in sorted(find_test_files()):
        for node_id in parse_file(path):
            print(node_id)
