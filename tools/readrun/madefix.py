"""madefix.py WITNESSES.yaml...: a witness row's `made:` set to one of its two words, where a reader wrote more ("later (1978)", "at the time");
an undated row's id `x..slug` and `date: ''` or `undated` set to `x.undated.slug` and null;
`form: transcript` set to transcription (its edges are given too: any file of rows may be)."""
import re, sys
for path in sys.argv[1:]:
    text = open(path).read()
    new, n = re.subn(r"(?m)(\bmade: )['\"]?(?:(later)|at the time|contemporaneous)\b(?: \([^)\n]*\))?['\"]?(?=\s*$|,|\})", lambda m: m[1] + (m[2] or 'contemporaneous'), text)
    new = re.sub(r"\bx\.\.(?=[a-z0-9])", "x.undated.", new)
    new = re.sub(r"(?m)^(  date:) (?:''|\"\"|'?undated'?) *$", r"\1 null", new)
    new = re.sub(r"(?m)(\bform: )transcript(?=\s*$|,|\})", r"\1transcription", new)
    if new != text:
        open(path, 'w').write(new)
        print(path, 'mended')
