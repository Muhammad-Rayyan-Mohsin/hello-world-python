#!/usr/bin/env python3
"""Print a "Hello, World!" greeting to standard output.

This module is a minimal example of a runnable Python script. The greeting
is produced by :func:`main`, which is invoked when the file is executed
directly:

    $ python hello_world.py
    Hello, World!

Importing the module does not print anything, so :func:`main` can also be
called from other code.
"""


def main():
    """
    A simple Hello World program.
    """
    print("Hello, World!")

if __name__ == "__main__":
    main()
