"""The threads rebuilt, second half: 'U.S.: ' on the name of every top-level thread but the places abroad and the
owner's exceptions (the owner, Dec. 16, 2026, rules/owner-words/2026-12.md, "# threads"). The queue's "Threads rebuilt".

    python3 -I tools/threads/us_prefix.py --dry-run     the names that would change
    python3 -I tools/threads/us_prefix.py               th.yaml written

STYLE
 1. Which threads: top-level (no `parent:`), not a ghost (no `see:`), and not in rebuild.ABROAD (the nations and
    regions abroad, Austria, Finland, Greece, Spain and Taiwan among them) or rebuild.EXCEPT (Arms control and
    testing, Jewish diaspora, Oil, United Nations, Berlin and Vienna, the Cuban Missile Crisis, Law of the sea).
    Their `s:` becomes 'U.S.: ' + the name ('U.S.: Defense'). A subthread's name is not changed: its name on the site
    is its parent's after the prefix is hidden.
 2. The prefix is stored in the data and hidden on the site: build.thread_label drops it, so thread_name, the thread
    pages, the calendar and the daybook show "Defense". The slug does not change; no entry changes.
 3. th.yaml's order does not change: check.thread_key sorts by thread_name, which has no prefix.
 4. A second run changes nothing.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..")))
sys.path.insert(0, HERE)

PREFIX = "U.S.: "


def targets(threads, skip):
    """STYLE 1: slug -> new name, for the threads (slug -> entry) that take the prefix and lack it."""
    out = {}
    for slug, e in threads.items():
        if e.get("parent") or e.get("see") or slug in skip or not e.get("s"):
            continue
        if not str(e["s"]).startswith(PREFIX):
            out[slug] = PREFIX + str(e["s"])
    return out


def main(argv):
    from tools.bib import store
    import rebuild
    series = store.Series(store.ROOT)
    cal = series.lists["cal"]
    th = cal.section(cal.data.get("threads_section"))
    new = targets(cal.threads(), rebuild.ABROAD | rebuild.EXCEPT)
    for slug, name in new.items():
        cal.threads()[slug]["s"] = name
    print(f"{len(new)} thread names take '{PREFIX}'")
    if "--dry-run" in argv:
        print("dry run: th.yaml not written")
        return 0
    if new:
        series.save_section(th)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
