from codesentinel.analyzers.ast_analyzer import ASTAnalyzer

code = """
import os
import sys

from fastapi import FastAPI

print("Hello")
"""

analyzer = ASTAnalyzer()

context = analyzer.analyze(code)

print(context)