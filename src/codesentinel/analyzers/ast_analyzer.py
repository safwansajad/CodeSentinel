import ast

from codesentinel.models.code_context import CodeContext

class ASTAnalyzer:
    def analyze(self, code: str) -> CodeContext:
        tree = ast.parse(code)

        context = CodeContext()

        for node in ast.walk(tree):

            if isinstance(node, ast.Import):
                for alias in node.names:
                    context.imports.append(alias.name)

            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    context.imports.append(node.module)

        return context