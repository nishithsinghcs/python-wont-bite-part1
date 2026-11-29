# Chapter 12: Modules and Packages

Code from *Python Won't Bite, Part 1*.

## Examples

| File | Section |
|---|---|
| [`calculator.py`](calculator.py) | 1. What Is a Module? |
| [`01_what_is_a_module.py`](01_what_is_a_module.py) | 1. What Is a Module? |
| [`02_types_of_imports.py`](02_types_of_imports.py) | 2. Types of Imports |
| [`03_types_of_imports.py`](03_types_of_imports.py) | 2. Types of Imports |
| [`04_types_of_imports.py`](04_types_of_imports.py) | 2. Types of Imports |
| [`myapp/greetings.py`](myapp/greetings.py) | 4. Creating and Using a Package |
| [`05_creating_and_using_a_package.py`](05_creating_and_using_a_package.py) | 4. Creating and Using a Package |
| [`06_built_in_standard_library_modules.py`](06_built_in_standard_library_modules.py) | 6. Built-in (Standard Library) Modules |
| [`07_third_party_packages_installed_with_pip.py`](07_third_party_packages_installed_with_pip.py) | 7. Third-Party Packages (Installed With pip) |
| [`mypackage/__init__.py`](mypackage/__init__.py) | 8. What __init__.py Is For |
| [`08_absolute_vs_relative_imports.py`](08_absolute_vs_relative_imports.py) | 9. Absolute vs Relative Imports |

## Supporting files

- [`myapp/__init__.py`](myapp/__init__.py)
- [`mypackage/math_operations.py`](mypackage/math_operations.py)
- [`mypackage/utils.py`](mypackage/utils.py)
- [`mypackage/data/__init__.py`](mypackage/data/__init__.py)
- [`mypackage/data/loader.py`](mypackage/data/loader.py)
- [`use_mypackage.py`](use_mypackage.py)

## Commands

Run these in a terminal, not in Python.

**7. Third-Party Packages (Installed With pip)**

```bash
pip install requests
```

## Layouts and snippets

Shown in the book for illustration; they are not standalone programs.

**3. What Is a Package?**

```text
mypackage/
    __init__.py
    utils.py
    math_operations.py
    data/
        __init__.py
        loader.py
```

**4. Creating and Using a Package**

```text
myapp/
    __init__.py
    greetings.py
```

**9. Absolute vs Relative Imports**

```python
from .utils import helper
from .submodule.loader import load_data
```

**10. Real-Life Scenario: A Project Structure**

```text
ecommerce/
    __init__.py
    cart/
        __init__.py
        add_to_cart.py
        remove_item.py
    payments/
        __init__.py
        stripe_gateway.py
        paypal_gateway.py
    users/
        __init__.py
        login.py
        signup.py
```

## How to run

```bash
cd chapters/ch12_modules_and_packages
python <file>.py
```

Solutions to this chapter's *Your Turn* exercises: [`solutions/ch12_modules_and_packages`](../../solutions/ch12_modules_and_packages)
