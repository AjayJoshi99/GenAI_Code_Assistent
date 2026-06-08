import ast
from pathlib import Path


class DependencyVisitor(ast.NodeVisitor):

    def __init__(self):

        self.classes = []
        self.functions = []
        self.imports = []
        self.calls = []

        self.current_function = None

    def visit_ClassDef(self, node):

        self.classes.append({"name": node.name, "line": node.lineno})

        self.generic_visit(node)

    def visit_FunctionDef(self, node):

        previous = self.current_function

        self.current_function = node.name

        self.functions.append({"name": node.name, "line": node.lineno})

        self.generic_visit(node)

        self.current_function = previous

    def visit_Import(self, node):

        for item in node.names:

            self.imports.append(item.name)

    def visit_ImportFrom(self, node):

        if node.module:

            self.imports.append(node.module)

    def visit_Call(self, node):

        if self.current_function:

            called_function = None

            if isinstance(node.func, ast.Name):

                called_function = node.func.id

            elif isinstance(node.func, ast.Attribute):

                called_function = node.func.attr

            if called_function:

                self.calls.append(
                    {"caller": self.current_function, "callee": called_function}
                )

        self.generic_visit(node)


def parse_python_file(file_path: str):

    try:

        with open(file_path, "r", encoding="utf-8") as f:

            source = f.read()

        tree = ast.parse(source)

        visitor = DependencyVisitor()

        visitor.visit(tree)

        return {
            "file_path": file_path,
            "classes": visitor.classes,
            "functions": visitor.functions,
            "imports": visitor.imports,
            "calls": visitor.calls,
        }

    except Exception as e:

        print(f"AST Parsing Error: {file_path} : {e}")

        return None


SUPPORTED_EXTENSIONS = {".py"}


def generate_ast_graph(repo_path: str):

    graph_data = []

    for path in Path(repo_path).rglob("*"):

        if path.is_file() and path.suffix in SUPPORTED_EXTENSIONS:

            result = parse_python_file(str(path))

            if result:

                graph_data.append(result)

    return graph_data
