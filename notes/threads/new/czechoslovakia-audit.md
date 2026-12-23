# Czechoslovakia thread: audit of the filing

Audit of `notes/threads/new/czechoslovakia.tsv`, a filing and not a reading: no source opened (pages opened: 0), no entry or thread changed, no patch (so no `dupes`, `leaveouts.py` or `patch-check`). Tokens: not measured by the auditor. `check_new_tsv.py`: 0 faults on 209 rows (3 before).

## Rows read

The TSV's 199 rows against their entries' lines in `lists/cal/`; the 236 rows of the preparer's `decisions.tsv` marked "none", against their lines; the questions of `unsure.tsv`.

## Faults, by kind

- C4, a thread beside its parent: 3.
- C4, primary inconsistent with a like row: 1.
- C4, entry left out of the thread: 10.
- Wrong `basis` wording, filing unaffected: 6.

## Rows changed (10)

- `cal.1968-08-22.china-leadership`, `cal.1968-08-22.soviet-union-czechoslovakia-2`, `cal.1968-08-23.china-leadership-2`: `soviet-union` dropped, as it sat beside its child `soviet-union-czechoslovakia`.
- `cal.1962-12-05.soviet-union-2`: primary `czechoslovakia`, `soviet-union` to `also`. The act is the Czechoslovak presiding officer's at his own party's congress, like Koucký's and Široký's (`cal.1962-12-07.soviet-union`).
- `basis` only: `cal.1964-05-08.china-leadership-3`, `cal.1964-05-08.china-leadership-7`, `cal.1964-09-10.soviet-union-leadership`, `cal.1967-02-24.soviet-union-leadership`, `cal.1967-07-05.soviet-union-leadership`, `cal.1968-08-23.soviet-union-leadership`.

## Rows added (10)

- `cal.1960-01.cuba-2`: Castro on relations with Czechoslovakia first, then Moscow.
- `cal.1960-06-08.cuba-16`: arms to Cuba through Czechoslovakia is the whole line.
- `cal.1960-06-30.africa-5`: Louw sounds the Belgians and Czechs on arms; two named.
- `cal.1960-07-02.cuba-6`: Raúl Castro in Prague, to Ceteka.
- `cal.1960-10-22.cuba`: Guevara to Prague, Moscow and Peking; the other two are already in the row.
- `cal.1960-12-07.cambodia`: the Prague and Moscow communiqués.
- `cal.1960-12-26.china-leadership-7`: the Czechoslovak consul, one of three named; China thread stays primary.
- `cal.1961-02-25.cuba-4`: Cubans training in Czechoslovakia is the whole line.
- `cal.1963-12-04.cuba`: Brezhnev sent to Czechoslovakia.
- `cal.1968-08-23.china-leadership-5`: a view of the Czechoslovak leadership passed to Zhou.

## Choices left as they were, for the session to weigh

- The invasion. Rows take `czechoslovakia` where a Czechoslovak person or body acts, is dealt with or is spoken of, and where Moscow's own steps name the country. Washington's and third governments' words on the invasion with no Czechoslovak in them stay on `soviet-union-czechoslovakia` alone: among them `cal.1968-08-20.soviet-union-czechoslovakia` to `-4`, `cal.1968-08-21.soviet-union-czechoslovakia`, `-3` (Johnson's statement), `cal.1968-08-22.soviet-union` (the veto), `cal.1968-08-22.soviet-union-czechoslovakia` (the Cabinet), `cal.1968-08-22.vietnam-hanoi-3`, `cal.1968-08-23.china-leadership` and `cal.1968.cuba`. The ground is the thread's statement (Czechoslovakia's party, government, police and their dealings). A wider reading, every government's word on the invasion, would add them.
- Lists of four or more delegations are treated as "one of many" (`notes/threads.md`, Comecon): `cal.1966-04-09.soviet-union-leadership-2`, `cal.1969-04-26.soviet-union-leadership-2`, `cal.1960-11-19.cambodia` (four countries) stay out.
- Entries on a China thread keep it as primary under the China exception, `china` and `china-army` included (`cal.1963-07-19.china`, `cal.1963-10-04.china-army`).

Entries outside the preparer's candidates were not searched.
