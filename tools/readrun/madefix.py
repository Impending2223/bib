"""madefix.py WITNESSES.yaml...: a witness row's `made:` set to one of its two words, where a reader wrote more ("later (1978)", "at the time")."""
import re, sys
for path in sys.argv[1:]:
    text = open(path).read()
    new, n = re.subn(r"(?m)(\bmade: )['\"]?(?:(later)|at the time|contemporaneous)\b(?: \([^)\n]*\))?['\"]?(?=\s*$|,|\})", lambda m: m[1] + (m[2] or 'contemporaneous'), text)
    if new != text:
        open(path, 'w').write(new)
        print(path, 'mended')
