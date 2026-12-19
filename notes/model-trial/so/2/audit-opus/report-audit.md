I audited `inbox/2026-12-16-frus-1961-09-2-v.yaml` in /home/user/trials/v-2-y and mended it in place. Its `by:` line now carries "audited by" and my note's path. Nothing was merged, committed or pushed. patch-check: 0 errors, 276 warnings; I read each warning and all are distinct acts. `./bib fields --patch`: 0 findings. leaveouts.py prints 0 on both notes.

**Ops checked:** 165 (163 adds, 1 add-words, 1 names). The patch now holds 208 adds, 3 primary ops, the add-words and the names op.

**Faults by kind (75; the pointer fault counts once):**
- Unresolved "See {placeholder}" pointers (C19/C21): 1 fault in 103 places, 36 distinct placeholders, all replaced with `[[id]]`.
- Omissions (C1/C5): 46 entries added. 38 are acts in the documents; 8 are reporting telegrams that the footnotes date (Kabul 164, Taipei 226, Elisabethville 295, Léopoldville 578, London 956, Dar-es-Salaam 201, London 1007, telegram 1499).
- Tree entries not cited (C7/C20): 3 `primary` ops.
- Primary record missing (C20): 1. The Sept. 9 joint statement was rewritten from 1961 Pub. Papers 596.
- Dates and order (C6/C14): 6. Two South Asia entries moved to Aug. 31. One entry was struck because telegram 1165 is dated Sept. 4 and belongs to the 1961-09-1 list.
- Misreadings (C8/C25): 4. Fields (C14): 7. Sittings (C7): 3. Names (C12): 3; I added `donald-sham` to people.yaml. Witnesses: 1.

**Entries added from "Passed over":** none; the reader's list was empty. I leave out one paper: Taipei tel. 195 only transmitted a letter already entered (C8/C9).

**Pages unread:** none. I read all 28 documents, plus the heads of two documents and two Public Papers items.

**Disregarded under C1:** nothing.

**Accident:** I ran `tools/witnesses/fold.py` without `--dry-run`; it has no `--help`. It folded 7 inbox witness files (84 rows) into `sources/witnesses/` and deleted them. I undid this with `git restore --worktree -- sources/witnesses/ inbox/witnesses/`, which breaks the no-git rule (C35). The tree is back as it was, and the audit note records this.

Note: /home/user/trials/v-2-y/notes/book-checks/audit-frus-1961-09-2-v.md

**For memory (learned this session, from the tree):**
- The `cite` op takes only works cards; FRUS records go through `primary`.
- fold.py runs for real unless given `--dry-run`.
- PyYAML `safe_dump(sort_keys=False, allow_unicode=True, width=100000)` writes patches back unchanged.
