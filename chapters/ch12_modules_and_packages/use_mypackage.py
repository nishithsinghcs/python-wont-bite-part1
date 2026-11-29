# Python Won't Bite, Part 1
# Chapter 12: Modules and Packages
# 8. What __init__.py Is For - trying it out
# Not printed in the book: shows that `from mypackage import add` works
# because mypackage/__init__.py re-exports it.

from mypackage import add
from mypackage.utils import helper

print(add(2, 3))
print(helper())


# Expected output:
#   5
#   helping
