```markdown
# chemically-motivated-plugin-marketplace Development Patterns

> Auto-generated skill from repository analysis

## Overview
This skill teaches you the core development patterns and conventions used in the `chemically-motivated-plugin-marketplace` Python repository. You will learn how to structure files, write imports and exports, and follow the project's coding and testing standards. This guide also provides step-by-step workflows and helpful commands to streamline your development process.

## Coding Conventions

### File Naming
- Use **snake_case** for all Python files.
  - Example: `plugin_manager.py`, `marketplace_utils.py`

### Import Style
- Use **relative imports** within the package.
  - Example:
    ```python
    from .plugin_manager import PluginManager
    from .utils import load_plugins
    ```

### Export Style
- Use **named exports** by explicitly listing items in `__all__` or by direct import.
  - Example:
    ```python
    __all__ = ['PluginManager', 'load_plugins']
    ```

### Commit Messages
- Freeform style, no strict prefixes.
- Average commit message length: ~32 characters.
  - Example: `Add initial plugin loader logic`

## Workflows

### Adding a New Plugin
**Trigger:** When you want to add a new plugin to the marketplace.
**Command:** `/add-plugin`

1. Create a new Python file for your plugin using snake_case (e.g., `my_new_plugin.py`).
2. Implement your plugin class or functions.
3. Use relative imports to access shared utilities or base classes.
4. Add your plugin to the appropriate registry or loader.
5. Write or update tests for your new plugin.
6. Commit your changes with a clear, descriptive message.

### Running Tests
**Trigger:** When you need to verify your code changes.
**Command:** `/run-tests`

1. Identify test files (pattern: `*.test.*`).
2. Run your preferred Python test runner (e.g., `pytest` or `unittest`) on the test files.
   - Example:
     ```bash
     pytest
     ```
3. Review the test output and fix any failures.

### Refactoring Code
**Trigger:** When improving code structure or readability.
**Command:** `/refactor`

1. Rename files or functions using snake_case if needed.
2. Update relative imports to match new file names.
3. Ensure named exports are consistent.
4. Run tests to confirm nothing is broken.
5. Commit your refactor with a descriptive message.

## Testing Patterns

- Test files follow the pattern: `*.test.*`
  - Example: `plugin_manager.test.py`
- Testing framework is not explicitly specified; use your preferred Python test runner (e.g., `pytest`, `unittest`).
- Tests should be placed alongside or near the code they test.
- Write clear, isolated test cases for each function or class.

## Commands
| Command      | Purpose                                   |
|--------------|-------------------------------------------|
| /add-plugin  | Guide for adding a new plugin             |
| /run-tests   | Steps to run the test suite               |
| /refactor    | Instructions for refactoring code safely  |
```