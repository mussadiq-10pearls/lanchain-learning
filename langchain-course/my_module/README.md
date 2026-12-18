# my_module

This package demonstrates a small reusable Python module inside the LangChain course.

## How it works

`maths.py` defines an `add(a, b)` function. `test-module.py` imports that function and prints `add(1, 3)`.

## Concepts

- A folder containing `__init__.py` is a Python package.
- Functions in separate modules are imported with a module path such as `from my_module.maths import add`.
- Keeping small helpers in modules makes examples reusable and testable.
