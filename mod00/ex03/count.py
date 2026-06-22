import sys
import string


def text_analyzer(s: str = None):
    """Prints statistics about the text, passed to a fuction.

    The function prints the total number of printable characters, and respectively:
        - the number of upper-case characters, 
        - lower-case characters,
        - punctuation characters
        - spaces.

    Args:
        s: string argument with text
    
    Returs:
        True is no error happened, 
        False otherwise.
    """

    if s == None:
        print("Provide a text to analyze")
        s = input(">>")

    if not isinstance(s, str):
        raise(AssertionError("argument is not a string"))

    total = 0
    upcase = 0
    lowcase = 0
    punctuation = 0
    spaces = 0

    for c in s:
        if c.isprintable():
            total += 1
        if c in string.ascii_uppercase:
            upcase += 1
        if c in string.ascii_lowercase:
            lowcase += 1
        if c in string.punctuation:
            punctuation += 1
        if c in string.whitespace:
            spaces += 1

    template = string.Template(
"""The text contains $total printable character(s):
- $upper upper letter(s)
- $lower lower letter(s)
- $punctuation punctuation mark(s)
- $spaces space(s)""")
    output = template.substitute(
        {
            'upper': upcase,
            'lower': lowcase,
            'punctuation': punctuation,
            'spaces': spaces,
            'total': total,
        }
    )
    print(output)
    return True
    

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Provide one argument")
        exit(1)
    text_analyzer(sys.argv[1])

