import os
import signal
import sys

signal.signal(signal.SIGPIPE, signal.SIG_DFL)  # ./bib find | head

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
if sys.argv[1:2] == ["rules"]:  # the governing documents (tools/bib/rules.py); light, no store loaded
    from bib.rules import main as rules_main  # noqa: E402
    sys.exit(rules_main(sys.argv[2:]))
if sys.argv[1:2] == ["asks"]:  # the owner's requests, done or not (tools/bib/asks.py); no store either
    from bib.asks import main as asks_main  # noqa: E402
    sys.exit(asks_main(sys.argv[2:]))
if sys.argv[1:2] == ["document"]:  # a printed document's citation from its row (tools/bib/documents.py); no store either
    from bib.documents import main as document_main  # noqa: E402
    sys.exit(document_main(sys.argv[2:]))
from bib.cli import main  # noqa: E402

sys.exit(main())
