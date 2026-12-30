# Leads

Events, figures, dates and sources the drafting agents of Oct. 2026 could not place, find or verify, tested against the calendar and the Executive roster on Oct. 15, 2026; an entry id marks a lead entered with a "Check". A lead leaves this list when it is written into the calendar or the roster (or its Check settled there), or is found to be wrong. Persons in the calendar without a name entry, and entries without a primary record, are not listed here: `./bib audit-cal` reports them (`notes/calendar-audit.md`).

## States and cities

- **The State register, four corrections from the procurement batch of Oct. 31, 2026** (`notes/procurement.md`, "The House vote on new lines"): N.Y., the NYC Board of Elections' *Annual Report* on HathiTrust (006269729, 1952-65; 000549504, 1950-63; search only) and the *Legislative Manual* 1964/65-1975 (search only); Cal., the *Supplement to the Statement of Vote* carries no House figures (1972 read); Ill., the *Official Vote*'s Chicago wards and Cook townships are the statewide offices' only (1960 read); Mich., the Department of State's *Official Canvass of Votes* (HathiTrust 102823787; 1960, 1962, 1964 full view) is not in the register. To enter in `sources/states.yaml` with their basis, then `python3 tools/sources/make_listing.py`.

### The States' laws and election sources (Oct. 28, 2026; sources/state-law.yaml, sources/states.yaml)
- Recorded "other" after two failures, perhaps less than an hour apart: Kentucky's acts page (403), Missouri's molaws (proxy 502), Utah's Pioneer service (503), docs.legis.wisconsin.gov (connection reset). Retry an hour apart.
- No free copy found of Oklahoma's, Nebraska's or Rhode Island's session laws (Rhode Island's State Library's digital run begins 1981).
- Statutes to read for the authority: the Washington, Idaho and Wyoming session-law sections; the Code of Iowa 1958, ch. 14; New York's, Mississippi's and Texas's codes (no open copy found).
- The journal clauses of the remaining constitutions, from the open blue books of the 1960s (Georgia, Maryland, Missouri, Iowa, Wisconsin).
- The calendar's journal Checks naming journals the register lacks: Florida House 1968, Georgia House 1967, and the Tennessee, Oklahoma, Maryland and Kentucky pointers.
- 67 State-record Checks rest on an assumed source (notes/state-sources.md): most city boards' returns for mayors (New York, Los Angeles, Pittsburgh, Chicago, Cleveland, Kansas City, St. Louis), and State archival series whose finding aids are unread (Texas primaries, Michigan's canvassers, Alabama, Kentucky, Utah, Georgia, Oklahoma).

### Governors barred from another term (Oct. 24, 2026; elections/term-limits.yaml)
- Georgia's 1945 provision and when succession was allowed (legis.ga.gov bot-checked); Tennessee's art. III, § 4 as amended (sos.tn.gov refuses this environment); New Mexico's art. V, § 1 as it stood in 1966.
- The dates and ballot texts of the changes in Indiana (1972), Mississippi (1986), Pennsylvania (1967), Louisiana (1966) and Alabama (Act 202 of 1967, ratified as Amendment 282?); South Carolina's 1926 bar, whether for life.
- Florida's, Virginia's, Maryland's and New Jersey's bars read only in their 1909 text or today's: a print of the 1960s.
- North Carolina, 1960: whether Hodges, who succeeded to the office, was barred.
- The result of Oklahoma's SQ 747 (2010). The *Book of the States*, 1960–68, would settle most (archive.org: borrow only).

### Alabama

- The textbook and teacher laws and the other acts against the movement, 1960–65: not entered. The *Acts of Alabama* and both houses' Journals, 1961–70, every session, are open on archive.org (`alabama-acts-1961_v1` … `alabama-acts-1969_1970_v3`, `alabama-house-journal-*`, `alabama-senate-journal-*`, `alabama-house-senate-journal-1962-special`, `-1964-special`; Oct. 23, 2026), each act with the day and minute of its approval (Act No. 252 of 1966 and the two commissions of 1963 now dated from them, patch reopen-states-2).
- Birmingham. Referendum on the change of government, Nov. 6, 1962: the vote (`cal.1962-11-06.alabama-birmingham`). Jefferson County's returns; ADAH.
- Birmingham. First round for mayor and council, Mar. 5, 1963: returns not found (`cal.1963-03-05.alabama-birmingham`). Same.
- Huntsville. Mayoral election, 1964 (Hearn): not found.
- Mobile. City Commission elections (Langan): not found.
- Montgomery. Mayoral elections (Earl James): not found.
- Tuscaloosa. Mayoral elections: not found. For the cities: the city clerks, ADAH, the local papers; the Register prints State returns only.

### Arizona

- Loyalty oath act, 1961 (the statute of *Elfbrandt v. Russell*): passage not entered, date not found. Session laws, 1961.
- *Klahr v. Goddard*, 1966: the court's plan only mentioned (`cal.1966-11-08.legislatures-az`).
- Whether 1966 gave the Republicans both houses for the first time (same entry). Official canvasses unseen from here; Arizona State Library, Archives (states.yaml gaps). azmemory.azlibrary.gov and azsos.gov: Cloudflare 403, Oct. 23, 2026, twice; archive.org has no Arizona canvass or *Official Canvass* by title.
- Phoenix (Charter Government Committee), Tucson: no verifiable city returns.

### Arkansas

- The State Police report on the Tucker prison farm, 1966: date not reached. Arkansas State Archives.
- Little Rock. Schools and city government, 1960–66: nothing verifiable written.

### California

- San Francisco. The police report on Hunters Point, 1966: the title *128 Hours* only as Wikipedia gives it (`cal.1966-09-27.states-and-cities-san-francisco`). The department's report; San Francisco Public Library.

### Colorado

- The legislature's reapportionment after *Lucas*, 1964–66: not entered. Session laws; *Book of the States*.
- Denver. Currigan's elections, urban renewal: no verifiable data.

### Florida

- Constitution Revision Commission, 1965–67, Chesterfield Smith chairman: no dates. *Laws of Florida*, 1965; the Commission's report.
- Burns's road bond referendum, 1965, defeated: no date. State Archives of Florida.
- The amendment shortening the governor's term (the 1964 term two years): date of ratification not verified (`cal.1964-05-26.governors-fl` cites Wikipedia). The Secretary of State's *Tabulation of Official Votes* for that election.
- Collins's broadcast on the sit-ins, Mar. 20, 1960: the date and wording (`cal.1960-03-20.sit-ins-fl`). Collins's papers, State Archives of Florida.
- Jacksonville. Loss of the schools' accreditation, 1964: no date; named only inside `cal.1965-10-01.states-and-cities-jacksonville`.
- Miami and Dade County. The Metro charter and home-rule fights; Chuck Hall first Metro mayor, 1963–64; High's re-elections, 1959, 1961, 1963, 1965: no reliable dates or figures. Dade County's election returns.
- Tampa, St. Petersburg, Orlando: nothing found.

### Georgia

- Congressional redistricting after *Wesberry*, 1964: not found. *Ga. Laws* 1964.
- Constitutional amendments, 1960–66 (dozens, mostly local): not entered. The Official Tabulation by Counties prints them (states.yaml).
- Atlanta. Mayoral race, 1965 (Allen over Muldawer): no date or figures. Fulton County's returns.
- Atlanta. House elections of June 15, 1965: which seats, and the count of eleven Negro members (`cal.1965-06-15.georgia-atlanta`).
- Atlanta. Maddox closes the Pickrick, 1964, after the permanent injunction of Sept. 4 (234 F. Supp. 179): not entered.
- Savannah, 1963; Augusta; Macon: not written.
- The Georgia challengers' delegation of 1968 (Bond's): its convention's date not read; the regulars' slate is `cal.1968-05-16.elections-1968-state-conventions`. CQ Weekly Report 26 (1968), index (archive.org `sim_cq-weekly_january-december-1968_26_index`, open; the issues not found open; archive.org searched again by identifier, `sim_cq-weekly_1968*`, Oct. 23, 2026: the index alone).

### Hawaii

- Honolulu (Blaisdell): no data.

### Idaho

- The sales tax act of Mar. 24, 1965 (`cal.1965-03-24.state-and-city-finance-id`): no bibliography. No work in the catalogue treats Idaho; Peirce, *The Mountain States of America* (1972) may (archive.org `mountainstatesof00peir`, lending only; its search-inside did not answer, Oct. 23, 2026). The session laws are open (legislature.idaho.gov).
- The referendum of Nov. 8, 1966, on the sales tax: not entered. No Idaho return for 1956–74 open: the Secretary of State's results archive and canvass site begin 1990 (canvass.sos.idaho.gov, open, Oct. 23, 2026); archive.org's abstracts begin 1980 (statistical microfiche); the Biennial Reports, 1959–66, and the *Blue Book* on HathiTrust only (Cloudflare 403, Oct. 23, 2026). Idaho State Archives; *Idaho Blue Book* (states.yaml gaps).
- Reapportionment, 1964–66: not entered.
- Herndon killed in a plane crash, Sept. 1966: the day (`cal.1966-09.governors-id`).

### Illinois

- Fair Employment Practices Act, 1961: no signing date; named only in the Motorola entry. *Laws of Illinois*, 1961.
- Motorola. The examiner's ruling, 1964: its date, and whether it was cited in the Senate's Title VII debate (`cal.1966-03-24.jobs-and-wages-il`). 110 Cong. Rec.
- The revenue article, 1966: not entered. *Official Vote*, 1966 (archive.org; states.yaml).
- Cook County. Ogilvie elected Board president, 1966: not entered. Same.
- Chicago. West Side riot, Aug. 1965: not verified, not written.
- Chicago. Robert Taylor Homes: no date beyond 1962.
- Chicago. The University of Illinois site at Harrison–Halsted: no exact date.
- Chicago. School boycott, Feb. 25, 1964: the figures and the date (`cal.1964-02-25.desegregation-schools-chicago`). The Board of Education's attendance figures.

### Indiana

- Repeal of the right-to-work law, 1965: the day (`cal.1965-01.jobs-and-wages-in`). *Laws of Indiana*, 1965; the Journals.
- The 1960 State conventions and the reapportionment: not covered. The Secretary of State's reports (states.yaml gaps).
- Gary. Katz elected mayor, Nov. 5, 1963: the figures (`cal.1963-11-05.mayors-indianapolis`). Lake County's returns.

### Iowa

- Death penalty abolished, 1965: the House's vote and the day of signing (`cal.1965-02.states-and-cities-ia`). *House Journal*, 1965.
- Liquor by the drink, 1963: not written.
- Des Moines. Mayoral elections: not written.

### Kansas

- School unification, 1966: not written.
- Wichita; Kansas City, Kans.: mayoral elections not written. Kansas's *Election Statistics*, every issue 1899–2010, are open in the State Library's KGI Online Library (states.yaml; the governors' races of 1960–66 now cite them), but print no city's returns: the county election offices, the Kansas Historical Society.

### Kentucky

- The sales tax act, 1960 (HB 75; 1960 Ky. Acts ch. 5, by the history of KRS 139.200 on the LRC's site, which answers again, Oct. 23, 2026): passage entered (`cal.1960-01-29.state-and-city-finance-ky`, `cal.1960-02-03.state-and-city-finance-ky`, patch reopen-states-2) from the House and Senate Journals of 1960 (archive.org `jhouseky1960v1`, `jsencoky1960`, open), which give the votes, the enrollment of Feb. 4 and the delivery to the Governor, not the day Combs approved it. *Kentucky Acts*, 1960, not found open: the LRC's Acts begin 1998; archive.org none; ExploreUK (University of Kentucky) behind an Anubis check, KDLA's CONTENTdm 403 (Oct. 23, 2026). The Journals of 1959–68 are on archive.org (`jsencoky1962`, `jsencoky1964`, `jhouseky1963ex`, `jhouseky1965ex`, `jhouseky1966v1`, `jhouseky1968v1`, `jhouseky1968v2`), for the other Kentucky acts.
- The sales tax entries of 1960 (`cal.1960-01-29.state-and-city-finance-ky`): no bibliography; no work on Kentucky in the catalogue.
- Lexington: nothing verifiable written.

### Louisiana

- The suitable-home act of 1960: its number and date not settled; the Flemming Rule's date and the 23,000 children (`cal.1961-01-16.welfare-la`).
- The four later extraordinary sessions of 1960–61: not entered. *Acts of Louisiana*; the Journals.
- Electors, 1964, and Perez's part: not found.
- The Deacons for Defense founded at Jonesboro, late 1964: not entered (no federal role that year).
- Bogalusa, 1965: not written.
- The second amendment of 1966: whether on the Nov. 8 ballot (`cal.1966-11-08.state-constitutions-la`). Nothing opened for 1956–74; Louisiana State Archives (states.yaml gaps).
- A full list of the amendments, 1960–66: not made.
- New Orleans. Democratic runoff for mayor: the date, Mar. 3, 1962 (`cal.1962-03-03.mayors-new-orleans`). Orleans Parish Democratic Executive Committee, *Mayoralty* (1962).
- New Orleans. The general election of 1962 (Schiro over Buckley): not found.
- Baton Rouge, Shreveport: not written.

### Michigan

- The legislature's seats after the 1964 election (`cal.1964-11-03.legislatures-mi`). *Michigan Manual*, 1965–66 (HathiTrust full view; states.yaml): babel.hathitrust.org a Cloudflare 403, Oct. 23, 2026, twice; archive.org has no Michigan Manual of the 1960s; Google Books' API over its daily quota.
- Flint, Grand Rapids: not covered.

### Minnesota

- The 1967 sales tax: the first collections and the referendum LeVander asked for, not pursued (`cal.1967-06-01.state-and-city-finance-mn-2`).
- Minneapolis. Mayoral races of 1963 and 1965: the votes; 1965 the day (`cal.1963-06-11.mayors-minneapolis`, `cal.1965-06.mayors-minneapolis`). The city's canvass.
- St. Paul. Mayoral races of 1960, 1962, 1964, 1966: no source with dates or votes.

### Mississippi

- Right-to-work amendment, June 7, 1960: the vote (`cal.1960-06-07.mississippi-ms`). For the votes: the *Official and Statistical Register* (HathiTrust), MDAH Series 0107 on paper (states.yaml).
- Section 241-A, Nov. 8, 1960: the vote and the date of the proclamation (`cal.1960-11-08.mississippi-ms`).
- The "1960 amendment authorizing the closing of schools" and a 1962 voter-qualification amendment: not found; only statutes found for 1962; perhaps none was proposed.
- Rejection of the poll tax amendment, Dec. 20, 1962: rests on the House Manual alone (`cal.1962-12-20.mississippi-us`). The legislature's journals.
- Reapportionment amendment, Feb. 5, 1963: the vote (`cal.1963-02-05.mississippi-ms`).
- Primaries for the House and Senate, June 2, 1964: no CQ or State figures. CQ's *Guide* prints the Senate's (not yet in `elections/primaries.yaml`).
- The regulars' State convention, July 28, 1964, and their electors: not entered.
- Amendments ratified, Aug. 17, 1965: the date, from *Time* and an MFDP leaflet (`cal.1965-08-17.mississippi-ms`).
- Special session on reapportionment, 1966, and the day of the congressional redistricting act: not written (`cal.1966-07-22.mississippi-ms` says only that it had passed).
- Jackson. Mayoral elections, 1961 and 1965 (Allen Thompson): not found.
- Hattiesburg. Mayoral elections: not found.
- From Dittmer, *Local People* (book agent, Oct. 23, 2026; `notes/book-checks/w.dittmer-local-people.md`), events the book dates loosely or that were left out as minor, each to be dated by a record: Clyde Kennard's conviction (fall 1960), Barnett's release of him (spring 1963) and his death, July 4, 1963 (Dittmer, 80–83); Cpl. Roman Duckworth shot by a Taylorsville policeman, Apr. 1962 (123; the day); the Clarksdale boycott and the arrest of Aaron Henry and the Coahoma NAACP's officers, Dec. 1961 (121–22); Leflore County's end of winter surplus commodities, July and Nov. 1962, the Civil Rights Commission's recommendation of federal distribution (143–45; USDA's own record); Block beaten and the Greenwood SNCC office raided, Aug. 1962 (132–33); the shootings into the Sisson and McDonald houses at Ruleville, Sept. 1962 (137–38); Stennis and Eastland in the Senate against the Greenwood suit, early Apr. 1963 (154: "Monday, April 2"; the Record's day); the Holmes County "First 14" at Lexington, Apr. 9, 1963 (192); Itta Bena, June 18, 1963, forty-five sentenced (173–74); the Voter Education Project's end of its Mississippi grants, Nov. 1963 (212); the Freedom Vote of Nov. 1964 for Hamer, Henry, Devine and Gray, some 60,000 ballots (322–23; the days); the NAACP's withdrawal from COFO, Mar. 7, 1965 (342–43); the Mississippi Freedom Labor Union and the Andrews plantation strike at Tribbett, Apr.–May 1965 (364); the Young Democrats' split, Aug. 1965 (348–49); the CDGM children at the House Education and Labor Committee, about Feb. 11, 1966, and OEO's $5.6 million grant two weeks later (374–75); the Senate investigator Cotter's report on CDGM, Aug. 5, 1966 (377); the "Say it isn't so" advertisement, Oct. 19, and the agreement of mid-December 1966 (380); the Field Foundation physicians' tour of the Delta, 1967, and USDA's lower food stamp price, July 1967 (383, 386); SCLC's Grenada campaign, July 1966 (403); the Jackson bombings of Sept.–Nov. 1967 (Temple Beth Israel) and Tarrants taken at Meridian, 1968 (417–18).
- Greenwood, Mar. 27–29, 1963: the Justice Department's memorandum of Apr. 8, 1963 (crmvet.org) refused this environment (HTTP 406); it should settle who the dog bit, and when (`cal.1963-03-27.mississippi`).
- *Gray v. Mississippi*, 233 F. Supp. 139 (N.D. Miss. 1964) (`cal.1964-08-24.mississippi`): the opinion is its record; no work in the catalogue was found that treats the Freedom Democrats' suit against the unpledged-elector law (Dittmer does not). Look in the electoral-college and Mississippi-politics literature (the unpledged elector movement of 1960–64) for one.
- Meridian. Mayoral election, 1965 (Key over Burns): not found.
- The Loyal Democrats' convention of 1968, which named the delegation seated at Chicago: date not read (`cal.1968-07-02.elections-1968-state-conventions`, the regulars'). CQ Weekly Report 26 (1968) 2108 ("Miss. delegation", by the index; not read; the issues not on archive.org, searched again Oct. 23, 2026).

### Missouri

- *Laws of Missouri*, 1824 on, and both Journals are open in Missouri Digital Heritage (CONTENTdm `molaws`, `housej`, `senatej`; full text by its API, `dmQuery`, `dmGetItemInfo`), each act with its day of approval: the Fair Employment Practices Act (Aug. 1, 1961) and the Public Accommodations Act (June 30, 1965) now cite them (patch reopen-states-2). St. Louis's public accommodations ordinance and the Kansas City referendum are not in them.
- Kansas City. Mayoral race, 1963: the day (`cal.1963-03.mayors-kansas-city`).
- Kansas City. Referendum of Apr. 1964: the day (Apr. 7, 8 or 18) and the vote (about 1,700) (`cal.1964-04-07.state-constitutions-kansas-city`). Board of Election Commissioners.
- St. Louis. Mayoral race, 1961: the opponent and the vote (`cal.1961-04-04.mayors-st-louis`).
- St. Louis. Public accommodations ordinance, 1961: not written.
- St. Louis. Jefferson Bank, 1963: the court's order and the sentences (`cal.1963-08-30.states-and-cities-st-louis`).
- St. Louis. Pruitt–Igoe: nothing dated within the span.

### Montana

- Reapportionment, 1964–66: not entered.

### Nebraska

- Omaha. Mayoral races of 1961 and 1965: the days (`cal.1961-05.mayors-omaha`, `cal.1965-05.mayors-omaha`). Douglas County Election Commissioner.

### Nevada

- The civil rights act, Apr. 5, 1965 (`cal.1965-04-05.desegregation-public-places-nv`, patch reopen-states-2, from the *Statutes of Nevada*, leg.state.nv.us): no bibliography. Elliott, *History of Nevada*, and Moehring, *Resort City in the Sunbelt*, are in the catalogue, not read for it.
- The Gaming Commission's Black Book, 1960; Sinatra's Cal-Neva license, 1963; the FBI's microphones in the casinos, 1966: not verified.
- Las Vegas. Gragson re-elected, 1963; the Clark County commission: not found.
- Reno: no data.

### New Jersey

- Census shows New Jersey drawing individual income tax revenue from fiscal 1962 ($6.5 million; `cal.1962-06-30.state-and-city-finance-us`): the act is probably the tax on commuters of 1961, not a general income tax. Check the act; *Laws of New Jersey*, 1961.

### New Mexico

- Reapportionment, 1964–66: not entered.
- Primary of 1962: the day (`cal.1962-05.governors-nm`). *Blue Book* (HathiTrust full view; Cloudflare 403, Oct. 23, 2026, twice); archive.org's *Blue Book* of 1968 lends only (`newmexicoblueboo0000unse`), its *Official Returns* begin 1978; Official Returns at the State Records Center (states.yaml).
- Albuquerque: no data.

### New York

- The Metcalf-Baker fair housing law extended, 1961: not placed.
- City University created, 1961, and the tuition fight: not placed.
- Off-track betting amendment, 1963: not placed.
- The days of the death-penalty law, 1965; the divorce law, 1966; the Medicaid law, 1966; the sales tax, 1965 (`cal.1965-06.crime-and-hijacking-ny`, `cal.1966-04-27.women-ny`, `cal.1966-04.health-ny`, `cal.1965-08-01.state-and-city-finance-ny`). *Laws of New York*.
- The legislature's seats, 1964–66 (`cal.1964-11-03.legislatures-ny`, `cal.1965-11-02.legislatures-ny`). *Legislative Manual*, 1965, 1966: archive.org's 1966 lends only (`manualforuseofle0000john`); HathiTrust holds none of the 1960s; the State Library's digital collections (nysl.ptfs.com) answer (Oct. 23, 2026), not searched; nysl.nysed.gov fails TLS from here.
- *Orans*: the cites 15 N.Y.2d 339 and 17 N.Y.2d 107 (`cal.1965-04-14.legislatures-ny`, `cal.1966-03-22.legislatures-ny`).
- Buffalo, 1961: Sedita beaten in the primary or in November (`cal.1961-11-07.mayors-ny`). Erie County Board of Elections.
- New York City. Charter vote, Nov. 7, 1961 (`cal.1961-11-07.state-constitutions-nyc`). Board of Elections.
- New York City. West Village urban renewal fight: not placed.
- New York City. The Lower Manhattan Expressway vote: Dec. 6 or 11, 1962 (`cal.1962-12.cities-and-housing-nyc`). Board of Estimate's minutes.
- New York City. Downstate Medical Center protests, 1963: not placed.
- New York City. School boycotts of Mar. 16 and Sept. 14, 1964: the counts (`cal.1964-03-16.desegregation-schools-nyc`, `cal.1964-09-14.desegregation-schools-nyc`). Board of Education.
- New York City. Primary of 1965: the date (`cal.1965-09-14.mayors-nyc`).
- New York City. Condon-Wadlin amnesty for the transit strikers, 1966: not placed.
- New York City. Surrogate primary, 1966: the date and the vote (`cal.1966-06-28.states-and-cities-nyc`).
- New York City. The income tax, 1966: the terms (`cal.1966-07.state-and-city-finance-nyc`).
- New York City. Review board referendum, Nov. 8, 1966: the vote, "nearly two to one" (`cal.1966-11-08.states-and-cities-nyc`). Board of Elections' canvass.
- Rochester. Council elections; mayors Gillette and Lamb: not placed.
- Yonkers. Elections: not placed.

### North Carolina

- Research Triangle: IBM and NIEHS, 1965: the month unknown.
- Durham, 1963: not written.
- Raleigh, Winston-Salem: nothing verifiable.

### North Dakota

- Special, 1st district, Oct. 22, 1963: no swing shown; Hove's label as printed, "Dem", in `congress/specials-state.yaml` keeps the build from computing it.

### Ohio

- Akron. Fair housing charter amendment, Nov. 3, 1964: the vote (`cal.1964-11-03.open-housing-akron`).
- Cleveland. Mayoral primary and general, 1962: the figures (`cal.1962-10-02.mayors-cleveland`, `cal.1962-11-06.mayors-cleveland`). 1965: Locher's 142-vote margin is Wikipedia's (`cal.1965-11-02.mayors-cleveland`). Cuyahoga County Board of Elections.
- Cincinnati, Columbus, Toledo: not covered. The county boards (states.yaml gaps).

### Oklahoma

- Justice N. B. Johnson removed by the Senate, 1965: the date (`cal.1965-01-21.states-and-cities-ok`). *House Journal*; the record of the Senate's trial.
- Tulsa (Hewgley, 1966); Oklahoma City (Wilkes, 1963; Shirk appointed, 1964): no dated, sourced entries.

### Oregon

- Portland (Schrunk): no data.

### Pennsylvania

- Special, 5th district, Apr. 28, 1964: votes CQ's; Green's swearing-in not found in the Record (`cal.1964-04-28.specials`). *Pa. Manual*, 1965–66, "Special Elections": not on archive.org (its 1961–62 and 1963–64 lend only, `pennsylvaniamanu0095iris`, `pennsylvaniamanu0096will`); HathiTrust search-only (Oct. 23, 2026).

### South Carolina

- Constitutional amendments, 1960–66: not entered. Secretary of State's reports before 1968, SC Archives (states.yaml gaps).
- Gantt at Clemson, 1963: *Integration with Dignity* (Skip Eisiminger ed., 2003), its subtitle not confirmed.
- *Matthew J. Perry* (Burke and Gergel eds.): the year not settled.
- Charleston movement, 1963; Columbia; Greenville: not written.

### Tennessee

- Limited constitutional convention, 1965: not written.
- Death penalty: Clement's commutations: not written. *Tennessee Blue Book*; TSLA (states.yaml).
- Memphis. Mayoral race of 1963 (Ingram) and the commission: no source. Shelby County Election Commission.
- Nashville. The first Metro election and Briley's: 1962 or 1963. Davidson County Election Commission.
- Chattanooga, Knoxville: nothing verifiable.
- The Republican State convention of May 2, 1964 (Wikipedia's narrative, "1964 Republican Party presidential primaries," citing the *New York Times*, May 3: Goldwater's people make the State's first all-white delegation in half a century; the table: 10 at large, uncommitted): not entered; the Times not read.

### Texas

- Texas Democratic Coalition, 1963: no founding date.
- Connally on public accommodations, 1963: not verified.
- Primaries for governor, 1960, 1964, 1966: figures from Wikipedia and the *Texas Almanac*, not the canvass (`cal.1960-05-07.governors-tx`, `cal.1964-05-02.governors-tx`, `cal.1966-05-07.governors-tx`). TSLA (states.yaml).
- Lockridge's district, 1966 (`cal.1966-11-08.legislatures-tx`).
- Crystal City, Apr. 2, 1963: the date, from the *Observer*'s "Tuesday of last week" (`cal.1963-04-02.states-and-cities-tx`).
- Dallas. Schools, Sept. 1961: the count of 18 (`cal.1961-09-06.desegregation-schools-dallas`).
- Houston. The Cutrer–Welch runoff, 1961: no date.
- Houston. Mayoral race, 1963: the dates and figures of both rounds; the runoff opponent printed "Hervey" and "Harvey" (`cal.1963-11.mayors-houston`). The city secretary's canvass.
- Houston. Annexations and the school board fights: no dated sources.
- San Antonio (the Good Government League, McAllister), Fort Worth, Austin: no dated, sourced entries.

### Utah

- Reapportionment, 1964–66: not entered.
- Salt Lake City (Bracken Lee): no data.

### Virginia

- Special session of 1963 (certificate of residence): not written.
- Special session on reapportionment, 1964: its dates (`cal.1964-09-18.legislatures-va`). *Acts of Assembly*; the Journals.
- Richmond. Annexation: the merger referendum, 1961 (Henrico 61 percent against); the award of 1965, 16–17 sq. mi. at $55 million, declined (422 U.S. 362–63): no dates.
- Richmond. At-large council elections: not written.
- Norfolk: nothing verifiable.

### Washington

- Tacoma. Open housing vote, 1964: the figures (`cal.1964-02-12.open-housing-tacoma`).
- Spokane: no data.

### Wisconsin

- Wisconsin's selective sales tax, 1961–62 (Nelson; Census counts it a general sales tax, first revenue in fiscal 1962): the act and its date not entered. docs.legis.wisconsin.gov and legis.wisconsin.gov reset the connection (Oct. 23, 2026, 05:2x, 05:46 and 06:11 UTC); the *Blue Book*, 1964, on archive.org lends only (`bwb_UD-990-539`); UW Digital Collections' Blue Books (search.library.wisc.edu/digital/AWIBlueBks) answer, but its search did not find the 1962 or 1964 volume; archive.org has no *Laws of Wisconsin* of the 1960s.
- Sales tax fight, 1961–62: not written.
- Milwaukee. Mayoral race, 1964: the opponent and the vote (`cal.1964-04-07.mayors-milwaukee`). The city's canvass.
- Milwaukee. The Amos suit: the day of filing (`cal.1965-06.desegregation-schools-milwaukee`).
- Milwaukee. The second school boycott: the days (`cal.1965-10-18.desegregation-schools-milwaukee`).
- Milwaukee. Groppi's pickets at the Eagles: the month they began (`cal.1966-08.desegregation-public-places-milwaukee`).
- Milwaukee. Annexations: not written.

### Wyoming

- Reapportionment, 1964–66: not entered.
- Primaries of 1962 and 1966: the days (`cal.1962-08.governors-wy`, `cal.1966-08.governors-wy`). *Wyoming Official Directory*, 1963, 56–58, and 1967, 72–74 (HathiTrust, Cloudflare 403, Oct. 23, 2026, twice; states.yaml); archive.org's Directories begin 1981 (statistical microfiche); the Secretary of State's historical compilations (sos.wyo.gov, open) give the general elections.

### 1968 (the States and cities agents, Oct. 17–18, 2026)

- Massachusetts, Nov. 5, 1968: Question 2 (a graduated income tax), Question 4 (a constitutional convention), Question 6 (advisory, capital punishment). *Election Statistics* 1967–68, pp. 355–409 (archive.org `electionstatisti19671968mass`): the scan prints no State totals.
- New York's Medicaid cutback of 1968. Ohio's Senate primary, May 7, 1968 (Gilligan over Lausche): national or State? Boston, James Brown's concert of Apr. 5, 1968.
- Georgia, Alabama, Louisiana and South Carolina: the amendments of Nov. 5, 1968 (the official returns are scans without text). Missouri's primaries of 1968. Mississippi: John Bell Williams's inaugural address, Jan. 16, 1968 (no text found).
- California: Reagan's 1968–69 budget; the fight over repealing the Rumford Act; the recall drive; the date of the extraordinary session on property tax (cited only through Proposition 1-A's chapters). Los Angeles: Yorty in 1968. Berkeley: the Telegraph Avenue curfew, June 30, 1968.
- Denver: Currigan's resignation and McNichols's succession (1968). New Mexico: the date of the 1968 primary. Oregon: the 1968 Senate recount. Alaska: Udall's land order of January 1969.
- The U.S. Conference of Mayors' 1968 meeting; the National League of Cities' 1968 congress.

### Primary records, Cal. III (the Cal. III audit agent, Oct. 22, 2026)

- Returns marked "Check" in Cal. III, 1966–68, with the State's own record not read: governors' primaries and elections (Tex., Minn., Me., Idaho, Vt., N.Y., Pa., Mich., N.M., Kan., Wyo., Wis., Tenn., La., Miss., W. Va., Ind.), the legislatures of Nov. 1966 and Nov. 1968, the State constitutions' votes (N.Y., Mich., La., Pa.), the mayors' races (Chicago, Philadelphia, Boston, Cleveland, Gary, Memphis, Baltimore, Indianapolis, San Francisco, Milwaukee) and the specials of 1966–68 (N.Y. 17th, 18th, 13th; R.I. 2d; Tex. 8th, 3d; Mich. 9th; Miss. 3d). Open copies listed in `sources/states.yaml` and not yet read for these entries: Cal., *Statement of Vote*, 1966–68 (archive.org, californiastate196668cali); Iowa, 1968gencanv.pdf (sos.iowa.gov a Cloudflare 403 from Oct. 23, 2026; the *Iowa Official Register*, 1969–70, publications.iowa.gov 41454, open, prints the 1968 general by county); Minn., the Canvassing Board's reports (lrl.mn.gov); S.C., the *Supplemental Report* of 1966; Mass., *Election Statistics*, 1967–68; Ill., *Official Vote*,
  1968. The entries say which. Alaska's returns of 1962–68 (elections.alaska.gov, read with the issuer its certificate names) now cite the 1966 general and the 1968 primary and general (patch reopen-states-2).
- Session laws named and not linked: N.Y., *Laws of New York*, 1966 (the Divorce Reform Law; Medicaid), 1968, ch. 174 (the Urban Development Corporation); Va. Acts 1966, c. 151 (the sales tax); N.J. L. 1966, c. 30; Fla. Laws 1968, Extraordinary Session (the teachers' strike, the constitution's joint resolutions); Tex., *House Journal*, 60th Leg., 1st C.S. (1968); Md., *Journal of Proceedings*, Jan. 7, 1969 (Mandel's election).

### From the CQ Weekly Report, 1968, and the Walker Report (read Oct. 31-Nov. 1, 2026; notes/book-checks/)

CQ Weekly Report, 1968-06-07:
- New York: the Republican State committee, Mar. 27, and the Democratic, Mar. 30, 1968 (1385); the court's acceptance of the districts, Mar. 20 (1386); the filing deadline, May 14.
- Florida: the revolt against Kirk, Mar. 28 (1383; CQ Weekly Report p. 741 of 1968).
- Maine: Merrill's change of party, Dec. 1967 (1380).
- California: the State's *Statement of Vote* for the House primaries of June 4 (CQ prints partial returns).
- New Jersey, Mississippi, Montana, South Dakota, Alabama, North Carolina: the canvasses for the June 1 and 4 primaries.
- (Second run) CQ's next Weekly Report: the House's votes of June 6 on the crime bill; the news conference's text.
- The Puyallup case, the Supreme Court's ruling on net fishing, argued against at the Court May 29 (1384): the case and its day.
- The roll calls on Voteview for H.R. 17522 (May 28, 347-28; 223-154) and Javits's amendment to H.R. 16913 (May 29, 31-30).
- Justice's appropriation, H.R. 17522: $448,384,000 (1426) or $488,384,000 (1428); CQ's own figures differ.
- A thread for science policy (the NSF bill, May 24) and for credit (H.R. 14907): the owner to rule.
- Edward Kennedy's key votes, 1963-68 (1398): CQ's selection, each a roll call the calendar may hold. CQ Weekly Report, 1968-07-26:
- Iowa, Apr. 17: CQ calls the body that chose the delegation the State committee, then the State convention (p. 1980). CQ Weekly Report, 1968-08-02:
- Arkansas's primary of July 30: the 1st District's figures and Rockefeller's are CQ's unofficial returns; the State's canvass (the *Historical Report of the Secretary of State*, as cal.1968-07-30.governors-ar cites it) for the official.
- Louisiana's primary of Aug. 17 (outlook, 2072–73): the candidates by district are there for the day's entry. CQ Weekly Report, 1968-08-09:
- The primaries of Aug. 1 (Tennessee) and Aug. 6 (Michigan, Idaho, Kansas, Missouri): CQ's figures are unofficial; the States' canvasses (`sources/states.yaml`; Kansas's *Election Statistics, 1968*, KGI Online Library) to replace them. CQ's Kansas governor's figures (2109) are far from the canvass the calendar already cites.
- Missouri's 1st District: CQ calls Clay's primary win the assurance of the State's first Negro Representative. CQ Weekly Report, 1968-08-16:
- New Mexico's districting act, Feb. 13, 1968 (CQ, Aug. 16, 1968, 2217): the session laws; thread Legislatures.
- Chicago: Daley's committee on the April riots, its report's day (CQ, Aug. 16, 1968, 2216); the taxi and bus strikes threatened for convention week (2183).
- Arkansas: the State's canvass for the 1st District's runoff of Aug. 13 (CQ's count partial).

### Kabaservice, *Rule and Ruin* (batch 3, Oct. 29, 2026; notes/book-checks/kabaservice-rule-and-ruin.md)
- Louisville's mayoral election, Nov. 2, 1965 (Kabaservice, 158): the names and figures (`cal.1965-11-02.mayors`).
- Hubbard against Dawson, the Democratic primary of 1966 (Kabaservice, 179): the day and the figures (`cal.1966-03.elections-1966-2`).
- The Maryland 6th District's primary, May 19, 1964 (Mathias's): the count.
- Specter's margin, Nov. 2, 1965 (about 36,000, by Kabaservice): the count (`cal.1965-11-02.mayors-philadelphia`).
- Ohio's and Pennsylvania's House primaries of 1966 (May 3, May 17): the counts.

### Navasky, *Kennedy Justice* (batch 3, Oct. 29, 2026; notes/book-checks/navasky-kennedy-justice.md)
- Marshall's Huntsville meeting (1962) and Ramsey Clark's at Mobile (August 1963, 222); Kennedy's telegram to Pritchett (Albany, 1961, 207); the Taconic meetings on the Voter Education Project (spring 1961, 207).

### Sorensen, *Kennedy* (batch 3, Oct. 29, 2026; notes/book-checks/sorensen-kennedy.md)
- The Haywood and Fayette counties evictions, Tennessee (Sorensen, 479): the days.

### Navasky, *Kennedy Justice* (batch 3, second run, Nov. 3–4, 2026; notes/book-checks/navasky-kennedy-justice.md)
- Marshall's Huntsville meeting (1962) and Ramsey Clark's Mobile meeting (1963) (222): the days.

### Branch, *Parting the Waters* (batch 3, Oct. 29 and Nov. 3, 2026; notes/book-checks/branch-parting-the-waters.md)

- Atlanta under Ivan Allen, 1962: the "Colored" and "White" signs taken from City Hall's fountains on his first day, the first integrated game at Ponce de Leon park (Allen, *Mayor*, 84–85, cited by Branch, 592 nn.3–4). Dates to find; no entry yet.
- Albany, Ga.: the New York Times's profile of Pritchett, July 1962 (Branch, 620; no note). The day to find.
- Albany: Kunstler's habeas corpus motion and the recorder's court's setting of the trial for Aug. 10, 1962 (Branch, 627). Days to find.
- Terrell County, Ga.: Judge Elliott's refusal of the Justice Department's injunction against Sheriff Mathews, Aug.–Sept. 1962 (Branch, 637). The day and the case to find.
- Birmingham: the judge's order setting the referendum of Nov. 6, 1962 (Branch, 656). Its day to find.
- North Carolina: the Republican State chairman's scandal, July 1962 (Branch, 591: Time, Aug. 3, 1962, 14; Albany Herald, July 27, 1962). His name to find; entered as `cal.1962-07.republican-party` with a Check.
- Albany, Ga.: the federal court order of November 1963 ending the Americus sedition charges, and the first convictions in the Albany Nine cases, November 1963 (Branch, 866, 868). The days to find.
- Raleigh (34 arrested), Durham (1,000), Albany (nearly 100), May 1963; Gadsden (450 renewing the Moore march), Danville (church doors broken), Albany (nearly 150), Kansas City (pickets at police stations), June 1963; Torrance, Calif., and Athens, Ga., pickets, Aug. 1963 (Branch, 806, 834, 864; New York Times, May 15, 26, May 21, 19, June 23, 62, 1963; SAC Atlanta to Director, May 31 and July 15, 1963, FBI file 157-4-2). Days to find.
- Atlanta: Funtown closed against integrated patrons, June 1963 (Atlanta Constitution, June 17, 1963, 5, cited by Branch, 834 n.9).
- Toledo, Ohio: a high school protest over "black students," 1963 (Jet, Oct. 3, 1963, 48, cited by Branch, 748 n.3).
- Ohio: two men chain themselves to the legislature's gallery; Alabama: a mob stones a white preacher's home, June 1963 (New York Times, June 14, 16, June 15, 9, 1963, cited by Branch, 825).
- Danville, Va.: SCLC's planning, Nov. 1963: Jack Greenberg to King, Nov. 7; Chase and King to W. J. Irwin of Dan River Mills, Nov. 18, 1963 (King Papers, KP31, folders 18-19, cited by Branch, 916 n.4).
- Birmingham: "Tall Paul," the disc jockey, announcing D-Day as a "big party," early May 1963 (Branch, 755; interview with Edwin Gardner).
- Jackson, Miss.: Thompson's committee of his own choosing and the NAACP's boycott of Citizens Council advertisers, May 1963 (Branch, 814; Evers, *For Us, the Living*); Robert Kennedy and the President receive the Jackson NAACP preachers, June 1963 (Branch, 831). Days to find.

### Branch, *Pillar of Fire* (batch 3, Oct. 29 and Nov. 3–4, 2026; notes/book-checks/branch-pillar-of-fire.md)

- Mayor Shelley and Trinity's vestry: the campaign to impeach Judge Simpson (Colburn, *Racial Change*, 131–35).
- Athens, Ga.: Benny Johnson's death by train, July 6, 1964, the FBI's inquiry (SAC Atlanta to Director, July 15 and 21, 1964, FLP-52, FLP-81; *Atlanta Constitution*, July 25, 1964).
- McComb: the bombing at the end of August, the handyman arrested (U.S. Commission on Civil Rights, *Law Enforcement* (1965), 30–35).
- Greenwood's mass meeting on nonviolence after the hospital siege, late July (Belfrage, *Freedom Summer*, 183–88).
- The Oakland meeting of the Friends of SNCC on Savio, Sept. 1964 (Mike Miller to Branch).
- Selma: the morticians' and barbers' marches, January 1965; the Dunn's Rest Home seamstresses (Boynton to King, Nov. 30, 1963, A/KP21f10).
- Atlanta: the business leaders and the King dinner, January 1965 (Pomerantz, *Where Peachtree Meets Sweet Auburn*, 334-40; Allen, *Mayor*, 95-99).
- Marion: James Orange's arrest, Feb. 18, 1965, the morning (Fager, *Selma 1965*, 72-73).
- Lowndes County: Rev. Lorenzo Harrison run out, Feb. 28, 1965 (NYT, Mar. 1, 1965, 17).
- Hattiesburg: the near-riot at the courthouse (*Hattiesburg American*, Jan. 15, 1966, 1); the rebuilding (Jan. 22, 1966, 1); Wilkins's fund drive; the second and third confessions, Mar. 1966.
- Athens, Ga.: Lackey and Guest acquitted, spring 1966 (Rosen to DeLoach, June 16, 1966, FLP-475); Sims and Myers to prison, 1968.
- Meridian: Price's race for sheriff, 1967; Cox's release of the convicted; two Negro churches burned, 1968 (Nelson, *Terror in the Night*); the payment to Roberts (Jack Nelson, LAT, 1970: the article's day).
- Hattiesburg, 1968-69: the second and third Dahmer murder convictions (NYT, July 20 and 29, 1968; Feb. 1, 1969); Bowers's second mistrial (NYT, Jan. 26, 1969, 1): its day against the span's end.

### Branch, *At Canaan's Edge* (batch 3, Oct. 29 and Nov. 3–4, 2026; notes/book-checks/branch-at-canaans-edge.md)

- Alabama, Jan. 29–30, 1966: Wilcox, Selma, Macon and Greene County meetings on the May primary and independent parties; a Macon County "black panther" caucus called for Feb. 6 (Branch, *At Canaan's Edge*, 432; SAC Mobile to Director, Feb. 21, 1966, FBPA-2). The days and whether the caucus met.
- Chicago, Feb.–Mar. 1966: the Warren Avenue mass meeting with the landlords Condor and Costalis (Branch, 441–42; Ralph, *Northern Protest*, 63; Look, June 14, 1966); Hoover's agents warn Archbishop Cody (Garrow, *FBI and Martin Luther King*, 176); AFSC testing teams in the suburbs; Clay Evans's Breadbasket chapter and his church's cancelled permits (Frady, *Jesse*, 196–98). No days given.
- Lowndes County, Feb. 1966: the case name and day of Frank Johnson's school order of Feb. 11 and of the dismissal of the eviction suit (Branch, 438; Eagles, *Outside Agitator*, 255; Southern Courier, June 18–19, 1966).
- Memphis, Feb.–Apr. 1968: the City Council's resolution of Feb. 23 and the injunctions against Wurf and AFSCME (Branch, 699, 755; Beifuss, *At the River I Stand*, 83ff.); Robert Clark's day in the Mississippi House, Jan. 1968 (cal.1968-01.mississippi-2).
- Oakland, Feb. 17, 1968: the "Free Huey" rally's day (cal.1968-02-17.black-nationalism; Carmichael, *Stokely Speaks*, 111–30).

### Smith, *On His Own Terms* (batch 3, Oct. 29 and Nov. 4, 2026; notes/book-checks/smith-on-his-own-terms.md)

- New York's session laws of 1960 for the dates the 1960 program was signed (minimum wage, Housing Finance Agency, arts council).
- New York's direct primary law of 1967 and the State Historic Trust: the session laws (Smith 502 n., "1967" only).
- New York's session laws of 1961, 1962, 1963 and 1964 for the days the governor signed the higher education program, the Metcalf-Baker law, the Job Development Authority, the State University Construction Fund (Mar. 31, 1962, Smith's date), the Albany County lease, the liquor bills; and the canvass of the bond issue of Nov. 1961.
- the Liquor Authority scandal: Epstein's removal, Hostetter's appointment, the Walsh commission (Smith 391-92; *Life*, Apr. 5, 1963).
- *Public Papers of Nelson A. Rockefeller*, 1962 (pp. 1036-39, 1120, 1132-35, 1159, 1208-12): find an open copy.
- New York's session laws of 1965-68 for the days the 1965 sales tax, the death penalty law, the free legal services bills, the transit settlement law (1966), the Rye-Oyster Bay Bridge law (1967), the Medicaid law and its cuts were signed.
- Storm King: the FPC's order of Mar. 1965 and Scenic Hudson v. FPC (2d Cir., Dec. 1965), for Conservation.

### Bernstein, *Guns or Butter* (batch 3, sixth run, Nov. 4, 2026; notes/book-checks/bernstein-guns-or-butter.md)

- California's Motor Vehicle Pollution Control Act of 1960.
- New York's smog of Thanksgiving, 1966 (the days).

### Woods, *Fulbright: A Biography* (batch 3, Nov. 4, 2026; notes/book-checks/woods-fulbright.md)

- Arkansas: the State Democratic Committee's minutes, June 27 and Aug. 10, 1968; the 1960 primary's candidates' filings; the AFL-CIO convention of June 1968; the *Arkansas Gazette* run of 1960-68 (Woods's chief newspaper source).

### Thomas, *Robert Kennedy* (batch 3, third run, Nov. 4, 2026; notes/book-checks/thomas-robert-kennedy.md)
- The Wayne County, W. Va., case of 1960-63 (RFK to Burke Marshall, Sept. 23, 1963, Burke Marshall Papers); Danville, Va., 1963, Geoghegan sent (Geoghegan OH, JFKL; 112); Savannah, Sept. 1960 (Scott Peek OH, SHO); Chafin's *Just Good Politics*, 127-45 (Logan County, W. Va.?), not held.

### Novak, *The Agony of the G.O.P. 1964* (batch 3, third run, Nov. 4, 2026; notes/book-checks/novak-agony-of-the-g.md)
- Pennsylvania: the Scranton-Dilworth debates and Dilworth's empty chair at WNEP, fall 1962 (96–98); Scranton's men against Hugus, Allegheny County, to the primary of Apr. 28, 1964 (275–76); Hugus's and Robertson's elections as county chairmen, 1962 (118–20).
- Michigan: Swainson's veto on Detroit's income tax, 1962 (92); the day Romney's tax program died, 1963 (228–29).
- Virginia: the Lake Barcroft district convention, Fairfax County, 1964 (346–47).
- Washington: the King and Spokane county caucuses, 1964 (352–53).

### Thomas, *Robert Kennedy* (batch 3, fourth run, Nov. 4, 2026; notes/book-checks/thomas-robert-kennedy.md)
- Bedford-Stuyvesant: Goldman, "Performance in Black and White," Ford Foundation, Feb. 1969 (Burke Marshall Papers, JFKL), for the project's dated steps (Thomas, 460).

### Thomas, *Robert Kennedy* (batch 3, fifth run, Nov. 4, 2026; notes/book-checks/thomas-robert-kennedy.md)
- Bedford-Stuyvesant: IBM's plant; Frank Thomas named director; the Pei and Johnson superblock (Thomas, 326, 341-42; Goldman, 1969, 26-32).

### Ralph, *Northern Protest* (batch 4, Nov. 5, 2026; notes/book-checks/ralph-northern-protest.md)

- The Webb suit's filing (1961) and its docket: Ralph gives no day (15); the federal court's records. Concerns cal.1961-09.desegregation-schools.
- The Illinois fair employment practices act of 1961, the Chicago Fair Housing Ordinance of Sept. 1963 (the City Council's *Journal of Proceedings*), Kerner's executive order on housing (July 1966; Kerner papers, ISHL): each needs its day and text. Concerns the new entries of Sept. 1963 and July 14, 1966.
- The Illinois Rally for Civil Rights, Soldier Field, 1964 (King to 75,000): Ralph dates it to the year only (39, 48).
- The Chicago bond referendum of June 1966: the day and the result (the Board of Election Commissioners' canvass). Concerns cal.1966-06.state-and-city-finance.
- The two Negro independents elected to the State Senate, Nov. 1966, and the two to the City Council, early 1967: names and counts (Ralph 230 names none). Concerns the new entries of Nov. 8, 1966 and Feb. 28, 1967.
- CCCO's founding (1962), Doris Baker's firing and TFIS (1961): the year only (9, 17).
- The Gautreaux suit (1966): filing day (228).

### Anderson and Pickering, *Confronting the Color Line* (batch 4, Nov. 5, 2026; notes/book-checks/anderson-confronting-the-color-line.md)

- The Illinois Supreme Court's decision striking down the Armstrong Act (1967; the *Tometz* case from Waukegan, n.12.16): the report and the day, for cal.1967-06.desegregation-schools; Illinois's reports (`sources/state-law.yaml`).
- The New Rochelle opinions (Kaufman, January 1961; the Court of Appeals, Aug. 2, 1961; the Supreme Court's refusal of a stay, Aug. 29, 1961): Anderson cites only the Civil Rights Commission's summary (n.3.22); the reports to find and link.
- Kerner's executive order of July 1966 and the two injunctions against it (216, 223, 232): the order's text and the courts.
- The *Webb* and *Burroughs* files (N.D. Ill. 61 C 1569; 62 C 206): the dockets, for the filing, dismissal and settlement days.
- The Chicago school bond votes of April 1962 and Nov. 8, 1966, and Daley's bonds of June 14, 1966: the Board of Election Commissioners' canvass for the counts.

### Young, *An Easy Burden* (batch 4, Nov. 5, 2026; notes/book-checks/young-easy-burden.md)

- Georgia Republicans at Macon, 1964: Q. V. Williamson and John Calhoun walk out, C. A. Scott stays (Young, 312). Look: the *Atlanta Daily World* and the *Atlanta Constitution*, 1964, for the State convention's day.
- Atlanta's sanitation strike with SCLC's ministers arrested at the truck yard; Ivan Allen's two-step offer (Young, 493–95; Young puts it in 1968). Look: the *Atlanta Constitution*; Ivan Allen's papers (Atlanta History Center).

### Peirce, *The Great Plains States of America* (batch 4, Nov. 5, 2026; notes/book-checks/peirce-great-plains-states-of.md: its Leads, and the rows of its Passed over marked "a lead", where Peirce gives the year only, or less)

- Missouri. Eagleton elected lieutenant governor, 1964 (36): the Nov. 3, 1964 canvass.
- Missouri. The State House reapportioned under court order, mid-1960s (39): undated.
- Missouri. Hearnes's programs, 1965–72: school aid up 161 percent, regional clinics, an arts council (41): undated.
- Missouri. Danforth elected attorney general by 80,000 votes, the first Republican statewide in 22 years, 1968 (43): the Nov. 5, 1968 canvass.
- Missouri. St. Louis's detoxification center, the first, 1966 (59): undated.
- Missouri. The Steamfitters' conviction (Peirce 65, "four months later"; the Justice Department's inquiry is in the calendar in part, July 22, 1968): the docket of *United States v. Pipefitters Local 562* (E.D. Mo.).
- Missouri. St. Louis city–county merger rejected, 1962 (66): the vote's day.
- Missouri. Roos elected and re-elected St. Louis County supervisor, 1962, 1966 (67): the canvasses.
- Missouri. St. Louis County's new charter, 1968 (67): undated.
- Missouri. Kansas City's riot of 1968 (Peirce 69: six Negroes shot dead): not in the calendar; the *Kansas City Star* and the city's own reports would date it.
- Missouri. The Citizens Association out of Kansas City's government; Cookingham ousted, 1959–63 (71): undated.
- Missouri. Bolling beats the factions' purge with two-thirds of the primary vote, 1964 (72): the Aug. 4, 1964 canvass.
- Missouri. Jackson County's Committee for County Progress, 1964, 1966, 1968: Wheeler coroner; the reform slate, Reese; the first Negro elected countywide; the reformers again (72): undated.
- Iowa. Liquor by the drink approved after a stormy debate, 1963 (95): the session law's day.
- Iowa. Waterloo's riot; Hughes calls the troops (96): undated.
- Iowa. Iowa's tax increases, 1965, 1967 (101): undated.
- Iowa. Twenty community colleges authorized at once, 1965 (103): the session law.
- Iowa. Des Moines elects Urban mayor, 1967 (106): the city's canvass.
- Iowa. The *Des Moines Register*'s endorsements, 1960–68: Nixon, Johnson, Humphrey (108): the editorials' days (R13).
- Minnesota. McCarthy's backers take the DFL in three districts, 1968 (118): undated.
- Minnesota. The Republicans' young legislators elected with party backing, 1962 (120): the block holds the legislatures, not the program.
- Minnesota. Minnesota's Republicans for Rockefeller, and for the apportionment plan, at Miami Beach, 1968 (121): the delegation's votes, not entered.
- Minnesota. Minneapolis's Republican leaders and the *Tribune* for Johnson, 1964 (131): undated.
- Minnesota. Edwards's appointment to the human relations commission: rejected twice, confirmed the third time, 1967 (132): undated.
- Minnesota. The State takes over the junior colleges, 1967 (146): the session law.
- North Dakota. Guy's conference of governors at Minot: the Old West Trail, 1961 (164): the day.
- North Dakota. Peirce's undated figure for McCarney's repealer, "seven to one" (167): which referral it means; North Dakota's *Abstract of Votes* for the special election of July 17, 1963, and any other referral of the 1960s.
- North Dakota. Federal praise for North Dakota's junkyard screening, 1968 (169): undated.
- North Dakota. The legislature's study of the schools; the university's New School, 1965, 1968 (170): undated.
- South Dakota. A Birch-type candidate against Mundt in the primary, 1966 (181): the June 7, 1966 canvass.
- Nebraska. The school reorganization approved, 1968 (192): the vote's day.
- Nebraska. Nebraska's general school aid; the highway bonds approved, 1967, 1968 (199): the session law; the Nov. 5, 1968 canvass.
- Nebraska. Morrison: he would not veto a broad tax, 1964 (206): undated in the campaign.
- Nebraska. The income tax passed; Sorensen holds the bill; Morrison lets it become law and signs the referendum petition, 1965 (206): the days (the session laws, 1965).
- Nebraska. Tiemann denied a seat in the delegation for not declaring for Nixon, 1968 (208): undated.
- Nebraska. Omaha councilmen indicted with the mayor, 1960s (217): undated.
- Nebraska. Kiewit buys the *Omaha World-Herald* for some $40 million, early 1960s (219): the day.
- Nebraska. The *World-Herald* falls silent on a Presidential choice; Johnson's rumored word to Kiewit, 1964 (219): undated; rumor (R13).
- Kansas. Anderson's school districts (1,290 to 325), his prison reforms; Avery's tax increase, 1961–66 (235): undated.
- Oklahoma. The amendment letting a governor succeed himself, 1966 (258): the vote's day.
- Oklahoma. The Oklahoma Supreme Court's scandal, mid-1960s: one justice impeached, two convicted; Welch (261): undated.
- Oklahoma. Sneed's court plan by initiative; the legislature's own, approved by the voters; new courts Jan. 1969, 1967–69 (261): the days.
- Oklahoma. Pontesso Oklahoma's director of corrections, 1967 (263): the day.
- Oklahoma. The sales tax for schools voted down; the NEA's sanctions, 1965 (264): the days.
- Oklahoma. Mrs. Latting's apportionment plan adopted by the legislature, 1966 (275): the session law.
- Oklahoma. The *Daily Oklahoman* (Gaylord) for Bellmon over Monroney; the FCC commissioners Nicholas Johnson and Kenneth Cox's study of Oklahoma broadcasting, 1968 (276–77): the days (R13).
- Texas. The meeting at Briscoe's ranch on Connally's candidacy; Strauss on Barnes, 1961 (300): the day.
- Texas. Barnes Speaker at 26; Barnes lieutenant governor, 1965, 1968 (300–301): the day; the block.
- Texas. The liberals' try for the State convention, beaten by Johnson and Rayburn, 1960 (303): the day.
- Texas. The poll tax repealed (so Peirce), 1967 (310): Peirce's year to be held against the court's ruling and the State's amendment, when read.
- Texas. Erwin a regent, 1963 (321): the day.
- Texas. Jordan's losing races for the House, 1962, 1964 (339): the canvasses.
- Texas. Dallas's $175 million bond issue, 1967 (346): the day.
- Texas. The North Central Texas Council of Governments, 1966 (355): the day.
- Texas. HemisFair, 1968 (357): the opening's day.
- Texas. The Rio Grande City strike fails, 1967 (366): undated.
- Texas. MAYO founded, 1967 (368–69): the day.
- Texas. Gutierrez's scuffle with the Rangers, 1963 (369): undated.

### Peirce, *The Mountain States of America* (batch 4, Nov. 5, 2026; notes/book-checks/peirce-mountain-states-of-america.md)

- Colorado. The legislature's income tax cut of January 1963 (`cal.1963-01.state-and-city-finance-co`): the day and the act. Colo. Sess. Laws 1963.
- Colorado. Love's tax increase of 1965 (58); Colorado's first air pollution law, 1966 (56): the acts and days. Session laws.
- Colorado. The Rocky Mountain Arsenal's deep-well injection of wastes, from 1962, and the Denver earthquakes (57); the Army's plan, late 1960s, to dump its nerve gas at sea (57): no dates.
- Colorado. Love for Scranton, 1964, and for Rockefeller, 1968 (59): no dates. The 1964 and 1968 calendars' Republican nomination threads.
- Colorado. Denver: Mayor Currigan resigns for Continental Airlines, 1968 (37): the day. With "Denver. Currigan's elections" (Colorado, above).
- Colorado. NORAD's Cheyenne Mountain works begun, 1961 (42): the day.
- Wyoming. The right-to-work act of the 1963 session, signed by Hansen, the Guard in reserve; the session's resolutions against Social Security increases and wilderness, for an amendment barring the federal courts from apportionment, and for a "Court of the Union" (76–78): the days. Wyoming *Session Laws*, 1963.
- Wyoming. Hansen's recommendations to the 1965 legislature (education matching funds, urban renewal, minimum wage, fair employment, the Senate's apportionment) (78): the message's day.
- Wyoming. Hathaway's program, 1967–68: the reorganization, the industrial safety law, the strip-mining law, school consolidation, the trona access bill over the Union Pacific (78): the acts' days. Session laws, 1967.
- Wyoming. Initiative and referendum provided, 1968 (76): the amendment's day.
- Wyoming. The oil companies' move of 550 jobs from Casper to Denver, 1964–65; the Powder River find of 1967 (73–74): no dates.
- Montana. The copper strike of 1967–68, eight and a half months, at Butte (102): not found in the calendar under "copper"; its start and settlement days. The Labor disputes thread.
- Montana. Glasgow Air Force Base closed, 1960s (110): the day.
- Idaho. The preprimary convention law in force 1964–70 (139): the act.
- Idaho. Simplot's money against Church, 1968 (135); every major Idaho newspaper against Church in 1962 but the Lewiston *Tribune* (149): no dates.
- Idaho. The Federal Power Commission's approval of High Mountain Sheep, 1964 (147): the day (387 U.S. 428 gives the year).
- Idaho. The three Idaho Power dams completed, 1968 (146): the day.
- Nevada. Sinatra's gaming license given up, 1963 (161; already a lead, Nevada, above: Peirce confirms the year only).
- Nevada. Sandy Smith's report in the *Chicago Sun-Times* on Caesar's Palace's owners, 1966 (162); Vinson to a congressional committee on the skim, "late in 1968" (162): the days. The Daily Digest for Vinson's testimony.
- Nevada. Laxalt on Hughes, "the greatest thing that has happened to Nevada since the Comstock Lode," 1968; the Stardust deal, 1968, by Jack Anderson's account (165): the days.
- Nevada. The hotels and casinos opened to Negroes, 1964, on Bob Bailey's complaint to federal authorities (168): the day.
- Nevada. Greenspun's part in bringing Hughes to Las Vegas, 1966 (170): no date.
- Utah. Kennedy at the Tabernacle, 1960 (201): not in the calendar; Peirce gives no day. The 1960 campaign's schedule.
- Utah. Johnson's courting of McKay, 1964: McKay at the White House, the Tabernacle Choir there, two visits by Johnson (202): the days.
- Utah. Benson sent to Great Britain for two years for his Birch ties (204): no date.
- Utah. The Industrial Promotion Board and the freeport law, 1965; $67 million in building bonds, 1965; the reorganization's reversal, 1966 (207–08, 210): the acts' days.
- Utah. The teachers' two-day strike and the NEA's sanctions, 1963 (209): the days.
- Utah. The church in California against the fair housing law, 1964 (196): no date. The Proposition 14 entries.
- Utah. Flaming Gorge Dam and Glen Canyon Dam completed, 1963; Canyonlands National Park, 1964 (186–87): the days (the act for Canyonlands in the Statutes).
- Arizona. The Republican county chairman thrown out of Pulliam's office, and the papers' balanced coverage, 1964 (222): no date.
- Arizona. The debt-limit referendum rejected 5 to 1, 1965 (225): the day and the count.
- Arizona. The Arizona Academy founded, 1962 (229); Udall's warning on the Mafia, 1968 (242); the *Tucson Citizen*'s purchase, 1965 (242): the days.
- New Mexico. Tijerina's Alianza claims part of the Carson National Forest, 1966 (263): not in the calendar; the day.
- New Mexico. Montoya's Humphrey slate for the 1968 convention fought to a near draw by the McCarthy–Kennedy Democrats (267): the State convention's day.
- New Mexico. The meson facility at Los Alamos approved by Johnson in 1968 over the Budget Bureau, "as an apparent favor" to Anderson (272): the day, and a source for the favor.
- New Mexico. Walker Air Force Base closed, 1967 (283); the Navajo–San Juan projects authorized, 1962 (267, 288): the days (the act in the Statutes).
- New Mexico. The film promotion begun under Cargo, 1967 (274): no date.
- New Mexico. The Navajo: Nakai chairman, 1963; MacDonald head of the tribe's OEO office, 1963 (290): the days.

### Cohen and Taylor, *American Pharaoh* (batch 4, Nov. 6, 2026; notes/book-checks/cohen-american-pharaoh.md)

- Chicago, the City Council's Journal of Proceedings, 1961–68: the days of the votes the book leaves undated (the Harrison-Halsted site, 1961; the budget of 1962; the fair housing ordinance of 1963, 30–16; the resolution of 45–1, Aug. 1966; the renaming of South Parkway, 1968). Not found open here; the Municipal Reference Collection, Harold Washington Library.
- The *Chicago Tribune* and *Daily News* of the dates the book's notes give (the witnesses file): ProQuest Historical Newspapers; not open here.
- Illinois, Journals of the House and Senate, 1961: the "Daley double" sales tax, passed by the House and lost in the Senate on a party vote.
- Cook County, the Board of Election Commissioners' canvasses of 1962, 1966, 1968 and the primaries of Mar. 21, 1972: the counts for the new entries marked "Check: the counts."
- Chicago, the Department of Investigation's statement by John Clarke on the convention of 1968, released about 1978 in *Alliance to End Repression v. Rochford*, No. 74 C 3268 (N.D. Ill.): an entry once it is read.

### Smith, *On His Own Terms* (batch 5, Nov. 6, 2026; notes/book-checks/smith-on-his-own-terms.md)

- New York's session laws of 1961 for the public authorities' bills (`cal.1961-04.states-and-cities`, Check). (Those of 1967 and 1965 are above, under Smith's earlier runs.)
- Lefkowitz's nomination for mayor, 1961 (Smith 360, undated).
- Wilm's resignation as conservation commissioner (Smith 389, undated).
- St. Paul's mayoral election of 1960 (`cal.1960-05-06.mayors`; CQ, May 6, 1960, 792): the day and the vote, from the city's or county's canvass or the St. Paul papers.
- Maryland's May 17, 1960 primary (`cal.1960-05-06.elections-1960-primaries-5`): the returns, from the State's canvass.

## National

### de Gaulle, *Lettres, notes et carnets*, t. 9, the year 1962 (Dec. 22-23, 2026; notes/book-checks/lnc-09-1962-sonnet.md, -haiku.md)
- cal.1962-09-28.middle-east: the day of the Shah's visit at which de Gaulle agreed to send a French expert to Iran; the note of Sept. 28 (265) gives none.
- cal.1962-01-11.europe-and-the-alliance-france and the other letters answered: the incoming letters are registered as witnesses, not read; FRUS holds some (Kennedy, Dec. 31, 1961: FRUS 1961-63, XIV).
- Gazetteer keys wanted: Baden-Baden, Courmayeur, Champs-sur-Marne, Reims, Les Rousses.
- First names not given by the volume: Degraeve (cal.1962-01-07.france), Revol (cal.1962-03-06), Boulin, and the ministers of the draft list of Apr. 11 (228: Jacquinot, Fontanet, Bokanowski, Missoffe).
- cal.1962.south-asia-2 ("Ayub Khan visits France", the year only): whether it is the visit of Sept. 15 (cal.1962-09-15.africa; chronology, 419).

### FRUS documents of March 1961, list 4 (Dec. 22-23, 2026; notes/book-checks/frus-1961-03-4.md)
- cal.1960-12-28.indonesia-2: Eisenhower's letter to Sukarno on Pope is not printed in the documents read; FRUS 1958-60, XVII.
- cal.1961-02-03.indonesia-3: Pauker's three Rand papers (RM-2619-RC, RM-2637-RC, D-8448) not read; rand.org.
- cal.1961-03-18.laos: the full memorandum of the Laos conversation, Central Files, 751J.00/3-1861, not printed.
- cal.1961-03-18.soviet-union-3: the printed text breaks off at "perhaps the w" (V, doc. 47); the rest of Gromyko's remark.
- cal.1961-03-16.congo-6: Tabs A-G of XXV, doc. 164 are not printed.

### CQ Weekly Report, Nov. 1, 1963 (Dec. 23, 2026; notes/book-checks/cq-weekly-report-from-1963-11.md)
- H. Res. 314's vote of Oct. 28: settle 119-116 (p. 1873) against 119-164 (p. 1890) on voteview.
- The "planning for peace" resolutions: 17 Senators at p. 1887, 19 in the summary at p. 1892.
- cal.1963-10-22.program: the place of the Academy of Sciences address (Public Papers 1963).

### Rules hearings on H.R. 7152, pt. 1, pp. 1, 88-307 (Dec. 23, 2026; notes/book-checks/rules-1a-sonnet.md, -1b-sonnet, -1a-haiku, -1b-haiku, -1c-haiku)
- cal.1961-07-19.voting-rights: the Louisiana parish of the voting suit, its court and parties (p. 91).
- cal.1964-01-09.women: the day of the McDonough amendment adding sex, put at 1957 or 1960 and at the 84th Congress (pp. 125-126).
- Indiana: a Senate committee on Indianapolis elections "several years ago"; no year (pp. 165-166).
- cal.1964-01-14.civil-rights-bill-14: the days of Meany's and Reuther's testimony (p. 192); hearings of Subcommittee No. 5.
- The Virginia separate-ballot statute, "recently passed" (p. 162); the Nelson case on preemption (p. 182).
- cal.1964-01-15.civil-rights-bill-3: the day of Powell's statement that he rewrote the bill at the White House (p. 207).
- cal.1964-01-15: the days of Celebrezze's testimony on 128 programs (p. 248), Scherer's letter to McCulloch (p. 250), the Attorney General's refusal of Rules' or Judiciary's invitation (p. 283).
- The Ohio barbershop case of "last month" (p. 219) and the Jacksonville golf course case (p. 222): names and days.
- What Colmer read "a few weeks ago" of Russia's "great chief" (p. 240); Willis's bill on Supreme Court jurisdiction, number and date (p. 304); the Federal judges' session on sentencing (p. 303).
- Marches planned on Albany, N.Y. (p. 204): days. Segni's address to Congress (p. 217): the Record.
### CQ Weekly Report, Jan. 29, 1960 (Dec. 23, 2026; notes/book-checks/cq-weekly-report-cq-1960-01-29-*.md)
- S. Rept. 1032 (Senate Permanent Investigations) and S. Rept. 1043 (Joint Economic Committee), 86th Cong.: named at CQ 158 and 172 (`cal.1960-01-26.economy-2`), not read.
- The Senators' individual votes on S. 2436, CQ 176: not read from the page image (`cal.1960-01-25.congress` has the tally and CQ's names paired or announced).

### The building trades (Nov. 4, 2026; inbox/2026-11-04-building-trades.yaml)
- The Cleveland Plan, 1966-67: the OFCC's pre-award manning requirements on federally assisted construction in Cleveland, and their suspension; the days not found. Upheld in the State courts after the span: *Weiner v. Cuyahoga Community College Dist.*, 19 Ohio St. 2d 35 (1969) (recalled; the page to check). Graham, *Civil Rights Era*; Sugrue, *Affirmative Action from Below*.
- The common-situs bills after the hearings of June 1965: whether House Education and Labor reported one in the 89th or 90th Congress, and any floor action (the Daily Digest; CQ Almanac 1965-67).
- The Douglas Commission's report, *Building the American City* (Dec. 1968), and the Kaiser Committee's technical studies (1968), Dunlop and Mills on construction labor among them: the day each was transmitted; not in the calendar beyond the commission's appointment (cal.1967-01-12.cities-and-housing) and the Kaiser report (Jan. 1969).
- The Downstate Medical Center protests, July-Aug. 1963: Rockefeller's agreement with the Brooklyn ministers, its day (cal.1963-07.civil-rights-organizations); Taylor, *Black Churches of Brooklyn*; Biondi, *To Stand and Fight*.
- Comptroller General Staats's opinion on the Philadelphia Pre-Award Plan, 48 Comp. Gen. 326 (1968): the day, recalled as Nov. 18, 1968 (cal.1968-11.civil-rights-the-executive).
- The Gateway Arch walkout of early 1966 and the injunction, *United States v. Building & Construction Trades Council of St. Louis*, 271 F. Supp. 447 (E.D. Mo. 1966): the days (cal.1966-02-04.states-and-cities-st-louis).

### The spot-check of Oct. 28, 2026 (notes/spot-check-2026-10-28.md)
- Watson, *Into the Missile Age*, 350, names Gates's testimony of Jan. 25, 1960, before House Science and Astronautics: narrow the Check on cal.1960-01-26.defense.
- cal.1967-09-25.vietnam-congress: "47 other Republicans" against Gibbons's footnote list of 24 cosponsors; the Record.
- No copy reached of Gibbons, pts. II and III, *Current Documents* 1963, or the Pentagon Papers (the Government's and Gravel's editions): their pinpoints are unchecked.
- Futrell, *The Advisory Years*: archive.org's text is badly garbled; read from the page images.
- cal.1967-10-23.vietnam: "Phúc Yên authorized Sept. 28 and cancelled" (from the Pennsylvania entry, folded in by the duplicates sweep): FRUS 1964–68, V, doc. 312 (Sept. 11), cited for it, does not show it. Gibbons, IV, 793–96, or the Joint Chiefs' history FRUS cites.
- cal.1968-08-19.testing cites FRUS 1964–68, XIV, doc. 285, which is Rusk on the consulates, not Dobrynin's note (doc. 286).
- House roll calls: three entries now give the Record's printed tallies against Voteview's file (Aug. 24 and Sept. 17, 1965; June 13, 1967). The calendar's other roll calls probably take Voteview's counts: a pass holding each to the Record's printed tally (notes/disagreements-2026-10-28.md).
- The Daily Diary days the National Archives Catalog lacks would settle cal.1963-12-03.foreign-aid, cal.1965-07-29.medicare, cal.1965-08-05.economy and cal.1965-08-09.vietnam-congress.
- 134 disagreement Checks remain open after stage 2 (notes/disagreements-2026-10-28.md): the *New York Times* and the hearings they name were not read.

- Caro, *The Passage of Power* (`w.caro-passage-of-power`; `notes/book-checks/caro-passage-of-power.md`), events the book gives without a day or that wait on a record: Johnson's secret meeting with Ben-Gurion at Fortas's house, Mar. 1960 (81-82); Connally's and India Edwards's press conference on Kennedy's Addison's disease, just before July 5, 1960 (96-97); the Texas canvassing board and the Republicans' petition for a recount, Nov. 11-Dec. 19, 1960 (152-54); the first leaders' breakfast, Jan. 24, 1961, Johnson with Kennedy beforehand by Evelyn Lincoln's account (178); Rayburn's leave-taking of the House, Aug. 16, 1961 (190; the Record); Johnson at the East Room meeting with the retail chains' executives on civil rights, the day after June 3, 1963 (261); Young's and Burdick's charges against Baker, Nov. 15, 1963, and *Life*'s "Bobby Baker Case," Nov. 18 (296-98); the Joint Chiefs' budget meeting at the Ranch, Dec. 30, 1963 (517); the record of Johnson's approval of OPLAN 34-A, Jan. 16, 1964 (535: no NSAM; FRUS 1964-68, I, not found by date); the record of Smith's agreement in House Rules, Jan. 23, 1964, to end the hearings Jan. 30 (560). New stations for the thread statements of Baker, Poverty and Press and broadcasting (`c2`) when the patch is merged.
- The conventions (`elections/conventions.yaml`, `cal.1968-08-05.elections-1968`): how and when each Republican delegation of 1968 was chosen is Wikipedia's table ("1968 Republican primaries and state conventions"), each row from a newspaper; read it against the Senate Library's *Nomination and Election of the President and Vice President ... Including the Manner of Selecting Delegates* (Jan. 1968; archive.org `nominationelecti0000na`, borrow only; govinfo's Serial Set holds the 1988 and 1992 editions, not this one; HathiTrust bot-checked, 403 cloudflare, Oct. 23, 2026, twice). Open questions there: whether each primary bound its delegates; Alabama (CQ Guide 6th (2010) 409 says a delegate-selection primary was held; the table gives conventions); New York's ten at large; Michigan's and Texas's district delegates (the table gives the State convention alone); Puerto Rico and the Virgin Islands (not in the table); the table's own doubts (Tennessee's 9th district, Mar. 28; Louisiana's 1st and 2nd, May 30). Its delegate counts disagree with the Call in places (Florida 36, the Call 34) and were not taken.
- The other conventions (`elections/conventions.yaml`): Republican 1964 (San Francisco: the Scott civil rights and extremism amendments' roll calls; *Twenty-eighth Republican National Convention*, archive.org `twentyeighthrepu0000unse`, borrow, may be the program); Democratic 1964 (Atlantic City: the Mississippi and Alabama seatings; *Official Report of the Proceedings of the Democratic National Convention and Committee*, `officialreportof0000chai`, borrow, 942 pp.); Democratic 1968 (Chicago: the unit rule, the Georgia, Mississippi, Texas, Alabama and North Carolina seatings, the minority Vietnam plank, the first ballot by State; Proceedings not found online, archive.org searched again Oct. 23, 2026; Wikipedia gives only the totals, Humphrey 1,759.25; how chosen, the Hughes Commission's Table I, 114 Cong. Rec. 31549 (Oct. 14, 1968), now in the file; the Call's apportionment not found); 1960 both (not found). Bain and Parris, *Convention Decisions and Voting Records* (2d ed. 1973; `conventiondecisi0000bain`, borrow; HathiTrust search-only) prints every roll call by State; CQ's *National Party Conventions, 1831-1972* (`nationalpartycon0000cong_n4e9`, borrow; HathiTrust search-only) the apportionments. The Republican Proceedings run on archive.org's `sim_republican-national-convention-proceedings_*` from 1968 only.
- The Republican roll calls of 1968 in the Names: each delegation's vote is not yet a row in the candidates' records (as `primary_rows` does for the primaries).
- From Schlesinger, *Thousand Days* (book-thousand-days, Oct. 24, 2026): the memoranda it quotes and FRUS does not print, to read at the Kennedy Library: Heller to Kennedy, May 1, 1963, on Lampman's poverty figures (1011; `cal.1963-05-01.poverty`); Fulbright's memorandum of Mar. 29–30, 1961 (251); Sharon's report to Stevenson on the breakfast of Nov. 14, 1960 (156–57); Kennedy's dictated letter to Sharon, Nov. 18, 1960 (157). The day Kennedy's letter to Stevenson was released, Dec. 1962 (838; `cal.1962-12-05.missile-crisis`). Schlesinger's *Journals, 1952–2000* (2007) prints the journal the book is written from: no card yet; read it for the days of the new entries. Not entered: the cabinet meeting of Oct. 29, 1963, Kennedy's doodles of "poverty" (1012); Figueres at dinner with Berle, Mann and Schlesinger, Apr. 17, 1961 (275); Schlesinger with Rusk, Apr. 8, 1961 (257); Kennedy to Schlesinger, Dec. 1, 1962, to warn Stevenson of the Bartlett–Alsop article (835).
- From Mann, *A Grand Delusion* (book-mann and book-mann-2, Oct. 29, 2026; `notes/book-checks/mann-grand-delusion.md`, Passed over and Leads): undated in the book, the day to find: Kennedy's spring 1963 meeting with the leaders and his words to Mansfield on withdrawal after the election (O'Donnell's account); Morse's "McNamara's war" (spring 1964), his speech at Utah State (1964) and "I blame nobody but Johnson" (*New York Times*, spring 1966); Kuchel for the resumption of the bombing, Jan.–Feb. 1966 (Dietz, 150–51; not in the Senate's Record of Jan. 31); Johnson to Moyers, "a hitchhiker caught in a hailstorm on a Texas highway" (1965; PBS, *Vietnam: A Television History*); Russell's recollection of Johnson in tears, March 1968; Humphrey's softened draft plank and Johnson's promise of news from Paris, late July 1968 (Solberg, 346–50). And Thomas Mann before Foreign Relations in "early May" 1965 (entered by the month, `cal.1965-05.latin-america-dominican-republic`): the Daily Digest shows no such session; the committee's *Executive Sessions*, 1965 (Historical Series, XVII).

- Senate Finance's hearings on the tax bill, Oct. 15, 1963: the date not verified. The hearings on H.R. 8363 (govinfo).
- The rail arbitration board's award, Nov. 26, 1963: not entered.
- Reynolds's session with the Rules Committee's staff, Nov. 22, 1963 (`cal.1963-11-22.baker`): not in the printed hearings, whose pt. 1 opens with his executive testimony of Jan. 9 and 17, 1964, "released to the public January 21, 1964" (*Financial or Business Interests of Officers or Employees of the Senate*, govinfo CHRG-88shrg27211p1, p. II; `cal.1964-01-21.baker` in the patch reopen-national, Oct. 23, 2026). The Rules Committee's hearings, 27 parts, and *Construction of the District of Columbia Stadium* (Oct.–Dec. 1964, 13 parts) are all on govinfo (CHRG-88shrg27211, -88shrg35326, -88shrg38408, -89shrg38408, -88shrg47380).
- Senate Finance's vote on the tax bill, Jan. 1964: not found; the entry gives only Long's report of Jan. 28 (`cal.1964-02-07.economy`).
- Baker takes the Fifth before the Rules Committee, 1964: the date not verified.
- Myer Feldman's research on Goldwater, 1964 (the "Five O'Clock Club"): no reliable source for the name.
- Goldwater's advisers' meeting before his announcement of Jan. 3, 1964: no date, place or names.
- Goldwater's *Why Not Victory?* (1962): no publication date.
- Goldwater as chairman of the Republican Senatorial Campaign Committee in the elections of 1962: not entered.
- A meeting of Kennedy and Goldwater, Apr. 1961: not verified.
- Goldwater on the Jenkins arrest: the date (`cal.1964-10-19.goldwater`).
- The FBI's name checks on Goldwater's Senate office for Moyers: whether before Oct. 1964 (`cal.1964-10-27.goldwater`). Church Committee, Book II.
- The White House Festival of the Arts, June 1965: not entered.
- *United States v. Brown* and *Estes v. Texas*, June 7, 1965: not entered.
- Senate Finance's report on Medicare, June 30, 1965: the report confirmed, its contents not.
- Special message on four-year terms for the House, Jan. 20, 1966: not written. APP.
- Message on rural America, Jan. 25, 1966: not written. APP.
- Message on international education, Feb. 2, 1966: not written. APP.
- Johnson's Freedom House speech, Feb. 23, 1966: not written. APP.
- The "Crisis and Commitment" statement of Wilkins, Randolph and others, Oct. 1966: no verified source.
- The General Electric strike and the Taft-Hartley injunction, Oct. 2–18, 1966: no verified source.
- Johnson's call to Mills, Nov. 12, 1966: its content behind PRDE's subscription. The Miller Center gives it free (`daybook/recordings/millercenter.yaml`: 9:21 a.m., tape WH6611.04, citations 11035–11037), but millercenter.org fails TLS verification from here (a self-signed certificate in the chain; Oct. 23, 2026, 00:2x and 00:56 UTC), so the recording is not heard. No entry written. Listen in a browser; Johnson's Daily Diary for the day is not in the National Archives Catalog's selection (see the Diary lead below).
- Moyers's resignation, Dec. 1966: the date not verified.
- A change in the Federal Reserve's policy, late Dec. 1966: not verified. FOMC minutes; *Federal Reserve Bulletin*.
- The Southern Governors' Conference on civil rights; the Democratic governors' other meetings with Johnson; the National League of Cities' policy acts: no entries.
- The Council of State Governments' General Assembly of the States, Dec. 1962: the place and the days (`cal.1962-12.states-and-cities-us`).
- Republican governors at Denver, Dec. 4–5, 1964 (`cal.1964-12-04.elections-1964-us`), and at Colorado Springs, Dec. 9–10, 1966 (`cal.1966-12-09.elections-1968-us`): the days, from a newspaper index and the press.
- Governors' Conference at Los Angeles, July 7, 1966: the one "no," Hatfield's; the proceedings give no roll (`cal.1966-07-07.vietnam-us`).
- Revenue sharing set aside, Dec. 1964: rests on the *Ripon Forum* (`cal.1965-08-02.state-and-city-finance-us`).
- Applications for an Article V convention: the counts are the Article V Library's; each Record cite to be read (`cal.1963-12.states-and-cities-us`, `cal.1966-12.court-us`).
- The legislatures' seats after each election, 1960–66: from Klarner's data, not the *Book of the States* (the `legislatures-us` entries); Minnesota coded by caucus, Nebraska left out.
- The States' Medicaid laws, 1966–67: no dates verified. The *Social Security Bulletin* of those years: ssa.gov refuses this environment (403, "Access Denied", Oct. 23, 2026, twice); archive.org's run (`sim_social-security-bulletin_YYYY-MM_*`, open) stops at Dec. 1961; not on govinfo; FRASER's title not found.
- The House Judiciary subcommittee's and the Senate Judiciary Committee's hearings on the civil rights bill, 1963: titles and links not confirmed. govinfo's search answers again by its web backend (`www.govinfo.gov/wssearch/search`, POST; the API's DEMO_KEY is spent, Oct. 23, 2026) and finds no 1963 Judiciary hearing on the bill (Senate Commerce's on S. 1732 only). archive.org `1963-civil-rights-hearings` is House Judiciary's *Civil Rights*, pt. 4 (Oct. 15–16, 1963), open, not read; parts 1–3 not found. Senate Judiciary's (*Civil Rights: The President's Program, 1963*) is read at printed pp. 1–60 and 93–154 (run s1731-1, Dec. 23, 2026).
- Senate Judiciary, *Civil Rights: The President's Program, 1963*, printed pp. 61–92: missing from the Drive copy (PDF pp. 70–101 repeat pp. 29–60; HathiTrust refused this machine, archive.org had none). The rest of July 17 (`cal.1963-07-17.civil-rights-bill-3`: Ervin on discretion, Eastland, Keating, Dodd) and the statements of Hart, Keating, Hruska and Dodd. From the run s1731-1, Dec. 23, 2026.
- Same hearings, undated: Ervin's speech "Alexander Hamilton's Phantom" to the Harvard Law School Association of New York City (111–12), no day; the Cooper–Dodd bill resting on the Fourteenth Amendment (41), no day of introduction. From the run s1731-1.
- Same hearings, printed pp. 155-266 (run s1731-2, Dec. 23, 2026). Dean Griswold's testimony before Senate Commerce on S. 1732 (176-77, "last week"): day not given. The Washington Star editorial Kennedy calls "about 3 weeks ago" (255-56): Ervin takes it for June 25. The newspapers' own printings of the four reprinted pieces (Evening Bulletin, July 24; Wall Street Journal, June 20; Evening Star, June 25; Greensboro Daily News, June 21, 1963) not held. The directive of New York's Commissioner Allen on racial imbalance: its day and text (cal.1963-06-25.desegregation-schools). The full names of Judge Layton (D. Del.) and Chief Judge Wright; whether Swift's Judge Elliott is J. Robert Elliott. Whether Ervin's barber-shop amendment and Keating's title VI amendment were offered. The Civil Rights Commission's report of 94.1 percent registered in Ervin's county: its day.
- The Forrest County suit (cal.1961-07-06.voting-rights): the complaint and docket; the days of the denial of the preliminary injunction and of the 95 of 106 rejections (Marshall: "thereafter", 160-61). The Congressional Record and Daily Digest for July 25-Aug. 1, 1963, not read. From the run s1731-2.
- Ackerman and Nou's article on the poll tax (2009): not found on Crossref.
- Chapter numbers in Branch, Garrow and Eskew for the civil rights entries of 1963: tables of contents not reached.
- Fiscal 1964 estimates of the Jan. 1963 *Economic Report* (Tables C-56, C-58): not in `indicators/administrative-budget.yaml` or `cash-budget.yaml`, so FY1964 shows one estimate.

### Constitutional amendments and the electoral college (the sweep of Oct. 18, 2026)

- Bayh's and Celler's direct-election resolutions of January 1969: introduced in the 91st Congress's first days; dates and numbers not read (the Senate section of the 1969 History of Bills).
- The fear in 1968 of a deadlock thrown into the House by Wallace's electors; statements and proposals on it (candidates', members' pledges). No source read.
- The day Bayh turned from the administration's plan to direct election (late 1966?). Unsourced.
- House Judiciary's hearings on presidential disability, February 1965: the days. The Record shows only the month.
- The first day of Bayh's 1965 apportionment hearings (the Record gives only Apr. 27–29); Senate Judiciary's handling of S.J. Res. 2 before Aug. 4, 1965.
- The House's 1962 poll tax hearings: Robert Kennedy appeared Mar. 15, 1962; what he said.
- The American Bar Association's conference on presidential disability (1964): the days.
- Mississippi's unpledged-elector law of 1963: its text, its date of enactment.
- The House's vote on the poll tax amendment, Aug. 27, 1962: 294–86 as written, 295 yeas on Voteview (`cal.1962-08-27.voting-rights`). The bound Record.
- A Gallup question on a school prayer amendment, 1962–68: not found.
- Printed hearings without a copy found online (govinfo's CHRG and archive.org searched by title, Oct. 23, 2026; HathiTrust bot-checked): *Four-Year Term for Representatives* (Senate, 1966; Y 4.J 89/2:R 29/4); the Senate's prayer hearings of 1962 and 1966; the House's of 1964 (Becker); Bayh's disability hearings of 1964; Kefauver's of 1961; Ervin's convention bill, 1967. On govinfo now: *Congressional Tenure of Office* (CHRG-89hhrg60990; Katzenbach, p. 179, linked in the patch reopen-national), *Presidential Inability* (Senate, June 11 and 18, 1963, CHRG-88shrg20328O), *Presidential Inability and Vacancies in the Office of Vice President* (Senate, Jan. 29, 1965, CHRG-89shrg42688: `cal.1965-01-29.succession` in the patch), and the staff study *Proposed Amendments to the Constitution Relating to School Prayers* (House Judiciary, 1964, CPRT-88HPRT30528O).

### Left out of 1968 as minor, or not placed (the drafting agents, Oct. 17–18, 2026)

- Jan.–Feb.: Wilson in Washington, Feb. 7–9; Jean Rey's visit; the Tlatelolco statement; Apollo 5; the *Enterprise* protests at Sasebo; *Epton v. New York*. Primary records not found for Robert Kennedy's Chicago speech (the JFK Library refuses this environment, 403, Oct. 23, 2026; no other open copy found), Orangeburg, Wallace's and Nixon's announcements, Romney's withdrawal, the Memphis strike, Cronkite's broadcast.
- May–June: Columbia's second occupation; the state visits (Thanom, Bourguiba, Gorton, Trejos, the Shah); Hayden's retirement; the Uniform Monday Holiday Act; Wheeler's reappointment.
- July–Aug.: the postal commission's report (July 16); the elective governors of the Virgin Islands and Guam; the cotton pocket veto; the Architectural Barriers Act; the Census report on Negroes (July 31). The Fortas hearings' printed volume (not on govinfo or archive.org by title, Oct. 23, 2026).
- Nov.–Jan. 1969: Nixon's White House staff appointments; Moynihan; Yost; Hickel's hearings; the Douglas Commission's report; Palach.
- Gallup's releases of Jan. 1–20, 1969: the 1969 pages of *The Gallup Poll* not yet read.

### The books read again (stage 5, Oct. 29, 2026; the leads at the end of each book's notes/book-checks/ file)

- Dittmer and Miller: de Gaulle's statement of Aug. 29, 1963; the *Washington Daily News* on Richardson, Oct. 2, 1963; FRUS 1961-63, III, docs. 274-75; the Nolting-Diệm talks of Nov.-Dec. 1961; the Mississippi regulars' endorsement of Goldwater; Kennedy's news conference of Mar. 21, 1963 on the Civil Rights Commission's hearings (an `also` and a sentence on `cal.1963-03-21.cuba`); the Daily Diary's backup for Aug. 15-26, 1964; the FBI's file on the Freedom Democrats.

- Nixon, *RN* (1978), 1961-68: not read (Oct. 29, 2026). The owner's copy (Drive 1cSYO3uxBPW3hJnQlueDMCJn6m_LXjVij, 59 MB) is in a folder not shared by link, over the Drive tool's 10 MB limit and without a text layer it will return; archive.org's four copies of the 1978 edition lend only. Waits on the owner's copy in the shared books folder. Its 1961-68 chapters: Republican Party, the elections threads, Vietnam, transition-and-staff.
- Caro and Dallek: news conferences in the Public Papers not yet in the calendar; the notes of the NSC of Feb. 8, 1967 and the Cabinet meetings of July 19, 1967 and Aug. 22, 1968, not read; Evelyn Lincoln's diary; the hours of the calls Caro quotes, McCormack on Nov. 29, 1963 and Bundy on Mar. 2, 1964; William Bundy's manuscript history; the 24 recordings the two books cite, found in the catalogues and not heard (the Miller Center's pages fail TLS here).
- *A Thousand Days* and *The Vantage Point*: Laos's public record, Mar.-Apr. 1961; the messages of 1961; Hawkins's cable (FRUS 1961-63, X, doc. 98); the breakfast meeting of Nov. 21, 1967; the Dominican Republic, the India food, the Kennedy Round and the arms talks as Johnson tells them; four discrepancies kept as Checks (the Mundt vote, 57-36 by Johnson; the reserve call-up of the Mar. 4, 1968 draft, about 245,000 by Johnson against FRUS's 262,000; the Rules Committee of Mar. 19, 1968, "lost by one vote" by Johnson against the Digest's deferral; Mills's statement, Nov. 11, 1964 by Johnson against the calendar's Dec. 2).
- Frankum, *Victory in Vietnam*, Johns: Hanoi's Politburo decisions not entered, and Hồ's appeals of 1965, 1966 and 1968; Nam Bắc, 1966-68; Market Time; the target list of June 1964; the herbicide decision of 1961; the Laos side of Eisenhower and Kennedy's Camp David talk of Apr. 22, 1961; O'Donnell's account of Kennedy to Mansfield, Dec. 1962, and its day; the Record's page for Cooper's Senate speech of Jan. 26, 1966; the Miller Center recordings Johns cites (Johnson with Eisenhower, Feb. 15, 1965 and Oct. 3, 1966; with Russell, May 27, 1964), not heard.
- Hess and Broder, *The Republican Establishment* (1967): read whole, pp. 1-420, Oct. 29, 2026 (two runs). Undated or unsettled in pp. 71-420 (notes/book-checks/hess-republican-establishment.md, "The rest"): the Wednesday Group's founding (mid-1963, 72); Scott's "in" and "out" groups to the California Republican League (1965, 73); the House Republicans' "State of the Union" and tax sharing (Jan. 1967, 85); Nixon's letter to Goldwater on "extremism in defense of liberty" (Aug. 1964, 171); Nixon to the ASNE (1964, 151); Reagan on *Meet the Press* on the Rumford Act (267: the programs of Jan. 9 and Sept. 11, 1966 both list him); Reagan's 1967 budget, tuition and tax acts (283-87: the session laws); Florida's court-ordered special election of the legislature (Apr. 1967, 352: the day and the canvass); Wallace to Ted Knap, $1 million raised (Apr. 1967, 357: the column); Hatfield's "Prelude to Manila" on statewide television (autumn 1966, 388) and his Harvard Young Republicans speech (389). Undated in pp. 1-70 (the rows of notes/book-checks/hess-republican-establishment.md, "to leads"): Burch named chairman and the executive committee remade (July 1964); Rhodes's release of Ohio's delegation to Goldwater (July 1964); Hugh Scott's call for Burch's removal (Nov. 1964); Goldwater and Bliss at Goldwater's Washington apartment (Dec. 1964-Jan. 1965); Rhodes to the House Policy Committee, Goodell's Planning and Research Committee, Ford's failed move against Arends (Jan. 1965); Bliss's denunciation of the Free Society Association (June 1965); the Boosters Club (1965); the Coordinating Committee's papers on civil rights, extremism and inflation, and Bliss's statement on Welch (1965-66); Bliss's Opinion Research study (1966); Miller's endorsement of Rockefeller and Jackie Robinson (1966); Brooke on "the extremists of black power and white power" and Agnew's turn against Mahoney (Oct. 1966); Nixon's answer to Johnson of Nov. 1966; the national committee at New Orleans (Jan. 1967); Ford's "no such deals" speech (Jan. 1967); Morton's moderates against Dirksen (1967); the Democratic National Committee's release on the rent supplements vote (May 1967); Ashbrook's speech and the ACU's report on the Ripon Society (the Record, 1966-67); Specter's election as Philadelphia's district attorney (Nov. 1965); Campaign Consultants Incorporated (Jan. 1966; the owner to rule).

### Primary records (stage 4, Oct. 29, 2026; notes/primary-records/<years>.md, each entry's record or why none)

- 1960-62: the July 1960 recess resolution's record; the Rules Committee's vote count on school aid; the Mansfield committee print; the Fulbright memorandum and the Kennedy Library's files (jfklibrary.org refuses this environment, 403); the TFX hearings, pt. 2; Utah's 1960 primary (only the congressional page online); the 1961-62 *Michigan Manual* (no open copy); Wyoming's vote-totals PDF answers 404 (recheck `sources/states.yaml`); the East Berlin order of Sept. 8, 1960; the Security Council's record of the Kuwait veto (its viewer a script); Rusk's talk at the CENTO meeting; Faisal's ten-point program; Georgia's, New York's, Tennessee's and Michigan's session laws and journals (no open copy); the Albany orders and Black's order in *Meredith v. Fair* (unreported).

- 1963-64: Illinois's *Official Vote* 1964, the at-large House table only in rotated page images (totals unread); the Wisconsin Blue Books (the UW site refuses this environment); California's 1963 Journals and *Statutory Record* (scans without text: the Rumford Act's passage and Unruh's lock-in); the *Minnesota Legislative Manual* for Rolvaag's oath; Robert Kennedy's letter to the Senate Commerce Committee on Barnett's charges (the hearings on S. 1732, not on govinfo); the 1963 Article V applications, each by page in 109 Cong. Rec.; Lee White's memo of July 6, 1964 (named in the Daily Diary); the Miller Center recordings of Dec. 7 and 27, 1963 and Aug. 25, 1964, not heard (its pages fail TLS here); no FRUS record found for the Tanganyika-Zanzibar union (Apr. 26, 1964) or the end of martial law in Seoul (July 28, 1964).
- 1965-66: the Foreign Relations Committee's *Executive Sessions* (Historical Series), vols. XVII (1965) and XVIII (1966), not on govinfo; S. Rep. 89-1359 and the Delano and Ribicoff hearings (govinfo's search hit its demo key's rate limit); the Miller Center's tape pages fail TLS through the proxy (two recordings, Dec. 3, 1965 and Mar. 14, 1966, linked behind "To check:", not heard); the Daily Diary for Aug. 9-11, 1965 and June 1, 1966 (not online); Oregon's records system (ORMS) serves files only by byte ranges (the other years readable so); California's Statutes are scans without text; Minnesota's veto list (lrl.mn.gov) did not answer: Rolvaag's veto of May 24, 1965; web.archive.org refuses this environment: Vermont's 1966 primary; the Security Council's records of Dec. 5 and 8, 1966 (Rhodesia); New York's Laws and Manuals, Virginia's Acts, Florida's Laws, Oklahoma's House Journal, and the N.M., Pa., Mich., Tenn., Wyo., Wis. and Vt. election publications (no open copy found). The audit does not count a record on archive.org or a State or university host as a primary record (about ten entries a span).

- 1967: the Apollo 204 hearings, House Apr. 10 (D144) and Senate Apr. 11 (D145), not in the calendar; the day of Mills's statement (Oct. 7-8?); S. Res. 180 adopted 82-0, Nov. 30 (FRUS 1964-68, V, doc. 421), not in the calendar; the Record still to be searched for Robert Kennedy's speech of Feb. 8, Ryan's letter of Oct. 12, *Meet the Press* of Nov. 19, McCarthy's statement of Nov. 30, Tower of May 2; Johnson and Fulbright by telephone, June 19, 10:57 p.m., recorded (FRUS V, doc. 207), not in the calendar; Thompson at the luncheon of June 14, against the calendar's June 13 (doc. 193 n.3); the Pell-Bộ follow-ups of May 27, June 29, July 31 and Aug. 30 (doc. 214); the Hanoi bombing restriction extended through Sept. 7 (doc. 308); *Current Documents, 1967* (pp. 843-44, 892-93, 925-26, 1038-39), no open copy; the 1967 session laws of Ark., Colo., Tenn., Or. and Nev. (HathiTrust, bot-checked); the Daily Diary open for 11 days of 1967 only.

- 1968-69: the Joint Economic Committee's 1969 hearings, to date Barr's testimony (the Digest of Jan. 17, 1969 lists none); an open government copy of the Walker and Miami reports (archive.org lends them only); the Daily Diary's images for Apr. 4-7, 1968, to be read; the Apollo 8 air-to-ground transcript; the Bureau of Mines' report on the Farmington mine explosion; Kentucky's *Acts*, 1968, for the approval of H.B. 399; the 1968 legislatures countable race by race from California's *Statement of Vote*, Alaska's Official Returns and Iowa's *Official Register*; the Peers Report's figures for Mỹ Lai against the entry's (a Check there); the King Papers' texts of his speeches (not open here).

### The official histories, reread (stage 3, Oct. 28-29, 2026; notes/book-checks/, one file a volume)

Dated events the volumes give that the calendar lacks, each with the volume's page in its book-check file ("Passed over", "to leads"):

- Watson, *Into the Missile Age*: Polaris to Congress (Aug. 8, 1960), the 19-ship program (Oct. 5), the limited-war study (Aug. 3, Oct. 4), the Unified Command Plan (Dec. 30); Fylingdales (Feb. 17), the Berlin flights plan (Feb.-Mar.), the U-2 overflight of Apr. 9, the Augusta NSC on NATO's missiles (Nov. 17; FRUS 1958-60, VII, pt. 1, doc. 273), Norstad's atomic pool (Nov. 21), the Disarmament Administration (Sept. 9).
- Kaplan, Landa and Drea, *The McNamara Ascendancy*: the base-closure entries (1961-64) rest on Kaplan alone: the Department's releases not found.
- Drea, *McNamara, Clifford*: Vance and Sikes on the supplemental (Jan. 10, 1966); the FY1968 budget to Johnson (Dec. 5, 1966); the news conference's Vietnam remarks (July 31, 1968); McNamara urges a pause (Dec. 2, 1965); the DIA-CIA bombing assessment (Nov. 18, 1965); the Case I deployments (Feb. 9, 1966); the Honolulu air-war conference (July 8, 1966); the Chiefs' 1967 proposals and their answer to Program 4 (Nov. 4, Dec. 2, 1966); McNaughton (May 6, 1967); Program 5 ordered (July 14); the bombing restrictions (May 29, Sept. 20-26); the Tuesday lunch of Feb. 13, 1968 (FRUS 1964-68, VI, 206-10); Johnson with Wheeler (July 30, Aug. 2, 1968); the NPT draft (Oct. 16, 1966); the launcher freeze (Oct. 4, Nov. 2, 1967); the ABM speech and Thompson with Gromyko (Aug. 2, 19, 28, Sept. 12, 1967); Kosygin's reply (May 12, 1968); the seabed proposal (June 3, 1968; FRUS 1964-68, XI, doc. 242); NATO (Aug. 26, 1966: Drea prints 1965, Check the year; Sept. 23; July 8 and Aug. 23, 1966; Apr. 13, 1967); Israel's Phantoms (Nov. 7, Dec. 11, 20, 21, 1968); Palomares (Jan. 21, Apr. 7, 1966).
- The Air Force and Navy volumes: Johnson with McNamara and the Chiefs (Mar. 15, 1965; Marolda 531-32) and the enclave meeting (Mar. 29); Rolling Thunder 6 and Blue Tree approved (Mar. 9, 1965; Van Staaveren 85); the address of May 13, 1965; the POL strikes put off for Ronning (June 10-15, 1966); the first open USAF jet missions in the South (Feb. 19-24, 1965) and the JCS order of Mar. 9 (Futrell 267); a Hanoi-area SAM site struck Aug. 9, 1965, the line moved to 20°30′N Aug. 11 (Van Staaveren 167); OPLAN 34A approved by McNamara in Saigon (Dec. 20, 1963); the second 34A raid (Aug. 3-4, 1964); MAAG Laos out (Oct. 6, 1962); Souvanna voted prime minister (Aug. 16, 1960); the Laos coalition (June 11-24, 1962); JCSM-330-63 (Apr. 25, 1963); the first Barrel Roll mission (Dec. 14, 1964); the first B-52 strike in Laos (*Interdiction* gives Dec. 10, 1965, p. 101, and Dec. 12, p. 133); the second Mụ Giạ B-52 strike (Apr. 21, 1966); Klusmann's escape (Aug. 21, 1964); MACTHAI apart from MACV (May 27, 1965).
- The JCS volumes (Poole 8-9; *The JCS and the War in Vietnam*, pts. 1-3): Johnson's letter of instructions to McNamara (Mar. 5, 1964); Wheeler Chairman (July 3, 1964); SIOP-63 approved (June 18-19, 1962); Taylor named Chairman (July 20, 1962); Program Six approved (Mar. 13, 1968); Clifford sworn in (Mar. 1, 1968); the Montagnard revolt (Sept. 19-20, 1964); Khánh's warning before his coup (Jan. 28, 1964); the White House meeting of Dec. 6, 1963; the meeting of Mar. 15, 1965 on "losing"; the NLF's holiday truces (Nov. 25, 1966); the *Enterprise* speech (Nov. 11,
  1967) and the five points (Dec. 19, 1967); the Khe Sanh withdrawal completed (July 7, 1968); the *Pueblo*'s mission authorized (Jan. 2, 1968); the Yemeni revolution (Sept. 26-27, 1962). FRUS cited by page only, not yet matched to documents: 1964-68, VI, 457-474, 523-534, 875-885. No open copy found of the Stennis hearings, *Air War against North Vietnam* (1967), or of Cronkite's broadcast of Feb. 27, 1968; jcs.mil's PDFs refuse this environment (403).
- Access: history.defense.gov's and media.defense.gov's PDFs refuse this environment (403); the DTIC scans on archive.org served (Drea, DTIC_ADA552481; archive.org labels the leaf of p. 441 "457"; its pages for Anthony run one high from p. 115 to p. 333). The OSD strategic-arms chronology not reached.

### One event, one entry (the folds agent, Oct. 28, 2026; notes/folds-2026-10-28.md)

- `cal.1964-12-24.vietnam` cites FRUS 1964–68, I, doc. 465 for the Brink bombing and the reprisal refused; the document is the cable on Taylor and Hương's threatened expulsion. Find the document that bears the refusal.
- `cal.1965-08-11.court`: the Judiciary Committee's hearing on Fortas, Aug. 5, 1965, as the entry of July 28 had it; no source read for the day.
- `cal.1963-12-03` (the foreign-aid thread's entry): it names no foreign aid; the thread kept only as `also:`. Review.

### The districts' partisan voting index (the PVI agent, Oct. 28, 2026; notes/extensions/memos/pvi-districts.md)

- 1964 by district (for 1966-72): the Census's supplements to the 88th Data Book, *Redistricted States*, Nos. 8-32, full view on HathiTrust (`mdp.39015084491953`; Nos. 1-7, `mdp.39015084491797`, print 1952-60 only), bot-checked here: whether they print 1964 is not known. Else CQ Weekly Report's district returns after the 1964 election; the compilations since (Park-Egan's atlas, Jacobson's file) only as checks against the Census volumes.
- 1968 on the 92d's lines (for 1970): *Congressional District Data, Districts of the 92d Congress* (CDD-92, 1971-72), HathiTrust `uc1.c025786080`, pts. 1-46, bot-checked; whether it prints the vote is not known.
- 1972 by district (for 1974): the Census's *Congressional District Data, 94th Congress* (1974; LCCN 74603410), the NRCC's *Vote Comparison*, CQ, Barone's *Almanac of American Politics* 1974: none searched open.
- The split-county districts left "n.a." in 1962 and 1964: no source found that recomputes CQ's 1956 and 1960 figures on the new lines.

### The 1960 Census and the reapportionment (Oct. 21, 2026)

- `cal.1960-08.legislatures`: the day the Census Bureau released PC(P1)-1 (its press release; the *Times*, Aug. 1960).
- `cal.1961-01-10.legislatures`: the House Document number of the President's statement and the day it was laid before the House; the date of the Clerk's certificates to the governors under 2 U.S.C. § 2a(b); the apportionment population (excluding the District), not entered.
- `cal.1960-03-15.legislatures`: Proclamation 3337's Federal Register and Statutes at Large cites.
- `cal.1960-04-01.legislatures`: "one household in four asked the longer questions": verify against the Bureau's *1960 Censuses of Population and Housing: Procedural History* (1966); the enumerators and the mail-out not entered.
- `cal.1966-12-12.georgia` (*Fortson v. Morris*, the Assembly choosing the governor) left out of Districting and apportionment: a judgment to review.

### The span splits (the spans agents, Oct. 20–21, 2026)

Dates marked "Check" in the new parts, from recall or the old entry, and parts written with "Check: the record" where no document was found. Each under the entry it concerns; `./bib find -t check -l cal` lists the rest.

- 1960: the cabinet's announcements (`cal.1960-12-01.transition-and-staff` and its parts): Hodges Dec. 3, Udall Dec. 7, Freeman and Goldberg Dec. 15, Day Dec. 17; Stevenson Dec. 8 or 12. Herter and Harman, Dec. 9. The 1960 gold price (Oct. 20): the record.
- 1961: the Rusk–McNamara memorandum of Nov. 11 (`cal.1961-11-11.vietnam`): cited FRUS 1961–63, I, docs. 234, 236; not in the daybook; the Pentagon Papers. Bridges's death (Nov. 26): the record.
- 1962: Jimmy Carter's Georgia Senate primary, Oct. 16, and the Georgetown fraud: not in the calendar; Carter, *Turning Point* (already on `cal.1962-09-27.georgia`). The Record page for Celebrezze's confirmation (July 31). The Maryland Court of Appeals decision of July 23 and the Tennessee acts of 1962: their reports. Elliott's and Tuttle's Albany orders; Barnett's interposition proclamation: the records.
- 1963–65: test-ban hearing days, Aug. 15 and 20, 1963; Freedom Summer's second week of training; the Notasulga order; the National Leadership Council's dates, June 1965. Spans kept for lack of dated stations: New York's special session, Dec. 15–30, 1964; Maryland's, Oct. 11–21, 1965; Nevada's, Oct. 25–Nov. 13, 1965.
- 1966: Quill's "drop dead" day (the transit strike); Bond's special election; Voteview RS0890265 (Jan. 26): its description; the Business Council, Mar. 30 (no APP); the Schenley agreement; Connally at New Braunfels; "fox in a chicken coop": its source; the Record's pages for the split roll calls.
- 1967: the House's date for the OEO amendments (Nov. 15?); Ways and Means on the surcharge (Oct. 3?); the discount rate, Nov. 19; the Johnson–Ramsey Clark tape, Jan. 20 or 21; the Stennis report's title; Hoover's (July 25) and Dirksen's (July 26) tapes: their subjects.
- 1968: the New York sanitation strike and the day of Rockefeller's proposal; Murton's digging and his firing; the East Los Angeles thirteen, indicted May 31 or arrested Mar. 31; the days of the bills of Texas's special session and of Florida's joint resolutions; Christian's "no breakthrough"; Rusk's testimony, Mar. 11–12: the hours and the words.
- Single-day entries that still take in another day (a second pass): Jan. 26, 1960, Vietnam (Feb. 12); Feb. 4, 1960, school aid (Feb. 3); May 13, 1960, the veto (the passage votes).

### Federal finance (the fiscal agent, Oct. 21, 2026)

- Appropriations (the bills agent, Oct. 22, 2026): each session's table is now in, read from the tables printed in the bound Record (`congress/appropriations.yaml`). Still to do: the Senate's *Appropriations, Budget Estimates, Etc.* for the 1960s, not found open (govinfo's Serial Set holds the editions of the 70th–82d Congresses and from the 91st's second session, SERIALSET-12888_02, none of 1959–69; archive.org only the 1980s'; HathiTrust bot-checked, Oct. 23, 2026), would give the House and Senate columns and the supplementals of every session alike; 88th, 2d sess. (1964): the Record's summary prints no estimates (the full table, 110 Cong. Rec. 24054–24055, does, bill by bill, its OCR poor); 89th, 1st (1965): the table of Oct. 22, 1965, prints no bill numbers and no subtotal by fiscal year; 90th, 1st (1967): the table is as of Dec. 11, 1967, before foreign assistance and the supplemental were enacted (a later table: the 1968 Index, "Appropriations, 90th Congress, 1st session" not found; look in the Record of Jan. 1968).
- Fiscal 1968's first-reported actual on the administrative basis, by source and by function: not in the budget of January 1969 (unified only), nor in the Treasury's *Annual Report* for fiscal 1968 (archive.org, SecTreasAnnReport1968, read Oct. 22, 2026: outlays on the unified basis, by agency, p. 6), nor in the *Treasury Bulletin* (FRASER, read Oct. 23, 2026): its administrative budget tables, expenditures by function among them, run through the Jan. 1968 issue and stop (the cumulative contents, Feb. and Aug. 1968); from Feb. 1968 it reports the unified budget only. Left: the Treasury's *Combined Statement of Receipts, Expenditures and Balances* for fiscal 1968, or the Annual Report's statistical appendix (`budgets/budgets.yaml`, 1968 `actual: null`; its note still says the Bulletin is unread).
- Fiscal 1967's expenditures by function, interest (13,524) and general government (2,708): read from the OCR text of the Treasury's *Annual Report*, 1967, p. 484, not the page image (the lines add to the printed total).
- Debt limit: the Senate's tabling of Gore's depletion amendment to H.R. 12381, June 18, 1960 (Johnson's motion, 39–26, RS0860354), left out as minor; the Senate's passage of H.R. 7677, June 28 or 29, 1961, without a roll call (the 1961 History of Bills prints p. 11624, which falls on June 28, but the debate it cites runs to 11651, June 29); CRS's *The Debt Limit: History and Recent Increases* (Austin, RL31967): crsreports.congress.gov 403 (cloudflare); read on everycrsreport.com (versions 2003–Nov. 2, 2015), Oct. 23, 2026: no account of the acts of 1960–68 one by one ("Since then, Congress has enacted 78 separate measures"; it points to OMB's Table 7.3, the table's source already). Settled.
- Revenue effects not in Tempalski's OTA Working Paper 81: the Excise Tax Reduction Act of 1965 (cal.1965-06-21.economy), the investment credit's suspension (cal.1966-11-08.economy) and restoration (cal.1967-06-13.economy). The Treasury's estimates are in the next January's budgets (the receipts chapters) and the Treasury's Annual Reports.
- Bill histories still to do (`congress/bills.yaml`, the plan's item 3; the Revenue Act of 1962 and the Tax Adjustment Act done Oct. 22, 2026, with nine others): the Interest Equalization Tax Act (H.R. 8000, 1963–64), the Excise Tax Reduction Act of 1965 (H.R. 8371), the investment credit's suspension (H.R. 17607) and restoration (H.R. 6950), the Foreign Investors Tax Act (H.R. 13103, 1966), and the twelve debt-limit acts. The History of Bills parts are on govinfo (1960 pt15, 1961 pt17, 1962 pt18, 1963 pt20, 1964 pt19, 1965 pt22, 1966 pt22, 1967 pt28, 1968 pt25); the pages turn to days by each part's granule records (printPageRange in the package's mods.xml). Senate Finance's hearings on H.R. 8363 (Oct.–Dec. 1963) are not in the History and not yet in the calendar.
- Bills' courses (the bills agent, Oct. 22, 2026), what the History of Bills misprints or omits: H.R. 7152's introduction, printed p. 11227 (June 19, 1963), is on p. 11252 (June 20); H.R. 2362's Senate debate, printed from p. 7195 (a House page of Apr. 6, 1965), begins on the Senate's day of Apr. 7; H.R. 12752's conference report, printed "submitted in House and agreed to" pp. 5775, 5778 (Mar. 14, 1966), was agreed to Mar. 15, p. 5788. Voteview dates the Senate's passage of H.R. 10650 Sept. 5, 1962 (RS0870375); the Record prints the roll call in the proceedings of Sept. 6. Not yet in the tables: the committees' hearings (Ways and Means on H.R. 6675, Judiciary on S. 1564 and H.R. 7152, Senate Finance on H.R. 10650 and H.R. 11970), which the History does not give; the House's Rules Committee votes. The Senate's agreement to the conference reports on H.R. 11970 (Oct. 4, 1962) and H.R. 2580 (Sept. 30, 1965) has no roll call in Voteview; the tables show none.

### Money, the foreign accounts, the debt's terms (the indicators agent, Oct. 22-23, 2026)

The series `tools/indicators/make_finance.py` writes (its docstring; `tools/bib/finance.py`). FRASER was down Oct. 22, 01:40-13:15 UTC; on its return (Oct. 23) the first printings were read for the exchange rates (the *Federal Reserve Bulletin*), the mortgage rates (the *Bulletin*, from July 1964), the debt's interest rate (the *Treasury Bulletin*, 1960-68) and its average length for 1963-65 (the same). Still the next January's *Economic Report*, not the first printing, or not in at all (all on FRASER, open; not reached in the time):
- First printings, the month after: the money stock and free reserves (the *Bulletin*, "Money supply and related data"; "Reserves and borrowings of member banks": the text layers are too garbled for free reserves, read by eye), the debt's holders and its average length for 1961-62 and 1966-68 (the *Treasury Bulletin*, "Ownership of Federal securities"; Table 4 of "Public debt operations"), reserve assets (the *Treasury Bulletin*'s gold and reserve table), the trade balances by quarter (the *Survey of Current Business*'s balance-of-payments articles, Mar., June, Sept., Dec.). Reserve assets for 1961 and the IMF position for 1962-65 (the Reports print neither) and Q4 1968 (the *Survey*, Mar. 1969) wait on the same reading.
- FHA yields Jan. 1960-Mar. 1963: the *Bulletin*'s table begins in July 1964 at Apr. 1963; the Reports print the yield from Feb. 1968 only. The FHA's own releases or the *Survey*'s "Home mortgage rates" may have them.
- The *Bulletin* of June 1966: FRASER's copy lacks pp. 857-858 (security markets, mortgages); Apr.-May 1966 are taken from July. Its Dec. 1965 *Treasury Bulletin* maturity figure for Nov. 1965 is illegible.
- The London gold price (the fixing; the two-tier market from Mar. 17, 1968): not in the *Bulletin*'s tables read; the IMF's *International Financial Statistics* or the Bank of England's *Quarterly Bulletin* (not reached). `gold-london`.
- Liquid liabilities to foreign official institutions, monthly (*Treasury Bulletin*, "Capital movements"; the *Bulletin*, "Gold reserves and dollar holdings") and foreign holders of the debt (*Treasury Bulletin*, "Treasury survey of ownership"): no series yet (`liquid-liabilities` has its cell in finance.py).
- Unit labor costs and hourly compensation as first published (BLS's quarterly releases; *Monthly Labor Review*, "Current labor statistics"; the CEA's *Economic Indicators*, on FRASER): the rows carry today's figures only. BLS's own sites refuse this environment (403, AkamaiGHost, Oct. 23, 2026, twice).
- The current account (BEA's BOPBCA, quarterly from 1960, on FRED): no contemporary figure read; left out.

### Oil (the oil agent, Oct. 21, 2026)

- The Machiasport refinery fight, 1968 (Occidental's proposed foreign-trade-zone refinery at Machiasport, Me., and its import quota): not verified, no record read; the Federal Register's Foreign-Trade Zones Board notices of 1968 and the Cabinet Task Force on Oil Import Control, *The Oil Import Question* (Feb. 1970), would date it. govinfo's search answers by its web backend (Oct. 23, 2026): "Machiasport", 1968–70, 245 hits, the bound Record's days (House, Oct. 14, 1968; 1969 passim) and two Coastal Zone Information Center reports of 1970, not read; on the oil import question it holds House Interior's print, *Report on the Oil Import Question* (CPRT-91HPRT48467), not the Task Force's report.
- The Foreign Petroleum Supply Committee's plan of action, June 1967: awaiting Interior, the Office of Emergency Planning and the Attorney General on June 24 (FRUS 1964–68, XXXIV, doc. 249); the day it was approved, or whether, not found. Vietor, *Energy Policy in America since 1945*, likely gives it.
- Proclamation 3279 (Mar. 10, 1959) and its amendments of 1959 (3290, Apr. 30; 3328, Dec. 10) fall before the calendar; any amendment after Proclamation 3823 (Jan. 29, 1968) and before Jan. 20, 1969 not looked for (the Federal Register's list of CFR parts affected, title 3).
- The Bureau of Mines' own *Monthly Petroleum Statement* (Mineral Industry Surveys), earlier than the Survey of Current Business's figures now used as "first": no open copy found (archive.org and govinfo none, searched again Oct. 23, 2026; HathiTrust 403, cloudflare). The API's annual *Proved Reserves* reports (each spring) likewise; the Yearbook's reprint stands in.
- The Minerals Yearbook pages for reserves (oil-reserves rows): 1960, 1965–68 checked against the page images; 1961–64 placed by the page headers in archive.org's OCR (II, 365, 382, 398, 391) Check.
- The Kuwait and Saudi finds as they bore on policy, Algeria's and Nigeria's exports, Abu Dhabi's first oil, the Iranian consortium's quotas: not entered (the memo's item 3, `notes/extensions/memos/military-oil-vietnam.md`).

### Leaders and committees (the rosters of Oct. 21, 2026)

- Senate Armed Services, 88th Congress: the *Directory* of Mar. 1, 1963 prints Stennis 2nd and Harry F. Byrd 3rd; Nelson's file ranks Byrd 2nd. Nelson's order kept; settle from the Senate *Journal*, 1963.
- Senate Commerce: Nelson codes it Interstate and Foreign Commerce (354) for all of the 87th; the *Directory* of Jan. 10, 1962 prints "Commerce" often. The rename's date.
- Russell, President pro tempore to Jan. 21, 1971 (the day he died and the 92nd convened): left out of the 92nd (see congress/committees-hand.yaml).
- Subcommittees of the 89th-91st and 93rd Congresses: no open list found. The 92nd's are in (Oct. 23, 2026): the *Congressional Staff Directory*, 1971 (`1971congressiona008514mbp`, open), read by make_subcommittees.py's RULES unchanged: 267 subcommittees, 2,641 places. The *Directory* prints none to Mar. 1971; from Dec. 3, 1971 it prints each subcommittee's chairman and ranking minority member, in two columns the OCR runs together (not read). The *Staff Directory*'s 1965, 1967 and 1969 editions are not on archive.org (searched again Oct. 23, 2026, by title, by Brownson, by date). HathiTrust's copies are bot-checked here (403, cloudflare). Other sources: the committees' own printed calendars (each lists its subcommittees), and the Digest's reports of organizational meetings, which name some (House Post Office and Civil Service, Feb. 25, 1965; House Banking and Currency, Mar. 16, 1965; Senate Government Operations, Jan. 24, 1967).
- The subcommittees of the 87th, 88th and 92nd (congress/subcommittees.yaml): 117 of 459 carry a Check (the 92nd's, 74 of 267) (a printed count the names read do not make, a chairman's line not matched, a surname unread, a name not put right): read those leaves by eye (each row links its leaf). The ex officio members the Staff Directory marks by a footnote are not marked.
- Select committees the first- and second-session *Directories* do not print: the Senate's Select Committee on National Water Resources (1959-61, the 86th: hearings in 1960), the House's Select Committee on Export Control (hearings in 1962), the House select committee on the Powell case (H. Res. 1, 1967), the Joint Committee on Inaugural Arrangements. Their hearings' rows are not linked.
- Not yet built: ratios changed during a Congress.

### Ebooks and feeds

- The Public Papers from GPO's volumes (`sources/ppp-text/`, Oct. 22, 2026): items the OCR lost, their text run into the item before: 1968–69, items 110, 111 and 113 (the headings on pages the scan reads as photographs, PDF pp. 397–413 of PPP-1968-book1); and Kennedy 1963's item 480 (Johnson's, Dec. 6, 1963, after item 479). Read them off the pages and split them by hand (a `HAND` table in `tools/ppp/make_ppp_text.py`).
- The Public Papers: the APP documents no item matches (`unmatched_app` in `sources/ppp-matches.json`, 79) and the items no APP document matches (`unmatched_ppp`, 89): most are a day apart or retitled; check a sample and widen the rule, or match by hand. The headings whose day the OCR lost (152 items, `filed` dates) want their dates read off the page.
- The Public Papers of 1953–59 and 1969–74 (Eisenhower's first seven volumes, Nixon's and Ford's) are on govinfo the same way: the Names' presidential documents and the Executive roster's sources of those years still link APP.
- The Public Papers' text: misreadings no rule meets stand (names above all: "Ribicofi", "Pvanch"); the volumes' indexes and the Appendix A lists of White House releases are not read. A spell pass against a name list (the series' persons) would mend many names.
- The Miller Center's audio links in the feeds come from the earlier JSON:API pull, unchecked: millercenter.org fails TLS verification through this environment's proxy (a self-signed certificate in the chain; Oct. 23, 2026, twice; not bypassed) and its audio host refused (403). Open a few in a browser.
- Recordings made at the LBJ Ranch are dated in Eastern time, not Central; FRUS images are not in the books.

### Committee hearings (the Daily Digest)

- Hearings a calendar entry should cite by the Digest's line and the printed hearing: Senate Foreign Relations on Vietnam, Feb. 1966; Ways and Means on the tax bill, 1963–64.
- The four gaps (1966 June 9-15, Sept. 1-7; 1967 Jan. 18-24; 1968 Apr. 11-17), checked against the Digest's pages: June 1966, a day heading the OCR ran together ("Tuesday.June14, 1966", D295); Sept. 1966, the Labor Day recess (no meetings Sept. 2; the House's of Sept. 6 had been filed under the 7th); Jan. 1967, Monday, Jan. 23's heading lost by the OCR (D14) and the Senate's and House's "Committee Meetings" headings misread; Apr. 1968, the Easter recess (H. Con. Res. 761), with Apr. 23's meetings lost under a misread heading. Fixed by rule (make_committees.py STYLE 1-3) and every year rerun: 29,105 meetings where there were 26,103 (546 now filed under the day held, 341 subcommittee names put whole; 45 leads too garbled to name a committee, "committee (name unread)"). The gaps left: recesses (1967 Feb. 9-15, Lincoln's Birthday; the summer and fall adjournments). Check a sample of 1960-65 by eye: the new rules add rows there too.
- A meeting reported inside another day's paragraph ("... On Friday, July 26, committee heard testimony from Ivan Allen, Jr.": Senate Commerce, D358, 1963, filed July 29) stays with the paragraph's day; only a paragraph that opens "On Friday, ..." is filed under the day held.
- A Senate meeting filed as the House's where a chamber's heading the layout misplaces remains possible (1968-01-23, Senate Judiciary's Antitrust and Monopoly Subcommittee, before the column rule); check the chamber of a meeting whose subcommittee only the other chamber has.
- The calendar's entries on hearings and testimony were checked against the Digest's days (the committee named, the week around): none found that the Digest dates otherwise (Allen before Senate Commerce, July 26, 1963, is right).
- Not yet done: the *Monthly Catalog*'s titles of the printed hearings.

### State conventions and caucuses (the state conventions agent, Oct. 22, 2026)

- Entered: the subthreads "1964 Elections: State conventions" (ten Republican conventions, Feb. 29 to June 19) and "1968 Elections: State conventions" (twelve Democratic, May 16 to July 13), from Wikipedia's tables ("1964 Republican Party presidential primaries," "1968 Democratic Party presidential primaries"), each row from a paper of the day. The papers (newspapers.com) and the *Times* (TimesMachine: 403, envoy, Oct. 23, 2026, a subscriber's login) not read: each entry's Check. The table is loose in places (headline dates of 1972 for 1968; Minnesota 13½ chosen, Humphrey 14; Missouri's Times cite dated May 17).
- 1960: no State convention entered. Kennedy's and Johnson's delegations (Texas, Michigan, Pennsylvania, Illinois, New York, Missouri, Iowa, Kansas, Colorado …): no open source found; Wikipedia has no table for 1960. CQ Weekly Report 18 (1960), index (archive.org `sim_cq-weekly_january-december-1960_18_index`, open; the issues not found open): "Convention delegates, how chosen"; Texas delegation 1141; New York delegation 635, 929, 1099; Missouri 568, 792; Alabama 684, 789; Maryland 790; California 1088; "Southerners send delegations". White, *Making of the President 1960*.
- 1964, not entered: the district conventions (North Carolina, Kansas, Louisiana, Minnesota, Missouri, Tennessee, Virginia), and the State conventions of North Carolina (Feb. 29), North Dakota, Kentucky, Iowa, Alaska, Nevada, Maine (Smith), Delaware, Michigan (48, Romney's, uncommitted), Wyoming, Rhode Island, Vermont, Arkansas, Illinois (May 23), Nebraska, Hawaii, Missouri, Connecticut, Idaho, Minnesota, New Mexico, Utah and Virginia (June 13), Puerto Rico and the Virgin Islands (Rockefeller's). The AP's count of May 24 (Goldwater 304, Scranton 70, Rhodes 58, Lodge 44, Rockefeller 39, uncommitted 224; Wikipedia, citing the Times, May 25). The Democrats' Mississippi regulars' convention of July 28 (a lead under Mississippi).
- 1968, not entered: the Republican State conventions (their dates are in `elections/conventions.yaml`, 1968-R); the Democrats' Nevada, South Carolina, Kansas, Alaska, Arizona, Maryland, Delaware, Wyoming, Hawaii, Maine, Vermont, Rhode Island (committee), Louisiana, Idaho, Montana, Arkansas (committee), Illinois (June 28), Tennessee, New Mexico, North Dakota, Oklahoma, Kentucky, Utah and Virginia conventions; Minnesota's and Colorado's district conventions; Pennsylvania's State committee (not in the table). The Credentials Committee's hearings at Chicago before Aug. 26 (Georgia, Mississippi, Texas, Alabama, North Carolina): dates not read. CQ Weekly Report 26 (1968), by its index: "Conn. delegate walkout" 1624; "Minn. delegates" 1627, 2250; "Delegate count poll" 2176; "Delegate credentials" 2242–2254.
- The Hughes Commission's report (114 Cong. Rec. 31544–31556) tells of a district convention in Missouri held in secret, two counties' conventions in Oklahoma, and three Indiana district conventions taped by McCarthy's delegates (31551), and Michigan's Sixth District: neither dated nor placed.
- A State's row in a conventions table (`pqcv1968R-WA`) cannot be linked from an entry's note: the markup takes `[[id]]` and outside links only. The 1968 Democratic entries cite the Hughes Commission's Table I instead.

### Primary records, Cal. II (the Cal. II audit agent, Oct. 22, 2026)

- Robert Kennedy's sessions with John Bartlow Martin, Apr. 13, Apr. 30 and May 14, 1964 (`cal.1964-04-13.robert-kennedy`, `cal.1964-04-30.robert-kennedy`, `cal.1964-05-14.robert-kennedy`): which of JFKOH-RFK-02 to -04 on which day, and the link. The Kennedy Library refuses this environment (Cloudflare, 403; retried Oct. 23, 2026, 00:2x and 00:56 UTC). Elsewhere: archive.org has no copy of the transcripts (searched "JFKOH-RFK", identifier `jfkoh*`: one other interview only, `jfkoh-jajr-01-tr`); its four copies of Guthman and Shulman, *Robert Kennedy in His Own Words* (1988; `robertkennedyinh00kenn`, `robertkennedyinh0000kenn`, `robertkennedyinh0000robe`, `bwb_S0-EGG-499`) are borrow-only; the Wayback Machine is refused by this environment's egress policy; the National Archives Catalog's search stopped answering JSON here mid-session. A person in a browser: jfklibrary.org, JFKOH-RFK-02 to -04, each transcript's first page gives its date.
- King and Johnson at the White House, Dec. 18, 1964, and King with Humphrey, Katzenbach and Johnson, Feb. 9, 1965 (`cal.1964-12-18.king`, `cal.1965-02-09.voting-rights`): no Public Papers item, no recording catalogued. The President's Daily Diary: discoverlbj.org (the day's item, `https://www.discoverlbj.org/item/pdd-19641218`, `pdd-19650209`, the address form Wikipedia's citations give) refuses this environment (Cloudflare block page, 403, Oct. 23, 2026, 00:2x and 00:56 UTC) and its robots.txt bars ClaudeBot, anthropic-ai and Claude-Web by name; the National Archives Catalog holds 50 of the Diary's days, neither of these (`daybook/diary.yaml`); archive.org has no copy. A person in a browser.

- The President's Daily Diary (Johnson's), the rest of it (Oct. 23, 2026): the 50 days the National Archives Catalog gives (`daybook/diary.yaml`, `tools/daybook/make_daily_diary.py`) are read against the calendar (`notes/diary-discrepancies.md`); every other day of Nov. 22, 1963–Jan. 20, 1969 is on discoverlbj.org only (`item/pdd-YYYYMMDD`; refused here by Cloudflare's bot protection, 403, whatever the request calls itself; its robots.txt bars the AI crawlers by name, ClaudeBot among them, and leaves user-directed fetches to its general rule. The owner can fetch the days in a browser: `notes/procurement.md`). 1,154 calendar entries of the span are tagged `name:johnson-lyndon-b`; those recording a meeting, call, visit, signing, address or trip want the Diary's day cited and checked, in date order, from Nov. 22, 1963 (the Catalog's days done). The Catalog's "Appointment Files [Diary Backup]" (naId 1756089, 1,893 file units) are scanned for 8 days only. Also from the Diary: the Johnson–Ramsey Clark tape, Jan. 20 or 21, 1967 (`cal.1967-01-20.soviet-union`; FRUS gives Jan. 20, the Miller Center Jan. 21 for citation 11383).
- McNamara's Directive 5120.36, July 26, 1963 (`cal.1963-07-26.civil-rights-the-executive`): the text not found open (esd.whs.mil 403, AkamaiGHost, Oct. 23, 2026, twice; archive.org and govinfo none). MacGregor quotes part of it, p. 548 (CMH's text on archive.org, `cmhPub-50-1-1-nsia`), now cited with its title in the patch reopen-national.
- The copper producers back to 36 cents, Nov. 19, 1965 (`cal.1965-11-19.economy`): the record found is the day before's, Memorandum Approving the Release of Copper From the National Stockpile, 1965 Pub. Papers 1119 (Nov. 18, 1965); the producers' price notices not.
- The State Department's statement on Saudi visas and the air unit, June 29, 1963 (`cal.1963-06-29.middle-east-yemen`): not in the *Bulletin*'s index for 1963. The Department's press releases.
- The Alpha 66 attack on the *Lvov* (`cal.1963-03-17.cuba`): the Department's statement of Mar. 19 and FRUS put it the night of Mar. 18; the entry is dated Mar. 17 (Check there).

### The audit of Cal. I, 1960–62 (Oct. 22, 2026)

- Black's order as circuit justice vacating Cameron's stays, Sept. 10, 1962 (`cal.1962-09-10.mississippi`): the report of the order in the Supreme Court Reporter (Check the cite). Oct. 23, 2026: case.law's S. Ct. runs 2013–20 only (its ReportersMetadata); the Fifth Circuit's Meredith v. Fair opinions of 1962 there (305 F.2d 341, 343; 306 F.2d 374; 313 F.2d 532, 534) do not print it; CourtListener 429 (throttled), twice.
- Elliott's injunction against the Albany marches, July 20, 1962, and Tuttle's order vacating it, July 24 (`cal.1962-07-20.albany`, `cal.1962-07-24.georgia-albany`): the orders' record (F. Supp., F.2d, or the court files at the National Archives, Atlanta). case.law's F.2d (305–313) and F. Supp. (200–213) of 1962 hold no Albany case by name (Oct. 23, 2026).
- Flemming's ruling on Louisiana's suitable-home law, Jan. 16, 1961 (`cal.1961-01-16.welfare-la`): HEW's decision as printed (its State Letter; the Federal Register). The *Social Security Bulletin* (archive.org, open to 1961) gives only "in January 1961" (July 1961, p. 19) and Louisiana's August figure, 24,000 children (Dec. 1960, p. 1): both now cited in the patch reopen-national; the day is Wikipedia's.
- Barnett's interposition proclamation, Sept. 13, 1962 (`cal.1962-09-13.mississippi-ole-miss`): the text as the State printed it (Miss. Senate or House Journal, 1962 special session).
- Governors' and primaries' returns marked "Check" in Cal. I with no open copy in `sources/states.yaml` for 1960–62: La. (1960 runoff and general), N.M. (1960, 1962), Utah (1960 primary: vote.utah.gov's file "1960Pri.pdf" is the primary of Sept. 11, 1962, U.S. Senator, Representatives and attorney general only, no governor), Wyo. (1962), Wis. (1962 primary), Tenn. (1962 primary), Pa. (1962), Mich. (1960 Proposal 3), Tex. (1960–62 primaries, the 1961 Senate special). The entries say which.

### Primary records, Cal. III (the Cal. III audit agent, Oct. 22, 2026)

Searched in the Daily Digest (daybook/committees), the bound Record's days, the Public Papers and FRUS; not found:
- Powell's select committee, Feb. 8 and 14, 1967 (`cal.1967-02-08.congress`, `cal.1967-02-14.congress-powell`): the Digest prints no row for it; *In re Adam Clayton Powell*, the hearings, no open copy found (not on govinfo or archive.org by title, Oct. 23, 2026). Clark's subcommittee at Jackson, Apr. 10, 1967 (`cal.1967-04-10.poverty`), and the Migratory Labor subcommittee at Delano, Mar. 16, 1966 (`cal.1966-03-16.jobs-and-wages-ca`): field hearings, not in the Digest; the printed hearings (govinfo holds *Examination of the War on Poverty*, 1967, by part, and the Migratory Labor subcommittee's of 1967, not that of 1966; the Jackson part not identified). Barr to the Joint Economic Committee, Jan. 17, 1969 (`cal.1969-01-17.economy`): not in the Digest of the day. The Stennis subcommittee's report, Aug. 31, 1967 (`cal.1967-08-31.vietnam-air-war`): the committee print (govinfo holds the hearings, *Air War Against North Vietnam*, pts. 1–5, CHRG-90shrg83802p1–p5; the report not found by title).
- The draft: the National Security Council's advice to Hershey, Feb. 16, 1968 (`cal.1968-02-16.draft`), and Hershey's and Clark's statements of Dec. 9 and 11, 1967 (`cal.1967-12-09.draft`, `cal.1967-12-11.draft`): Selective Service's and Justice's releases. The signers of the House Democrats' statement of Dec. 13, 1967, now linked (`cal.1967-12-13.draft`): count them on the page.
- Johnson's operations, Nov. 16, 1966 (`cal.1966-11-16.succession`): no Public Papers item; the White House's bulletins.
- The Walker report, Dec. 1, 1968 (`cal.1968-12-01.civil-disorders`): archive.org's copy is lent only (`rightsinconflict0000dani`; not on govinfo, Oct. 23, 2026). The Kerner report: the Bantam edition is open on archive.org (reportofnation00unit), now linked for the cities it profiles (Tampa, Cincinnati, Atlanta, Newark, Plainfield, Detroit); GPO's edition not reached (Oct. 23, 2026: ncjrs.gov 301s to ojp.gov, where the old PDF's path 404s, and the old host's PDF answers 520; archive.org's other copies are Bantam's or Dutton's, lent only; govinfo none). Buffalo and Milwaukee, 1967, it only lists (ch. 2).
- The Daily Digest's days: `daybook/committees/1966-03.yaml` files the Senate rows of the Digest of Mar. 10, 1966 (D103–D104, Fairbank's among them) under Mar. 9, and `1966-02.yaml` Rusk's of Feb. 18 (D59) under Feb. 17: a day heading the OCR lost (tools/daybook/make_committees.py, STYLE 1–2).
- Presidential primaries and conventions, 1972 and 1976 (the `elections-1972`, `elections-1976` entries): CQ's figures only; the States' canvasses.
- The rest of Cal. III's entries without a primary record are protests, riots, campaign appearances, broadcasts and party meetings (civil disorders, war opposition, students, King, Robert Kennedy, the 1968 campaign): the record is the press, a broadcast's transcript, or the organizations' papers.

### Schlesinger, *Robert Kennedy and His Times* (the book agent, Oct. 23, 2026; notes/book-checks/w.schlesinger-robert-kennedy-and-his.md)

- Kennedy to Johnson, late April 1965, urging a bombing pause (Schlesinger, 729, from Johnson's *Vantage Point*): no day.
- The Hertz affair, 1965: Kraft and Kennedy with Guellal; the NLF's offer to free Gustav Hertz in Algiers, refused by Taylor (Schlesinger, 731–32): no dates.
- Kennedy's press conference at the University of Southern California, "early in November" 1965, on draft cards and blood for the North Vietnamese (Schlesinger, 732); the Senate speech against refusing Robert Thompson burial at Arlington, January 1966 (733): the Record for the day.
- Kennedy's walk through Bedford-Stuyvesant, Feb. 4, 1966 (Schlesinger, 786), the start of the Bedford-Stuyvesant project (`cal.1966-12-09.poverty-nyc`): no record found.
- Kennedy and Joseph Clark with Freeman the day after the Delta tour (Apr. 12, 1967?), and the subcommittee's letter to Johnson (Schlesinger, 795; Kotz, *Let Them Eat Promises*): the letter's date. Not entered.
- Kennedy at the Oxford Union, end of January 1967, and with de Gaulle, Couve de Murville, Malraux, Sainteny, Kiesinger, Brandt, Fanfani, Saragat and the Pope (Schlesinger, 764–66): days not given; the embassies' cables (FRUS 1964–68, V, XII?).
- The Landon Lecture, Mar. 18, 1968 (`cal.1968-03-18.robert-kennedy`): its text, the JFK Library's speeches page (bot-checked here). The China speech, Chicago, Feb. 8, 1967 (`cal.1967-02-08.robert-kennedy`): its full text and its place.
- The Alliance for Progress speech, May 9–10, 1966 (`cal.1966-05-09.robert-kennedy`): the pages each day runs to in 112 Cong. Rec. (the speech opens at 10090 and resumes at 10187).
- From Zelizer, *Taxing America*, and Stein, *Fiscal Revolution* (book-zelizer-stein, Oct. 24, 2026; `notes/book-checks/zelizer-taxing-america.md`, `stein-fiscal-revolution.md`): Kennedy, Mills, O'Brien and Dillon off the record, July 29, 1963 (JFK Library, Presidential Recordings Transcripts, Tax Cut Proposals, vol. II, Audiotape 101; Zelizer, 191, 201): not in PRDE's or the Miller Center's catalogue. Dillon to the New York Financial Writers, June 4, 1962 (`cal.1962-06-04.economy`): the Record's day for 108 Cong. Rec. 10299 (pt. 8; the Senate of June 12 runs 10197–10283, of June 13 from 10303). Fowler's visit to Mills in Arkansas, fall 1962 (Stein, 434), and their three-and-a-half-hour meeting, Nov. 1962 (Zelizer, 196: Fowler to Dillon, Nov. 1962, JFK Library): no day. The Labor-Management committee's call at the White House, early Feb. 1963 (Stein, 438, *Business Week*, Feb. 9, 1963): no day. Mills, Ture and O'Brien in Mills's office (Ture's account; Zelizer, 261) and Johnson's speaker call to Ackley with Mills in the room (Ackley's account; Zelizer, 260), both 1967, no day. Mills's advice to Johnson, Sept. 1967, to choose guns over butter (Zelizer, 263): no day. Martin's "worst financial crisis since 1931," Apr. 19, 1968 (Zelizer, 273, from the *Wall Street Journal*, Apr. 24): the speech not found. Mills's announcement after the devaluation, Nov. 20, 1967 (*New York Times*, Nov. 21: texts of his announcement and an address; Zelizer, 267–68): not read. Mills's "first public statement of support" at the Golden Ring Council's luncheon (Zelizer, 242, gives no day; his sources, the *New York Times* and the *Wall Street Journal* of Mar. 11, 1965): not entered. The bills.yaml step of Apr. 20, 1961 (`revenue-1962`) points to `cal.1961-04-20.cuba`; it should point to the new `cal.1961-04-20.economy` once merged (the patch takes the tax message out of the Cuba entry's `c` and `n`).

### Perlstein, *Before the Storm*, and Johns, *Vietnam's Second Front* (the book agent, Oct. 24, 2026; notes/book-checks/perlstein-before-the-storm.md, johns-vietnams-second-front.md)

- The FCC's and the D.C. Circuit's rulings on Burch's demand for equal time, October 1964 (Perlstein, 493): not read; `cal.1964-10-19.republican-party` holds the event.
- The Republican joint leadership's statement on bipartisanship, May 31, 1963 (Johns, 31); Bob Wilson's "Kennedy Klan" speech, Oct. 2, 1963 (37); Goldwater's Pikesville speech, "Lyndon Johnson's war," Sept. 1964 (71): days and texts.
- Laird's speech of Jan. 29, 1966 (Johns, n. 110 to 105); the Republican Policy Committee's statement on the Democrats' divisions, Mar. 2, 1966 (108); Eisenhower's call to Johnson, Oct. 3, 1966 (116; DDE Post-Presidential Papers).
- Javits's change on the war, Feb. 12, 1967, and Morton's "I was wrong," August 1967 (Johns, 139); Findley's resolution to send the war to the World Court, May 19, 1967 (154); Laird's House speech, July 17, 1967 (157); Laird's speech of Sept. 11, 1967 and Dirksen's demand for a resolution of support at the Coordinating Committee, Laird and Ford against (171): the Record and the Committee's papers.
- The Ripon Society's "The Realities of Vietnam": Johns gives September 1967 (171) and Oct. 2, 1967 (177).
- Johnson's call to Nixon, Aug. 28, 1968 (Johns, 220; the LBJ Library's transcript): not in PRDE's August list read here.

### Young, *Two Suns of the Southwest* (the book agent, Oct. 29, 2026; notes/book-checks/young-two-suns.md)

- The rest of the book read Oct. 29, 2026 (pp. 152-207 and the notes; notes/book-checks/young-two-suns.md, "The rest"). Still to do: log the records the notes give for the first run's pages (1-151; notes pp. 225-246) and map them as `via` rows. Leads from pp. 152-207: Kitchel on *Meet the Press*, June 14, 1964 (Spivak Papers, cited 247 n.33): the transcript and an entry; the Democratic Study Group's campaign work from 1963 (205): the dates; Rockefeller's note after the election, Nov. 13, 1964 (203, 253 n.): its text and recipient; Carter to Johnson on Bryant and Wallace (179; the note's day): the memorandum.
- The Platform Committee's hearings at San Francisco, July 1964: Rockefeller, Romney, Scranton, Goldwater, Lodge, Milton Eisenhower (Young, 99–100, undated): the days from the convention's *Proceedings*.
- Nixon at the Waldorf-Astoria, Memorial Day weekend, 1964, plotting to take the convention, by Goldwater's account (Young, 93–94): the day and Goldwater's text.
- Johnson's calls on the Freedom Democrats with Reuther, Humphrey, Sanders and Connally (Young, 133–35, undated): match to the Miller Center's rows of Aug. 25, 1964 (Sanders, 4:32 p.m., WH6408-37-5183, 5184; Sanders and Connally).
- Johnson and Humphrey by telephone on Wallace and Maryland, spring 1964 (Young, 118): the recording.
- Johnson and Humphrey at the White House, "like a marriage with no chance of divorce," "the day before" the announcement (Young, 128): the day.
- Humphrey's acceptance, Aug. 27, 1964, "But not Senator Goldwater!" (Young, 140): a text and an entry.
- Johnson's Easter drive at the Ranch with four reporters, late March 1964, and *Time*'s story (Young, 144): the day.
- Buckley's memorandum to *National Review*'s staff after New Hampshire, March 1964 (Young, 78–79): the day.
- Smathers to Humphrey the night of Nov. 22, 1963, on "a liberal running with" Johnson, by Smathers's telling to Johnson (Young, 125): the recording.
- Robert Kennedy to Rowland Evans at lunch, early December 1963, on staying and the ticket (Young, 48).
- Johnson to Sorensen on the civil rights bill, and his urging a Southern tour, spring 1963 (Young, 40–41).

### Garrow, *Bearing the Cross* (the book agent, Oct. 24, 2026; notes/book-checks/garrow-bearing-the-cross.md)

- The FBI's acts against King (`cal.1963-05-31.king`, `-10-05`, `-11-20`, `-12`, `cal.1964-01-05.king`, `cal.1965-01-05.king`, `-01-11`, `cal.1967-04-19.king`, `cal.1967-07-10.king`, `cal.1968-03-28.king` and others) carry "Made public: Check": the Church Committee's Book III (S. Rep. No. 94-755, 1976) is the likely first publication; intelligence.senate.gov refuses this environment ("Access Denied," Akamai, Oct. 24, 2026). Read it elsewhere (govinfo's Serial Set, archive.org) and date each.
- SCLC's convention, Aug. 14–17, 1967: a resolution against every candidate for the war; King to go "all out" to defeat Johnson in 1968 (Garrow, 575; the *Atlanta Constitution*, Aug. 17–18, 1967): the day.
- The White House on the Poor People's Campaign: "Memorandum for Marvin Watson," Feb. 2, 1968, and Johnson's news conference that day (Garrow, 595, 717 n.22); Temple to Johnson, Feb. 23, 1968, and Barefoot Sanders to Johnson (two), Mar. 13, 1968 (718 nn.29, 31): not entered.
- The march of Clergy and Laymen Concerned through Arlington Cemetery, Feb. 6, 1968, King at its head (Garrow, 595), and King with Carmichael, Rap Brown and Courtland Cox, Feb. 7 (596): not entered; the war-opposition thread's February.
- Hoover's SAC letter 68-16, Mar. 12, 1968, the "ghetto informant" program (Garrow, 607, 720 n.37): against `cal.1968-03-04.black-nationalism`.
- Louis Martin's call to Andrew Young, April 1967, asking whether King would see Johnson (Garrow, 558): the day.

### The Attorney General's and OLC's opinions (Oct. 24, 2026; daybook/opinions.yaml)
- OLC's yearly count of opinions, 1960–68, from the Attorney General's *Annual Reports* (justice.gov's archive pages are bot-checked here; look for open copies on HathiTrust's catalog or archive.org).
- The four opinions the Public Papers name and the register lists under `known`, unread: the budget message of Jan. 18, 1960; refugee parole, July 14, 1960; copper, Mar. 21 and Dec. 2, 1966. Find the texts.
- OLC memoranda the volumes do not print, in the Justice Department's and Katzenbach's files at the Kennedy and Johnson Libraries (troops at Oxford, Sept. 1962, among them: recalled, not verified).
- OLC's FOIA reading room and daybooks: not searched.

### Johnson, *The Vantage Point* (Oct. 24, 2026): dated by the book, not entered
- Camp David on the nonproliferation treaty, Oct. 1–2, 1966 (478). Johnson's call to Chiari naming Anderson and Vaughn, Apr. 3, 1964 (184). Christian and Connally on a withdrawal statement, Sept. 1967 (428). Ridgway at lunch, Feb. 1, 1968 (389). The meetings of Mar. 8, 10 and 15, 1968, and Russell on Mar. 29 (402–21). The Tuesday lunch of Aug. 20, 1968, on Czechoslovakia (487; FRUS silent). Zwick's memorandum, Oct. 23, 1968, and the Cabinet of Dec. 4, 1968 (557). Nixon's "prior consultation and prior agreement," mid-November 1968 (556–57).
- From Dallek, *Flawed Giant* (book-dallek-giant, Oct. 24, 2026; `notes/book-checks/dallek-flawed-giant.md`): Johnson's trip to Beirut and Tehran, Aug. 1962 (`cal.1962-08-23.middle-east`), has no bibliography now that Dallek, who does not treat it, is dropped. Not entered, each to be dated or read in its record (Dallek's page): Bundy to Johnson, Oct. 1, 1964, to "give a hint of firmness" (240; FRUS 1964–68, I does not print it in the daybook); Johnson asks Lou Harris, Nov. 1, 1964, whether a failure to answer Bien Hoa would cost votes (241); Russell's two and a half hours at the White House, May 13, 1966 (367); Johnson and Russell on the three choices in the bombing, May 12, 1967 (469; a recording?); Johnson off the record with Drew Pearson on Robert Kennedy, Mar. 13, 1967 (454); with Sen. McIntyre, Dec. 28, 1967 (501); the board of the Urban Institute, Apr. 26, 1968 (535); Bailey asks to see Johnson on the convention, July 29, 1968 (574); Johnson tells Clifford, Rusk and Rostow of the Nixon meeting's aims, then Nixon, July 26 (571; entered for July 24 from FRUS). The day of Webb's resignation (`cal.1968-09-16.space`, 423–24) against the press. The Leadership breakfast of Dec. 3, 1963 (`cal.1963-12-03.foreign-aid`), against the Diary Backup (Dallek's text says Dec. 5). The AMA officers at the White House (`cal.1965-07-29.medicare`): the Daily Diary of July 29, 1965, not on the Catalog.

### Kallina, *Kennedy v. Nixon* (the book agent, Oct. 29, 2026; notes/book-checks/kallina-kennedy-v-nixon.md)
- Undated in Kallina, each to be dated from its record before entry (his page): Franklin D. Roosevelt Jr.'s charge on Humphrey's war record, and Kennedy's warning through Eugene McCarthy (65; *NYT*, May 7, 1960); Johnson on Joseph Kennedy and an aide's Addison's charge (72; India Edwards OHI; *NYT*, July 5); Daley's formal support, Docking's and Loveless's withdrawals, Brown's release of his delegates, July 8–13 (72); Russell's "worst platform" (80); Rockefeller telling Eisenhower of his stand on medical care for the aged (85–86; a memorandum of May 4, 1960, 233 n.11); Eisenhower urging Anderson and Gruenther to run, early 1960 (87); Rockefeller's talk of a draft, April–May (88); Kennedy's "gap on which we are gambling with our survival," February (89); Goldwater's assurance to Nixon before the convention (93); Kennedy and the Negro delegates "the morning after the convention" (140; the note cites the *Post* of July 11); Wilkins's praise of Nixon (143; *NYT*, June 21, 1960); Powell's dealings and his $50,000 (150); the King–Kennedy meeting planned for Miami and dropped (152); Robert Kennedy's anger at Shriver and the three governors' threat (153–54); Vandiver's "a sad day" (154); the "blue bomb" leaflets (155); Morrow's and Jackie Robinson's efforts to reach Nixon, the Justice Department's draft statement, Rogers to Hagerty (155–56); ten Southern governors for Kennedy after the first debate (124); Herter asked to have Nixon drop Quemoy (127); Kennedy's late-September Cuba speech and Riesman's letter (127); Bissell's offers through Stevenson (129); Truman at San Antonio, Powell on the Klan, Robert Kennedy in the Catskills (168–69); Harlow's, Flanigan's and Flemming's pleas on religion, Billy Graham's article for *Life* (170; Graham to Nixon, Sept. 24, Oct. 17, Nov. 2); Eisenhower's October speeches on "fear mongering" (162; *NYT*, Oct. 11–21); Russell's return, Oct. 30, and his campaigning in Texas (167); Kennedy to Red Fay, "with every word he utters" (164); the Democrats' thought of challenging California's absentee ballots (181; Leventhal to Robert Kennedy, Dec. 7); the unpledged electors' effort, Dec. 1–15 (188); Kennedy and Johnson in Byrd's office (196).
- Dated only in Kallina's notes: Claude Robinson's memoranda to Nixon on the debates, Aug. 1 and Sept. 1, 1960 (239–40 nn.8, 10), and his evaluations of Oct. 13 and Oct. 28 (241 n.25, 250–51 n.47); Harris's final State surveys, Nov. 2–4 (250 n.42); Tydings's report on Florida, Aug. 11 (254 n.50); Hillings to Nixon, Dec. 21, "stolen" (257 n.12).
- The legislative leaders' meeting, late 1959 or early 1960, at which Halleck would have killed the bill suspending section 315 and Nixon said "Let the bill go through" (119–20; Merriam's reminiscence): Kallina did not find it in the leaders' records at Abilene. The suspension's day: Kallina gives June 27, 1960 (117); the joint resolution was approved Aug. 24 (74 Stat. 554): find each chamber's vote in the Record.
- The Gallup releases of 1960 (`cal.1960-07-06.opinion` ... `cal.1960-11-07.opinion`) stand on Kallina's notes; read them in *The Gallup Poll*, III, 1675–90, and add the other 1960 releases (the poll of July 30–Aug. 4 entered by its release, Aug. 17).
- Texas: the Republicans' suit over the count dismissed Dec. 12, 1960 (Kallina, 252 n.21; the *Houston Chronicle*, Nov. 22–24 and after). The calendar holds no entry on the Texas challenge: read the *Chronicle* and the State's canvass.
- Chicago after the inauguration: the official recount of February–March 1961, Morris Wexler's report of Apr. 13, 1961, and the indictment of some six hundred election judges (Kallina, 209–10; Special Prosecutor's Report, Chicago History Museum): entries for `cal.1961` (Illinois, Chicago).

### Nixon, *RN* (the book agent, Oct. 29, 2026; notes/book-checks/nixon-rn.md)
- Undated in *RN*, each to be dated from another record before entry (his page): Eisenhower's offer to help raise money for recounts in Illinois and Texas, Nov. 1960 (224); a Kennedy adviser's call to Herter on Quemoy and Matsu after the third debate (220); Nixon's talk with Eisenhower at the El Dorado Country Club and his letter to him on running for governor, summer 1961 (237); Robert Kennedy's Justice Department inquiry into the Hughes loan, 1961 (247; the *New York Times*, 1972); the IRS audit of Nixon's returns "three months after" Nov. 1962 (247; the supervisor's letter to Rose Woods, 1973); Nixon's statement in Oakland and televised address from San Diego for Kennedy's Cuban quarantine, Oct. 1962 (244); Eisenhower's call to Hagerty against ABC's Hiss program, Nov. 1962 (246); the European and Middle Eastern trip from June 12, 1963: Franco, de Gaulle's lunch, Nasser, Kennedy's call in Rome (248–50); Hoover's report that Oswald had meant to kill Nixon (252; Marina Oswald's testimony); the Asian trip after Mar. 10, 1964, to Apr. 15: Ayub Khan, Thanom, Pote Sarasin, the dinner with Lodge in Saigon, Chiang, Ikeda, Satō, Kishi (256–58; the Saigon days in the press); the Nixon–Goldwater letters on "extremism," late July or early Aug. 1964 (261; Kitchel Papers, cited by Perlstein); Rockefeller's statement of Nov. 4, 1964 (263); Bliss's refusal of the plane, 1966 (272); Nixon's column on Manila, "a quest for peace or a quest for votes?", late Sept. or Oct. 1966 (273); Eisenhower's statement for Nixon after Nov. 4, 1966 (276); the first Nixon for President Committee, announced in Washington, Mar. 1967 (279); Reagan's Southern tour with White, July 1968 (309); Mitchell's and Nixon's tentative choice of Agnew, late July 1968 (312); Haldeman's memorandum with Kissinger's forecast of a halt in mid-October, and Rusk's reassurance to Agnew, late Sept.–early Oct. 1968 (324); Dirksen's confrontation with Johnson after Oct. 22, 1968 (326: FRUS 1964–68, VII, may hold the call); Nixon's meeting with Humphrey and Muskie at Opa-locka and the UN post offered, between Nov. 6 and 11, 1968 (336); Humphrey's refusal of the UN, Jackson's of Defense, Shriver's conditions, Brooke's and Whitney Young's refusals (338–39); Agnew at Key Biscayne and his West Wing office (340); Moynihan's and Burns's appointments (341–42); Hanoi's reply through Sainteny and Nixon's second message, Dec. 1968–Jan. 1969 (349).
- Dated in *RN*, the words to be read in the press before entry: Humphrey's "Richard the Silent," Oct. 15, 1968 (319); Humphrey's "batten down the hatches," Oct. 28, 1968 (321).
- The day of each month-only entry from *RN* (the Bohemian Grove, July 1967; the trips of March–June 1967; the Agnew meeting, late March 1968; Kissinger's call of late September 1968): the press, the Nixon Library's schedules.

### Logevall, *Choosing War*, and Barrett, *Uncertain Warriors* (the reading agent, Oct. 29, 2026; notes/book-checks/logevall-choosing-war.md, barrett-uncertain-warriors.md)

- Nixon back from Saigon, early April 1964, calls the administration's policy "soft" (Logevall, 135 n.4). Republican Party / Vietnam; the day and his words from the *Times*.
- Goldwater, late August 1964: the Matthias memorandum shows a secret plan to negotiate (Logevall, 228). Goldwater thread; beside `cal.1964-08-21.vietnam`; the day.
- The war game Sigma II-64, Sept. 8–17, 1964 (Logevall, 242 n.37). Vietnam.
- The White House meeting of Jan. 6, 1965: Rusk to talk Fulbright out of a debate (Logevall, 307 n.11). Vietnam: Congress; FRUS 1964–68, II, doc. 17, not yet read for this.
- Johnson with the Joint Chiefs, Mar. 15, 1965: "Kill more Vietcong" (Logevall, 370 n.85). Vietnam; the Daily Diary and the record.
- Vance's cable to McNamara in Saigon, July 17, 1965: Johnson's decision on the 34 battalions (Barrett, 41–43 n.107). Vietnam: the July decision.
- Brooke (R-Mass.) to Johnson, May 19, 1967, an approach to the war like McNamara's (Barrett, 87 n.85: NS Agency file, Defense, vol. iv, box 12, LBJ Library). Vietnam: Congress / Republicans in Congress; the letter not read.
- Mansfield to Johnson, May 29, 1967, a bombing halt and a barrier (Barrett, 92 n.114); Fulbright to Johnson, June 30, 1967 (94 n.120). Vietnam: Congress.
- Acheson with Johnson, the night of Feb. 28, 1968 (Barrett, 128–29 n.61). Vietnam: 205,000.
- Fulbright in the Senate, Apr. 1, 1968: the halt "not significant inducement" (Barrett, 156 n.149; 114 Cong. Rec. 8569, Apr. 2). Vietnam: Congress.

### Humphrey, *The Education of a Public Man* (batch 3, Oct. 29, 2026; notes/book-checks/humphrey-education-of-a-public-1976.md)
- Undated in the memoir, each to be dated from another record before entry (his page): Robert Kennedy's story of Hoffa money and the anti-Catholic mailings in Wisconsin, 1960 (208–09); Waters's slating offer and the second payment in West Virginia (214–16); the Charleston debate with Kennedy (220; the day from the papers); Andolsek's appointment urged after a leaders' breakfast (237–38); the White House pool lunch on the disarmament agency, summer 1961 (251–52); the test-ban resolution with Dodd (253; S. Res. 148, 1963, in the Record); Stennis on the civil rights newsletter and Russell's closing speech on the clergy, 1964 (278, 282; the Record); Rowe's call from Humphrey's office to Johnson, "I will be loyal," summer 1964 (298; the recordings); the late-March 1965 NSC and Humphrey's list of unilateral steps (319–20; FRUS II); Martin's Bangkok communiqué and the backgrounder citing Souvanna, Feb. 1966 (332–33); Humphrey's report to Johnson after Saigon and his New York speech, Nov. 1967 (349); McCarthy's word that he would run, late 1967 (376); Johnson's bedroom talk on the nineteenth parallel, Feb.–Mar. 1968 (357); the Detroit Economic Club and the ministers, and the oil men at Waverly, 1968 (397–98, 400); Model Cities through Muskie and Holifield, 1966 (409); the NSC and the aid to Israel, June 1967 (417); the "Marshall Plan" for the cities before the county officials at Detroit (428); Nixon's offer of the UN at Opa-locka, after the 1968 election (432–33); Unruh's offer to Johnson (489 n.3); Rockefeller sounded for second place, 1968 (490–91 n.2).
- The Gridiron dinner and Byrd at the White House, "spring 1964" (290–93): the tax bill was reported in January 1964, so Humphrey's date cannot stand; find the dinner (December 1963?) before entry.
- Feb. 6–7, 1965: Humphrey, Ball and Stevenson against the strikes in a Cabinet Room meeting (319); FRUS II, docs. 76–78, 80–81, do not list Humphrey. The Daily Diary, if the Catalog adds the days.
- July 14, 1965: the advisers' meeting Humphrey was not asked to, the photograph in the *Times* the next day (327). Vietnam; the Daily Diary.
- *Meet the Press* with Sevareid's question on the Honolulu declaration and the Atlantic Charter (337–38): the LOC inventory has Humphrey on Mar. 13, 1966 only; find the program.
- Mexico City, Apr. 1, 1968: Humphrey to sign Protocol II of the Treaty of Tlatelolco (358–59); the signing not in the calendar (the U.S.T. cite).

### Sundquist, *Politics and Policy* (batch 3, Oct. 29, 2026; notes/book-checks/sundquist-politics-and-policy.md)
- The Appalachian governors' two meetings of 1960 (Tawes) and their meeting with Feldman, May 1961 (Sundquist, 100): the Conference of Appalachian Governors' records; the *Times*. Jobs and wages.
- The DSG's leak of the discharge petition's signatures to the *Times*, Feb.-Mar. 1960 (247; Berman, *A Bill Becomes a Law*, 72-78): the day. Voting rights.
- The DSG's telegram calling the civil rights proposals "inadequate," June 1963 (263): its day and text. Civil rights bill.
- The Republican leaders' study committees on automation, asked about at the news conference of Apr. 21, 1961 (1961 Pub. Papers 307): the day named. Republican Party: In Congress.
- Randolph's public works project cancelled before the Medicare vote, July 1962 (Sorensen, 345; Sundquist, 312-13): the day and the project. Medicare.
- Stephen Young on Hough, "112 Cong. Rec. 16246 (July 26, 1966)" (Sundquist, 284 n.197): the page tables do not put that page on that day's Senate; find the speech. Civil disorders.
- Members' words Sundquist cites by the Record's page, not read (the book-check's "Passed over": Mills, June 8, 1961, 9778; Proxmire, Mar. 9, 1961, 3601; Forand, June 22, 1960; Edith Green, Feb. 25, 1960; Weltner, July 2, 1964, 15894; Inouye, Jan. 25, 1967; Carlson, Capehart, Williams, Bennett, Bush, June 1962): to read and enter.

### Solberg, *Hubert Humphrey* (batch 3, Oct. 29, 2026; notes/book-checks/solberg-hubert-humphrey.md)
- Papers Solberg cites by date in the Humphrey Papers (Minnesota Historical Society) and not yet entered for want of their matter, each a possible entry: Humphrey to Kennedy, a 32-page memorandum after the Bay of Pigs, 1961 (217); Humphrey to Johnson on Latin American personnel, Dec. 14 and 16, 1963 (242); Humphrey's note of the Cabinet of Jan. 22, 1965 (270); Humphrey to Johnson on the housing committee, June 3 and 9, 1965 (278); Humphrey to Johnson on summer jobs, July 19, 1966 (297); Humphrey's memoranda of his talks with Satō and Park, July 2, 1967 (308); Humphrey to Johnson on the hundred mayors, Aug. 23 and 25, 1967 (310). National.
- Valenti to Johnson, Mar. 4, 1966, "sniping and revitalized criticism" over Humphrey's report (291): the seven-page report was out Mar. 3; the memorandum's day and matter. Vietnam: Humphrey in Asia.
- Johnson's "We do not need all these memos," Valenti's notes of the President's meeting of May 16, 1965 (Solberg, 274 n.): the day and the meeting. Vietnam.
- Harpsund, July 1963 (219–21): the weekend of the Socialist leaders at Erlander's residence, Humphrey with Reuther and Brandt; the day. Foreign (Europe).
- The Rochester debate with Peterson, fall 1960 (213); the first President's Club dinner at Newark, $304,065, 1965 (279); the National Book Awards walkout, March 1967 (304); Maryland's unit rule and Delaware's delegates, 1968 (337); the ADA board's endorsement, 73–13, early October 1968 (386): the days.
- Humphrey with Johnson, Oct. 4, 1968, 7 to 9:55 p.m., by the Daily Diary as Solberg's note gives it (386 n.), and Connell's "Agenda": what was settled. 1968 elections.
- Humphrey at the Waldorf, July 1968: a statement on Vietnam within ten days (347; the *Times* of July 24): the day.
- Rowe's warning to Johnson in March 1968, "something startling and dramatic" (319), cited from Schandler: the memorandum itself.
- O'Brien's calls to Edward Kennedy on the second place, and Van Dyk's channel through Peabody to Rockefeller, August 1968 (351): the days.
- The Mudd interview, CBS, Aug. 29 or 31, 1968 (370; the note: Aug. 31, Wechsler files): Humphrey on Daley; the day.
- Nixon to Humphrey, Oct. 17, 1966 (299), and his call after the grocers' speech, Nov. 1967 (313, Humphrey's memorandum of Nov. 21): whether either is more than private sympathy.
- Humphrey's letter to William White, July 1964: Goldwater "and his crew have kidnapped the Republican party" (257): the day.

### From the CQ Weekly Report, 1968, and the Walker Report (read Oct. 31-Nov. 1, 2026; notes/book-checks/)

CQ Weekly Report, 1968-03-01:
- cal.1968-02-25.opinion: Gallup's Johnson–Rockefeller heat of the same release (46–41–13, CQ 425); read Gallup, III, 2106–07, and add it.
- cal.1968-02-26.opinion: Harris's second three-way race of Feb. 26 (44–36–12–8): which Republican; read the Harris release (*Washington Post*).
- cal.1968-02-21.economy: the recommittal, 188–206 (CQ) or 189–205 (Voteview); the Record's roll call.
- The card `w.cq-weekly-report`: the first volume's year, for a structured card.
- The rows marked "lead" in Passed over above, each from the page given.
- cal.1968-02-28.elections-1968-4: Romney at Boston on Feb. 28 (CQ 419) beside his withdrawal in Washington the same day (CQ 418): the day of the Boston remarks. CQ Weekly Report, 1968-06-07:
- The Army's civil-disturbance directorate on alert, June 5 (CQ June 7, 1968, 1367): an entry, Defense or Civil disorders.
- Sirhan's arraignment, June 5, 7 a.m. (1367): an entry, Assassination; the court record.
- The violence commission's members (1369): into cal.1968-06-10.civil-disorders; the Public Papers of June 6-10.
- The Senate's 75-0 on H.R. 16489, June 6 (1368): its Voteview roll call, for cal.1968-06-06.assassination.
- CQ's next Weekly Report (June 14, 1968): the House vote on the crime bill (promised at 1433) and the Northern California House primaries (promised at 1373).
- The pages not read in this run (above). CQ Weekly Report, 1968-06-21:
- cal.1968-06-18.elections-1968-ny, -ny-2, -ny-3: CQ's figures are unofficial and incomplete; New York's canvass of the June 18 primary (`sources/states.yaml`, NY) for the delegates, the Senate and the House races.
- cal.1968-06-17.elections-1968-me: Maine's returns of the June 17 primary.
- cal.1968-04-15.elections-1968: McCarthy at Phoenix, "April 15" as CQ prints it (p. 1543), beside his Phoenix remarks of June 15: the day.
- cal.1968-06-18.elections-1968-ny-3: CQ gives the 28th District's Republican, Hamilton Fish, as "(R 1920-45)": which Fish, and the Names tag.
- cal.1968-06.elections-1968-4: CQ prints "George A. Hinman"; Part III has George L.
- cal.1968-06-20.economy-surcharge: Gross's resolution, 257–162 (CQ vote 111): the roll call on Voteview, to link.
- cal.1968-06-13.elections-1968: Callaway's words of June 1 as Rockefeller quotes them; the July reader's June 24 entry has Callaway's answer.
- cal.1968-06-16.elections-1968-3: McCarthy's gun and third-party remarks of June 16: one occasion or two.
- The organization entries (June): the persons CQ names without name entries (Blair Clark, John M. Bailey, Maguire, Birkhead, Douglass, Bill Jones, Trammell, Farley and others): K–J Cong. III.K or 1968 III, for the owner.
- R13: Carl T. Rowan (a name entry, `rowan-carl-t`; his column entered for carrying Humphrey's words): whether he is a named columnist.
- The earlier *Weekly Reports* CQ points to: pp. 344, 714 (Campaign Consultants), 1060, 1222 (ADA's endorsement), 1315 (Shafer's hearings), 1337 (the convention), 1380, 1385, 1486 (Trammell); 1966, p. 1078 (Maguire).
- The year-only rows of Passed over above (Haldeman 1960, 1962; Hood, Mardian 1964; McManus, Robinson, Douglass 1966; the Conference of Concerned Democrats' founding).
- The pages not read in this run (1508–32, 1549–69): a second pass. CQ Weekly Report, 1968-07-26:
- Part 1 (pp. 1856–1937) to be read in full: the State-by-State outlook and the Senators' biographies date many events of 1968 not taken here (rows above).
- The surcharge retrospective (pp. 1969–74): cites to the thread Economy: Surcharge, and the steps it may lack (row).
- The Commission on Executive, Legislative and Judicial Salaries, named June 3, 1968 (p. 1945).
- Columnists: none named.
- The Missouri act of Aug. 22, 1967 (Laws of Missouri, Missouri Digital Heritage) and the Supreme Court's order of Mar. 4, 1968 (U.S. Reports), for the entries' primary records. CQ Weekly Report, 1968-08-02:
- Name entries wanted: John M. Bailey, chairman of the Democratic National Committee; Fletcher Thompson (R Ga.), 90th Congress (no roster key found under "Thompson, Fletcher"); Joseph D. Duffey; Harold Willens; Robert F. Goheen; Francis C. Turner, Lowell K. Bridwell (the Executive roster: Federal Highway Administration); Paul J. Tierney (ICC); Jerome J. Keating (letter carriers); Frank Fitzsimmons (Teamsters); David J. McDonald (Steelworkers; no key fits him: `mcdonald-david-l` is the admiral). Each is in an entry of this patch without a tag.
- Voteview's House numbering for the 90th Congress, second session, at the end of July: CQ's vote number + 245; the Senate's + 315 (checked on 38 roll calls). The CR numbers CQ prints for the House (287–294) do not map the same way.
- The signings of July 26–27 (Interior appropriation, PL 90-425; S. 1752, PL 90-427; the veterans' bills): entries wait for their Statutes at Large pages. CQ Weekly Report, 1968-08-09:
- The Platform Committee's executive session of Aug. 2 (2097): the law-and-order and injustice language, to enter.
- The President's news conference of July 31: its Vietnam passage (above).
- The roll calls of July 31 on the foreign aid bill, Voteview, for the entry's links.
- Public Law 90-449 (H.R. 15387, Aug. 2): its Statutes at Large cite (tools/executive/resolve_statutes.py).
- The Virginia elector case: the three-judge court's opinion, July 17 (F. Supp.), and its appeal.
- The federal court's dismissal of the Florida and Louisiana suits, Aug. 7: the case and the judge (CQ names neither).
- The Proceedings (cited in cal.1968-08-07.elections-1968) on Reagan's motion: put to a vote or not (CQ says not).
- Columnists: none named.
- Persons without name entries named in the new entries: Robert T. Hood Jr. (N.C.), Orvas Beerman (Ind.), Barrington D. Parker, Joy Rohm, William Murfin, Charles deGravelles, Von D. Mizell, Leslie Slote, Robert R. Douglass, Burns W. Roper, Wainwright Dawson Jr., Cass S. Hough, John Millett, J. Robert Stassen, Buena Chaney, Kenneth T. Lyons, John S. Andrews, Jack McDonald of the Young Republicans (not tagged: CQ names a Michigan Representative Jack McDonald too, 2109; whether one man, not settled), Samuel C. Jackson (tagged; check the tag is the same man). For Part III K–J Cong. III.K, where the owner wants them. CQ Weekly Report, 1968-08-16:
- Part I of no. 33 (Aug. 16, 1968): not in the scan; what it holds (a special report?) to find.
- The House and Senate members' votes on the Aug. 1 roll calls (CQ, Aug. 16, 1968, 2225–27): Voteview for each.
- The earlier steps of the bills above (State Technical Services, S. 752, grain standards, S. 1752, S. 3640, H.R. 3136, H.R. 17144, H.R. 13781, H.R. 18299): the Record and CQ's earlier issues (CQ, Aug. 16, 1968, 2209–14).
- S. 355 in 1967: referred Mar. 9, its hearing Apr. 11, the House Republican Policy Committee's statement of May 10 (CQ, Aug. 16, 1968, 2201): the 1967 entries.
- The Statutes at Large cites of P.L. 90-422, 90-427, 90-433, 90-447, 90-472 (sources/statute-links.json).
- The Public Papers for July 31 (Export Expansion Advisory Committee), Aug. 12 (the veto of H.R. 10915, H.R. 10864, Bikini) and Dec. 12, 1967 (AFL-CIO): to add as each entry's primary record.
- The Treasury's compilation of fiscal 1967 grants-in-aid (CQ, Aug. 16, 1968, 2193–99): its release.
- Nixon's strategy for the fall (CQ, Aug. 16, 1968, 2181): a dated source. CQ Weekly Report, 1968-08-30:
- The Democratic convention's roll calls by State, 1968: the first ballot (CQ, Aug. 30, 1968, 2288: 2,622 votes, Humphrey 1,760¼, abstaining 14) and the Vietnam plank (2287: yeas 1,041¼, nays 1,567¾), for the `rollcall:1968-D-*` tables until the *Official Proceedings* are found. Also the credentials roll calls (Texas, Georgia, Alabama), the Unruh motion, the 1972 unit rule and the National Committee proposal: totals only in CQ (2286–87, 2293).
- The Credentials Committee's decisions, Aug. 19–23, 1968: their days (CQ gives the hearings' days only). Where: Chester, *American Melodrama*; the committee's report in the Proceedings.
- The Platform Committee's votes on gun control and welfare (CQ, 2285): their day and count.
- The favorite sons' withdrawals before the ballot of Aug. 28 (Connally, Ellington, McKeithen, Smathers, Moore) and Daley's endorsement of Humphrey: their days (CQ, 2342, undated).
- The Sunday programs of Aug. 25, 1968 (McCarthy, McGovern, Muskie and Harold Hughes, Richard Hughes, Humphrey at 4:05 p.m.): what was said; the transcripts. CQ gives a second Humphrey *Meet the Press* the same day.
- The court injunction against Chicago's bus strike, Aug. 25–26, 1968: the court and the day.
- Albert's address as permanent chairman, Aug. 27, 1968: its text (Proceedings).
- Utah's State conventions, July 12–13 and July 26–27, 1968, and Rhode Island's Democratic committee, June 30, 1968: the votes (CQ, 2311–12, gives none).
- The lobbyist registrations of Apr. 1–June 30, 1968 (CQ, 2325–32, 101): a pass of their own, registrant by registrant, if the owner wants the lobbies' filings in the calendar.
- The Harris poll released Aug. 19, 1968 (bombing halt, coalition): the field dates.
- *Chicago Tribune*, first edition of Aug. 26 (dated Aug. 27), 1968: the report of Johnson's order on the plank; Boggs's denial, its day.
- The floor steps of July 24–30, 1968, on the public works, maritime, Virgin Islands and highway bills (CQ, Aug. 30, 2315–22): for the reader of the Aug. 2 issue, if not entered there; and the Virgin Islands bill's House committee report, June 5, and passage, June 17 (2319–20).
- New Mexico's primary, Aug. 27, 1968: the counts (CQ printed none; the State's canvass).
- Oklahoma's primary, Aug. 27, 1968: the State Election Board's figures against CQ's "almost complete" returns. Rights in Conflict (Walker Report):
- The rows marked "lead" above, each from its page; first the Mobilization's police meetings (Aug. 7, 21, 23), the Coalition's letters, the Free City group's June meetings, the preconvention publicity (Rubin, Rollins), the press chapter's telegrams and arrests (pp. 317–28), Huntley's broadcast (Huntley has a name entry).
- The records the report names and the series does not hold: the Joint Command Monitor Log, the Chicago police radio log, the Illinois National Guard's After Action Report and duty officer's log, the FBI's 2,017 witness statements, the Los Angeles police inspector's report (pp. 1–2), the Secret Service's intelligence summary of Aug. 8 (p. 113): where they are now (the Commission's records, RG 283, National Archives; the Chicago police) not searched.
- Judge William J. Lynch's opinion of Aug. 23, 1968, on the Mobilization's suit (the report quotes it, p. 67, but gives no caption or reporter): to find, if reported, and cite as the primary record of cal.1968-08-23.elections-1968-chicago-2.
- The day the report was made public (Dec. 1, 1968, in the calendar): not in the report; the Commission's release or the *Times*.
- The Bantam paperback (`w.rights-in-conflict`): its pages not compared with the Dutton's.
- Persons the report names with no name entry: Conlisk, Stahl, Baugher, Barry (Park District), Brig. Gen. Richard T. Dunn, Judge Lynch, Raymond Simon, Thomas Foran, Frank Sullivan, Dan Rather, Mike Wallace, Krassner, Ginsberg, Carlos Russell, Clinton Deveaux, Martin Slate, Richard Neuhaus, Murray Kempton (a columnist, R13: to propose), Donald Peterson (Wisconsin's chairman). Michaelis (Task Force III's commander, p. 116) may be the John H. Michaelis who has an entry: not tagged, not confirmed.

### Elections data and the recordings (Nov. 1, 2026)

- The House lags for 1968 on New York's new lines (39 seats) and two of Louisiana's: no CQ table found (Mar. 1, June 7, June 21, the Eastern roundup); the candidate is the *Election Index to Redistricted States* (1968). Louisiana: CQ's outlook, July 26, 1968, 2072-73, prints no table; check the shapes in `congress/geo.json` (whether the State's lines changed at all). The seats: `notes/house-lags.md`, 1968.
- The 1964 presidential vote on the 93d Congress's lines: America Votes 6's county and ward figures, or the Census's interim CDD-93 reports (`notes/extensions/memos/pvi-districts.md`).
- The governors of 1960 still resting on weak sources (Ark., Del., Mass., Minn., Mo., Tex., W. Va.): America Votes 4 (1962) not found open.
- Name entries wanted (CQ readers, Aug. 16, 1968): Jim Wright (the roster's "Wright, James C., Jr.": no key answers), Blair Clark, John M. Bailey.
- PRDE's transcripts: readable on its site by registered users only. For the owner: the 48-hour trial, a library's Rotunda subscription, or individual purchase; and the printed volumes (Norton, *The Presidential Recordings*: Kennedy's July-Oct. 1962, Johnson's from Nov. 1963 into 1964; check the volumes' spans), for Drive like the other books. Its search API returns the text too; the series has not used it.

### Bissell, *Reflections of a Cold Warrior* (batch 3, Oct. 29, 2026; notes/book-checks/bissell-reflections-of-a-cold.md)
- Discoverer XI and XII, early 1960: the months (Bissell; the Air Force's and NRO's histories). Space.
- Kennedy's word to Bissell that he must resign as Deputy Director for Plans: the month (`cal.1961-04.cuba-bay-of-pigs`). Cuba: Bay of Pigs.

### McPherson, *A Political Education* (batch 3, Oct. 29, 2026; notes/book-checks/mcpherson-political-education.md)
- The Senate debate of Aug. 1960 on the Kennedy Foundation's airlift of African students (Scott's attack, Kennedy's reply): the day and the Record's page (McPherson, 179–80).
- Mansfield's speech on Rule XXII, Sept. 1961: the day and page in the Record (`cal.1961-09.rules`).
- The closing of eleven veterans hospitals, Jan. 1965, and the Prettyman committee's report (McPherson 281–82; 1965 Pub. Papers 379).
- The escape-clause tariffs on watches and sheet glass rolled back, Jan. 1967 (the proclamations; McPherson 291–92 against the Papers' statement of Oct. 12, 1967).
- The Corps of Engineers' order against discrimination at its recreation facilities, summer 1964 (McPherson 225–26).
- The Child Development Group of Mississippi, 1966: Shriver's cutoff and the compromise (McPherson 353–55).
- Roche's memoranda on the ARVN and the M-16 (1967), "Riot Lessons" (May 1, 1968, now an entry), McPherson's Harlem memorandum (1968): the LBJ Library's files.
- The days of the entries the book dates by month or season (each its "Check: the day"); the Senate speeches of Tydings, Bayh, Harris, Muskie and Hart against the war (McPherson 420, undated).

### Chester, Hodgson and Page, *An American Melodrama* (batch 3, Oct. 29, 2026; notes/book-checks/chester-american-melodrama.md)
- Pennsylvania's Democratic primary, Apr. 23, 1968: Chester prints the McCarthy and Humphrey–Johnson figures two ways (153, 548). Check: the Pennsylvania *Manual* or the State's canvass. 1968 elections.
- The Democratic convention's presidential roll call, Aug. 28, 1968: Chester gives Humphrey 1,760¼ (585). Check: the *Official Proceedings*, not found open (the conventions, above).
- New York's Senate primary, June 18, 1968 (O'Dwyer): CQ's *Guide* for the count.

### Clifford, *Counsel to the President* (batch 3, Oct. 29, 2026; notes/book-checks/clifford-counsel-to-the-president-2.md)
- Kennedy's answer to Truman (July 1960, "fourteen years in major elective office"): its day (Clifford, 321; `cal.1960-07.elections-1960-11`).
- The Symington Committee on the Defense Establishment's report, December 1960 (Clifford, 330).
- The Blauvelt story, 1962: *Parade*, Sept. 2; *Newsweek*'s piece, at Kennedy's request (Clifford, 371–74).
- Lady Bird Johnson's memorandum urging Johnson to run in 1964 (Clifford, 394; her diary).
- Some fifty FRUS papers from or to Clifford as Secretary (1964–68: VI, VII, X, XI, XII, XIX, XX, XXII, XXVIII, XXIX, XXXIII) are in the daybook and in no calendar entry: Hoopes's memorandum of Mar. 14, 1968 (VI, doc. 126), Clifford's of Mar. 15 (VI, doc. 129), Wheeler's of Mar. 20 (VI, doc. 144), Clifford's staff meeting of May 20 (VI, doc. 238), the telephone call of Nov. 23 (VII, doc. 231), the PFIAB papers of 1964 (XXXIII, docs. 188, 200, 201, 207) among them. Under the owner's ruling they are entries; the reading entered only those the book treats.

### Kabaservice, *Rule and Ruin* (batch 3, Oct. 29, 2026; notes/book-checks/kabaservice-rule-and-ruin.md)
- Kuchel's speech against the Birch Society (Kabaservice, 137): 107 Cong. Rec. 5003 (Mar. 30, 1961), or May 2, 1963. Republican Party: In Congress.
- Percy's "New Dawn for Our Cities" (1966); the Mondale–Percy housing negotiation (1968); the Community Self-Determination Act (Taft, Goodell, Curtis; *Ripon Forum*, Sept. 1968): their months, the act's introduction.
- Kuchel's libel suit (1965): the affidavit's and the suit's days.
- The Republican Governors Association's meeting of summer 1967 (Kabaservice, 207–8, 211): the date and place (`cal.1967-07.elections-1968-3`).
- Persons named without a name entry: Bruce Chapman, George Gilder, Emil Frankel, Josiah Lee Auspitz, Tanya Melich, Robert D. Behn, Edward Failor, William Prendergast, John R. Price (of Ripon), Michael C. Smith, Saul Alinsky, Newt Gingrich.

### Navasky, *Kennedy Justice* (batch 3, Oct. 29, 2026; notes/book-checks/navasky-kennedy-justice.md)
- Lausche's speech in the Senate on Hoover (1961; the Record); the meeting of the intelligence agencies on organized crime (February 1961, Navasky 49); the IRS order of Feb. 24, 1961 (Navasky 78; Pearson's column of 1966); the House Republicans' report on organized crime and the urban poor (1967, Navasky 49 n.); Pearson's column on the King tap and Salinger's Portland statement (May 1968, Navasky 136); the microphones on King, June, November and December 1965 (147); Robert Kennedy to Thurmond on Communists in the movement (July 1963, 151); the Chacharis indictment's year ("February 21," 375) and plea; the Chicago Hoffa verdict's day (424); the Barnett contempt case dropped (1965, 239); Kennedy's meeting on Cox's apportionment memorandum (late summer 1963, 314–15) and on the Colorado case (February 1964, 319); the Attorney General's committee on poverty and the administration of federal criminal justice (April 1961, 441); Lewis R. Morgan's, Ainsworth's and Garza's nominations (the Record); the Tractors for Freedom committee's end (June 25, 1961, 327); Kennedy's testimony to Edward Long's committee on Baron and *Life* (undated, 428).

### Rusk, *As I Saw It* (batch 3, Oct. 29, 2026; notes/book-checks/rusk-as-i-saw-it-1990.md)
- The McCloy–Zorin statement, Sept. 20, 1961 (*Bulletin*, Oct. 9, 1961, 589): an entry wanted, thread Testing.
- The Rusk–Dobrynin evening on the Potomac, June 1963 (Rusk 256; FRUS 1961–63, VII?); Bundy to Johnson on Rusk's rest, 1964 (Rusk 418; a staff memorandum: date it); the 1965 draft NPT and the 1967 safeguards offer (Rusk 341–44: the dates); Peggy Rusk's wedding, Sept. 1967 (Rusk 581; the day, the press).

### Nixon, *Six Crises* (batch 3, Oct. 29, 2026; notes/book-checks/nixon-six-crises.md)
- Morton on television, before the conventions, that the Republican nominee would debate (323); and the Senate's passage of the Section 315 joint resolution, which Nixon puts before the conventions (74 Stat. 554 is of Aug. 24). Entered with a Check, `cal.1960-07.elections-1960-7`.
- The Democrats on religion, autumn 1960 (365–66): Hodges at Charlottesville; Jackson's charge of "conniving"; Diggs; Powell; COPE's pamphlet; the Kennedy-Johnson Labor Committee's leaflet; Stevenson on Nixon's Quaker faith: the days (`cal.1960-10.elections-1960-7`, with a Check).
- Kennedy on Cuba: the television interview of May 1960 (351; `cal.1960-05.elections-1960-6`, with a Check); the place and text of Sept. 15 and the program of Sept. 30 (entered with Checks); the Scripps-Howard statement of Sept. 23 and the statement of Oct. 23.
- Nixon's nightly telecasts of the last week, at Dewey's suggestion (364): the days, from APP's list (`cal.1960-10-31.elections-1960-2`, with a Check).
- Which Toledo text of Oct. 26, 1960 carries the testing pledge (APP lists two).
- *Six Crises*: the day of publication (March 1962) and the first printing's p. 354, set before the White House's statement of Mar. 20, 1962.

### Sorensen, *Kennedy* (batch 3, Oct. 29, 2026; notes/book-checks/sorensen-kennedy.md)
- Undated or not verified in the book: Powell on Kennedy "soft" on Communism before the New Hampshire primary, Mar. 1960 (133); the Kennedy–Humphrey television debate in West Virginia, May 1960 (140; its day); Byrd's endorsement of Humphrey, May 1960 (141); Mrs. Roosevelt and Humphrey's switch to Stevenson, convention week (155); Kennedy at Hyde Park and Independence, summer 1960 (170); the SAC briefing at Omaha, late Aug. 1960 (187, 612); the networks' offer of debates and the acceptances (196); the USIA's prestige polls given the *Times* (203); the New York speech on Quemoy and Matsu (204); the Puerto Rican bishops' pastoral letter (209); Sorensen at the Norris Centennial, 1961 (262); Baring's demand for dismissals (260); the Kennedy–Johnson disability agreement (267); the directive on the ambassadors' authority, perhaps the letter of May 29, 1961 (278); Burke's speech toned down, Jan. 1961 (286); the television interview before the Bay of Pigs (296); Byrd's birthday picnic (345); Schlesinger's memorandum on midterm campaigning, 1962 (353); the press conference on the clergy, 1961 (360); Criswell, the POAU and Cushing on the school bill (363); the veto of the District's obscene-publications bill (364); the *Times* story on eastern Kentucky and the relief program, Oct. 1963 (404); the margin requirements cut, July 1962 (424); the Communications Workers in the Rose Garden, Feb. 1962 (438); Kennedy with Blough, Sept. 1961 (445).

### White, *Suite 3505* (batch 3, Oct. 29, 2026; notes/book-checks/white-suite-3505.md)
- The plane crash of spring 1962 with $70,000 in a candidate's man's baggage (62–63; White names neither the flight nor the candidate).
- Romney and White at Lansing on Durant, between Oct. 1963 and May 1964 (212–13).
- Arkansas's deadline for requesting a presidential primary, 1964, passed without Goldwater's request (261 n.3).
- The Billie Sol Estes affair is not in the calendar at all (63: only Dirksen and Halleck's demand entered, May 1962).
- The acceptance of July 16, 1964, is bundled in `cal.1964-07-15.elections-1964` with the nomination and Miller's (the spans rule: three events).

### Mann, *The Walls of Jericho* (batch 3, Oct. 29, 2026; notes/book-checks/mann-walls-of-jericho.md)
- Reedy to Johnson, "dry tinder," undated (1963), Civil Rights, Confidential Memos—Reedy, Vice Presidential Papers, LBJ Library (Mann, 339): the date.
- The *CBS Reports* debate of Thurmond and Humphrey on the bill, March 1964, printed in the Record of Mar. 26 (110 Cong. Rec. 6428–29): the day of the broadcast.
- Katzenbach before House Judiciary on the voting bill, Mar. 18, 1965 (Mann, 467): an entry from the Digest's committee meeting.
- Johnson's words on the poll tax, spring 1965 (Mann, 471), and King's on the Senate's vote of May 11, 1965 (472): their days.
- Johnson to Russell by telephone on Russell's letter of July 1, 1968 (Mann, 497, from Temple's oral history): no recording found July 1–10; the day.
- Alexander Lawrence's nomination and confirmation, 1968: the days (the Senate's Executive Journal).
- Hickenlooper and Simpson against the Dirksen agreement, May 1964 (CQ, May 22, 1964, 987, cited by Mann, 423).
- Findlay, *Church People in the Struggle*, cited by Mann, 412, for the vigil and the Georgetown convocation: no card.
- Van Dyk's memorandum to Humphrey on the Vice Presidency, 1964 (Eisele, 197–98, cited by Mann, 433): the date.

### White, *The Making of the President 1960* (batch 3, Oct. 29, 2026; notes/book-checks/white-making-of-the-president.md)
- The Oct. 12 Quemoy speech (White, 292 n.4): which of the day's APP documents carries it.
- Gallup's readings White gives (250, 264, 319–20), to be set against *The Gallup Poll*, vol. III.
- Section 315, "June 27th" (White, 282): a vote in Congress that day? The *Record*.

### Rusk, *As I Saw It* (batch 3, second run, Nov. 4, 2026; notes/book-checks/rusk-as-i-saw-it-1990.md)
- The Dean Rusk Collection's taped interviews (University of Georgia, Russell Library): whether open online, and the tape for each passage the calendar cites (Rusk, 12, 639; `x.1984.rusk-interviews-with-richard-rusk`).
- The General Assembly's resolution on weapons in orbit, Oct. 1963 (Rusk 345: the day and number; entered); the draft NPT tabled, Aug. 1965 (Rusk 341: the day; FRUS 1964–68, XI; entered); the Rusk–Dobrynin evening on the Potomac, June 1963 (Rusk 256: the day; entered); Rusk's address to the General Assembly on the Brezhnev doctrine, fall 1968 (Rusk 361–62); Peggy Rusk's wedding (*Time*, Sept. 1967: the issue; entered).

### Ball, *The Past Has Another Pattern* (batch 3, second run, Nov. 4, 2026; notes/book-checks/ball-past-has-another-pattern.md)
- Kennedy's letter to the chiefs of mission, 1961 (Ball 171; the day); Fowler Hamilton named to AID (184); the Cabinet Committee on Textiles and the defense mobilization finding (188-89); Herter and Blumenthal named, Nov. 1962 (198-99); the Balance of Payments Committee (204-05); Kennedy's press conference of July 17, 1963 (374; the Papers); Johnson's "devil's advocate" (384); Alsop's column of Nov. 23, 1964 (384: the paper and page); Clifford's statement of Dec. 29, 1968 (414: the occasion; the daybook's Sunday programs that day have Rostow and McGovern, not Clifford); Ball's promise to Humphrey (451).
- Sources not held: Weintal and Bartlett, *Facing the Brink* (1967), and Abel, *The Missile Crisis* (1966), cited by Ball and by Rusk's list of works (Rusk, 641), have no cards; Radvanyi, *Delusion and Reality* (1978), neither.

### Humphrey, *The Education of a Public Man* (batch 3, second run, Nov. 4, 2026; notes/book-checks/humphrey-education-of-a-public-1976.md)
- The test-ban resolution with Dodd: its day in the Record, 1963 (memoir 253; Solberg 218).
- Russell's closing speech on the clergy, June 1964: the Record's day (282).
- A cabinet meeting June 16 and a leaders' meeting June 20, 1966, Humphrey present (343): the Daily Diary.
- The signing at Mexico City, Apr. 1, 1968? (359 and its note): the Protocol to the Treaty of Tlatelolco; the *Bulletin*. Entered with a Check, `cal.1968-04-01.testing-npt` (Nov. 11, 2026).
- From the blind audit of the pilot (Nov. 11, 2026): McNamara floated for the vice presidency, 1964, "a ploy aimed entirely at Robert Kennedy" (289–90): the days. Vermont among the State convention fights with Kennedy's people Humphrey says he won, 1968 (375): the convention's day and division. The deer at the Ranch, "the previous year" (307): a year only. Rome, the opera, a demonstrator's bag of yellow paint (415): the year and day. Windsor, dinner with the Queen and Prince Philip, the Wilsons there, a night at the castle (416): the day.
- Nixon's offer of the UN to Humphrey at Opa-locka, Nov.–Dec. 1968 (432–33): the day.
- Detroit Economic Club and the black ministers, 1968 (397–98); San Francisco and Alioto (492 n.8): the days.

### Solberg, *Hubert Humphrey* (batch 3, second run, Nov. 4, 2026; notes/book-checks/solberg-hubert-humphrey.md)
- Humphrey's "Trip to Germany," Oct. 24–27, 1963 (Solberg's note to 232, Humphrey Papers, Box 709): the trip.
- The Cabinet of Jan. 22, 1965, Humphrey's note for the record (WHM u/p, Box 48): the meeting and Rusk's word.
- Valenti's notes of the President's meeting on Vietnam, May 16, 1965 (Office files of the President, LBJ Library).
- McGrory's column on "Lyndon Johnson's Eleanor Roosevelt" (the *New York Post*, July 1966) and the remark's day (the *Times*, July 26 and 29, 1966).
- The writers' press conference against Humphrey, 1966 (*Esquire*, Nov. 1966, 106).
- The rows of the book-check's Passed over marked "to enter" and "month only": 23 events the next run should enter; and the studies the notes cite for pp. 298–407, not yet edges in `sources/witnesses/by-work/solberg-hubert-humphrey.yaml` (pp. 510–526 to read by eye).

### Sorensen, *Kennedy* (batch 3, second run, Nov. 4, 2026; notes/book-checks/sorensen-kennedy.md)
- Truman's "go to hell" remark and Nixon's rebuke, Oct. 1960 (193; the day and place); Ramsey Pollard's statements for Nixon, 1960 (194); the New York speech on Quemoy and Matsu, Oct. 8–12, 1960 (204; the daybook's APP rows of Oct. 12); the *Times*'s story on the USIA surveys, Oct. 1960 (203; `cal.1960-10.elections-1960-9`); the *Times*'s story on eastern Kentucky, fall 1963 (404); the Federal Reserve's cut in margin requirements, July 1962 (424; its record; `cal.1962-07.economy-4`); Kennedy's television interview the week before the Bay of Pigs (296; `cal.1961-04.cuba-bay-of-pigs-6`); Burke's speech of Jan. 1961 (286; its text and the day); the Kennedy–Blough meeting of Sept. 1961 (445).
- Still passed over, no month given: Kennedy on Nixon's hospital stay and Scott's Truth Squad (185); Eisenhower's refusal to brief Stevenson and Bowles ("those early weeks", 176); the NAE and Reformation Sunday (195); Explorer, the Mercury failure and the B-70 money (208). The foreign chapters (XII–XIII, XIX–XXVI) to read page by page for the informal record (R7).

### Guthman and Shulman, eds., *Robert Kennedy in His Own Words* (batch 3, second run, Nov. 4, 2026; notes/book-checks/robert-kennedy-in-his.md)
- Hoover's meeting with King, Dec. 1, 1964, and Kennedy's account of it (140); the President on Levison to King, June 1963 (142); the first White House meeting with leaders, about June 13, 1963 (182); the press conference of July 17, 1963 (226); Hanson Baldwin's *Times* story on the satellites, 1963 (304); Goldwater's demand for dismissals, late 1962 (363); Johnson's Christmas telegram, Dec. 1963 (406). The Kennedy Library's transcripts (JFKOH-RFK-01 on its site; the others to find) would settle each session's pages.

### Guthman, *We Band of Brothers* (batch 3, second run, Nov. 4, 2026; notes/book-checks/guthman-we-band-of-brothers.md)
- Guthman's appointment as Justice's press officer, Jan. 18–23, 1961 (80); Robert Kennedy at the International Police Academy, Feb. 1964 (116; the Department's speeches on justice.gov); the CBS panel of Mar. 5, 1961 (226); Gallup's Vice Presidential reading of Apr. 12, 1964 (269); Scranton, Mar. 17, 1964 (267); the Keogh case's acts of Mar. 1961 and the stories of Oct. 1961 (140–50; the trial record, *United States v. Keogh*); word to Kennedy in mid-January 1965 that Johnson leaned toward withdrawal from Vietnam (318).

### White, *The Making of the President 1968* (batch 3, second run, Nov. 4, 2026; notes/book-checks/white-making-of-the-president-1969.md)
- Mar. 12, 1968, New Hampshire: White's figures differ from the entry's (89, 131); check the State's canvass. Nov. 5, 1968: the AP's totals (396, App. A) against the Clerk's. Dec. 1964: White's New York meeting of Nixon, Eisenhower and Goldwater on Burch (32) against Phoenix, Jan. 12, 1965.
- The Passed over rows marked "lead" (White's page | the date | the matter | what to find):
  - 7 | Jan. 31, 1968 | McCarthy at Foreign Relations' executive session (the Tonkin resolution, the *Pueblo*); New Jersey supporters | lead: the session from the Daily Digest.
  - 8 | Jan. 1968 | five secret polls of McCarthy's New Hampshire vote, 8 to 11 percent | lead: undated.
  - 19 | Jan. 25, 1965 | the "Fork-in-the-Y" memorandum (White's date) | already in (Jan. 27), not cited; lead: the date.
  - 32 | Dec. 1964 | Nixon, Eisenhower and Goldwater in New York agree Burch out, Bliss in | lead: the record has Phoenix, Jan. 12, 1965.
  - 33 | 1965 | Nixon to New York editors: "religious, recidivist and reactionary" | lead: undated.
  - 43 | 1963 | Nixon's interview with Drummond: "categorically" no candidacy | lead: undated.
  - 56 | spring 1967 | Travis Cross and Campaign Consultants hired | lead: the month.
  - 57 | May–Aug. 1967 | Romney's polls level with Johnson's; up after Detroit | lead: the polls by release.
  - 60 | Nov.–Dec. 1967 | Romney in Paris and Vietnam | lead: not checked against the calendar.
  - 61 | Feb. 1968 | Romney's neutralization speech | lead: the day.
  - 72 | 1967 | Lowenstein's twenty Senators and Congressmen | lead: undated.
  - 74 | Sept. 1967 | Lowenstein to Gavin | lead: undated.
  - 79–80 | fall 1967 | McCarthy at Berkeley: Rusk should resign | lead: the day.
  - 83 n.2 | Jan. 1968 | a privately commissioned analysis of New Hampshire | lead: unnamed.
  - 87 | Feb.–Mar. 1968 | Whelton, Nashua's city chairman, joins McCarthy | lead: the day.
  - 101 | n.d. | Johnson to Sidey: "because I didn't go to Harvard" | lead: undated.
  - 102 | Feb. 1968 | news conference: no intention of seeing Westmoreland leave | lead: not checked.
  - 104 | 1966 | Johnson cuts the National Committee's budget, voter registration | lead: the month.
  - 136 | Mar. 1968 | Kleindienst's first regional meeting, Denver | lead: the day.
  - 167–68 | Mar. 1968 | the L Street headquarters; 28,000 letters in six days | lead: the days.
  - 174 | May 1968 | Robert Kennedy pulled from his car, a tooth broken | lead: the day.
  - 178 | late May 1968 | three utility towers blown up near San Francisco | lead: the day.
  - 198 | 1966–67 | the Chicago nurses, the Texas tower, the Capitol and St. Petersburg vandals, the East Village murders | lead: the crimes thread, dates from the record.
  - 206 | Mar. 1968 | department-store arsons, Chicago and New York | lead: the days.
  - 238 | late July 1968 | Klein's Gallup; Harris pre-leaked; Crossley's poll | lead: not checked against Opinion.
  - 243 | Aug. 5, 1968 | the opening: Eisenhower's tape, John Wayne | lead: not checked.
  - 260 | 1967 | Chicago chosen for the convention, by Johnson | lead: not checked.
  - 264–65 | 1968 | Daley's "shoot to kill"; McGovern's announcement, Aug. 10 | lead: not checked.
  - 267–68 | July–Aug. 1968 | McCarthy's threat of a rump convention; students kept home; Quayle's polls | lead: undated.
  - 271 | Aug. 1968 | Humphrey to Daley on permits; Humphrey at the Ranch | lead: the days.
  - 280–81 | Aug. 25–26, 1968 | Fort Hood's troops; the Rangers; DiSalle's announcement; the bus strike | lead: not checked.
  - 289 | Aug. 24, 27, 1968 | Dellinger's announcements | lead: not checked.
  - 294 | Aug. 28, 1968 | the phone strike's settlement recommended | lead.
  - 324–25 | Sept. 1968 | Nixon at San Francisco, Houston, White Plains, Charlotte | lead: not checked.
  - 335–36 | Sept. 1968 | Humphrey at Boston with Edward Kennedy, the hecklers | lead: not checked.
  - 342, 358–59, 363 | Sept.–Oct. 1968 | Humphrey at Louisville and Detroit; Nixon's securities letter; the "trust" press conference | lead: undated.
  - 353 | Sept. 27, 1968 | Portland, small crowds | lead: the day.
  - 365 | Sept. 1968 | Flint's Local 599 poll | lead.
  - 381 | Nov. 2, 1968 | eleven South Vietnamese senators for Nixon | lead.
  - 382–84 | Nov. 1968 | Harris's final poll; the *Los Angeles Times*'s; Derge's panels | lead.
  - 417–18 | May 1960; Nov. 1968 | the Pill; Johnson's committee on population | lead.
- Press figures for Part III, proposed: Lou Gordon (WKBD), Jerry Flint (*New York Times*, Detroit), Walter Ridder (Ridder Publications), Mary McGrory, Charles Bailey (*Minneapolis Tribune*), Paul Jablow (*Charlotte Observer*), Raymond Coffey (*Chicago Daily News*), Thomas Whiteside: none tagged.

### White and Gill, *Suite 3505* (batch 3, second run, Nov. 4, 2026; notes/book-checks/white-suite-3505.md)
- Part III entries proposed (R13) for Walter Trohan (*Chicago Tribune*), Jack Steele (Scripps-Howard), Victor Riesel (labor columnist), John S. Knight (*Detroit Free Press*, the Knight papers), Richard Bergholz (*Los Angeles Times*), Carlton Kent (*Chicago Sun-Times*), each treated by White, *Suite 3505*. Lee Minton (Glass Bottle Blowers, AFL-CIO vice president): no name entry; Riesel's column of Sept. 16, 1963.

### White, *The Making of the President 1964* (batch 3, second run, Nov. 4, 2026; notes/book-checks/white-making-of-the-president-1965.md)
- Rockefeller's divorce announced, Nov. 1961 (77; not in the calendar). Wyoming's legislature, 1963, for supplanting the Supreme Court (89): the Court of the Union amendment; the State's session laws. The *Time*, *Newsweek* and *Life* covers on Goldwater, fall 1963 (93). South Carolina's Republican State committee reconstituted as the Draft Goldwater Committee (95). Goldwater's bid for Len Hall, Dec. 1963 (97). Goldwater's first-week remark on the missiles, the Economic Club of New York speech, and the Guantanamo remark, Jan.–Feb. 1964 (103–04): the days, from the papers. The cartoon of Eisenhower crying (154). The *Sun-Times*'s plant-gate poll (235), the day. Eighty-odd members of Eisenhower's administration, seven of his Cabinet, against Goldwater, July 1964 (196): the statement and its day.
- Part III entries proposed (R13): Chalmers Roberts (*Washington Post*), Russell Baker (*New York Times*), Loye Miller (*Time*), Jimmy Breslin (*Herald Tribune*), Charles Seib (*Washington Star*).
- Rowe's questioning of Humphrey: White has an August weekend, Humphrey's memoir July (`cal.1964-07.elections-1964-6`, combined): the day.

### Paterson, *Contesting Castro* (batch 3, second run, Nov. 4, 2026; notes/book-checks/paterson-contesting-castro.md)
- Earl E. T. Smith's advice to Kennedy on the religious issue: the memorandum of Sept. 12, 1960, Box 551, Senate Files, Pre-Presidential Papers, JFK Library (`cal.1960-09-12.elections-1960-3`).
- *The Fourth Floor* (1962): the month of publication.
- The Judiciary subcommittee's inquiry into Wieland and its reprimand (*State Department Security: Wieland*): the dates.
- Press figures for Part III, proposed: Herbert L. Matthews (*New York Times*; Paterson, 69–80, 207, 226; Jones and Bissell name him); Jean Daniel (*L'Express*; Paterson, 261; Schlesinger and Reeves).

### Bissell, *Reflections of a Cold Warrior* (batch 3, second run, Nov. 4, 2026; notes/book-checks/bissell-reflections-of-a-cold.md)
- Taylor's presidency of IDA (about 1966) and his remark to Bissell: the date (IDA's records).
- Thomas D. White's "trees-full-of-owls" remark: its occasion (*Business Week*, July 13, 1963, 58).
- The Bell report itself (Apr. 30, 1962): its text, for the calendar's May 1 entry (printed as a House or Senate document; not reached).
- Still undated in Bissell: Discoverer XI and XII, early 1960 (137); Doris Mirage's yellow pad, 1960 (157); three members of the Revolutionary Council at the camp in Guatemala, 1961 (181); Kennedy's word that Bissell must leave, 1961 (191); Bissell's memorandum to Harold Brown on IDA's organization, 1962–63 (231).

### Jones, *The Bay of Pigs* (batch 3, second run, Nov. 4, 2026; notes/book-checks/jones-bay-of-pigs.md)
- Johnson's remark to Califano on Castro and Kennedy (Califano, *Inside* (2004), 126): its date.
- The Church Committee's testimony Jones cites by page (Helms, June 13, 1975; Sullivan, Apr. 21, 1976; Morgan, Mar. 19, 1976): the JFK Collection's copies at the National Archives (Mary Ferrell Foundation's scans), not reached.
- Shackley's directives from Harvey, spring 1962 (157–58): undated.

### Navasky, *Kennedy Justice* (batch 3, second run, Nov. 3–4, 2026; notes/book-checks/navasky-kennedy-justice.md)
- Robert Kennedy to the FBI National Academy's 67th graduating class (50, undated; the Academy's records); John Douglas named the Department's liaison to the March on Washington (182, no month); Representative Thomas F. Johnson's indictment by a Baltimore grand jury before the 1962 election, by Katzenbach's account (365; the court's docket); Hoover's "beastly punks," November 1962 (17), if the owner wants repetitions.
- Still dated by the year only: Lausche's speech in the Senate on Hoover, 1961 (37; the Record); the House Republicans' report on organized crime, 1967 (49); the summer-1961 nomination and confirmation of 258 (the Record); Hoffa at the Miami convention, 1961 (410); the Chicago Hoffa verdict (424); the Tractors for Freedom committee's end (327: Navasky gives no June 25).

### Shesol, *Mutual Contempt* (batch 3, second run, Nov. 4, 2026; notes/book-checks/shesol-mutual-contempt.md)
- the end-of-July 1960 meeting of the Kennedy and Johnson advisers at Hyannis Port (58); Lee White's executive order expanding the CEEO, "on a Sunday" (84; E.O. 11114, June 22, 1963, to check); the address of Nov. 27, 1963: Bundy's calls between Johnson and Robert Kennedy on Tuesday or Wednesday (121; Manchester, 480); Robert Kennedy at Harriman's dinner (71; Reeves, 347n); the President's go-ahead for the contractors' survey (summer 1962, 83) and Wirtz's survey (1963, 83); Kennedy and Bartlett at Camp David on 1968 (winter 1962–63, 112); the pages 300–475 listed in the book-check's Passed over.
- Press figures for Part III, proposed: Alan L. Otten (*Wall Street Journal*), Paul O'Neil (*Life*), William Beecher (*Wall Street Journal*), Jean Daniel (*L'Express*, *The New Republic*), Peregrine Worsthorne (*Daily Telegraph*), Gore Vidal (as a political writer, *Esquire*), each with Shesol's pages.

### Thomas, *Robert Kennedy* (batch 3, second run, Nov. 4, 2026; notes/book-checks/thomas-robert-kennedy.md)
- Salinger's Portland statement on the King tap: its day (Thomas 379 n. cites Witcover, *85 Days*, 212; `cal.1968-05-24.king`).
- The FBI files Thomas reads for May 17, 18 and 23, 1968, not cited by folder (379).

### McNamara, *In Retrospect* (batch 3, second run, Nov. 4, 2026; notes/book-checks/mcnamara-in-retrospect.md)
- A paginated copy of *In Retrospect* (Times Books 1995 or Vintage 1996), to turn the chapter-and-note pinpoints into pages, and to hold up the hardcover pages other readers cite (176–77, 186–87, 215, 283, 311–14).
- *Public Statements of Robert S. McNamara*, 1961–68 (OSD), cited by volume and page throughout: where a copy can be read (DTIC? the Pentagon Library), for the press conferences of Feb. 5, 1962, Apr. 24, 1964, June 16, 1965, and the remarks of July 23 and Oct. 9, 1962, Dec. 21, 1963, Mar. 9, 1964, Nov. 29, 1965.
- Goldwater's charges of Mar. 20, Aug. 11 and Oct. 6, 1964: where he made them (McNamara, ch. 6).
- McNamara's speech of Sept. 18, 1964 ("100 million Americans during the first hour"): where.

### Califano, *The Triumph and Tragedy of Lyndon Johnson* (batch 3, second run, Nov. 4, 2026; notes/book-checks/califano-triumph-and-tragedy-of.md)
- the Penn-Central decisions: the ICC's report of Apr. 6, 1966 (327 I.C.C. 475?) and the examiner's of Mar. 1965; the U.S. Reports cites of the remand (Mar. 27, 1967) and the approval (Jan. 15, 1968) (Califano 159–65).
- the House's vote on the highway beauty bill, Oct. 7–8, 1965, the roll call (Califano 85).
- Freeman's press conference on food prices, Mar. 1966 (138); Johnson's on Mexican Americans, Mar. 1966 (135).
- Califano's memorandum on private wiretapping, Feb. 1966, and Long's hearings, May 1966 (187).
- Johnson's order on the draft boards, Dec. 1966 (197); the railroad shopcraft award, Oct. 1967 (195).
- Boyd's telegram to the governors on highway funds, 1967 (244); Lindsay's word of a Kerner Commission interim report (260); the JOBS report of Dec. 1, 1968 (226); the message on the District, Mar. 1968 (259).
- the King wiretap stopped, May 1965; the FBI's report of Apr. 19, 1967 (277): the LBJ Library's files.
- Califano's own records (DG, TL, SP, 69N) at the LBJ Library (345), the witnesses' roots for some 150 entries: their finding aid, to read the dates where the book and the Daily Diary differ.
- the *Times*'s editorial on Demonstration Cities, May 15, 1966 (131), to enter it read.

### McPherson, *A Political Education* (batch 3, second run, Nov. 4, 2026; notes/book-checks/mcpherson-political-education.md)
- The Senate debate of Aug. 1960 on the Kennedy Foundation's airlift of African students, now an entry (`cal.1960-08.elections-1960-7`): the day and the Record's page (McPherson, 179–80).
- Johnson and Luce on the press (McPherson 266–67) and Rowland Evans's talk with McPherson on the bombing, 1967 (401–02): the days (the Daily Diary; Evans and Novak's columns of 1967).
- McPherson's memoranda, the LBJ Library's files (McPherson's office files), to read the witnesses now registered unread.

### Branch, *Parting the Waters* (batch 3, Oct. 29 and Nov. 3, 2026; notes/book-checks/branch-parting-the-waters.md)

- "Ink for Jack," the pens mailed to the White House on the housing order, 1962 (Branch, 586–87). The month to find.
- Robert Kennedy, "There wasn't one area of the world that I visited ... that I wasn't asked about the question of civil rights" (New York Times, Apr. 24, 1962, 1, 20, cited by Branch, 566 n.4). The occasion to find.
- Ruby Hurley: "Albany was successful only if the objective was to go to jail" (Lewis, *King*, 169, cited by Branch, 631 n.2). The day to find.
- King to his staff, "I don't want to be a fireman anymore," autumn 1962 (Branch, 632; interviews: Wyatt Tee Walker, Dec. 21, 1984).
- Murrow's urging of a second emancipation proclamation from 1961 (Golden, *Mr. Kennedy and the Negroes*, 123–24, cited by Branch, 640 n.3). No card for Golden's book.
- The Budget Bureau's memorandum to Lee White against using the Civil War Centennial Commission for Emancipation Day (Lee White Papers, Box 20, JFK Library, cited by Branch, 685 n.4): undated in Branch; entered under Dec. 26, 1962, in part.
- Works Branch cites without a card in the catalogue: Watters, *Down to Now*; Watters and Cleghorn, *Climbing Jacob's Ladder*; Lord, *The Past That Would Not Die*; Meredith, *Three Years in Mississippi*; Kunstler, *Deep in My Heart*; Lewis, *King: A Critical Biography*; Raines, *My Soul Is Rested*; Summers, *Goddess*; Collier and Horowitz, *The Kennedys*; Allen, *Mayor*; Golden, *Mr. Kennedy and the Negroes*. Registered here as witnesses (study rows); cards to make.
- Press figures for a Part III entry (R13): Claude Sitton (New York Times, the South), entered many times here; Pat Watters (Atlanta Journal); Lawrence Spivak has a name entry.
- The Robert Kennedy–Belafonte call on King's treatment in jail, Apr. 13-15, 1963 (Branch, 735): its day.
- The White House meeting of the President with 250 religious leaders in the East Room, June 17, 1963 (Branch, 833): no entry found; the record to find.
- The President to reporters on Hoover's files on senators, "Boy, the dirt he has on those senators," autumn 1963 (Bradlee, *Conversations with Kennedy*, 228, cited by Branch, 914 n.1). The day to find.
- Robert Kennedy's tongue-lashings of Johnson at interagency hiring meetings, June 1963 (Schlesinger, *Robert Kennedy and His Times*, 360-61, cited by Branch, 813 n.1).
- The President, "How the hell did this happen?", on an airman's march for Birmingham at an Air Force base in South Dakota, May 1963 (Lee White, third oral history interview, 1964, cited by Branch, 807 n.3).
- Stories that Johnson would be sent to Scandinavia during the March on Washington (New York Times, Aug. 5, 1963, cited by Branch, 864 n.2).
- Rockefeller's drop of thirteen points in Gallup's poll after his marriage, May 1963 (Chicago Sun-Times, May 26, 1963, 5, cited by Branch, 789 n.5): the poll's dates.
- Works Branch cites without a card in the catalogue (registered here as study or memoir rows): Lewis, *King: A Critical Biography*; Watters, *Down to Now*; Watters and Cleghorn, *Climbing Jacob's Ladder*; Raines, *My Soul Is Rested*; Silver, *Mississippi: The Closed Society*; Kunstler, *Deep in My Heart*; Meredith, *Three Years in Mississippi*; Wilkins, *Standing Fast*; Roger Wilkins, *A Man's Life*; Farmer, *Lay Bare the Heart*; Abram, *The Day Is Short*; Whitehead, *Attack on Terror*; Viorst, *Fire in the Streets*; Manchester, *The Glory and the Dream*; Powers, *Secrecy and Power*; Allen, *Mayor*; Goreau, *Just Mahalia, Baby*; Buckley, *The Hornes*; Miller, *Lyndon*; C. King, *My Life with Martin Luther King, Jr.*; Breitman, ed., *Malcolm X Speaks*; Corley, "The Quest for Racial Harmony" (dissertation). Cards to make.
- Press figures for a Part III entry (R13): Claude Sitton and Foster Hailey (New York Times), Pat Watters (Atlanta Journal), James Free (Birmingham News's Washington correspondent), Clarence B. Hanson (publisher, Birmingham News), C. A. Scott (Atlanta Daily World); Clark Mollenhoff has a name entry.
- Open runs named: the Pacifica Radio Archive's tapes of 1963 (tapes 0388, 4745a, 4817, 3014); Folkways's "Birmingham, Alabama, 1963: Mass Meeting" (FH 5487) and "Movement Soul" (FD 5486); the Donald H. Smith tapes (State Historical Society of Wisconsin). Access not tested here.

### Kotz, *Judgment Days* (batch 3, Nov. 3, 2026; notes/book-checks/kotz-judgment-days.md)

- The Miller Center's catalogue has recordings for most of the calls Kotz's notes cite (TT, by tape and PNO); not heard.
- The FBI King file (100-106670) and Hoover's Official and Confidential File, as Kotz cites them; the Stokes Committee's and the Church Committee's printed volumes print some (Kotz's notes).
- Steve Horn's log of the Senate's bill, 1964 (Manuscript Division, Library of Congress): many days of April–June 1964 (Kotz, 131–50).
- Kotz's interviews (more than 150 persons, on the record; his interview list, 475–479): not deposited, so far as the book says.
- Belfrage, *Freedom Summer* (1965), cited by Kotz: no card. (Colburn, *Racial Change and Community Crisis* (1985), has one: `w.colburn-racial-change-and-community`.)
- Pages 42–84 and 187–434 read by their dated passages only (chapters 8 to 14): to be read in full (the book-check, "What remains unread").

### Mann, *The Walls of Jericho* (batch 3, second run, Nov. 4, 2026; notes/book-checks/mann-walls-of-jericho.md)

- The Mann edges' pages come from the notes' OCR; a reader with the book should verify a sample against the printed notes, pp. 543–582.
- Talmadge, the Strobers, Watson, Harvey, Goldsmith, Mooney, Viorst, Lord, Friedman, Fleming and Bennett: no cards (`./bib works adopt`).
- The Passed over rows still to be turned into entries under the rules now in force (the book-check, "Resumed, Nov. 3–4, 2026"): pp. 339, 343, 356, 359–64, 369, 375, 381, 385, 387, 393, 397–98, 408, 418–23, 433–37, 443, 448, 450–51, 455, 464, 466, 469, 471–72, 489–98.

### Branch, *Pillar of Fire* (batch 3, Oct. 29 and Nov. 3–4, 2026; notes/book-checks/branch-pillar-of-fire.md)

- Steinbeck to Valenti, July 10 and Aug. 5, 1964, and "Notes and questions for J.V. about LBJ," Valenti Papers, AC 84-57, LBJ Library; Johnson–Steinbeck call, Aug. 21, 1964, Cit. 5111 (Branch 467 n.): communications planning, R7; not entered.
- Roy Cohn's slander suit against King and others over the July 30 statement on Commissioner Murphy (NYT Apr. 13, May 27, June 3, 1965; Branch 423 n.).
- Johnson's public acts of Aug. 3, 1964 (land transfer bill, International Hydrological Decade, the foreign-language editors): the Papers' items to be checked against the calendar.
- Theodore White's CBS *The Making of the President 1964* (Peabody tape 65043): its broadcast date.
- Goldwater's half-hour broadcast on nuclear weapons and his television spending (Edwards, *Goldwater*, 287, 319).
- The White House recordings behind the new entries are open on the Miller Center's pages (each in "To check:"): a listening run would move them to the primary record.
- Part III entries to propose (persons the entries name who have none): James Bevel; Judge Bryan Simpson; Holsted "Hoss" Manucy; Wallace D. Muhammad; Charles Sherrod; Aubrey Williams; Hobart Taylor Jr.; Clarence B. Jones; Harold DeWolf; Eugene Carson Blake; Abraham Heschel; Robert Spike; Harry Belafonte; the Athens Klansmen (Sims, Myers, Lackey, Guest), as defendants (R12). Press figures (R13): Paul Good (ABC), John Herbers (*NYT*), Bill Minor (*Times-Picayune*), John H. Sengstacke (*Chicago Defender*), C. A. Scott (*Atlanta Daily World*), Larry Still (*Jet*).
- The Christian Nationalist State Army's plot against King at Los Angeles, Feb. 24-25, 1965 (SAC, Los Angeles, to Director, Feb. 24, 1965, FK-980, FK-954; LAT, Feb. 27, 1965, 12).
- *Cooper v. Pate* (S.D. Ill.; the Supreme Court's order, 1964): Malcolm X as the State's witness, the trial set for Feb. 22, 1965 (Chicago Tribune, June 8, 1965).
- The Nation of Islam's convention, Chicago, Feb. 26, 1965 (the Epilogue, 601).
- Part III entries to propose: Louis Martin (DNC); Harry Wachtel; Clarence Jones (again); C. T. Vivian; James Bevel (again); Hosea Williams has one; Wilson Baker has one; Archibald Carey; Raymond Sharrieff; Louis X (Farrakhan); Leon 4X Ameer, Talmadge Hayer has one; Jesse Morris; Albert Turner; F. D. Reese; Annie Lee Cooper; Frank Soracco. Press (R13): Eugene Patterson (*Atlanta Constitution*), Richard Valeriani (NBC), Roy Reed and John Herbers (*NYT*), Irv Kupcinet, Les Crane, Gordon Parks (*Life*).
- Head Start's announcement, Feb. 19, 1965: the record (Levitan, *Great Society's Poor Law*, 136); the Papers print no item that day.
- The Nation of Islam: the arrests of Hayer's two co-defendants, Feb.-Mar. 1965 (Goldman, *Death and Life*); Hayer's testimony at the trial, 1966 (ibid., 318-59); the Newark temple wrecked by the police (*Jet*, Jan. 13, 1966, 24-27); the FBI's anonymous mailings on Temple No. 7, 1968 (Magida, *Prophet of Rage*, 105).
- The Los Angeles police's shooting of Ronald Stokes and the Muslims, Apr. 1962, and the trial: not in the calendar (for the reader of *Parting the Waters*); the convictions' days (LAT, Mar. 3, 1965).
- Moses, 1965-68: the summer conference of antiwar activists in New York with Lowenstein (Chafe, 218-20); the Ghana conference, autumn 1965; the "Roots" conference, New Orleans, spring 1966; his induction notice's date; Tanzania's asylum, summer 1968.
- Cager Lee's day: Branch's Aug. 20, 1965, against the examiners' first day, Aug. 10, in the calendar (Owens to Blackwell, Aug. 21, 1965, A/SC146f5; Doar, Fla. St. U. L. Rev., Fall 1997, 14).
- *The Autobiography of Malcolm X*: Doubleday's cancellation and Grove's publication day (Warren, Baltimore Sun, Nov. 16, 1992).
- Part III entries to propose: Wallace D. Muhammad (W. D. Mohammed); Louis X (Farrakhan); Norman 3X Butler; Captain Joseph (Yusuf Shah); J. C. Fairley; J. L. Martin (FBI); Roy K. Moore (FBI, Jackson); Lawrence Byrd; Billy Roy Pitts; Charles Wilson (Laurel); Delmar Dennis; Thomas Tarrants; Kathy Ainsworth; Devours Nix; Cager Lee. Press (R13): Eliot Fremont-Smith (*NYT*); I. F. Stone (*I. F. Stone's Weekly*, *NYRB*); Jack Nelson (*LAT*).

### Branch, *At Canaan's Edge* (batch 3, Oct. 29 and Nov. 3–4, 2026; notes/book-checks/branch-at-canaans-edge.md)

- Birmingham, Jan. 24, 1966: the Attorney General's certification for federal examiners in Jefferson County, Federal Register, January 1966 (cal.1966-01-24.voting-rights).
- Motley's nomination to the Southern District of New York: the day (cal.1966-01.civil-rights-the-executive-2; Washington Post, Jan. 26, 1966, 2).
- Postage from 5 to 6 cents, Jan. 7, 1968: the Postal Revenue and Federal Salary Act of 1967 and its effective day (Branch, 666).
- Patman's bill against bank sales of lottery tickets, Feb. 1968, and the hearing Branch cites (Senate Banking, Aug. 19, 1967) (Branch, 675–76).
- Komer's announcement of Jan. 25, 1968, two-thirds of South Vietnam's people secure (NYT, Jan. 25 or 26, 1968; Branch, 676).
- The FBI's papers of Feb.–Apr. 1968 on King (Parade, Feb. 29; the propaganda of late March; SAC Jackson, Apr. 4): FBI King file, as Branch's notes give them (734–35).
- Johnson at St. Patrick's Cathedral, Apr. 4, 1968, Cooke's installation (Branch, 764).
- The National Guard's drive for Negro members, Mar. 31, 1968 (NYT, Mar. 31, 1968, 1; Branch, 751).

### Kabaservice, *Rule and Ruin* (batch 3, second run, Nov. 4, 2026; notes/book-checks/kabaservice-rule-and-ruin.md)

- Dumont demands that Hughes fire Genovese; Hughes refuses, Aug. 1965 (Kabaservice, 159; the *Times*, Aug. 12, 1965, cited 159 n.163): the day.
- A poll, fall 1967, Johnson two points ahead of Stassen (Kabaservice, 230): the day and the pollster.
- The by-work edges at 51 n.70, 87 n.61, 101 n.20, 172 n.46, 188 nn.133-136 stand a page beside the note's marker; those at 54 n.80, 59 n.110, 83 n.46, 210 n.73 at notes whose marker the text layer does not show: to verify against the book.

### Goldberg, *Barry Goldwater* (batch 3, Nov. 4, 2026; notes/book-checks/goldberg-barry-goldwater.md)

- The Passed over rows marked "a lead" (some forty, 1960-68, each with Goldberg's page and note): the book-check's "Passed over".
- Eisenhower's telephone log, June-July 1964 (Appointment Book Series, Eisenhower Library; Goldberg 200 n.127): an entry a call.
- Goldberg's notes rest heavily on the Barker History Center's Goldwater Collection, the Arizona Historical Foundation's Goldwater Papers (the Alpha File), the Hoover Institution's Kitchel, Brown and Free Society Association collections: none open here.
- Persons named without a name entry: Dan Smoot, Elizabeth Churchill Brown, Jack Stewart, William Saufley, Gregory Shorey Jr.
- The State convention entries of 1964 (Oklahoma, North Carolina, Texas) and Nixon's acceptance (Aug. 8, 1968) await Goldberg's cites.

### Smith, *On His Own Terms* (batch 3, Oct. 29 and Nov. 4, 2026; notes/book-checks/smith-on-his-own-terms.md)

- Miller's election as national chairman, 1961: no entry; the day from the national committee's record (Smith 357).
- Laurance Rockefeller's $30,000 loan to Miller, 1961 (Smith 387 n.): the day.
- Kennedy to Bradlee on Rockefeller and *Newsweek*'s cover (Bradlee, *Conversations with Kennedy*, 74-75): the day.
- cards to make (no card yet, cited in full in "To check:"): Klein, *Lindsay's Promise* (1970); Benjamin and Hurd, *Rockefeller in Retrospect* (1984); Schlesinger, *Journals, 1952-2000*; Hevesi, *Legislative Politics in New York State*; Gordon, *Battery Park City* (1997); Robert David Johnson, *All the Way with LBJ*; *Public Papers of Nelson A. Rockefeller* (a card a year, as the Bulletin's).
- the Johnson-Rockefeller recording of Nov. 9, 1965, 9:15 p.m. (Miller Center, WH6511-05-9147): to hear and cite as the primary record of cal.1965-11-09.states-and-cities-2.
- the Public Papers of Governor Rockefeller (1959-73), cited by Smith throughout as "NR, PP": find a copy; the statement of Apr. 5, 1968 (1968, 1039), the ASNE speech (1968, 1303-08), the postelection press conference (1964, 876).
- Press: Murray Kempton, Victor Riesel, Gene Spagnoli (the *Daily News* at Albany), Jimmy Breslin: Part III entries to propose (R13); Kempton's columns of Nov. 5, 1965, and June 16, 1966, entered.

### Nixon, *Six Crises* (batch 3, second run, Nov. 4, 2026; notes/book-checks/nixon-six-crises.md)

- *Six Crises*, xi–xii: April 1961, Adela Rogers St. Johns's call, Ken McCormick of Doubleday in California the next day, the six crises chosen, the book undertaken. Not entered: the pinpoint test (`is_pin` in `tools/bib/claims.py`) takes no roman folio, so "xi–xii" fails [claims]; a ruling or a fix would let the front matter of any book be cited (*Rights in Conflict*'s "xiii–xiv" is in the same case). The entry would go under Republican Party.
- *Newsweek*'s informal poll of the reporters who covered the campaign, Kennedy 37, Nixon 13 (396): the issue.
- Willard Edwards's letter to Nixon on the coverage (419–20), and Dewey's counsel against decisions for sixty days (423 n.15): the dates.
- Press figures for Part III (R13), with the work that treats them (*Six Crises*, 359): David Lawrence, the columnist; Sam Lubell; Ernest K. Lindley of *Newsweek*; Leon Pearson and Elmer Peterson of NBC. And Whittaker Chambers, who has no name entry (cal.1961-02.elections-1962, cal.1961-07-09.conservative-movement).
- The newsweeklies' forecasts (cal.1960-10-25.elections-1960-6 to -8) and Lubell's election-eve forecast: the issues and the medium.

### White, *The Making of the President 1960* (batch 3, second run, Nov. 4, 2026; notes/book-checks/white-making-of-the-president.md)

- the House Committee on Education's "testing" of the education bill on Mar. 9, 1961 (White, 375): the Digest's rows for March 1961 (`daybook/committees/1961-03.yaml`) show the education hearings on other days; which day White meant.
- the Congress's hearings on the National Purpose, 1960, and the *Times*'s front-page dispatch from Moscow at the year's opening (White, 377): the days.
- John Bartlow Martin and Joseph Kraft as the campaign's "editorial advance" (White, 324): when they joined; Kraft and Martin for Part III (R13).
- the figures of chapter 15 with no series to hold them: the stockpile at the end of 1960, "thirty-five kilomegatons" (372–73, after Hadley, *The Nation's Safety and Arms Control*); the science appropriations of 1960 (379).
- For the merger (not applied: the AP's reading, White's Appendix A, not given): the AP's tabulation of Dec. 17, 1960 (`x.1960-12-17.associated-press-final-tabulation-of-the-presidential`) is a variant of `cal.1960-11-08.elections-1960` unit A (R41).

### Zelizer, *The Fierce Urgency of Now* (batch 3, Nov. 4, 2026; notes/book-checks/zelizer-fierce-urgency-of-now.md)

- Oct. 29, 1963, the Judiciary Committee's vote: 23–11 (*Times*, Oct. 30) against the entry's 20–12; the committee's report.
- Aug. 13 or Aug. 9, 1966, the House's passage of the civil rights bill: the Record.
- The AMA's meeting with Johnson, late June or July 29, 1965: the Daily Diary.
- Not read: pp. 1–2 (chs. 7–9 and the epilogue read in the third run, Nov. 4, 2026; the sixteen cites not located: below, third run).

### Bernstein, *Guns or Butter* (batch 3, Nov. 3–4, 2026, the second and third runs; notes/book-checks/bernstein-guns-or-butter.md)

- The Passed over rows marked "a lead" (the second and third runs).
- Nov. 22, 1966, the Ranch: the fiscal year of McNamara's $20 billion and the deficit's $1.8 and $9 billion (360): Shapley, 367–74.
- Califano's oral histories as Bernstein numbers them (I, XXIV, XL, XLI, LVII) against `x.undated.joseph-a-califano-jr-oral-history` (Mar. 16, Dec. 21, 1988, June 13, 1989): perhaps one series.
- The Kennedy Center act's Statutes cite (`cal.1964-01-23.program`, Check); the Finance Committee's report of Jan. 28, 1964 (S. Rep. No. 830, registered, not read).
- The press, named and passed over: *Congressional Quarterly*'s "Lobbying by Business Key to Passage" (June 1968, 376); a Karachi columnist on Bashir's invitation (1961, 10); the White House reporters on the $101–102 billion figure (Nov.–Dec. 1963, 30).
- Heller to Johnson, Nov. 25, 1963: `x.1963-11-25.heller-to-johnson-case-for-a-101-102` ("Case for a $101-102 billion Budget," GEN-CEA File, LBJ Library; Bernstein 32 n.2d) and `x.1963-11-25.walter-heller-to-lyndon-johnson-nov` (Kermit Gordon Papers, Box 13, "The Tax Bill and Budget Expenditures," JFK Library; Zelizer, *Taxing America*, 202 n.95) may be one memorandum in two files: left apart by the merger (two repositories, the second row's description only the folder's), for a reader with either copy.

### Preston, *The War Council* (batch 3, second run, Nov. 4, 2026; notes/book-checks/preston-war-council.md)

- Preston's interviews (Kaysen, Katzenbach, Bator, McNamara, Hughes, Thomson, 1999) and Joseph Kraft's interviews with Forrestal (Apr. 8, July 28, Aug. 14, 1964), registered `open: not held`: where Kraft's transcripts are (Preston names no repository).
- Forrestal to Bundy and Kaysen, Aug. 18, 1962, and Forrestal to Kennedy, Aug. 28, 1963: in Harriman's papers held privately by Kai Bird (Preston 107 n.17, 124 n.64); Bird's notes may say where they went.
- The Mar. 1965 memorandum of Bundy's for a speech on Kennedy's policy (cal.1965-03.vietnam-support): Preston names no document; Small, *Johnson, Nixon, and the Doves*, 40, and Reeves, 660-61, may.
- (The reader's query on `w.bird-color-of-truth` carrying William Bundy's role line as a note: the card has no note now; the line is not on the card, nor on the Viet. II.H.1 listing.)

### Bird, *The Color of Truth* (batch 3, Nov. 4, 2026; notes/book-checks/bird-color-of-truth.md)

- The Public Broadcasting Laboratory's $10 million (1967), the Bedford-Stuyvesant Corporation's Ford grant (1966), the Southwest Council of La Raza's (1968): the days, from the Ford Foundation's annual reports or the *Times*.
- Forrestal's Kraft interviews (1964) and Joseph Kraft's papers; Bird's "Harriman/Bird Papers" (the Harriman papers held by Bird), where they went.
- I. F. Stone's "Reply to the White Paper": *I. F. Stone's Weekly*, Mar. 8, 1965 (the issue to confirm).
- Kraft and I. F. Stone have no name entries: propose Part III entries (R13).

### Woods, *J. William Fulbright, Vietnam, and the Search for a Cold War Foreign Policy* (batch 3, Nov. 4, 2026; notes/book-checks/woods-j-william-fulbright-vietnam.md)

- The Mount Vernon dinner (Woods 41, "June 11"): the date, against the Public Papers' account of Ayub Khan's visit (July 1961).
- Woods's footnotes: Fulbright to Kennedy, June 28, 1961 (WHOF, box 639, Kennedy Papers); "Memorandum Submitted to Department of Defense," Aug. 2, 1961 (SPF, series 4:19, box 26:1): the memorandum's record for cal.1961-08-02.right-and-the-military.
- Woods, second run: the papers of government on pp. 132-136 (Lodge, Apr. 29, 1966; Rostow to Harriman, Jan. 28; Rostow to Johnson, Apr. 5 and June 1; Harriman to Rusk, May 10; the NSC of May 10 and June 17; Hoover to Tolson, July 1): entries by R8, FRUS 1964-68, IV first where it prints them.
- The Minutemen plot (Woods 125): Brooks's testimony in Kansas City, its day (the *Arkansas Gazette*, Apr. 8, 1966).
- Athan G. Theoharis, *From the Secret Files of J. Edgar Hoover* (1991): no card; a witness row only (Woods 119 n.47).
- The Fulbright Papers (SPF, University of Arkansas), the Marcy Papers (SFRC, RG 46) and the LBJ Library's files Woods cites, item by item in the witness file: the archival copies of the new entries, none read.
- 113 Cong. Rec. 15018 (Senate, June 7, 1967): Fulbright's Pacem in Terris speech as printed, for its day and words.
- Woods's account of Fulbright's questions to Russell (a declaration of war; a million men?): the Record of Feb.-Mar. 1967, the day not found (Woods's page cites Mar. 13, a letter).
- *The Arrogance of Power*'s day of publication (Random House, Dec. 1966).
- Part III entries to propose (R13): William S. White (columnist, *Washington Post*); Martin Agronsky (CBS); E. W. Kenworthy and John W. Finney (*New York Times*, on the Tonkin inquiry); J. Russell Wiggins has one.
- Persons without name entries named in the new entries: Seth Tillman, Carl Marcy's staff (William Bader, Don Newhouse), Ben Grinage, Lee Williams, Cyrus Eaton, Erich Fromm, Martha Gellhorn, Igor Bubnov, David Ness.

### Westmoreland, *A Soldier Reports* (batch 3, second and third readings, Nov. 3–4, 2026; notes/book-checks/westmoreland-soldier-reports.md)

- Westmoreland's message against the Chiefs' proposal on the dependents and the Marines, Nov. 1964 (112): its day; FRUS 1964-68, I.
- The joint planning of reprisals authorized, late Jan. 1965 (115): the cable.
- State's cable to Lodge on pacification, Sept. 1965 (161): FRUS 1964-68, III.
- The defector at Khe Sanh (Jan. 20, 1968) and the strategy conference of Jan. 27 (317-20): the entries, if any.
- Westmoreland's CBS interview with Steve Rowan, Nov. 1967 (231, 234): the day and the broadcast; CBS's archive.
- His press conferences: Saigon, on dissent, after Apr. 1967 (226); the northern provinces, Feb. 1968 (345); the White House lawn, the link-up at Khe Sanh, Apr. 1968 (347): the days.
- Gavin's letter in *Harper's*, Feb. 1966 (129): the issue's pages; read the letter.

### Berman, *Lyndon Johnson's War* (batch 3, Nov. 4, 2026; notes/book-checks/berman-lyndon-johnsons-war.md)

- Fulbright's "sick society" (Berman 60): the speech and its day.
- The second JASON study of 1967 (121-22; *Pentagon Papers*, IV, 116, 224-25): its day; an entry under the air war.
- Johnson's Christmas message, Dec. 24, 1967 (137): the Public Papers.
- Johnson at Dallas, Feb. 27, 1968, the National Rural Electric Cooperative Association (174-75): find or make the entry.
- Kennan at a McCarthy campaign dinner, March 1968 (181): the day and the words.
- Gallup, Mar. 10, 1968, 49 percent "wrong" (185): the Opinion entry.
- Aiken's "declare that we have achieved our objectives" and Marks's exchange with Johnson (202-3): the day of Aiken's remark; Marks's oral history.
- The *Pueblo*: Rusk's "act of war ... cool it," Bucher's confession, the 15,000 reservists, Bates, Church (144-45): their days.
- Rostow at the Tuesday lunch on Tet's news, Wheeler's "mugging" (146): place in the Jan. 30, 1968, lunch's entry; Westmoreland's cable to Sharp (700 dead).
- Enthoven's "Alternative Strategies" (177, *Pentagon Papers*, IV, 556-57): its day.
- Work on SNIE 14.3-67 suspended (76): its day.
- Johnson on NBC and the *Times* (183), "an interview on September 20, 1967": whether the Australian broadcasters' meeting (a Check in cal.1967-09-20.vietnam-2); his remark to Max Frankel.
- Press figures for Part III (R13): Peter Lisagor (*Chicago Daily News*), Russell Baker (*New York Times*), Hedrick Smith, Ward Just (*Washington Post*), Don Oberdorfer (*Washington Post*), R. W. Apple (no name entry found), with this book and Oberdorfer's *Tet!*.
- The CBS-Westmoreland Joint Exhibits and the Lawyers' Brief (passim): where a set is open (the LBJ Library's CBS Subpoena files are cited by case and document).

### The MACV Command Histories, 1964, 1965, 1967, 1968 (batch 3, second runs, Nov. 3–4, 2026; notes/book-checks/macv-command-history.md)

- Annex C of the 1968 volume (the Office of Information and the press, pp. 935-96): its dated incidents (above), to be read off the page images. The 1967 volume's "Press and Public Opinion," 959-69: the Washington meeting on public support (no date given); Westmoreland's instruction that TV crews be escorted (no date given).
- Propose Part III entries for the press figures named here without one: Don Webster (CBS), Osborn Elliott (*Newsweek*), John S. Carroll (*Baltimore Sun*), Alvin B. Webb Jr. (UPI); the History treats each.
- The congressional delegation of Schwengel and Cowger and its complaint to the press (1967 vol., 1201): no date given.
- Westmoreland's "Historical Briefings" (1965: Sept. 4, Oct. 3, 25, 31, Nov. 21) and his Honolulu notebook (Apr. 18, Aug. 20, 1965), cited by the 1965 volume's notes: whether CMH or the LBJ Library holds them open.
- Bob Hope's Christmas tour of 1964 (1964 vol., 20): the troupe's stops; the press.
- Propose Part III entries (K–J Cong. III.J or Viet.) for the press figures the annex treats: Bill Tuohy (*Los Angeles Times*), Donald Kirk (*Washington Star*), Peter Braestrup (*Washington Post*; a name entry wanted), John S. Carroll (*Baltimore Sun*), Helen A. Musgrove (Jacksonville *Journal*), Joseph B. Treaster (*New York Times*), Gene Roberts (*New York Times*), John Wheeler (AP), Everett G. Martin (*Newsweek*).
- The 1968 volume's Annex C, its undated items: Gene Roberts's article on the press and the military; Wheeler's on Khe Sanh; the Schlesinger-Alsop exchange; the *Tampa Tribune*'s editorial of Sept. 30 (983, not read off the page); Clifford's message praising MACV's press work ("nine days later," 970).

### Kotz, *Judgment Days* (batch 3, third run, Nov. 4, 2026; notes/book-checks/kotz-judgment-days.md)

- The Miller Center's recordings of Aug. 1964 that Kotz's notes cite and the series has not heard: Wilkins (Aug. 15), Eastland (Aug. 17, 22, 23), Daley, Reuther (Aug. 1, 9, 17, 21, 24), Wirtz, Humphrey (Aug. 14, 20, 25), Rowe, Hoyt, Jenkins, Russell, Sanders, Wynn, Barr; and of 1964–65: Katzenbach (Nov. 11, Dec. 14, Feb. 5), DeLoach (Nov. 20), King (Jan. 15), Powell (Mar. 1), Humphrey and Russell (Mar. 6), McNamara (Mar. 6).
- *S. Rep. No. 94-755*, Book III (1976), open on the Senate's site: pp. 81, 143–63 print or describe the FBI's papers on King of Oct. 1963–Jan. 1965 that Kotz cites (the report of Dec. 1, Moyers's note, the anonymous letter): to read and cite as the primary record.
- Russell's handwritten notes, Aug. 20 and 25, 1964 (Richard B. Russell Library, University of Georgia); Lady Bird Johnson's diary, Mar. 7, 1965 (LBJ Library).
- Kotz's interviews of this run: Moses, Markman, Edwin King, Victoria Gray Adams, Guyot, Stegall, Patterson, Farmer, Bradlee, Burke Marshall, Graham and Herbers, Vivian, Cotton, Mathias, Hosea Williams, John Lewis, Lee White, Lynda Bird Johnson Robb, Ken Young and Larry Levinson, Christian: not deposited.
- Anne Romaine's interviews (Rauh, Edwin King, Hamer), State Historical Society of Wisconsin: the pages Kotz cites.
- Press figures for Part III (R13): Palmer Hoyt (*Denver Post*), James McCartney (*Chicago Daily News*), David Kraslow (*Los Angeles Times*), Eugene Patterson (*Atlanta Constitution*), Fred Graham and John Herbers (*New York Times*), with Kotz, 212, 239, 248–49.

### Bernstein, *Guns or Butter* (batch 3, fourth run, Nov. 4, 2026; notes/book-checks/bernstein-guns-or-butter.md)

- The fourth run's Passed over rows marked "a lead".
- The 1965 task force report on the cities, printed as appendix 2 of Haar, *Between the Idea and the Reality* (`w.haar-between-the-idea-and`): its pages to read.
- The press, named and passed over: the *Chicago Tribune* and Arthur Krock in the *New York Times* "outraged" at the Motorola ruling (1964, 74: the days); the wire stories on Califano's briefing (1966, 464); Smoot's broadcasts against the bill (1966, 466).

### Shesol, *Mutual Contempt* (batch 3, third run, Nov. 4, 2026; notes/book-checks/shesol-mutual-contempt.md)

- The third run's Passed over rows marked "lead," each with its page; chief among them the days of Feinberg's nomination (1966), Goldman's resignation and Roche's appointment (1966), the Senate doves' meetings (1967), McNamara's memorandum given Kennedy (1967), Christian's memorandum on Wilson (1968), "The People Left Behind" (Sept. 1967), and Johnson at the National Press Club (Jan. 1969).
- Press: Part III entries to propose for Hayes Redmon (Moyers's press office), Fred Panzer, William Connell (Humphrey's aide), Jerry Bruno, Peter Edelman, Jack Newfield (*Village Voice*), Peter Lisagor (*Chicago Daily News*), Richard Harwood (*Washington Post*), Robert Scheer (*Ramparts*), Penn Kimball, Michael Janeway and Elizabeth Drew (*Atlantic*), each with Shesol's pages.
- Bundled entries, for the owner (R17): `cal.1968-03-14.robert-kennedy` holds the meeting with Clifford (Mar. 14) and the announcement (Mar. 16); `cal.1968-04-24.elections-1968` holds Freeman's endorsement and the next day's.

### Kotz, *Judgment Days* (batch 3, fourth run, Nov. 4, 2026; notes/book-checks/kotz-judgment-days.md)

- The Miller Center's recordings this run's notes cite, not heard: Ellington and Katzenbach, Mar. 8, 1965 (8:29, 8:38); Katzenbach, Mar. 11 (10:35); Dirksen, Mar. 18 and Apr. 5; Ball, Apr. 9; Russell, July 19; Marshall, July 7; Califano, Aug. 14 (6:25, 8:09); Long and Sawyer, Aug. 17; McCone, Aug. 18, 1965; Whitney Young, July 5, 1966. Branigin, Aug. 17, 1965, 6:36 p.m. (WH6508.05, PNO 5) is not in the Miller Center's catalogue.
- The Church committee's Book III (S. Rep. No. 94-755) on intelligence.senate.gov: refused here ("Access Denied," Nov. 4, 2026). Its pp. 174, 179–82 print the FBI's papers of Mar. 1968 that Kotz cites.
- The FBI's Levison wiretaps (100-111180) as Kotz cites them (SDLTAP): Feb. 18, Apr. 5, 8, 12, 1967; Mar. 26, 28, 29, Apr. 1, 1968.
- Studies the notes cite without a card: Fager, *Selma, 1965* (1974); Raines, *My Soul Is Rested* (1977); Harwood and Johnson, *Lyndon* (1973); Leuchtenburg, "The Old Farmhand from Dixie," *Atlantic* (Dec. 1992); Roy Young, "Presidential Leadership and Civil Rights Legislation"; "Pottinger" (the Justice Department's review of 1977); Weiss, *Whitney M. Young Jr.*; Stewart Burns, *To the Mountain Top*; Hampton and Fayer, *Voices of Freedom*; Gerald McKnight, *The Last Crusade* (card `w.mcknight-last-crusade`, to read).
- Kotz's interviews of this run: Hirsch, Fauntroy, Goodwin, Forman, Greenberg, Brimmer, Roger Wilkins, Bernhard, Gaither, Mondale, Byrne, Cohen, Ramsey Clark, Height, Marian Logan, Juanita Abernathy, James Lawson, Edward Kennedy: not deposited.
- Press figures for Part III (R13): William S. White (syndicated), Carl Rowan (columnist; his own Part III place as USIA director to check), Renata Adler (*The New Yorker*), Robert Semple Jr. and John Herbers (*New York Times*), Richard L. Lyons and Carroll Kilpatrick (*Washington Post*).

### Fursenko and Naftali, *Khrushchev's Cold War* (batch 3, third run, Nov. 4, 2026; notes/book-checks/fursenko-khrushchevs-cold-war.md)

- Oct. 24, 1962: McNamara's depth-charge rules and Kennedy's worry, from the morning ExComm's tape (Presidential Recordings, III, 191–97): an entry for a reader of the tapes.
- The press: a Part III entry for Warren Rogers (*Herald Tribune*, Pentagon pool), named in cal.1962-10-26.soviet-union, and for Thomas J. Hamilton (*New York Times* at the UN), cal.1962-11-15.missile-crisis-2; both treated by this work (486, 502).

### Bernstein, *Guns or Butter* (batch 3, fifth run, Nov. 4, 2026; notes/book-checks/bernstein-guns-or-butter.md)

- The rows of the fifth run's Passed over marked "a lead".
- The Juvenile Delinquency and Youth Offenses Control Act of 1961: its day and Statutes cite.
- Lampman to Heller, June 10, 1963 (Administrative History of the Council, LBJ Library).
- The poverty hearings' printed volumes (House, pt. 1, pp. 6–7, 64–65, 108–9, 114–15, 146, 184–85, 309, 314, 631–36) and the Record of July 22–23 and Aug. 7, 1964, for the days of Green's, McNamara's and Kennedy's exchanges and Smathers's amendment.
- The Ways and Means hearings of 1963–64 (pt. 2, 644, 650–51) for Annis's day.
- The ABA's agreement (July 11 or later; Cater to Johnson, Aug. 25, 1965).
- The press: Murrow's "Harvest of Shame"; Reston's "Franklin Delano Hoover twist"; Lippmann's 1963 column on Goldwater; Henshaw's "Washington Pipeline" (attached to Spain to Manatos, July 30, 1964).
- Propose a Part III entry for Douglass Cater (White House staff, education and Medicare), who has no name entry.

### Bernstein, *Guns or Butter* (batch 3, sixth run, Nov. 4, 2026; notes/book-checks/bernstein-guns-or-butter.md)

- The rows of the sixth run's Passed over marked "a lead".
- *United States v. Alabama*, 252 F. Supp. 95 (M.D. Ala. 1966): its day.
- The Senate Judiciary's report of Sept. 15, 1965, on the immigration bill (no Digest row found).
- Feighan's and Celler's fight over the joint committee's funds.
- The Commerce Department's highway beauty regulations of 1966–67 (Federal Register).
- The Ford compromise of Dec. 17, 1965 (O'Brien to Califano, Dec. 29, registered).
- The House's wilderness hearings of 1964 (pp. 1205 for Zahniser) and Zahniser's death.
- Johnson's promise to the AFL-CIO, Nov. 18, 1965 (no Papers item that day: the record).
- Propose a Part III entry for Abba P. Schwartz (State, Bureau of Security and Consular Affairs, 1962–66), whose name entry comes from FRUS's lists only, and for Michael A. Feighan (House Judiciary, Subcommittee No. 1), whose comes from the rosters.

### Bernstein, *Guns or Butter* (batch 3, seventh run, Nov. 4, 2026; notes/book-checks/bernstein-guns-or-butter.md)

- The rows of the seventh run's Passed over marked "a lead".
- The McNamara–Webb memorandum on the moon (1961).
- The Berkeley days of Sept. 20–30, Nov. 9, Dec. 4 and 7, 1964, and Jan. 2, 1965.
- Propose Part III entries for the press figures David Wise (*Herald Tribune*), Charles Mohr (*New York Times*), Peter Grose (*New York Times*); and for Hans J. Morgenthau, Louis Martin (Democratic National Committee), Norman Thomas, James Bevel and Allard Lowenstein, named here without name entries.

### Woods, *Fulbright: A Biography* (batch 3, Nov. 4, 2026; notes/book-checks/woods-fulbright.md)

- Pat M. Holt's and Carl Marcy's oral histories (Senate Historical Office, 1980 and 1983): the source of a score of entries here; open on senate.gov? To find and read.
- The Marcy Papers (SFRC, RG 46) and the Fulbright Papers (SPF, Arkansas), item by item in the witness files: none read.
- The Record pages Woods cites and this run did not read (each a Check on its entry): June 27, 1962, 11879; Mar. 1, 1960, 3976-81; Mar. 18, 1964, 5639; Nov. 19, 1963, 22361; Dec. 6, 1963, 23726-28; Dec. 18, 1963, 25032-33; July 23, 1964, 16764; Mar. 21, 1966, 6416; Mar. 25, 1966, 6749-53; Aug. 22, 1966, 20191; Mar. 16, 1967, 7057; Apr. 27, 1967, 11042-43; Aug. 9, 1967, 22126-27; July 13, 1961 (Goldwater).
- The Senate's adoption of S. Res. 191 (Woods: Sept. 20, 1961): its day in the Record.
- Part III entries to propose (R13 and the Names): Pat M. Holt, Seth Tillman, Lee Williams, Jack Yingling, Norvill Jones, John Erickson (Fulbright's staff); Walter Pincus; Doris Fleeson, Holmes Alexander, Clayton Fritchey, Paul Harvey, George Todt (columnists); Dan Smoot, Billy James Hargis, Kent Courtney (radical right); Sol Linowitz; Jim Johnson ("Justice Jim"), Bobby K. Hayes, Winston G. Chandler, Kenneth G. Jones, Charles Bernard (Fulbright's opponents); Bill Darby, Jack Pickens, Witt Stephens (Arkansas); H. L. Hunt; Isadore Hamlin, Maurice Boukstein; R. B. McCallum; John A. Morsell.

### Kotz, *Judgment Days* (batch 3, fifth run, Nov. 4, 2026; notes/book-checks/kotz-judgment-days.md)

- `x.1963-10-28.office-of-director-oct-28-1963` and `x.1963-10-28.note-to-hoover-oct-28-1963` (both O&C file 24, Oct. 28, 1963): perhaps one paper; join them if a reader sees it.
- The Sullivan to Belmont memorandum of Dec. 24, 1963: two rows (FK-NR, Branch; 100-3-116-684, Garrow); Kotz cites the King main file, sec. 7. Likewise Baumgardner to Sullivan, Jan. 8, 1964 (FSC-NR, Branch; FBIMLK sec. 7, Kotz).
- The House Select Committee on Assassinations' hearings, vol. 6, print the FBI's King papers Kotz cites (131–32, 159–61): a printed source to find open.
- The Pottinger Report (1977), its exhibits (Belmont to Tolson, Oct. 17, 1963, exhibit 13).
- Press figures for Part III (R13): Robert S. Allen and Paul Scott (syndicated column).

### Zelizer, *The Fierce Urgency of Now* (batch 3, third run, Nov. 4, 2026; notes/book-checks/zelizer-fierce-urgency-of-now.md)

- The recordings this run names, not heard (Miller Center): Cook, May 14, 1966; Daley, Aug. 16, 1966; Douglas, Oct. 16, 1966; Humphrey, Dec. 31, 1966; Dirksen, Mar. 12 and Oct. 31, 1968; Fowler, Mar. 24, 1968; and those already registered (Wilkins, Goldberg, Wirtz, Reuther).
- Works the notes cite without a card: Watson, *Lion in the Lobby*; Gould, *Grand Old Party* (2012); Mathias and Morris, "Fair Housing Legislation," *Cityscape* (1999); von Hoffman, "Let Us Continue" (2009); Hulsey, *Everett Dirksen and His Presidents*; Matusow, *The Unraveling of America*; Hayward, *The Age of Reagan*; Gould, *1968*.
- Press figures for Part III (R13): Ben A. Franklin, Gene Roberts, John Herbers (*New York Times*); Philip Potter (*Baltimore Sun*); Edwin Dale (*New Republic*, *Times*); Lyn Shepard (*Christian Science Monitor*).

### Bernstein, *Guns or Butter* (batch 3, eighth run, Nov. 4, 2026; notes/book-checks/bernstein-guns-or-butter.md)

- The rows of the eighth run's Passed over marked "a lead".
- The Hirshhorn act's Statutes cite (Nov. 7, 1966).
- The Social Security hearings of 1967 (Senate Finance, Aug. 22–Sept. 26), for Robert Kennedy's and Wiley's days.
- Stanton's talk with Cater on the receiver tax (1967).
- The Feb. 27, 1968 meeting at Rusk's dining room.
- Propose Part III entries for Ripley, Stevens, Hirshhorn, Keeney, Heckscher, George Wiley, Elizabeth Wickenden, Maurice Donahue (no name entries).

### Sorensen, *Kennedy* (batch 3, third run, Nov. 4, 2026; notes/book-checks/sorensen-kennedy.md)
- The days of the leads in the third run's Passed over (Sorensen gives none; the calendar of the month to be read for each): Kennedy's order changing the *Fortune* writer's Air Force post (316 n.3); the sessions with Luce and the *Time* study (317); the publishers' committee of May 1961 (321); the news-contact restrictions of Oct. 1962 and the rule for aides (321); the USIA polls' release (322); the state-by-state White House luncheons with editors (327); Ellis's plan to see the Pope on church shelters, 1961 (613); Teller's $50 billion shelters (615); the shelter booklet toned down, Dec. 1961 (616); the Republican leadership seminars, Jan. 1962 (324); the news conference of Apr. 3, 1963 on Khrushchev's standing (555); Neustadt's Skybolt study, 1963 (569).

### Fursenko and Naftali, *"One Hell of a Gamble"* (batch 3, second run, Nov. 4, 2026; notes/book-checks/fursenko-one-hell-of-a.md)
- Schlesinger to Kennedy, May 3, 1961 ("Kennedy has lost his magic," POF, 102 n.2); U. A. Johnson's memorandum of Mar. 16, 1962 (157 n.26); the six low-level flights authorized Oct. 23, 1962 (250); the CIA's halt of Mongoose, Oct. 28, 1962, 4:30 p.m. (Harvey's chronology of Nov. 14, 1962, 288 n.98); the Marine battalion from El Toro, Oct. 21, 1962 (244): to enter from their records.
- Kennedy's Cuba economy request and Goodwin's economic-warfare proposal, Sept. 1961 (143 n.47–48): the days.
- The press: Frank Holeman (*New York Daily News*, Nixon's beat and the Bolshakov channel; the work treats him at 110–12, 249, 275): a Part III entry; he is named in the new entries of Apr. 29–30, 1961, but not in Names. Paul W. Ward (*Baltimore Sun*?), his article of early December 1963 on a right-wing plot (348): the day and paper.

### Thomas, *Robert Kennedy* (batch 3, third run, Nov. 4, 2026; notes/book-checks/thomas-robert-kennedy.md)
- McManus to Helms, Nov. 5, 1962 (Thomas, 235 n.): its matter.
- McMillan's 48-page memorandum on Sinatra, 1961-63, RFK Confidential File (Thomas, 173 n.): undated.
- Undated in Thomas, to date from the sources his notes give: Corbin in West Virginia (94); Singleton at Houston and Graves at St. Louis (99); Sinatra's investigator's report on Nixon (107); the extortion schemes (108); the Keogh stairway argument (113); "an attorney general we can't fix" (114); the Treasury's eavesdropping course (118); the Georgetown police "academy" (142); Ball's Zanzibar memorandum (143); JM/WAVE's cost (151); Robert Kennedy and Harvey (151-52); Guantánamo supplies for an underground (178); Abdullah and the Hotel Theresa (178); the Dunbar High pool (185); the Hickory Hill seminars (188); Tretick's pictures (190); the denials to editors on Monroe (192); the FBI's test of the Russians' wine (208); the tally of the ExComm (217); the CIA's stand-down of sabotage (234); Artime's bases in Guatemala, Costa Rica and Nicaragua, 1963 (238).
- The press figures without a name entry whom this run names or enters: Sander Vanocur (NBC), Murray Kempton, Marguerite Higgins (*New York Herald Tribune*), Peter Maas (*Saturday Evening Post*), Frank Holeman (*New York Daily News*), William Haddad (*New York Post*), Warren Rogers (*New York Herald Tribune*): proposed for Part III.
- Thomas's interviews (some ninety persons) are not deposited: every such witness is open. The Stein and Plimpton oral histories (STOH) and the Senate Historical Office's (SHO) are named but not read.

### Novak, *The Agony of the G.O.P. 1964* (batch 3, third run, Nov. 4, 2026; notes/book-checks/novak-agony-of-the-g.md)
- Press figures for Part III entries (R13), each named by Novak: Willard Edwards (7), Paul Duke (99), Gould Lincoln (103), Robert C. Albright (236), Jack Bell (34, 211), Cabell Phillips (104, 132, 216, 226), Felix Belair Jr. (259), Warren Weaver Jr. (147), Leo Egan (70), Alan L. Otten (295, 430), Richard Dougherty (403), Jack Steele (401), Samuel Lubell (379), Mervin Shoemaker (375), Joseph A. Loftus (436), James Burnham (355), Murray Kempton (450).
- Party figures the calendar names and Part III lacks (K–J Cong. III.K or Opp. III): Wirt Yerger, Tony Smith, Victor Johnston, Bert Teague, Stewart Lamprey, William Loeb, Doloris Bridges, Ione Harrington, Charles Barr, Tad Smith, Tom Fairfield Brown, William Keisling, Craig Truax, Walter Alessandroni, Robert Mullen, Paul Grindle, David Goldberg, Alexander Lankler, Mary Scranton, Charles Carpentier, Bruce Chapman, Harry O'Donnell, Fred Young, Jean Tool, Mort Frayne, Charles Moore, Houston Flournoy, Joseph Martin Jr., Edwin Durno, Howell Appling, Robert C. Albright.
- Gallup figures Novak gives that the calendar's poll entries do not match: Rockefeller 43, Goldwater 26 before the remarriage, Goldwater 40, Rockefeller 29 after (148); Romney 13, 16, 18 (161); Lodge 42, 36, 28 (380); June 6, 1964 (441). Gallup's releases to place them.
- Goldwater's school-tax bill of 1961, put in the Record by a colleague (33–34 & n.2): its day in the Record.
- Rockefeller's letters and wire on long-term foreign aid financing, 1961 (70): the House vote's day.
- Javits's protest on the Senate floor against "The White Man's Party?" (195 n.13): the Record, June–July 1963.
- The undated rows of Passed over marked "lead," each with its page.

### Sorensen, *Kennedy* (batch 3, fourth run, Nov. 4, 2026; notes/book-checks/sorensen-kennedy.md)
- The Senate resolution of thirty-four for an atmospheric ban, May 1963 (the Record; 729); the Republicans' statements on the test ban: Jackson, Dirksen and Halleck, June-Aug. 1963 (736-37); LeMay's and Power's testimony, and Strauss, Burke, Radford and Twining against the treaty, Aug. 1963 (739); the Air Force Association's stand (739); the Harris poll on the treaty (737); Nixon's attack on the wheat sale, Oct. 1963 (742); Gallup's "peace party" (745); Barnett's telegrams of Oct. 1962 (707); the NSC's attendance (Robert Kennedy, Sorensen) after the Bay of Pigs (644); a thread for the United Nations (the report of Nov. 20, 1963, 1963 Pub. Papers 880, has none).
- Defense (602-36): McNamara's ninety-six questions, Mar. 1961 (604); the Strike Command (606); the bill on the Chiefs' tenure, 1963 (607-08); the Office of Emergency Planning and Ellis's judgeship, 1962 (614); the shelter booklet and the shelter bill of 1962 (615-16); the Chiefs on resuming tests, Feb. 1961, the June panel, the early August order (618; FRUS VII); the reactions of Peking, Tass, Young Americans for Freedom and SDA to the resumption, Mar. 1962 (624); the magazine interview of Mar. 1962 on first use (627 n.3); the green berets, Farm Gate and Jungle Jim, the Special Group (Counterinsurgency), 1961-62 (632-33).

### Thomas, *Robert Kennedy* (batch 3, fourth run, Nov. 4, 2026; notes/book-checks/thomas-robert-kennedy.md)
- Van Kirk's account (263 n.; Hersh, 406-07): Robert Kennedy fed Baker material to the Rules Committee's Republicans, 1963; O'Donnell denies.
- Courtney Evans's memorandum of June 25, 1963, and Hoover's of Nov. 7, 1963 (Thomas, 444-48): their matter; the FBI's files to read where released (the Mary Ferrell Foundation, the FBI's Vault).
- the White House telephone logs, Oct. 25-29, 1963 (JFKL), and Robert Kennedy's own logs (RFK Papers): every call Thomas lists is an entry once read.
- the Drew film of June 10-11, 1963 ("Crisis: Behind a Presidential Commitment," ABC; Thomas's "Kennedy v. Wallace: A Crisis Up Close"): its days and scenes, if a copy or shot list is open.
- Thomas's undated scenes of 1965-66 to date from the papers his notes name: Johnson's "divine retribution" to Salinger (Dallek, *Flawed Giant*, 136); Kennedy's lunch with Rowland Evans, Feb. 1966; the Vietnam trip called off in Feb. 1966 (Kraft STOH).
- proposed for Part III (R13): Murray Kempton (the *New Republic*, "Pure Irish," 1964), Clark Mollenhoff has an entry; Andrew Glass (*Saturday Evening Post*), James Horan and Dom Frasca (*Journal-American*), William Beggs (*Miami News*).

### Thomas, *Robert Kennedy* (batch 3, fifth run, Nov. 4, 2026; notes/book-checks/thomas-robert-kennedy.md)
- Johnson to Katzenbach, "God, it just murders Bobby and Jackie both" (Thomas, 331; Shesol, 362): the call's day, perhaps a recording of Jan. 1967.
- the LBJ appointment calendars and telephone logs of May 18 and 23, 1968 (Thomas, 475), for the Pearson and DeLoach entries.
- John Bartlow Martin's Campaign Journal and memoranda (Martin Papers, Library of Congress), cited by page (Thomas, 470-76): Indiana's days, the "Local Talking Points," the ministers' price in San Francisco.
- cards to make (R53): David Halberstam, *The Unfinished Odyssey of Robert Kennedy* (cited at 107, 157, 204, 206); Manchester, *Controversy and Other Essays in Journalism*; Reich, *Financier*; McCarthy, *Up 'Til Now*; Lester and Irene David, *Bobby Kennedy*; Salinger, *P.S.*; O'Brien, *No Final Victories*; Rogers, *When I Think of Bobby*; Cronin and Kennedy, *The Riverkeepers*. Registered as witnesses meanwhile where cited.
- Thomas's undated scenes of 1966-68 to date from the sources his notes name: Daley's "M-O-N-E-Y" to the White House (Lemann, 122-29); the Ford grant of $750,000; Fay's manuscript (Myrick Land Papers, Boston University); Ginsberg in Kennedy's office (Schlesinger, 819); Kennedy and Paul VI, June 1966 (Schlesinger, 749-50); the Billings threat of 1966; Meany's "jitterbug"; the Oakland Black Caucus; the Queens boss; Buddy Young in Memphis; Dutton's Goldwater file for Johnson, 1964.
- proposed for Part III (R13), where no entry is: Jimmy Breslin, Richard Harwood (*Washington Post*), Warren Rogers (*Look*), Jayne Ikard (*Newsweek*), Martin Nolan (*Boston Globe*), Hays Gorey (*Time*), Joseph Kraft, Jack Newfield (*Village Voice*).

### Wells, *The War Within* (batch 4, Nov. 5, 2026; notes/book-checks/wells-war-within.md)

- the witness `x.1965-04-14.bundy-to-johnson-left-wing-student-protest` (Wells, for cal.1965-04-14.students) may be one memorandum with `x.1965-04-14.mcgeorge-bundy-to-johnson-further-peace`: read both citations against the LBJ Library's file and join them by `amend:` if one document.
- Hershey's revocation of the student deferments of thirteen of the Ann Arbor sit-in, after Oct. 15, 1965 (Wells, 57, undated): the Selective Service's records or the *Times* for the day.
- The FBI's letter on Morse approved by DeLoach, Mar. 3, 1966, its contents censored (Wells, 69): the FBI's released files on Morse.

### Ralph, *Northern Protest* (batch 4, Nov. 5, 2026; notes/book-checks/ralph-northern-protest.md)

- Katzenbach's call to King on the marches and Douglas's race (183): undated; LBJ Library.
- Carmichael's "a sham" on the 1966 bill (175): undated.

### Gibbons, *The U.S. Government and the Vietnam War* (batch 5, Nov. 6, 2026; notes/book-checks/gibbons-u-s-government-and.md)

- the ten White House briefings of members, Feb.–Mar. 1965 (III, 128): each one's day (Transcripts of Vietnam Briefings, LBJ Library); cal.1965-02.vietnam-congress-2.
- Cotton's endorsement, Mar. 1965, 111 Cong. Rec. 4743 (III, 140 n.34): its day.
- the Speaker's Committee's trip and its meeting with Johnson, July 1966 (IV, 351): their days (112 Cong. Rec. 15364–76, 16688–91).
- others in Congress on the Buddhist crisis, May 1966, 112 Cong. Rec. 10666–12105 passim (IV, 319 n.16): speakers and days.

### Anderson and Pickering, *Confronting the Color Line* (batch 4, Nov. 5, 2026; notes/book-checks/anderson-confronting-the-color-line.md)

- Feb. 1963, Daley "reportedly" hangs up on Willis (107): undated and unsourced in the text; the note (4.8, *Chicago Defender*, Feb. 2–8, 1963) to read.
- Late July 1966, Archbishop Cody asks a conference with King and Raby (222): the day not given.
- Summer 1965, Daley's appeal, "with tears in his eyes," to the South Shore Commission (159): undated.

### Young, *An Easy Burden* (batch 4, Nov. 5, 2026; notes/book-checks/young-easy-burden.md)

- Louis Martin's meeting of the Negro publishers with Johnson at the White House against King's stand on the war, 1967 (Young, 430). Look: the Daily Diary for 1967; Louis Martin's papers; with Garrow's lead on Louis Martin's call to Young, April 1967 (States and cities, Garrow, *Bearing the Cross*).
- Young's meeting of Southern Negro ministers in Atlanta on the war, 1967 (Young, 432). No day.
- Walter Fauntroy's anonymous callers on the FBI's transcripts of King's conference calls: on the Nobel lecture, late 1964 (317), and on the war and the Goldberg meeting, 1965–67 (432). Look: the FBI's King file.
- Herbert Jenkins's warning to Martin Luther King Sr. that Hoover was out to get his son; the false fire call at Edwina Smith's apartment (316–17). No dates.
- Press (R13): propose a Part III entry for John Herbers of the *New York Times*, with Young, 316, and `cal.1965-01.press-and-broadcasting`.

### Peirce, *The Great Plains States of America* (batch 4, Nov. 5, 2026; notes/book-checks/peirce-great-plains-states-of.md: its Leads, and the rows of its Passed over marked "a lead", where Peirce gives the year only, or less)

- Symington from hawk to dove, 1966–67 (35): undated.
- Cannon and Hayden on where conferences sit; the appropriation bills held three months, 1962 (37): undated; the Record, spring–summer 1962.
- Cannon's death; Hungate succeeds, 1964 (37): Peirce gives the year.
- The Senate Ethics Committee clears Long; *Life*: "whitewash," 1967 (43): undated.
- Johnson's pardon of Lawrence Callanan, 1964, and the Steamfitters' $50,000 to his campaign (Peirce 64): the pardon's day, the Pardon Attorney's register.
- Hughes about to endorse Kennedy before Los Angeles, 1968 (97): undated.
- Senator Young of North Dakota denounces the Birch Society, early 1960s (166): undated.
- Case's death, 1962 (181): no entry found; the day from the Record.
- Pearson succeeds Schoeppel, 1962 (227): no entry for the appointment.
- Landon goads the administration on the trade bill and rounds up Midwestern votes, 1962 (229): undated.
- Landon and Norman Thomas on a SANE platform in New York, 1960 (229): the day.
- Kerr's $99,600 from savings-and-loan men during the tax bill, by Baker's testimony at his trial, 1962 (255): undated.
- Albert's heart attack, 1966 (256): the day.
- Billie Sol Estes arrested, 1962 (282): the day (the calendar has his affair in May 1962).
- Yarborough's minimum wage bill through the Senate, 1966 (304): not matched to an entry.
- Padre Island National Seashore, 1962 (317): the act's day.
- The Trinity River project authorized, 1965 (330): the act.
- The Viva Kennedy clubs, 1960 (361): undated.
- The Civil Rights Commission's hearing in San Antonio, 1968 (362): the day.
- The bracero program's end; González its chief opponent, 1964 (364): the day.

### Peirce, *The Mountain States of America* (batch 4, Nov. 5, 2026; notes/book-checks/peirce-mountain-states-of-america.md)

- The regional: the Federation of Rocky Mountain States formed, 1966 (24); WEST formed by the investor-owned utilities, 1964 (21): the days.
- Space: Martin Marietta's $280 million Mars contract, late 1960s (34): the day (NASA's Viking contract).
- Mansfield, "according to some accounts," the reason Kennedy chose Johnson for the ticket (119): unattributed.
- John King's reported $250,000 to Nixon's 1968 campaign (35): no date or source.

### Taylor, *Swords and Plowshares* (batch 4, Nov. 6, 2026; notes/book-checks/taylor-swords-and-plowshares.md)

- The after-action critique of the Bay of Pigs in the President's sitting room, Taylor presenting for the Cuba Study Group; Kennedy: "Well, at least nobody got mad" (192). Undated (after June 13, 1961). Where to look: the President's appointment book, July 1961; FRUS 1961-63, X.
- Kennedy's own suggestion to infiltrate the brigade in detachments of 200 or 300 (193). Undated, before Apr. 17, 1961. The Taylor board's records (Operation Zapata).
- Kennedy's directive that colonels eligible for brigadier general rotate through Vietnam; the police academy for Latin America (202). Undated, 1962. The Special Group (CI)'s minutes.
- Kennedy to the Chiefs on the test ban, Taylor and the Chiefs as a group (286). Undated, summer 1963. FRUS 1961-63, VII.
- The Chiefs' luncheon for Lodge before he went to Saigon (294). Undated, summer 1963. Taylor's appointment book, NDU.
- The visits of Mountbatten, Foertsch and Miller to the Chiefs, 1962-63 (284). Undated.

### Wofford, *Of Kennedys and Kings* (batch 4, Nov. 6, 2026; notes/book-checks/wofford-of-kennedys-and-kings.md)

- Kempton's two columns of 1968 (`cal.1968-03.press-and-broadcasting-2`, `cal.1968-06.press-and-broadcasting`): the paper and the day; Kempton has no name entry (R13: propose one, the works treating him: Wofford, 442; Branch; proposed above too, under Smith, *On His Own Terms*).
- The Michigan group's notes of the Georgetown breakfast, May 1960 (`cal.1960-05.elections-1960-nomination-3`): where kept (Mildred Jeffrey's papers, Reuther Library, perhaps).
- Wofford's memorandums and letters to the President, 1960–62: Wofford Papers, JFK Library, not read.
- The Senate Foreign Relations hearing on the Peace Corps Act, 1961, Shriver's testimony on his return (274): govinfo.

### Zaroulis and Sullivan, *Who Spoke Up?* (batch 4, Nov. 5, 2026; notes/book-checks/zaroulis-who-spoke-up.md)

- The Fort Hood Three, *Mora v. McNamara* (1967): the case's papers and the Supreme Court's denial (Douglas dissenting), to be read for `cal.1966-06-30.draft`; Zaroulis and Sullivan, 87.
- The Second International Days, Boston and South Boston, Mar. 1966: the days of the arrests and the courthouse beating, from the *Times* of Mar. 26, 1966 and *Time*, Apr. 8, 1966 (the book's notes), for the two Boston entries.
- Muste with Hồ Chí Minh at Hanoi, Jan. 1967 (101–02), undated in the book; Jackie Robinson's criticism of King, Apr. 1967 (109); Business Executives Move for Vietnam Peace's announcement, Feb. 1968 (153); Church's *Ramparts* interview, Dec. 1964 (27): undated; another source needed.
- Press (R13): propose Part III entries for James Wechsler (*New York Post*) and Christopher Jencks (*New Republic*), if none is held; the book names them.

### Cohen and Taylor, *American Pharaoh* (batch 4, Nov. 6, 2026; notes/book-checks/cohen-american-pharaoh.md)

- The hearings of the House Committee on Banking and Currency (1961, the housing bill) and of the House Committee on Education and Labor (1964, the Economic Opportunity Act; Apr. 1965, the war on poverty in Chicago): the days of Daley's testimony and of Lynward Stevenson's.
- Press (R13): Jack Mabley (*Chicago's American*) and Lois Wille (*Chicago Daily News*, *The Nation*): propose for Part III, with this book; Mike Royko (*Chicago Daily News*), proposed with it and Royko's *Boss*, has an entry (1968 III.O).

### Graham, *The Uncertain Triumph* (batch 4, Nov. 5–6, 2026; notes/book-checks/graham-uncertain-triumph.md)

- Keppel sworn in as Commissioner of Education at the White House, Frankfurter too ill to give the oath (43): no day. Where: the Public Papers or the *Times*, Dec. 1962.
- The Price task force's evening with Johnson after its report, Johnson talking of Vietnam (89, from Redford and Blissett, *Organizing the Executive Branch*, 189): no day.
- Michel's letters to the White House for the names of the education task force; White to Cater, "you guys have created yet another monster"; Cater: "Nuts!" (70; EX FG 600, container 363, LBJ Library): no days.
- Howe's testimony before Yarborough's and Pucinski's subcommittees on bilingual education, 1967 (156–57): the days in the printed hearings (254 n.49, n.51).
- Gardner to Hill against S. 428's ethnic terms (158; n.d., EX LE/FA 2, LBJ Library): no date.
- Morse's complaint of 1968: $6.489 billion authorized, $3.791 billion asked; "the value of the life of one American Boy against the lives of a number of Viet Cong" (190–91, from *CQ Almanac 1968*, 493): the day, in the Record.
- Johnson's Cabinet-level committee on tuition costs, 1967 (147): no date.
- Keppel's encouragement of Carnegie and Ford money for Tyler's Exploratory Committee on Assessing the Progress of Education, 1965 (206): no month.
- Johnson's rejection of revenue sharing, 1966 (255 n.3): no month.
- Moyers's lists of ideas "under consideration," 1964 (57; Moyers file): undated.
- Cater's reminders to Johnson to see Gardner (258 n.5; Cater files): undated.
- Press (R13): propose Part III entries for Marjorie Hunter and Fred M. Hechinger (education) of the *New York Times*, the *Times*'s education coverage being treated by this book as a voice.

### Whalen and Whalen, *The Longest Debate* (batch 4, Nov. 5–6, 2026; notes/book-checks/whalen-longest-debate.md)

- Kennedy's request to Celler to stall the bill until the tax bill was out of Ways and Means (22–23): undated (summer 1963).
- Mansfield and Kennedy on Title II, "You've got to get it done" (18, Mansfield's oral history): undated (June 1963).
- Kennedy to a black leader, "The issue could cost me the election" (18, Sorensen, 502): undated.
- A secret poll of June 1963, the President's popularity from 66 to below 50 percent (18–19): undated, unsourced.
- Halleck's silence through the House debate; Arends: a conference "would tear ourselves apart" (107): undated.
- Mansfield to Burke Marshall after the literacy bill's defeat, 1962: "You'll never get a civil rights bill with a Democratic president" (130): undated.
- Robert Kennedy and Mansfield on the timing of cloture, and Johnson's cession of the day-to-day to Justice (130): undated, early 1964 (cited on `cal.1964-01.civil-rights-bill-2`).
- Humphrey's persuading Johnson and Mansfield to take the farm bill first (136): undated, February 1964.
- Udall's talks with the western Senators on cloture (178): undated, May 1964.
- Johnson's call to Russell the night of Nov. 22, 1963 (206, an unidentified clipping): its words not given.
- Pickets at McCulloch's house in Piqua, "Is Bill McCulloch anti-white?" (228; photographs in the family's papers): undated, after July 1964.
- Press (R13): propose Part III entries for Roger Mudd (CBS), William Small (CBS's Washington bureau), Andrew Glass (*New York Herald Tribune*), Holmes Alexander and Joseph Kraft (columnists), Martin Agronsky (NBC), May Craig (*Portland Press Herald*), Cecil E. Newman (*St. Paul Recorder*): the book treats each as a figure in the bill's course (149–51, 196, 46, 146, 140).

### Beschloss, ed., *Taking Charge* (batch 4, Nov. 5–6, 2026; notes/book-checks/taking-charge.md)

- The prologue's calls on Manchester's *The Death of a President*: to Katzenbach (Dec. 6, 1966; Jan. 25, 1967), Fortas (Dec. 16, 1966), Kintner (Dec. 20, 1966) and Moyers (Dec. 26, 1966) (11 n.4). The book runs Johnson's remarks together without saying which call holds which: the recordings (the Miller Center's catalogue for those days) would date each.
- Press (R13): press figures the book treats in exchanges with Johnson, for Part III entries where none exists: Marshall McNeil (Scripps-Howard), Walker Stone (Scripps-Howard), Gould Lincoln (*Washington Star*), Isabelle Shelton (*Washington Star*), Frances Lewine (AP), Marianne Means (Hearst), Doug Cornell (AP), Tom Collins (*Newsday*), Louis Kohlmeier (*Wall Street Journal*), John Barron (*Washington Star*); the publishers John S. Knight (*Miami Herald*), Houston Harte (*San Angelo Standard-Times*), Amon Carter Jr. (*Fort Worth Star-Telegram*), Paul Miller (Gannett), John Jones (*Houston Chronicle*); and Henry Luce, Clare Boothe Luce, Katharine Graham, Frank Stanton.

### DeBenedetti and Chatfield, *An American Ordeal* (batch 4, Nov. 5–6, 2026; notes/book-checks/debenedetti-american-ordeal.md)

- The CIA's report of Nov. 15, 1967, reprinted in full in DeBenedetti, *Peace and Change* 9 (Spring 1983), 35–39 (205 n.9): an open copy would let the entry's quotations be read off the document; a "Made public" line for the owner to weigh.
- Press (R13): the press figures the book treats with no Part III entry: François Sully (*Newsweek*, Saigon), Jack Newfield (*Village Voice*), Max Lerner (*New York Post*), Calvin Trillin (*New Yorker*); *Christian Century* and *Commonweal* as voices (R13's "two works" test). Homer Bigart, Neil Sheehan, John Chancellor and David Brinkley have name entries.

### Bernstein, *Guns or Butter* (batch 5, ninth run, Nov. 5–6, 2026; notes/book-checks/bernstein-guns-or-butter.md)

- Kennedy's remark on the poor (92): undated; Schlesinger's account of his thinking no act. The remark's day.
- Jenkins and O'Brien at the Gridiron dinner, "earlier that year" (134): no month.
- Javits to Johnson, Jan. 27, 1964 (162): the note names it, the text does not give its matter.
- Califano to the Army, 1962 (318): a year only.
- Duesenberry to Califano, Dec. 7, 1966 (570 n.3): its matter not stated.
- Reuss's guidepost hearings, Aug. 1966: no Digest row found by the word.
- The rat extermination bill, Dec. 1967: its day and vote.
- The Cape Cod slicks and the York River spill (287; 1966, a year only): the days.
- Finance's report on H.R. 15414 (Mar. 15, 1968): the report's number.

### Smith, *On His Own Terms* (batch 5, Nov. 6, 2026; notes/book-checks/smith-on-his-own-terms.md)

- The IRS's inquiry into Ronan, 1962 (Smith 378, undated; Ronan and Corbin, AI).

## Foreign

- The fourteen points' release by the State Department, Jan. 7, 1966 (*Bulletin*, Feb. 14, 1966, 225): an entry of its own?

- Meeker's memorandum on the legality of the United States' part in Vietnam (State's Legal Adviser, *Bulletin*, Mar. 1966) is in daybook/opinions.yaml only: a pointer from the Senate Foreign Relations Committee's Vietnam hearings of Mar. 1966.

- The war in the field (patch `inbox/2026-10-22-vietnam-field.yaml`, thread Vietnam: Operations), leads left by the drafting agent, Oct. 22, 2026:
  - Long Tân, Aug. 18, 1966: not entered; Carland names only McNeill, *To Long Tan* (1993). The Australian official history and the Australian War Memorial's records are the places to date and count it (awm.gov.au answers, Oct. 23, 2026; McNeill not open on archive.org: not read).
  - Vietnamese forms not verified, so written plain or left out: the hamlets of Dai Do (Apr. 30-May 2, 1968; written "the Dai Do hamlets", with a Check), Ho Bo Woods (Crimp, left out), Long Nguyen (Ông Thành, left out), Ca Lu (Khe Sanh's closing), Ngok Tavak, Dak Seang. Ấp Bàu Bàng's province (Bình Dương?) not tagged: no coordinates found. Suối Tre and Ấp Gù are written with marks the sources (Rogers prints Suoi Tre, Ap Gu) do not give: check them against a Vietnamese source.
  - Primary records for the field entries without one (the audit's list): the MACV Command Histories (Texas Tech: www.vietnam.ttu.edu answers once the intermediate certificate its server omits, InCommon RSA Server CA 2, is supplied, Oct. 23, 2026; the Virtual Vietnam Archive, vva.vietnam.ttu.edu, then asks a captcha: closed; no MACV Command History of 1964–68 on archive.org, MACVSOG's of 1971–72 only; again 05:2x UTC: the search page a captcha, "Validation request"; CINCPAC's Command Histories, 1962–69, on archive.org only as the National Security Archive's extracts, `us-china-intel-CI01561` and the like, 4–5 pp.), the units' after-action reports and the Marine command chronologies (NARA, series NAID 6160409, page images, open), CHECO reports: open on archive.org as DTIC's copies (184 items, `DTIC_ADA…`, title "Project CHECO Southeast Asia Report"; 58 dated before 1969: Plei Me, Silver Bayonet, Harvest Moon, Masher/White Wing, Hawthorne, Attleboro, Thayer/Irving, Paul Revere/Sam Houston, Dak To, Niagara, the Tet offensive, Delaware, Rolling Thunder, Arc Light, The War in Vietnam for 1965, 1966 and 1967). Used for Plei Me and Feb. 24, 1965 (patch `reopen-foreign-2`); the rest not read against the entries. The *Bulletin* and the daybook's Thursday briefings not searched for them.
  - Starlite (`cal.1965-08-18.vietnam`, Aug. 18-24): split the landing (Aug. 18) from the end (Aug. 24) once the end's record is read (Shulimson, *U.S. Marines in Vietnam, 1965*). The other proposed splits and re-threadings were made Oct. 23, 2026 (Ia Drang: X-Ray and Albany; Cedar Falls, Junction City, Đắk Tô, the DMZ of July 22, 1966).
  - The air war: tonnage by country and month is in CACTA's load fields (LTONS, LCLAS), but the subroutine DLTNS that converts them is not in NARA's documentation read (137.1DP.pdf); the other CACTA series (NAID 634496, the 1976 accession, bimonthly files) may fill the eight missing months (Aug. 1966; July, Nov. 1967; Mar., Apr., July, Nov. 1968). Thayer, vol. 5, prints the Report's monthly sorties for more months than were read (pp. 217-299, the monthly "Aircraft Sorties and Losses"); and the U.S. aircraft lost by month (the same articles) are not yet a row.
  - The Pentagon Papers (NARA, 2011): three parts carded (IV.C.5, IV.C.6.a, IV.C.6.b: `w.def-u-s-viet-rels-iv-c-6-b`, read for Program 5's approval, Aug. 10 and 14, 1967, patch `reopen-foreign-2`); the other forty-four not. IV.C.6.c and IV.C.10 are the next for the field: NARA's copies answer (Oct. 23, 2026; nara-media-001.s3.amazonaws.com/arcmedia/ research/pentagon-papers/Pentagon-Papers-Part-IV-C-6-c.pdf, -10; IV.C.7.a too), their title pages read: IV.C.6.b, *U.S. Ground Strategy and Force Deployments: 1965–1967*, vol. II, *Program 5*; IV.C.6.c, vol. III, *Program 6*; IV.C.10, *Statistical Survey of the War, North and South: 1965–1967*. Card each as IV.C.5's (`w.def-u-s-viet-rels-iv-c-5`) when an entry first cites it (a card nothing points to draws a warning).

- The *Department of State Bulletin*, vol. 59 (July 1-Dec. 30, 1968, nos. 1514-1540): no open copy reached, so the daybook's Bulletin list stops at June 24, 1968 (`tools/daybook/make_bulletin.py`). HathiTrust holds it in full view (msu.31293008121893 July-Sept., msu.31293008121901 Oct.-Dec., mdp.39015077199605, coo.31924070261031; catalog API, Oct. 22, 2026) but its pages are bot-checked here; archive.org has only the volume's semiannual index (`sim_department-of-state-bulletin_july-01-december-30-1968_59_index`: a concordance by subject and person, no titles, with the issues' pages); Google Books not reached (the API's daily quota spent); state.gov refused (403). A person in a browser can read the HathiTrust copy; the owner could allow babel.hathitrust.org, or an archive.org scan may appear (search `departmentofstat59`). Tried again Oct. 23, 2026: babel.hathitrust.org a Cloudflare 403 (the catalog API answers); archive.org's `departmentofstat*` items stop at vol. 58 and resume with vol. 61 (`departmentofstat611969unit`), no vol. 59; Google Books' API 429 (quota); state.gov 403 (AmazonS3). Again at 05:1x UTC: the same on every count (archive.org's `departmentofstat5*`/`6*` items, 29, hold vol. 58 and vol. 60, not 59).
- The *Bulletin*'s issue indexes not in the archive.org copies (a leaf missing or unreadable): July 1, 1963; Sept. 6 and Nov. 22, 1965; July 18 and Nov. 28, 1966. The semiannual indexes (archive.org's `sim_` items, open) list their items by subject and page; the HathiTrust copies have the issues (bot-checked, Oct. 23, 2026).
- The *Bulletin*'s check lists of press releases (each issue's index page: number, date, subject) could date the items whose page prints no single release (now filed by the issue's date): matching a subject to an item is fuzzy; not done.
- Military aid cut off to allies trading with Cuba, Feb. 18, 1964: not verified.
- The Rhodesian election, May 7, 1965: not entered.
- China's nuclear test by missile, Oct. 27, 1966: no verified source.
- Israel's raid on Samu, Jordan, Nov. 13, 1966: not entered; no thread fits.
- Johnson and Díaz Ordaz at the Amistad Dam, Dec. 3, 1966: no bibliography to hand.
- Galbraith, "Exit Strategy," *Boston Review* (2003): sources disagree on the issue.
- Đoàn Thêm's chronicles: the catalogues' years conflict.
- Denis Warner's articles of 1974–75 on the fall of Diệm: not confirmed.
- Peter Dale Scott's essay in the Gravel edition of the *Pentagon Papers*: pages not confirmed.

- The OAS Charter's Protocol of Buenos Aires: the Senate's consent, Apr. 10, 1968 (75–0), the ceremony of Apr. 23: left out, the U.S.T. and U.N.T.S. cites not verified.

### The span splits (the spans agents, Oct. 20–21, 2026)

- 1960: Katanga's secession; Discoverer XIII; the East German pass rule; Lumumba's escape; Eqbal's resignation; Cuba's nationalization of Oct. 24: the records. Yun's and Chang's elections (Aug. 12, 19); Boun Oum's investiture; the Dominican break (Aug. 26); the San José walkout and vote (Aug. 28–29); the Act of Bogotá (Sept. 12 or 13): the days.
- 1961: Mohamed V's death; Syria's recognition; the Soviet veto on Kuwait: the records. Dillon's pledge at Punta del Este; the legs of Johnson's trip; Talbot's assurance to Lebanon's ambassador: the days.
- 1962: the Dryden–Blagonravov talks in New York: the record.
- 1963–65: the East African mutinies, Jan. 1964; Tshombe's return, June 1964; the recognitions of Iraq and Syria, Feb.–Mar. 1963; the Hard Surface statement, June 29, 1963: the records. Faisal's answer to Bunker (Mar. 1963; FRUS 1961–63, XVIII, docs. 180–181); Kim Chong-p'il's departure, 1964; Mansur's speech of Oct. 31, 1964; Gromyko's "insulting," May 1965; who saw de Gaulle, Dec. 31, 1965: the days. Robert Kennedy in South America, Nov. 10–30, 1965: the stations. `cal.1965-12-17.india-and-china-food`: the Food subthread's bibliography.
- The peace offensive's January 1966 stations (Harriman with Tito, Jan. 1; Tokyo by Jan. 8; Humphrey back, Jan. 3; FRUS 1964–68, IV, docs. 7, 12): entries wanted in `jan66.yaml`.
- 1966: the Luxembourg adjournment, Jan. 17–18; State's Nigeria statement, Jan. 27; the day Masher was renamed (Carland 203); Humphrey's stops; Fairbank's day (Mar. 10); Humphrey's words on *Meet the Press*, Mar. 13; Subandrio's arrest; Johnson's congratulations to Aref (FRUS 1964–68, XXI, doc. 180, dated May 17); Kỳ's claim on Đà Nẵng; Lodge's words of May 30; the first self-immolation (May 29); the Huế consulate burned; the relief of Nhuận and the removals of Đính and Trí Quang; the Senators' appeal on prisoners (signers); the DMZ ground operations authorized (July 30); Johnson's arrival in Thailand (Oct. 27 or 28); the Freeman team's report (FRUS ed. note, Nov. 14); Smith's cabinet rejecting *Tiger* (Dec. 5); Britain's request to the Security Council (Dec. 8).
- Places the map could not set (no coordinates in Wikipedia): Chấp Lễ and Chánh Hòa, the Flaming Dart barracks (`cal.1965-02-07.vietnam`, `cal.1965-02-10.vietnam`); Xóm Bàng and Quảng Khê, the first Rolling Thunder targets (`cal.1965-03-02.vietnam`; Wikipedia's Quảng Khê is a commune in Đắk Nông); Route 15, the Ranch Hand road (`cal.1962-01-13.vietnam`). The Flaming Dart and Rolling Thunder studies; the Army Map Service sheets.
- The Struggle Movement's Vietnamese name (the subthread "Vietnam: Buddhist Uprising"; Wikipedia gives "Military-Civilian Struggle Committee" and, for the events, "Biến động Miền Trung"): Topmiller, *Lotus Unleashed*; Pham Van Minh, *Vietnamese Engaged Buddhism*.
- 1967: stations lost in the splits, to be entered again: Alliluyeva's arrival, Apr. 21; Talbot and Pattakos, Apr. 28 (FRUS 1964–68, XVI, doc. 282); Hill 875, Nov. 23. Also: the "letter of Jan. 27" of Mar. 2 (FRUS dates it Jan. 21); de Gaulle's and Brussels's texts; Rostow's "intermediate strategy" memorandum of May 22; Trinh and Burchett, Jan. 28; Hanoi's rejection, Mar. 27; Pennsylvania's visas refused, Aug. 21 and 31.
- 1968: the Moscow protocol's signing (Aug. 26 entered); the Prague troop treaty's signing and ratification; Ellsworth and Dobrynin (Dobrynin, *In Confidence* 186–87); Kissinger's NSC plan approved at Key Biscayne; Richardson's paper; Peru's seizure of IPC; the second wave in Saigon (May 25); Pegasus reaching Khe Sanh: the days.

### Gibbons, *The U.S. Government and the Vietnam War* (Oct. 21, 2026)

Events Gibbons treats that the calendar lacks, not entered: no record reached and linked. His page, then his source.

- The Kennedy Library's papers (Mansfield's memoranda, the leaders' meetings below; Fulbright's memorandum, under the Bay of Pigs and Cal. I): jfklibrary.org refuses this environment (Cloudflare, 403; Oct. 23, 2026, 00:2x, 00:56 and 05:14 UTC). No other open copy found: FRUS 1961–63 (the daybook's FRUS rows for those days) prints none of them; archive.org holds only stray items of the Library's (`jfknsf-328-003-p-0001`, NSAM 2; perma.cc captures of a few of its pages); the Wayback Machine is refused by this environment's egress policy. A person in a browser.
- `cal.1965-02-18.vietnam`: the Record's pages (Gibbons prints 2146 ff., not possible after 2869 on Feb. 17). `cal.1965-01-15.vietnam`: Gibbons prints vol. 110 for McGovern's speech.
- Parts I and IV: read from the owner's copies, Oct. 24–28, 2026 (inbox patch `2026-10-24-book-gibbons`; `notes/book-checks/gibbons-u-s-government-and.md`). Still not found open: archive.org's GPO microfiche collection has Parts II and III only. The Part I card `w.gibbons-u-s-government-and-1986` to be folded into the main card.
- Part IV (Oct. 28, 2026), not entered (no day, or no record reached): Stennis's speech, about Dec. 8, 1966; Javits's shift (*Times*, Feb. 13, 1967); House Armed Services with Rivers and Halleck, early Feb. 1967 (the day); Mansfield's Senate speech on the UN, Aug. 1967 (113 Cong. Rec. 21636; IV, 916); the Moyers–Rostow letters, Sept. 11 and 15, 1967 (IV, 907–08); the IVS resignations, Sept. 19–20, and Luce at State, Oct. 9, 1967 (IV, 904); Morton at the White House after Sept. 27, 1967 (the day); Symington's proposal, Oct. 3, 1967 (113 Cong. Rec. 28090–91); O'Neill's *Star* story and his meeting (the days); the Vint Hill Farms group, Oct. 1967; Rostow and Rusk on Mansfield's resolution, Oct. 26–27 (IV, 919: the days unclear); Wheeler to Westmoreland, JCS 9298, Oct. 31, Dec. 6 and Dec. 23, 1967 (IV, 931, 939–40; CMH, Westmoreland Papers); Westmoreland at the White House dinner for House Democrats, Nov. 16, 1967 (IV, 897 n.: the transcript from tape, LBJ Library); William Bundy to Rusk, Nov. 30, and Kohler, Dec. 2, on JCSM-663-67 (IV, 935); the Bermuda conference, Dec. 1–3, and Freedom House's Asian scholars, Dec. 20, 1967 (IV, 893–94 n.); Rostow and Vann, early Dec. 1967 (IV, 908; Sheehan, *Bright Shining Lie*, 700–701: the day); JASON's bombing study, Dec. 1967 (IV, 940); the CIA's follow-ups on the peace movement, Dec. 21, 1967, and Jan. 5, 1968 (IV, 871 n.); Johnson's "Salute to the President" remarks, Oct. 7, 1967 (1967 Pub. Papers 909; IV, 906), not yet an entry.

### The Bay of Pigs lead-up (the audit of Oct. 21, 2026)

- No primary record yet: Kennedy and Fulbright on the Mar. 30, 1961 flight (`cal.1961-03-30.cuba`; the Kennedy Library's POF; Schlesinger, *Thousand Days*); *La Hora*, Oct. 30, 1960, and *The Nation*, Nov. 19, 1960 (not read; the page); the start of training in Guatemala.
- The Times's cuts of Apr. 6, 1961, not checked against Clifton Daniel's text (June 1, 1966).
- The year of the FRUS 1961–63, X–XII microfiche supplement (cited without one).
- Not entered: the Oct. 31, 1960 cable for an assault force of at least 1,500 (a CIA message, by the National Security Archive's chronology); whether Dulles briefed the President-elect again on Nov. 29, 1960; Eisenhower and Kennedy on Cuba, Dec. 6, 1960 (Gleijeses, 26; for `cal.1960-12-06.transition-and-staff`); the Joint Staff told and the working group formed, Jan. 11–13, 1961 (FRUS X, doc. 16); the JCS team at Retalhuleu, Feb. 24–27 (doc. 56); the Revolutionary Council's announcement in New York, Mar. 22 (by the chronology); the meetings of Apr. 5 and 6 (docs. 83, 84); Esterline and Hawkins at Bissell's house, Apr. 8; Hawkins's cable of Apr. 13 (Taylor, par. 34); Kennedy's approval of the landing, midday Apr. 16 (Taylor, par. 37); the prisoners, about 1,200 (no source read); earlier releases of Schlesinger's memoranda of Feb. 11 and Apr. 5.

### Oil (the oil agent, Oct. 21, 2026)

- The posted price of Arabian light: entered (sources/oil-world.yaml, oilworld.py; Oct. 22, 2026) from the *Oil and Gas Journal* (archive.org, open, June 1959-Dec. 1961 only) and two CIA memoranda (June 1968, Mar. 1971). Left: the day of Esso Export's restoration in September 1960 (the Journal, Sept. 19: "last week"; `cal.1960-09-12.oil` carries a Check); the other companies' cuts of Aug. 10-19, 1960 (Shell, BP, Mobil, CFP, Getty: the Journal, Aug. 22, 62, and Aug. 29), not entered; Venezuela's postings after Dec. 1961 and any change in them (the Journal's weekly table; the 1962-69 issues not open: a library, or HathiTrust in a browser; archive.org has the annual indexes of 1962-65 open, `sim_oil-gas-journal_1962_60_index` and the like, which give the tables' pages, not the tables); OPEC's *Annual Statistical Bulletin* and the Energy Institute's workbook still bot-checked here (opec.org, energyinst.org: Cloudflare 403, Oct. 23, 2026).
- The world table a year: built (oilworld.py). Left: proved reserves by country for 1962-68. The *Journal*'s year-end tables of those years are not open; the Minerals Yearbook's country chapters (vol. IV, 1963-68, on archive.org) cite them by issue and page country by country ("Oil and Gas Journal, V. 62, No. 52, Dec. 28, 1964, p. 106"), and could be read for the main producers. No open series today counts crude by country in barrels for the 1960s.
- OPEC's conferences after Geneva (June 1962) and the royalty-expensing settlement of 1964 (FRUS 1964-68, XXXIV, doc. 190 recounts it): not entered; nor the Eleventh Conference's Resolutions 71 and 72 (doc. 190). *OPEC Official Resolutions and Press Releases, 1960-1980* is on archive.org, borrow only.
- The 1967 embargo's other days: Saudi Arabia's stop (June 6–7; FRUS gives Yamani's line, not the order), Libya's announcement (June 7), Boumediene's call for a year's cutoff (June 19), the Arab foreign ministers at Kuwait (June 17), Libya's quiet resumption to West Germany (Aug. 9): in FRUS 1964–68, XXXIV, docs. 233, 239, 243, 263; not entered.

### The *Bulletin* and *Current Documents* (the printed-record agent, Oct. 21, 2026)

- Kennedy's and Khrushchev's letters of Oct. 22–25, 1962 (FRUS 1961–63, VI, docs. 60–64; XI, doc. 44): private, and printed in the *Bulletin*, Nov. 19, 1973, 635–639 (FRUS's source notes). No calendar entries for them; each would carry "Made public: [[w.department-of-state-bulletin]], Nov. 19, 1973."
- The MAYFLOWER message (`cal.1965-05-12.vietnam`; FRUS 1964–68, II, doc. 293): its text in *Current Documents, 1965*, 868–869. When it was first made public not read; then a "Made public:" line.
- Johnson's reply to de Gaulle, Mar. 22, 1966 (`cal.1966-03-22.europe-and-the-alliance-france`; FRUS 1964–68, XIII, doc. 146): in *Current Documents, 1966*, 321–323. Whether released at the time not read.
- *Current Documents*' years of publication (the cards' `year`), from FRUS's bibliographies: 1956's "1957" (FRUS 1964–68, XX, alone), 1957's "1961" (a range, "1957–1967 ... 1961–1969"), 1965's "1969" (FRUS 1964–68, II, alone). Check on the volumes' title pages; no open copy found (HathiTrust's catalog search bot-checked here; archive.org's `americanforeignp0000vari`, dated 1958, lends only, its volume not named in its record; Oct. 23, 2026).
- The *Bulletin*, vol. 59 (July–Dec. 1968): no copy on archive.org but the index; 52 of FRUS's citations unlinked. HathiTrust holds it in full view (catalog only from here).
- `departmentofstat4461unit` (Apr.–June 1961) and `departmentofstat581968unit` (Jan.–Mar. 1968): both are read in `sources/dsb-pages.json` (no `unread`). archive.org/download still answers 500 for their text files (Oct. 23, 2026), but the item's own data node serves them (`https://ia600903.us.archive.org/<dir>/<file>`, `d1` and `dir` in the item's metadata): a rerun of `make_dsb_index.py` that fails so could fetch from there. Their issues' covers not found (no `leaf`): Apr. 10 and May 8, 1961; Jan. 1-Mar. 18, 1968.
- FRUS's own misprinted *Bulletin* citations, flagged Check in `daybook/printed.yaml` (28): e.g. "November 19, 1962, pp. 646–649" (FRUS 1961–63, XI, doc. 91) and "November 19, 1963" (VI, doc. 69), both for Nov. 19, 1973.
- The *Bulletin* as a daybook list (`daybook/bulletin/`): 1962 done (40 of 53 issues' indexes read); 1956–61 and 1963–69 remain (`python3 tools/daybook/make_bulletin.py YEAR`); 1962's issues of Mar. 26, June 25, Aug. 6, Sept. 3, 17, 24, Oct. 1, 8, 22, Nov. 12, 26, Dec. 24, 31 without an index read (cover not found, or no page numbers).

### The war's dead and strength (indicators/war-*.yaml; tools/indicators/make_war.py)

- The milestones as announced (the 1,000th, 10,000th, 20,000th, 30,000th American dead), for calendar entries in the thread Vietnam, dated by the record: not entered, no record read. The figures printed then put the crossings of the hostile dead (from Jan. 1, 1961) about early Nov. 1965 (267 through 1964; 1,369 in 1965), mid-May 1967 (6,644 through 1966; 9,480 through April, 10,713 through May, by the *Southeast Asia Analysis Report*, Oct. 1967), the second half of March 1968 (16,022 through 1967; 20,891 through Mar. 31, 1968, *Statistical Abstract*, 1968) and about mid-Dec. 1968 (30,614 through 1968, *Statistical Abstract*, 1969); a Thursday release follows each. Read: the *Times* the Friday after (TimesMachine; nytimes.com and TimesMachine refuse this environment, DataDome) or the DoD release. Tried here: the University Daily Kansan (digital.lib.ku.edu, open, OCR; Sept.-Dec. 1965 carries no weekly figures; its spring 1967 and 1968 and fall 1968 batches not found by id), the Michigan Daily, CDNC, the Battalion (TAMU), the UNI repository (bot-checked or refused), govinfo's search of the bound *Congressional Record* (works with DEMO_KEY, then rate-limited; a key would serve: members inserted the weekly figures). Oct. 23, 2026: nytimes.com still DataDome (403); govinfo's DEMO_KEY spent again within minutes.
- The weekly announced dead and strength (the "then" columns by month): the Thursday releases as the *Times* printed them, Jan. 1965-Jan. 1969, about 210 issues; only Jan.-Sept. 1967 (deaths) is read, from the *SEA Analysis Report*.
- MACV's month-end strength (the "today" column by month): the MACV Command Histories (Texas Tech's Virtual Vietnam Archive: a captcha, Oct. 23, 2026); the *SEA Analysis Report*'s deployment articles, Dec. 1966-Dec. 1968, give MACV's preliminary strength at irregular dates (Thayer, *A Systems Analysis View*, vol. 2, pp. 131-167, DTIC ADA051609).
- The *Statistical Abstract*, 1969, prints 14,500 for the forces at the end of 1962 ("1961-1962" column), against 11,300 in the 1967 and 1968 editions and the DoD's table of 1974: Check the column's meaning.
- Deaths by province of South Vietnam (DCAS field 28, casualty province): a map a year beside the Indochina maps (tools/bib/vnmap.py, another agent's).

### The enemy and the allies, the war table (tools/indicators/make_war_forces.py; the war-table agent, Oct. 22, 2026)

- MACV's order of battle month by month as carried before Oct. 31, 1967 (the old format, militia and cadre counted): only its October figure is read (Thayer, vol. 2, p. 8). The MACV monthly OB summaries and command histories (Texas Tech, refused here). The 1965 rows of the new format's first vintage (Thayer, vol. 8, p. 24) are too faint in the DTIC copy; Aug., Sept. and Dec. 1967 there partly (Check in the rows). Jul.-Dec. 1968 monthly: not found.
- Enemy killed (body count) by month, 1965-68, and 1965's total: not found open (the OSD SEA Statistical Summary's table; Thayer, *War Without Fronts* (1985): archive.org lends it; another copy there is a private upload, not a library's, and not used). Found Oct. 23, 2026, by year: Thayer, *How to Analyze a War Without Fronts: Vietnam, 1965-72*, *Journal of Defense Research*, ser. B, vol. 7B, no. 3 (ARPA, 1975), open on archive.org from the Library of Congress (`howtoanalyzewarw00thay`), table 51 (p. 847: Check the page), "VC/NVA deaths from hostile action" in thousands, from OASD(C)'s *Southeast Asia Statistical Summary*, table 2: 1965, 35; 1966, 56; 1967, 88; 1968, 181. Not entered (a later figure, rounded to thousands: `make_war_forces.py`'s enemy-killed rows). The quarters of 1968 as printed add to 180,958 against the year's 180,966P (Thayer, vol. 1, p. 123).
- Retrospective enemy figures: *Victory in Vietnam* (`w.vietnam-victory-in-vietnam`, the owner's copy read Oct. 23, 2026; patch `book-victory`) gives Hanoi's own counts, not entered as indicator rows: men sent down the trail, 7,664 in 1961 (456 n.26), over 40,000 by the end of 1963 since 1959 (115), almost 9,000 in 1964 (127), almost 50,000 in 1965 (170–71), 81,000 replacements in 1967 (466 n.13); full-time forces in the South 25,000 (1961), 40,000 (1962), 70,000 (1963) (459 n.41), 166,248 (1965) and 219,640 (1966) (191), but 204,000 at the end of 1966 and 278,000 at the end of 1967 (211): the book's two figures for 1966 disagree. For the war table's "later" columns, if wanted. Hanoi's statement of April 1995 on its losses (as the wire services reported it) not read.
- Hanoi's decisions entered from *Victory in Vietnam* alone (Feb. 25, 1961; Sept. 1961; Dec. 6, 1962; the Ninth Plenum, Dec. 1963; Sept. 1964; the Eleventh Plenum, Mar. 28, 1965; the Twelfth, Dec. 27, 1965; the Tet planning, June, July, Oct. 1967, Jan. 1968): no primary record reached. The resolutions in English: the Vietnam Documents and Research Notes series and the Pike collection (Texas Tech's Vietnam Center); Lien-Hang Nguyen, *Hanoi's War*, and Asselin, *Hanoi's Road to the Vietnam War*, treat the Ninth Plenum and the Tet resolutions (read Oct. 24, 2026: their pinpoints in `inbox/2026-10-24-book-asselin-nguyen.yaml`; the resolutions themselves still not reached). "Made public" written as the Hanoi edition of 1988 with a Check: an earlier printing may exist.
- Phước Thành, Sept. 17–18, 1961 (`cal.1961-09-17.vietnam`): the capital's name (Phước Vĩnh?) not verified, so not written and no `place:` tag; add it to the gazetteer with Wikipedia's coordinates and tag the entry.
- From *Victory in Vietnam*, not entered: Bàu Bàng, Nov. 12, 1965, the 9th Division against the 1st Infantry Division's 3d Brigade (160–61; the American record: Carland); the sapper raids on Chu Lai, Aug. 1965, and the Metropole, Dec. 1965 (161); a 12-day sweep of Củ Chi by almost 10,000 Americans, early 1966, unnamed (177, 463 n.4: perhaps Crimp, which the entry `cal.1966-01-08.vietnam-operations` dates Jan. 8–14; not cited there); the rocket attacks on Đà Nẵng air base, Feb. 22 [27?], 1967 (202), and on the base the history calls 241, Mar. 6–7, 1967 (200); Hồ Chí Minh's appeal of July 17, 1966 (182); Nam Bắc, Laos, Jan. 12–27, 1968 (213–14, the year misprinted 1967); Headquarters 500 for Military Region 4, Oct. 28, 1968 (226).
- RVNAF strength by service for 1965 and 1966 (Collins gives none) and quarterly before 1966: Thayer, vols. 6-7 (DTIC ADA039315, ADA051612), downloaded, not read page by page. RVNAF killed by month 1966: the months as read add to 9,459 (OSD) and 11,933 (J-1) against the printed 9,469 and 11,953 (Thayer, vol. 8, p. 212; the earlier table of Dec. 1967, p. 209, would settle the faint digits).
- Infiltration: CINCPAC's series (Thayer, vol. 2, p. 79) not taken; the months' later revisions after Sept. 1969.
- The order-of-battle dispute, for calendar entries: the meetings in Washington of August 1967 (named in FRUS 1964-68, V, doc. 314); Adams's protests and memoranda as his memoir dates them (*War of Numbers*, not open); the leak of the CIA's figures in the *New York Times*, spring 1968 (FRUS 1964-68, VI, doc. 202; the article not read); CBS's "The Uncounted Enemy" (Jan. 23, 1982) and *Westmoreland v. CBS* (1984-85) as "Made public" (Adler, not open); whether the Pentagon Papers print any of it; Westmoreland's press briefing of Nov. 22, 1967 (place, transcript) and whether MACV's briefing of Nov. 24 was to the press.
- The war table's day: the Thursday of the weekly casualty releases is the plan's (Oct. 20, 2026), not verified against the papers (TimesMachine refused). Jan. 1969's figures (their first Thursday, Feb. 6, past the calendar) are not shown.
- Armed Forces Day: Eisenhower's proclamation for 1960 not read; Proclamations 3399 (1961) and 3655 (1965) name the third Saturday of May "in each succeeding year", so no yearly proclamation is looked for; govinfo's Federal Register search was rate-limited (DEMO_KEY; again Oct. 23, 2026). APP's proclamations of Jan.-May 1960 in the daybook run 3331-3349 without a gap and hold none for Armed Forces Day: 1960's may have had none; the *Federal Register* of Mar.-May 1960 would settle it.

### The Johnson Plan (Middle East: Johnson Plan; the Johnson Plan agent, Oct. 22, 2026)

- Johnson's reappointment: FRUS 1961–63, XVII, doc. 166 n. 3 gives Jan. 18, 1962; the PCC's twentieth report (A/5337, para. 12) gives Mar. 2. Entered Jan. 18 with a Check (`cal.1962-01-18.middle-east-johnson-plan`); the PCC's records or U Thant's cable of Jan. 24 (circular telegram 1315) may settle it.
- The studies' pages on the plan not read: Gazit, Spiegel, Little ("Making of a Special Relationship"), Ben-Zvi (*Decade of Transition*), Bass (*Support Any Friend*), cited on `cal.1961-08-21.middle-east-johnson-plan` from their cards. archive.org's copies of Gazit and Ben-Zvi (presidentkennedy00gazi, decadeoftransiti0000benz) are borrow-only. A study of the plan itself not found in the catalogue; look for one (and Johnson's papers, Carnegie Endowment).
- Stations not entered: Johnson's draft proposals to State, July 17, 1962, and the talks of July 19–28 (FRUS XVIII, doc. 9); Harman's protest to Feldman and Talbot, Sept. 13 (doc. 48); Rusk's "Next Steps," Oct. 4 (doc. 67); Rusk, Talbot and Feldman with Kennedy, Nov. 28 (doc. 105); Barbour's refugee talks with Ben Gurion, Mar. 1963, and Rusk's memorandum of Mar. 28, 1963 (docs. 166, 201).
- The PCC's report of Dec. 7, 1962 (A/5337) is said by FRUS (XVIII, doc. 111 n.) to be printed in *Current Documents, 1962*, 757–760: the pages not seen. Johnson's draft report of Jan. 1963 and the plan's papers (FRUS's microfiche Supplement, the Arab-Israeli compilation) not read.
- The UN Digital Library's search answers 202 with an empty body here (still, Oct. 23, 2026); documents.un.org's `api/symbol/access?s=SYMBOL&l=en&t=pdf` gives the PDFs.

### Armed forces a year, and the estimates of the Soviet forces (forces/; the forces agent, Oct. 22, 2026)

- The Secretary's posture statements, fiscal 1963–69 (McNamara's, Feb. 1962 to Jan. 1968: the "fiscal year 1963–1967 defense program" and the rest), are open on archive.org, history.defense.gov's declassified copies mirrored (`RobertSMcNamaraFiscalYear19631967DefenseProgramand1963DefenseBudgetFebruary141962`, `...19641968...1964...`, `...19651969...`, `...19661970...1966Defense`, `...19671971...`, `...19681972...`, `...19691973...`; the House Armed Services copy of 1966 a duplicate): the strategic and general purpose forces, the divisions, NATO, by fiscal year, actual and programmed. Their OCR is rough and some tables are excised: to be read off the page images, not the text (Oct. 23, 2026). For the Armor, Annual Reports and world-table leads below.
- Armor: no open source found for the Army's tanks and armored vehicles in inventory, or its divisions by type (armored, mechanized, infantry, airborne, airmobile), 1960–68. The Secretary of Defense's *Annual Report* and the posture statements print the divisions by type (history.defense.gov, refused here; HathiTrust full view, bot-checked); the Army's *Green Book* and CMH's lineage volumes (history.army.mil, refused) the rest. Oct. 23, 2026: both hosts AkamaiGHost 403 again; the Annual Reports of fiscal 1961-68 are not on archive.org (DTIC's there begin with fiscal
  1979) nor found on govinfo. govinfo does hold, open, the OSD Historical Office's *The McNamara Ascendancy, 1961-1965* (GOVPUB-D-PURL-gpo58482) and *McNamara, Clifford, and the Burdens of Vietnam, 1965-1969* (GOVPUB-D-PURL-gpo58528) and CMH's *Advice and Support: The Middle Years* and *Combat Operations: Staying the Course* (GOVPUB-D114-...): later histories whose appendices may give the divisions and forces by year, not read. Again 05:14 UTC: both AkamaiGHost
  403. Open on archive.org: CMH Pub 60-7, Wilson, *Armies, Corps, Divisions, and Separate Brigades* (1999; `cmh-pub-60-7-armies-corps-divisions-and-separate-brigades-by-john-wilson`), each division's lineage and its reorganizations (the ROAD and airmobile conversions by date): a count by type and year could be compiled from it (later, not printed then); Wilson's *Maneuver and Firepower* (1998) lends only. The posture statements (above).
- Ships by type, 1966 and after (carriers, cruisers, destroyers, submarines, amphibious, auxiliaries, active fleet): NHHC's "U.S. Ship Force Levels" (history.navy.mil: its server omits its intermediate certificate, DigiCert Global G2 TLS RSA SHA256 2020 CA1; supplied, the site answers 404 with an empty body (AWS) to every path, Oct. 23, 2026; the Wayback Machine refused the connection the same day; again 05:2x UTC, the intermediate supplied: 404, empty body, awselb, the root included; the Wayback Machine "Blocked by egress policy"; no copy of the tables on archive.org by title). The *Statistical Abstract*'s class table ends with June 30, 1965 (1966 ed., table 373); Jane's by type for 1967–68 is in the world table.
- Navy and Marine aircraft by type: the Abstract printed them to Jan. 1, 1962 only (1965 ed., table 362; then withheld); the Navy's own inventory (the *Navy Aircraft* statistics) not found open.
- The SecDef *Annual Reports*, fiscal 1961–68: missiles on alert, Polaris boats at sea, bombers by type, as published then. Not open here (history.defense.gov refused; not on archive.org or govinfo, Oct. 23, 2026; again 05:14 UTC, Akamai 403; archive.org's title search finds DoD's Annual Reports from fiscal 1979 only). The posture statements (above) give much of the same, as classified then.
- The U.S. warhead stockpile, 1962–68, as the government released it: DoD's fact sheet of May 3, 2010 (defense.gov and open.defense.gov refused; state.gov's later fact sheets refused or down; Oct. 23, 2026: defense.gov, open.defense.gov AkamaiGHost 403, media.defense.gov 403, state.gov 403; again 05:14 UTC, the same; no copy on archive.org by title). Only DOE's 1994 table (totals to 1961) and FAS's series via Our World in Data are in.
- U.S. strength by country: DMDC's own Sept. 30 reports (309A) for 1957–68 were not reached; the figures are troopdata's transcription. Oct. 23, 2026: DMDC's site answers (its page API, `dwp/api/page?pageId=27`), but its historical files by State and country begin with fiscal 1996 (`historical.zip`); 1957–68 are not there. The printed reports (the Comptroller's) would settle them; the 1968 rows marked "e/" in it.
- The world table, then: NATO's Annual Review country chapters and force tables, the Defence Planning Committee's papers, MC documents, force goals (archives.nato.int: connection reset Oct. 22; on Oct. 23, 2026, at 00:33 and 01:17 UTC, every path, the uploaded PDFs included, answers a "Verifying Your Browser" script challenge: a bot check, not passed; archive.org's mirror `archives.nato.int_PDFS_2022` holds one document, AC/137-D/40; nato.int's new site drops the old /docu and /cps pages, 404); NATO's published figures of defence spending (the *NATO Letter*, Jan. 1963; press releases M4(67)2, Dec. 13, 1967, and M1(69)1, Jan. 16, 1969, as SIPRI cites them) not found open. Entered instead: SIPRI's first yearbook (1969), the NATO and Warsaw Pact countries' spending, 1960-68, its NATO sources NATO's own among them (forces/world.yaml, table `sipri`); *NATO Facts and Figures* (1969 ed., archive.org, lending only); the UK's *Statement on the Defence Estimates*, Canada's 1964 *White Paper on Defence*, Australia's reports (not found open); the Parallel History Project's Warsaw Pact documents (php.isn.ethz.ch: certificate mismatch; parallelhistoryproject.org: refused); the *Military Balance* itself, 1959–68 (archive.org lends; HathiTrust search only); the *Statistical Abstract*, 1966 ed.: census.gov serves it now (Oct. 23, 2026), and its international section (sec. 33, tables 1286-1312, part 13; part 14 is the appendices) prints no table of the world's forces: the 1967 edition's is the first. Also tried Oct. 23: parallelhistoryproject.org (proxy 502), php.isn.ethz.ch (certificate for another host), cvce.eu (WEU's Assembly documents; 403). Again Oct. 23, 05:06, 05:40 and 06:07 UTC: archives.nato.int answers 200 with a page that sends the browser to `/challenge` (AtoM's script challenge) on every path: the site's own bot check, not passed; the Wayback Machine "Blocked by egress policy"; archive.org holds no NATO Annual Review, DPC or force-goal paper by title (its CIA reading-room copies are the CIA's own papers on NATO); FRUS's NATO documents carry no force tables by country (sources/frus-text searched). parallelhistoryproject.org proxy 502, php.isn.ethz.ch the certificate mismatch, again. Entered instead, an ally's own count: the British government's regular forces at June 30 by service, 1960–68, from the *Annual Abstract of Statistics* (Central Statistical Office, from the Ministry of Defence), each year as first printed, nos. 98–106 (1961–69), open on archive.org (`annual-abstract-of-statistics-gb_1961_98` … `_1969_106`, read off the page images; forces/world.yaml, table `uk`). Other allies' own figures: Canada's *Canada Year Book* is open on Statistics Canada's site (www66.statcan.gc.ca, a PDF a page; the 1967 edition's defence chapter, pp. 1167–1183, gives no strength table by service; the strengths may stand in its employment chapter: not read); the UK's *Annual Abstract* also prints the reserves, the women's services and the intake (not entered); historic Hansard (api.parliament.uk) answers, for the Defence Estimates debates; hansard.parliament.uk and parlinfo.aph.gov.au (Australia) a bot check and a WAF 403. <!-- ACCESS: sources/access.yaml#nato -->
- The world table, later: ACDA's *World Military Expenditures and Arms Transfers*, 1963–1973 ed. (not found open; the 1966 edition of Dec. 1968 is in; ACDA's second, *World Military Expenditures, 1964–1968* (1970), is on archive.org as the ICPR's codebook and data listing of 1971, `DTIC_AD0731731`, spending by country a year, NATO and the Warsaw Pact marked: not read); SIPRI's military expenditure database (sipri.org answers; not yet read; its first yearbook's figures as printed then are in) and its arms transfers database (deliveries of aircraft, armor, ships and missiles, by supplier and recipient).
- The estimates: SNIE 11-14-61 (Nov. 21, 1961), NIE 11-4-60 (Dec. 1, 1960), NIE 11-3 (air defense, 1961–68), NIE 11-14-61 and the other general purpose estimates, and NIE 11-8-67 (not in FRUS) are not yet entries; the CIA's reading room and Steury's volume print more. When each estimate was first released (before FRUS) not checked.
- Armed Forces Day, 1968 figures: the tables count June 30 (and Sept. 30) of a year and stand under the next Armed Forces Day, so the figures for 1968 (Armed Forces Day, May 17, 1969) fall outside the calendar: forces.block(1968) renders them; no day carries them yet.

### Primary records, Cal. II (the Cal. II audit agent, Oct. 22, 2026)

Searched in FRUS by date (the daybook and sources/frus-text), the *Bulletin*'s index and the Public Papers, not found:
- Iraq: Harriman's approval of 40 light tanks and 12 transporters, Apr. 9, 1963 (`cal.1963-04-09.middle-east`): not in FRUS 1961–63, XVIII. Matthews' and Gibson's sources (State Central Files).
- The army mutinies in Tanganyika, Uganda and Kenya, Jan. 20, 1964 (`cal.1964-01-20.africa`); Tanganyika and Zanzibar united, Apr. 26, 1964 (`cal.1964-04-26.africa`); the Rivonia sentences, June 12, 1964 (`cal.1964-06-12.africa`). FRUS 1964–68, XXIV; the *Bulletin*.
- Seoul: martial law lifted, July 1964 (`cal.1964-07-28.japan-and-korea-normalization`). FRUS 1964–68, XXIX, pt. 1.
- American jets against the Viet Cong between An Khê and Pleiku, Feb. 24, 1965 (`cal.1965-02-24.vietnam`), and Plei Me, Oct. 19–25, 1965: given their record, Project CHECO's reports on archive.org (*The War in Vietnam, 1965*, `DTIC_ADA586319`, p. 17; *The Siege at Plei Me*, `DTIC_ADA487855`), patch `reopen-foreign-2`. CHECO puts Feb. 24 "near the An Khe Pass in Binh Dinh Province", the entry at the Mang Yang pass: Check (MACV's reports; Carland).
- The OAS Ad Hoc Committee's proposal for the Dominican Republic, June 18, 1965 (`cal.1965-06-18.latin-america`). The OAS's documents; the *Bulletin* (not in its index by that date).
- The Council of the Six, June 30, 1965, and de Gaulle's press conference of Sept. 9, 1965 (`cal.1965-06-30.european-community`, `cal.1965-09-09.european-community`). The Council's records; de Gaulle's *Discours et messages*.
- India across the Kashmir cease-fire line, Aug. 15, 1965 (`cal.1965-08-15.india-and-china`). FRUS 1964–68, XXV, by its documents of Aug. 16–31.

### The audit of Cal. I, 1960–62 (Oct. 22, 2026)

No document in the daybook's FRUS text, or item in the *Bulletin*'s index, names these events on or near their day; the record to find:
- East Germany's permits for West Germans entering East Berlin, Sept. 8, 1960 (`cal.1960-09-08.berlin-and-vienna`): the Department's statements of Sept. 3 and 9 (*Bulletin*, Sept. 26, 1960, 473–474) answer the decree of Aug. 30; the measure of Sept. 8 itself not found.
- Cuba's nationalization of the remaining American businesses, Oct. 24, 1960 (`cal.1960-10-24.cuba`): the Department's note or statement; FRUS 1958–60, VI has none on the day.
- Rusk and the Turkish Foreign Minister on the Jupiters, CENTO council, Ankara, Apr. 27–28, 1961 (`cal.1961-04-27.europe-and-the-alliance-jupiters`): FRUS 1961–63, XVI shows nothing by the text; the Secto telegrams.
- Fulbright's memorandum to Kennedy, Mar. 30, 1961 (`cal.1961-03-30.cuba`): FRUS 1961–63, X mentions Fulbright only; the memorandum at the Kennedy Library (POF), which refuses this environment (403, Oct. 23, 2026); no other open copy found (see Foreign, Gibbons).
- Clay's arrival in Berlin, Sept. 19, 1961; İnönü's government, Nov. 20, 1961; the Soviet veto of Kuwait's admission, Nov. 30, 1961 (the Security Council's verbatim record, S/PV); Operation Chopper, Jan. 12, 1962 (FRUS 1961–63, II, doc. 13 plans a helicopter operation that day: Check whether it is Chopper); Yun Po-sun's resignation, Mar. 22, 1962; Dryden and Blagonravov, Mar. 27–30, 1962; Saudi Arabia's break with the UAR, Nov. 6, 1962; Bosch's election, Dec. 20, 1962.

### The maps of Indochina (the map agent, Oct. 22, 2026; sources/indochina/README.md, tools/vnmap/)

- The 1960s provinces of North Vietnam, Laos and Cambodia: no open boundary set found; the map shows today's (CGAZ) with a caveat. The DRV's units of the 1960s (Hà Đông, Sơn Tây, Kiến An, Hồng Quảng, Hải Ninh, Nghĩa Lộ; the Tây Bắc and Việt Bắc autonomous regions) could be rebuilt from today's districts as the RVN's were (en and vi Wikipedia's province articles give the mergers and dates); Laos's provinces of the 1960s (about thirteen) and Cambodia's (khet) likewise. Look for the CIA's and the Army Map Service's maps of administrative divisions (University of Texas, PCL).
- Cities: the DRV's 1960 census for its towns under 100,000 (Nam Định, Vinh, Thanh Hóa; the DRV's census volume); Cambodia's 1962 census for Battambang and the provincial towns; the RVN's estimates for its provincial towns (the RVN's *Niên giám thống kê*, Statistical Yearbook); Laos's towns other than Vientiane. The UN *Demographic Yearbook* prints only capitals and cities of 100,000 and more (sources/indochina/cities.yaml).
- HYDE's own files (geo.public.data.uu.nl) answer with a bot check here (Oct. 23, 2026, 05:14 UTC: "Making sure you're not a bot!"); the population layer is ISIMIP3a's copy of HYDE 3.2.1. HYDE 3.3 for 1960 and 1970, from a host that answers, would be the newer model.
- Relief finer than ETOPO's 15″ (about 460 m) for the RVN: the Tilezen/Mapzen terrain tiles on AWS (SRTM, public domain; `elevation-tiles-prod/terrarium`) answer here; a second `raster-dem` source at zoom 9 for the RVN would add about 15 MB, but a source missing tiles at its top zoom leaves holes (tested), so it needs bounds and its own layer. Copernicus GLO-90 (on AWS) answers too; its licence (ESA's, with a notice) was not read in full.
- CRU CL 2.0 (crudata.uea.ac.uk) did not answer on Oct. 22, 2026: the rain grid covers lon 100–110.5, lat 8–23.5 only. HydroSHEDS (data.hydrosheds.org) answered 403: the rivers and lakes were not remade or widened to the frame. Both answer on Oct. 23, 2026 (range requests honored): `grid_10min_pre.dat.gz` 28.8 MB, `grid_10min_tmp.dat.gz` 11.0 MB; HydroRIVERS Asia 90.5 MB, HydroLAKES 820 MB. To cover the frame (lon 97.5–113, lat 5.5–26): set `W0, E0, S0, N0` in `tools/vnmap/layers.py` to the frame, rerun its steps `hydro`, `lakes` and `climate` on fresh downloads (SWORD's delta reaches unchanged), then `climate.py` for `climate.geojson`; the grid goes from 93 rows × 63 columns to 123 × 93, and the rivers and lakes files grow with the frame (`check`'s 50/60 MB limits to watch). Not done: the map agent's files. Retested 05:2x UTC: CRU 200 (`grid_10min_pre.dat.gz`, 28,825,342 bytes), HydroRIVERS Asia 200 (90,510,995 bytes, Cloudflare, no challenge). Not a small change: `W0, E0, S0, N0` are the whole script's extent (the superseded relief steps read them too), and `hydro` also wants SWORD's reaches and `lakes` GRanD's dams downloaded again; so the rain and rivers can now cover the frame, by that rerun, but it was left for the map agent.
- HYDE's host (geo.public.data.uu.nl): connection reset, Oct. 23, 2026.

### Primary records, Cal. III (the Cal. III audit agent, Oct. 22, 2026)

Searched in FRUS by text and date (sources/frus-text), the *Bulletin*'s index and the Public Papers; not found:
- Vietnam: the struggle movement at Huế, May 17, June 8, 10 and 15, 1966 (`cal.1966-05-17.vietnam-struggle`, `cal.1966-06-08.vietnam`, `cal.1966-06-10.vietnam-struggle`, `cal.1966-06-15.vietnam-struggle`); Hanoi's parade of prisoners, July 6, 1966; ground operations in the demilitarized zone authorized, July 30, 1966; McNamara's news conference on the barrier, Sept. 7, 1967 (DoD's transcript); Hanoi's refusals of visas to Marcovich and Aubrac, Aug. 21 and 31, 1967, and their message of Aug. 25 (FRUS 1964–68, V plans the trip, doc. 293); Trinh to Burchett, Jan. 28, 1967 (FRUS V, doc. 33, mentions it); Bunker and Westmoreland on *Meet the Press*, Nov. 19, 1967 (not in the *Bulletin*'s index).
- The UN: Egypt's request and Thant's order withdrawing UNEF, May 18, 1967 (`cal.1967-05-18.middle-east`): the Secretary-General's report (FRUS XIX, doc. 19, describes it); Britain's request for sanctions on Rhodesia, Dec. 8, 1966: the Security Council's verbatim record.
- Elsewhere: Nigeria, the Department's statement of Jan. 27, 1966 (not in the *Bulletin*'s index); Subandrio's arrest, Mar. 18, 1966; Arif's death, Apr. 13, 1966; Smith's cabinet and the *Tiger* document, Dec. 5, 1966 (FRUS XXIV, doc. 549, is the day before); China's hydrogen bomb, June 17, 1967; the *Mikhail Frunze*, June 29, 1967 (*Current Documents* cited); the Blue House raid, Jan. 21, 1968 (FRUS XXIX, pt. 1, doc. 213, mentions it); the revised draft of the nonproliferation treaty, Mar. 11, 1968 (the Eighteen-Nation Committee's record; *Documents on Disarmament*, 1968); Svoboda's election, the Action Program, the Moscow protocol and the stationing treaty, 1968 (FRUS XVII); Brezhnev at Warsaw, Nov. 12, 1968; the Six's councils, Jan. 17, 1966 and Dec. 19, 1967, and de Gaulle's press conference of Nov. 27, 1967.

### Frankum, *Like Rolling Thunder* (the book agent, Oct. 23, 2026; notes/book-checks/w.frankum-like-rolling-thunder.md)

- Barrel Roll's first mission: Frankum (p. 117) gives only "December 1964" and a first sortie for Vang Pao, Dec. 24; FRUS I, doc. 456 (Dec. 21) has the program under way. The day of the first mission (`cal.1964-12-10.laos`) is in the Air Force histories (Van Staaveren, *Interdiction in Southern Laos*; CHECO's Laos reports).
- Tiger Hound's first day, Dec. 6, 1965 (Frankum, 119), not in FRUS; and Sullivan's part: "established at my suggestion" (FRUS XXVIII, doc. 216) against Frankum's "strongly disagreed" (`cal.1965-12-06.laos`).
- Popeye (`cal.1967-01-13.laos`): the day Rusk approved (a Feb. 7, 1967 memorandum, Kohler to Unger, cited in FRUS XXVIII, doc. 274, n. 3); McNamara's memorandum to Ignatius "March 18" in the same note, its year unclear; when the program was first made public, and the year FRUS 1964–68, XXVIII was published (for a "Made public" line).
- The 19th-parallel limit of 1968: Frankum gives Apr. 3 (p. 61); FRUS VI doc. 189 shows it by Apr. 9. The order itself (JCS to CINCPAC) not found (`cal.1968-04-03.vietnam-2`).
- Flaming Dart II's South Vietnamese target (Chấp Lễ, or Frankum's target 32) and Pleiku's final count (Frankum: 8 killed, 128 wounded): MACV's or CINCPAC's reports.
- The first B-52 strike on the North: Apr. 11 (Frankum) or Apr. 12 (Staaveren), 1966.
- B-52 (Arc Light) sorties a month, 1965–68: CHECO (Trest, "USAF SAC Operations in Support of SEAsia," Dec. 17, 1969, Fig. 4) as Frankum prints it (p. 79), quarterly to 1966, monthly from 1967; the war table has no B-52 series (CACTA holds none). OSD's *Southeast Asia Analysis Report* (Thayer, vol. 5) may print them then.
- Gazetteer (sources/vn-provinces-1966/places.json): Uông Bí, the Thanh Hóa (Hàm Rồng) bridge, Xóm Bàng, Quảng Khê, the Nape and Ban Karai passes, the Se Kong valley: not in it; the new entries carry no place tag for them.
- Operation Bolo, Jan. 2, 1967 (seven MiGs, Frankum, 56): no record of a Washington decision found; not entered.

### Miller, *Misalliance* (the book agent, Oct. 23, 2026; notes/book-checks/w.miller-misalliance.md)

- Don tells Conein of the generals' plot at the Caravelle bar after the embassy's Fourth of July reception, 1963 (Miller, 284–85), but Miller, 286, has Nhu's JGS meeting of July 11 "three days after" it (July 8, the CIA report's date). Conein's Church Committee testimony (June 20, 1975) and the CIA reports of July 8 (DDRS) settle the day; not entered.
- Nhu and Maneli at Gia Long Palace, Sept. 2, 1963 (Miller, 306; introduced Aug. 25); Nhu tells Alsop in mid-September (Alsop's column, its date). De Gaulle's statement on Vietnam, Aug. 29, 1963 (Miller, 306): no calendar entry; its text (*Current Documents, 1963*?) and Washington's answer. Not entered.
- The *Times of Viet Nam*, Sept. 2, 1963, "CIA Financing Planned Coup D'Etat" (Miller, 295), and Oct. 7 against Phillips (296); Richardson named in the *Washington Daily News*, Oct. 2, 1963 (Miller, 313); Madame Nhu leaves Saigon Sept. 9, 1963, for Europe and the United States (298); Thục to Rome Sept. 7; Trần Kim Tuyến to Egypt, as consul-general, Sept. 12. The papers themselves not read; not entered.
- Don and Đính ask Diệm for generals in the cabinet, Sept. 5, 1963 (Miller, 314, from Don's memoirs): not entered.
- Nhất Linh (Nguyễn Tường Tam) kills himself, July 7, 1963 (Miller, 273–74); the self-immolation at Phan Thiết, Aug. 4, 1963 (275); the rallies of Aug. 18 (17,000 at Xá Lợi, 275): not entered.
- Diệm breaks relations with Laos, Oct. 1962 (Miller, 251; no day given): FRUS 1961–63, II or XXIV for the day.
- The Interministerial Committee for Strategic Hamlets (Miller, 238: "January 1962"; no day): the decree's date.
- Phước Vĩnh (`cal.1961-09-18.vietnam`) is not in the gazetteer; tagged `province:binh-duong` (Phú Giáo district, with Phước Vĩnh, joined Bình Dương in 1965: Wikipedia, "Phước Thành province"); its coordinates not found on Wikipedia.
- "Made public" lines wanted for the new entries of Dec. 4, 1960, Sept. 18 and Nov. 17, 1961, Feb. 2, 1962, and May–July 1963 (FRUS gives no earlier printing for them): the year each FRUS volume came out.

### The official histories (the official-histories agent, Oct. 23, 2026; notes/official-histories-discrepancies.md)

- Navy, vol. I: Hooper, Allard and Fitzgerald, *The Setting of the Stage to 1959* (1976), card `w.hooper-united-states-navy-and`: archive.org holds only lending copies (`settingofstageto0000unse_V1` and others); the Naval History and Heritage Command's PDF has no Wayback snapshot. Not read; the card links nowhere.
- Air Force: Thompson, *To Hanoi and Back* (1966–73), card `w.thompson-to-hanoi-and-back`, not read; nor the other Southeast Asia volumes (airlift, search and rescue; Nalty on South Vietnam, 1968–75).
- JCSM-672-66, Oct. 14, 1966: the Chiefs' rebuttal of McNamara's memorandum of that day (Cosmas, pt. 2, 462, 534, and its notes; Drea, 568, 577 nn.): no entry of its own. Cosmas, 462, gives the Chiefs' memorandum of Oct. 14 on the war's progress; FRUS 1964–68, IV, for the text.
- The JCS histories' notes cite some fifty JCSMs dated on the days of calendar entries on other matters; none read for an entry of its own.
- Pinpoints went on each event's first entry only; the later entries' `See` lines stand. Where a history treats a later day at length (Junction City's battles, Khâm Đức, the Paris talks' stations), its pages are in the first entry's run.
- The publishers' sites (history.defense.gov, jcs.mil, media.defense.gov) answer 403 here (Akamai); the cards' links were checked by the Wayback availability API (snapshots with status 200), not fetched.
- Hanoi's side, from Asselin, *Hanoi's Road to the Vietnam War* (2013), and Nguyen, *Hanoi's War* (2012) (patch `inbox/2026-10-24-book-asselin-nguyen.yaml`; `notes/book-checks/asselin-hanois-road.md`, `nguyen-hanois-war.md`), Oct. 24, 2026, not entered:
  - Hanoi asks the Geneva co-chairmen, Feb. 18, 1962, to "urgently study effective measures to end U.S. aggression" (Asselin, 127, from a Foreign Office minute): the note's text, and whether FRUS 1961–63, II prints it.
  - Bernard Fall with Phạm Văn Đồng and Hồ Chí Minh, late July 1962 (Asselin, 134): the day, and Fall's printed account.
  - Ye Jianying's military mission to Hanoi, December 1961 (Asselin, 114–15): the days.
  - Hanoi with Beijing against the partial test-ban treaty, August 1963 (Asselin, 159): the day of its statement.
  - Lê Duẩn and Lê Đức Thọ in Moscow after the Ninth Plenum, early 1964; Khrushchev refuses arms (Asselin, 180): the days.
  - Lê Duẩn, Nguyễn Chí Thanh and Nguyễn Văn Linh in Beijing, October 1966; Lê Đức Thọ and Nguyễn Duy Trinh in Moscow, December 1966 (Nguyen, 80); Giáp and Phạm Văn Đồng with Mao and Zhou, April 1967 (Nguyen, 95): days.
  - The National Assembly Standing Committee's decree on treason and espionage, Oct. 30, 1967 (Nguyen, 92–93): its text.
  - Zhou Enlai with Phạm Văn Đồng, Apr. 13 and 19, 1968; Zhou and Chen Yi with Xuân Thủy, May 7, 1968; Zhou with Phạm Hùng, June 1968 (Nguyen, 117–19, from *77 Conversations*); Lê Duẩn with the Soviet chargé Chivilev, May 2, 1968 (Nguyen, 118): not read in the source.
  - No name entry for Hoàng Minh Chính, Ưng Văn Khiêm, Phạm Hùng, Nguyễn Văn Linh, Trần Quốc Hoàn, or the men arrested in 1967 (Nguyễn Văn Vịnh, Lê Trọng Nghĩa, Vũ Đình Huỳnh, Vũ Thư Hiên): Viet. Part III entries wanted.
  - *Văn kiện Đảng toàn tập*: the volume and year of Lê Duẩn's letter of July 18, 1962 (Asselin, 134 n.122) and the year of vol. 29 (the Politburo's cables of Oct. 10 and 20, 1968); no card for the collection yet.
  - Asselin's date for the navy's war footing, July 6, 1964 (189 n.115), rests on the Defense Ministry's *Lịch sử quân sự Việt Nam*, vol. 11, 172: not read.
- Schwartz, *Lyndon Johnson and Europe*, and Chen Jian, *Mao's China and the Cold War* (patch `inbox/2026-10-24-book-schwartz-chen.yaml`; notes/book-checks/schwartz-lyndon-johnson-and-europe.md, chen-maos-china.md), Oct. 24, 2026:
  - The consular convention with the Soviet Union signed, Moscow, June 1, 1964 (Schwartz, 19): no entry; the Senate's entries of 1967 have nothing before them.
  - `cal.1968-06-11.berlin-and-vienna` (East German passports and visas) left with FRUS alone and no bibliography.
  - The days Chen gives by month only: the Soviet experts recalled, July 1960 (82; his CWIHP Bulletin article, nos. 8–9, 246–50, not read); Zhou Enlai in Moscow, November 1964 (84). The Navy's record of the engagement off Hainan, Apr. 8–9, 1965. American knowledge of the Chinese antiaircraft divisions, Aug. 1965 (Whiting, *Chinese Calculus of Deterrence*, 176–95, by Chen's notes: no card, not read).
  - Chen's Beijing–Hanoi meetings with no trace in Washington found, not entered (the list in chen-maos-china.md): the People's Daily editorial of Mar. 25, 1965 and Zhou at Tirana, Mar. 29, offering Chinese personnel, may have one (the *Bulletin*, CIA's daily brief).
  - *77 Conversations between Chinese and Foreign Leaders* (`w.77-conversations-between-chinese`): Zhou to Ayub Khan, Apr. 2, 1965, 79–85, and to Subandrio, May 28, 88, not read; read them for the place of the Ayub meeting.
  - Lạng Sơn not in the gazetteer (Wikipedia's article gives no coordinates now); the entries name Yên Bái and Kép. Lào Cai added Nov. 5, 2026, from "Lào Cai (city)" (`place:lao-cai`).

### Chen Jian, *Mao's China and the Cold War* (the back-fill agent, Oct. 29, 2026; notes/book-checks/chen-maos-china.md)

- Foreign: the Sino-American ambassadorial talks at Warsaw, 1960–68 (the 100th to the 133rd meetings): none in the calendar; FRUS 1958–60, XIX, 1961–63, XXII, 1964–68, XXX print the reports. Goh, *Constructing the U.S. Rapprochement*, treats them.
- Foreign: Peking's public warnings of spring 1965 (the *People's Daily* editorial of Mar. 25; Zhou at Tirana, Mar. 29), and Washington's reading of them: the daybook's FRUS II, March–April 1965, and INR's papers.
- Foreign: the Chinese, Vietnamese and Laotian meeting of July 5–8, 1964, and Zhou in Hanoi, May 1960: whether Washington knew (FRUS 1964–68, I; 1958–60, I).
- Foreign: Zhou's four points to Subandrio, May 28, 1965 (77 Conversations, 88).
- Foreign: the Chinese government's statement on the Warsaw talks after Nov. 25, 1968 (FRUS XXX, doc. 331 says one was coming): its day and text.

### Asselin, *Hanoi's Road to the Vietnam War* (the back-fill agent, Oct. 29, 2026; notes/book-checks/asselin-hanois-road.md)

- Foreign: the Control Commission's special report of June 1962 (Hanoi found in violation) and Washington's use of it.
- Foreign: Ye Jianying in Hanoi, Dec. 1961; Lê Duẩn and Thọ in Moscow, early 1964; Gromyko's letter to Xuân Thủy, late Dec. 1964 (Asselin, 204 n.210).
- Foreign: An Lão, Dec. 6, 1964: the day and the American advisers' record.
- Foreign: Seaborn's attempt at a third meeting with Phạm Văn Đồng, late 1964 (Asselin, 191 n.131).
- Foreign: the "Former Resistance Fighters" declaration of March 1960 (Asselin, 75).

### Nguyen, *Hanoi's War* (the back-fill agent, Oct. 29, 2026; notes/book-checks/nguyen-hanois-war.md)

- Foreign: de Gaulle's call for neutralization, Aug. 29, 1963, and Washington's answer (FRUS 1961–63, IV).
- Foreign: Thiệu's general mobilization, June 19, 1968; Thọ's arrival in Paris, June 1968.
- Foreign: the Standing Committee's decree on counterrevolutionary crimes, Oct. 30, 1967 (Nguyen, 92).
- Foreign: China's withdrawal of its antiaircraft troops after the halt, Nov. 1968 (Nguyen, 128, from Zhai): the dates.
- Foreign: Kosygin's message of Oct. 25, 1968, its text (FRUS 1964–68, VII, near doc. 122).

### Garrow, *Bearing the Cross* (the back-fill agent, Oct. 29, 2026; notes/book-checks/garrow-bearing-the-cross.md)

- The Church Committee's Book III (S. Rep. No. 94-755) on the FBI and King: where Garrow's FOIA files were first made public; `Made public: Check` stands on the FBI entries until it is read for each.
- The Kennedy tapes Garrow quotes (86.2, 88.4, 88.6, 108.1–2, 111.7, 112.1): PRDE only; the Miller Center has none. Hearing them would settle Robert Kennedy's words (May 20–21, 1963) and the meetings of Aug. 28 and Sept. 19, 1963. The meetings of May 20 and 21, 1963 on civil rights (Tapes 88.2, 88.6; JFK, Robert Kennedy, Marshall, Sorensen, White) are not yet entries: dated by the catalogue alone.
- Johnson and DeLoach, Nov. 20, 1964, 4:23 p.m. (PRDE 4005058), and Reedy and Lee White, Nov. 19, 10:50 a.m. (PRDE 4005056): catalogue rows only; whether either is on King is not known.
- Reedy on a "strong recommendation" for voting legislation, Feb. 6, 1965 (Garrow 387; *New York Times*, Feb. 7, 1965): undated in the text.
- Judge Simpson's orders at St. Augustine, June 9 and Aug. 5, 1964 (Garrow cites *Young v. Davis*, 9 Race Rel. L. Rep. 1515, June 22, 1964), and the records of *Kelley v. Page* and *Williams v. Wallace*: not read.
- Johnson's Daily Diary beyond the National Archives Catalog's fifty days (discoverlbj.org refuses this environment): the dates Garrow gives for King's meetings at the White House to be set against it.

### Schlesinger, *Robert Kennedy and His Times*, second reading (the re-ruling agent, Oct. 29, 2026; notes/book-checks/w.schlesinger-robert-kennedy-and-his.md)

National:
- The RFK Papers' memoranda and the Johnson Papers' memoranda the book cites (Watson, Roche, Rowe, Califano, Manatos, McPherson, Wilson to Johnson; Kennedy's dictated memoranda of 1961-64): each in its entry's To check.
- The Church committee's Hearings, vol. 6 (1975), 495-96, 509-10 (DeLoach's report on Atlantic City): not reached.
- The Congressional Record's daily-edition pages the book gives (S2995-S3000, Mar. 2, 1967; S14894-97, Oct. 17, 1967; S667-70, Jan. 23, 1967; 9609-20, May 9, 1966) against the bound Record's: the bound pages to be found for the entries that do not yet cite them.
- Undated in the book, to be dated from the press or the Record: the Appalachia amendment for thirteen New York counties (Feb. 1965); the Morrissey nomination and withdrawal (1965); the Kennedy-Clark jobs bill and the tax-incentive bill (1967); the University of Oklahoma and the Catholic college speeches (1967); RFK in Alabama (Mar. 1968); the Oakland meeting (May 1968); Johnson's statement and O'Connor's against Kennedy (Mar. 1968).
- Moynihan's speech to the ADA (Sept. 1967); Westmoreland's "pig in a poke" (Feb. 1967), at Johnson's direction (Westmoreland, *A Soldier Reports*, 224).

Foreign:
- Kennedy's memoranda of his talks with Mitterrand, Malraux, Brandt and Saragat (Jan.-Feb. 1967), passed as repeating the counsel entered; the Fanfani channel of Nov. 1965 (Kraslow and Loory, 132-33); Cabot's cable on the Polish visit (1964); the South African government's refusal of visas (May 25, 1966).

Access:
- www.intelligence.senate.gov refused this environment's requests for the Church committee's PDFs (a bot check); not tried further. The reports were read from archive.org's copies; the series links the Senate's copies. The JFK Library's oral-history pages are behind a bot check here (not tried further). The Department of Justice's PDFs of Kennedy's speeches open.

From the re-ruling of the "minor" rows (Oct. 29, 2026):
- Castro in the Soviet Union, Apr. 27-June 3, 1963 (the book, 543): not in the calendar; its record for the Cuba thread.
- Barghoorn's arrest, Oct. 31, 1963, and Kennedy's demand for his release (the book, 597): not in the calendar; FRUS 1961-63, V, and the news conference of Nov. 14, 1963.
- Harvey's protest to McCone of the Special Group's "tight controls" (the book, 479; Church committee, *Assassination Plots*, 144-46): its day.
- Katzenbach's briefing of Russell on the FBI's King tapes (the book, 364; Katzenbach's interview with Hackman, 69-70): its day.
- Cox's speech proposing a delay of vital price and wage increases (the book, 406): its day and place (the book: June 1962, the day the market fell). Robert Kennedy's defense of it at the White House, by Cox's account: its day.
- Kennedy to Galbraith, Nov. 1961, "limits to the number of defeats" (the book, 705; Galbraith's interview of 1977): its day.

### Perlstein, *Before the Storm*, back-fill (the back-fill agent, Oct. 29, 2026; notes/book-checks/perlstein-before-the-storm.md)

The leads left after batch 5 (Nov. 5, 2026; notes/book-checks/perlstein-before-the-storm.md):

- Laird's drafting of the platform of 1964 (367): no day or month in Perlstein; the platform committee's and the convention's *Proceedings* (borrow only).
- Fulbright's Senate speeches on Goldwaterism, "the closest thing in American politics to an equivalent of Russian Stalinism" (392–93): the Record's days (his note: Record copies in an LBJ Library folder, "October 16 to October 26").
- Brooke's "Our overriding, overwhelming distrust of big government" (515): from his *The Challenge of Change* (1966), by Kessel; the book's day.
- The FCC's and the D.C. Circuit's rulings on Burch's demand for equal time, October 1964 (493): not read; `cal.1964-10-19.republican-party` holds the event.
- The recordings entered by Perlstein's tapes and not heard here (millercenter.org fails TLS verification from this environment): Russell, Jan. 10, 1964, WH6401-10-1303 (`cal.1964-01-10.defense`); Smathers, WH6408-01-4604, catalogued Aug. 1, 1964, against Perlstein's Aug. 2 (`cal.1964-08-01.elections-1964-johnson`); and those Perlstein cites only by *Taking Charge*: Johnson and McNamara on Lodge, March 1964 (296), Humphrey and Johnson, July 1964 (366), Johnson and Eisenhower on the 707, October 1964 (437).
- Johnson's televised address to schoolchildren, Oct. 24, 1964 (497–98): no item of the Public Papers of Oct. 23–25 prints it; the record to find.

### Zelizer, *Taxing America*, back-fill (the back-fill agent, Oct. 29, 2026; notes/book-checks/zelizer-taxing-america.md)

National:
- The Revenue Act of 1962 in the House: reported mid-March, passed Mar. 29, 1962; Kennedy's letter of thanks to Mills, Mar. 22 (JFK Library, POF, Box 50); the conference of May and September (John Martin's notes, RG 233, 87th Cong., Box 15). None of the act's course is in the calendar but its signing.
- The Ways and Means hearings of April–May 1961 on the tax message, and of Jan. 27, 1965 on H.R. 1: the Daily Digest.
- The Ways and Means Republicans' paper of Oct. 1, 1962, "Reasons for a Vote Against: The Medicare Program" (JMIC); their statement against the investment credit, 1961 (JFK Library, POF, Box 107).
- Mills's speeches whose words Zelizer does not give: Pulaski County Bar, Oct. 30, 1964; Chamber of Commerce, Aug. 27, 1968; National Association of Accountants, Dec. 10, 1968 (Mills Papers); his *Issues and Answers* of Feb. 11, 1968 (transcript, LBJ Library); his *U.S. News* interview of Oct. 9, 1967.
- Zelizer's dates that differ from the record: the depreciation guidelines (July 1961 for July 1962); Dillon's warning (Nov. 24 in the text, Nov. 25 in the note); the conference vote of June 20, 1968 (268–159; Voteview 268–150).

### Schwartz, *Lyndon Johnson and Europe*, back-fill (the back-fill agent, Oct. 29, 2026; notes/book-checks/schwartz-lyndon-johnson-and-europe.md)

Foreign:
- The Consular Convention with the Soviet Union: signed June 1, 1964; the Senate's consent and ratification (1967–68).
- The T-39 shot down over East Germany, Jan. 28, 1964, Johnson's call to Walker Stone; the RB-66, Mar. 1964 (FRUS 1964–68, XIV, docs. 22–23).
- The NATO ministerial meeting of Dec. 1964 and its press ("rug-pulling"); the Soviet statement against the MLF of Nov. 15, 1964; de Gaulle's press conference on gold, Feb. 4, 1965; the British draft nonproliferation treaty, June 1965.
- The British records Schwartz cites for 1965–68 (PREM 13, the Public Record Office): McNamara and Healey, Rusk and Stewart, June 1965; the talks of Apr. 15, July 27–31, Sept. 9, 1965; Feb. 8–9, 1968. Not open here.
- Kosygin's letter of Jan. 1966 (Bator to Johnson, Jan. 12, 1966); the Acheson committee's report, June 1966; the NSAM of Aug. 14, 1965 on a French withdrawal; Eugene Rostow on the border tax, Jan. 8, 1968 (FRUS VIII, doc. 175).
- Johnson's interview with a German magazine, Apr. 1964: not identified.

### Gibbons, *The U.S. Government and the Vietnam War*, Part IV, 1967–Jan. 1968 (the back-fill agent, Oct. 29, 2026; notes/book-checks/gibbons-u-s-government-and.md)

- The Foreign Relations Committee's executive-session transcripts Gibbons cites as unpublished (Jan. 10 and 11, Oct. 31, Nov. 1, 2, 7, 16 and 30, 1967): whether the committee's Historical Series has printed them since; each entry that rests on one has it in "To check:".
- Laird's letter to Johnson of Feb. 9, 1967, printed in House Armed Services' hearings on military posture, 46–48.
- Fulbright's "Congress and Foreign Policy," July 20, 1967, *Separation of Powers*, Hearings, pt. 1, 41–53.
- The stag dinners of Sept. 12 and 26, Oct. 4 and 25, Nov. 2 and 16, 1967: the Daily Diary's lists of those present.
- The Luncheon of Sept. 5, 1967 (Jim Jones's notes): Johnson on the new government's program and "the doves."
- Phúc Yên's first strike, Oct. 25, 1967; the Hanoi circle closed indefinitely, Sept. 7.
- Symington's proposal of Oct. 3 itself: a statement or a speech off the floor, not found in the Record.

### Gibbons, *The U.S. Government and the Vietnam War*, Parts I–III (the back-fill agent, Oct. 29, 2026; notes/book-checks/gibbons-u-s-government-and.md)

- The executive sessions of Foreign Relations, 1961–65 (RG 46), behind every "To check:" here: the transcripts since published in the committee's *Executive Sessions* (Historical Series) would let these entries cite the record.
- Dodd's speech "later that same day" (III, 283, the note): the day may be another; the Record's index under Dodd.
- The House's executive sessions of Oct. 8, 1963 (Foreign Affairs) and Jan. 27 and 29, 1964 (Armed Services): closed.
- *Department of Defense Appropriations for 1965*, pt. 4 (1964), pp. 12, 101, 117: the hearing of Feb. 17, 1964, printed.
- *Foreign Assistance, 1964*, pp. 542–52: the hearing of June 23, 1964, printed.

### Zhai, *China and the Vietnam Wars* (the reading agent, Oct. 28, 2026; notes/book-checks/zhai-china-and-the-vietnam.md)

Foreign:

- The Warsaw talks, 1960–68: now three meetings in (124th, 127th; the 116th as Washington's knowledge of July 31, 1963); FRUS 1961–63, XXII and 1964–68, XXX print the rest (Chen's lead stands).
- Peking's public acts Washington met but the calendar lacks: Mao's statement of Aug. 29, 1963; the nine polemics, 1963–64; Zhou's statement on the bombing of Khang Khay, June 16, 1964, and the T-28 strike on the Chinese mission there; Ye Jianying's mission to Hanoi, Dec. 1961; Souvanna Phouma in Peking, Apr. 22–25, 1961; Zhou in Hanoi, May 9–14, 1960; the Moscow conference of Nov. 1960; Zhou's walkout from the Twenty-second Congress, Oct. 23, 1961.
- The Laos conference, 1961–62: Sihanouk's proposal (Jan. 1, 1961), Zurich (June 22, 1961), Boun Oum's repudiation (Dec. 27, 1961), the portfolios (June 12, 1962), Chen Yi's positions (May 24, June 26, 1961): FRUS XXIV.
- The peace initiatives of 1965–66 and Peking's refusals: Gordon Walker (Mar.–Apr. 1965), the conference on Cambodia, U Thant, Kosygin's proposal of Feb. 16, 1965, Armah's mission, Malraux (July 1965), Michalowski and Shelepin (Jan. 1966): FRUS II, III, IV, XXVII, XXVIII. Hanoi's Four Points (Apr. 8, 1965) not found in the calendar by that name.
- Mao and Edgar Snow, Jan. 9, 1965 (Snow's published account) and Washington's reading.
- Burris to Johnson, Feb. 5, 1962 (National Security Archive, Vietnam/Laos Collection, box 1): the Vice President's estimate of North Vietnamese troops in Laos.
- The tacit understanding with Peking, 1965–66: Rostow to Dobrynin, June 1966 (Dobrynin, *In Confidence*, 142).
- Muong Sai (Oudomxay) for the gazetteer, should an entry place an event there.

### Logevall, *Choosing War* (the reading agent, Oct. 29, 2026; notes/book-checks/logevall-choosing-war.md)

- De Gaulle's statement on Vietnam, Aug. 29, 1963 (Logevall, 2–3 n.3; *Le Monde*). France / Vietnam; the text.
- Hanoi agrees, mid-September 1964, through Moscow, to Thant's proposal of talks; Stevenson tells Rusk; no answer (Logevall, 212–13 nn.39–41). Vietnam; the day.
- Gromyko with Rusk at New York, Dec. 9, 1964: no American stake; a great-power conference (Logevall, 290 n.72). Soviet Union / Vietnam; FRUS.
- Thant's news conference of Feb. 12, 1965: talks "within or outside the United Nations" (Logevall, 343 n.16). Vietnam.
- Bruce with Wilson, Feb. 16–17, 1965: "the pill without the jam" (Logevall, 347–48 n.25). Europe and the alliance / Vietnam; Bruce's reports.
- Gromyko refuses the co-chairmen's proposal, Mar. 16, 1965 (Logevall, 364 n.70). Vietnam.

### Gifford, *The Center Cannot Hold* (the reading agent, Oct. 28, 2026; notes/book-checks/gifford-center-cannot-hold.md)

- Nixon's Policy Advisory Group and the announcement of his position papers, August 1960 (Gifford, 48; Campaign 1960 Position Papers, Box 2, Nixon Library): the day.
- The RNC Research Division's "Preliminary Analysis of the 1960 Presidential Vote" (Rockefeller Papers, RG 4, J.1, Box 11, Folder 96) and its report "The 1960 Elections," April 1961 (RG 4, Series G, Box 27, Folder 316): the days and findings (Gifford, 54–55, 88, 141).
- Nixon's committee on government contracts announces a drive on employers and unions, March 1960 (Gifford, 70; the *Afro-American*, Mar. 5, 1960): the day; the committee's release.
- Goldwater to Mississippi Republicans, spring 1960, his "Confederate" speech (the *Afro-American*, May 28, 1960, 4; Gifford, 72); and his invitations from the Minnesota, North Dakota and Mississippi conventions (*NR*, Apr. 9; 115).
- The airlift of African students: State's refusal, the Kennedy Foundation's grant, August 1960 (Gifford, 82; Rampersad, 346–47).
- Robinson joins Nixon's campaign, September 1960 (*California Eagle*, Sept. 8; Gifford, 83): the day.
- Nixon to the Booker T. Washington Political Club, Portland, Ore., September 1960 (*Defender*, Sept. 15; Gifford, 84).
- Lodge's forty-five-minute meeting with Nixon after the Harlem promise, Oct. 13–16 (the *Times*, Oct. 17, 1; Gifford, 85).
- Morrow's draft telegram on King's jailing and Robinson's plea to Nixon, by Safire's account, late October (Morrow, *Forty Years*, 206–208; Rampersad, 351; Gifford, 87).
- Val Washington's resignation from the RNC after the election (Gifford, 89).
- Rockefeller at a $100-a-plate Republican dinner, early 1960, not naming Nixon (*NR*, Feb. 13, 1960; Gifford, 114).
- Draft Rockefeller's proposal of Goldwater for second place; Rhodes sounds Goldwater, July 1960 (Rockefeller Papers, RG 15, Series 22, Subseries 4, Box 50, Folder 1200; Gifford, 52).
- Rockefeller's readiness for a floor fight on civil rights, his press release of July 23, 1960 (RG 15, Series 25, Box 6, Folder 109; Gifford, 76), and Scott's seconding: the days.
- Croll and Youth for Goldwater against Rockefeller's ten points, June 1960 (Gifford, 134; Evans, 91–92).
- Young Americans for Freedom's decision to endorse no one in 1960 (Gifford, 138; Andrew, 71).
- Kennedy on retraining textile and garment workers, New York, Oct. 12, 1960 (Gifford, 163): the APP record.
- South Carolina's Republicans impound the State's ballots after the election (Gifford, 165; Shorey to Gifford, 2004).
- Bridges: Nixon threw away a won election (cited by Valiukas to Hermann, Jan. 1, 1961; Gifford, 193): the day.
- A *U.S. News* poll of May 1960, Nixon the choice of 84 percent of Republicans (Gifford, 43), and Gallup's of late April 1960 on which party does more for Negroes (Gifford, 70): whether the Opinion thread wants them.

### Herring, *LBJ and Vietnam* (the reading agent, Oct. 28, 2026; notes/book-checks/herring-lbj-and-vietnam.md)

National:
- The President's Vietnam Group of 1966 (agendas of Mar. 3, 11 and May 16, 1966, NSF Country File, Vietnam, box 28; Memos to the President, Rostow, box 7): its meetings, if FRUS IV prints any.
- Komer's "A Strategic Plan for 1967 in Vietnam," Nov. 29, 1966, and "Strategic Guidelines for 1967," Dec. 10, 1966 (NSF Komer Files, boxes 5, 7): FRUS 1964–68, IV, doc. 318 (Komer to McNamara, Nov. 29) may be the first. An entry.
- The Non-Group: Herring dates its founding May 1967 at Johnson's instance (15, 189 n.44); the calendar names it Nov. 15,
  1966. Settle the dates.
- The Goodpaster study group's report, "Intensification of the Military Operations in Vietnam: Concept and Appraisal," July 14, 1965 (NSF Country File, Vietnam, box 20): look in FRUS III; an entry.
- The meetings of Sept. 13, 1965 (the Chiefs' SAM targets refused), Dec. 6–7, 1965 (Bundy's notes), Aug. 19, 1967 (Meeting Notes File), the NSC of Nov. 29, 1967 ("no divisions"), and June 9, 1968 (Tom Johnson's notes): look in FRUS for each.
- Westmoreland's record of the White House meeting of Nov. 22, 1967 (Westmoreland Papers, USAMHI, box 29): the same meeting as FRUS V, doc. 409 (Nov. 21) or another?
- Clifford's press conference of Apr. 11, 1968 (the ceiling on troops): Department of Defense release; an entry.
- The Democratic National Committee and the Young Democrats for the war: Moyers to Johnson, May 27, 1965 (Aides Files, Moyers, box 11); the Young Democrats' convention of 1965 (the party's campaign; an entry where dated).
- Members' word Herring gives undated: Fulbright, Mansfield and John Sherman Cooper for a full bombing halt after San Antonio (Oct. 1967); Thruston Morton's and Tip O'Neill's breaks with the war (1967): date them and enter them if not in.
- Eisenhower's memorandum of Sept. 16, 1966 (NSF Memos to the President, Rostow, box 10): Eisenhower on limited war; an informal-record entry if FRUS or Goodpaster's notes date it.
- McNaughton's death, July 19, 1967: the place and his office (named Secretary of the Navy?) from a source read; the entry carries a Check.
- *Look*, Nov. 30, 1965: the day it reached the newsstands (FRUS's editors: by Nov. 16).
- Edward Kennedy's speech of Jan. 25, 1968: the place and the words (the *Congressional Record* or the press).

Foreign:
- Fanfani's letter of Nov. 20, 1965 and the exchange to Dec. 4 (FRUS III, docs. 205, 207; XII, doc. 120): entries for the letter and Rusk's reply, the release already entered.
- The Hanoi Foreign Ministry's statement of Jan. 4, 1966, and Hồ's letter broadcast Jan. 28, 1966: entries if not in.
- Marigold's mid-November steps (Harriman and Cooper in Rome; State's proposals to Lodge; Read's restricted list).

### Longley, *LBJ's 1968* (the reading agent, Oct. 28, 2026; notes/book-checks/longley-lbjs-1968.md)

National:
- The Republican Coordinating Committee's statement on the riots, 1967 (Longley 4; date not given).
- The leaders' briefing before the State of the Union, Jan. 17, 1968 (Daily Diary; Longley 21), and Connally's note (Lady Bird Johnson, *White House Diary*, 617–18).
- Members on the *Pueblo*, Jan. 23–27: Rivers (*Washington Post*, Jan. 27; *New York Times*, Jan. 24), Fulbright (Jan. 24), Nixon (*Chicago Tribune*, Jan. 28); Allott in the Senate, Jan. 10, 1969 (115 Cong. Rec. 432); Humphrey, Aug. 13? (*New York Times*, Aug. 14).
- FRUS XXIX:1 docs. 225, 226 (the *Pueblo* lunch and evening meetings, Jan. 25); FRUS VI doc. 65 (Feb. 10); FRUS XVII doc. 93 (NSC, Sept. 4); FRUS VII, Nov. 2 (Rusk to Jones, 525): not yet entries.
- Recordings not yet entered: McNamara to Johnson, Jan. 31, 7:24 a.m. (tape F68.02); Clifford, Mar. 31, 16:54; the calls of Aug. 29 to Humphrey, Criswell, Sanford, Clark, Muskie, Daley (Miller Center, WH6808.04–.05).
- The Fortas campaign's undated or ill-dated moves: Dirksen's news conference (early July; Goldstein to Jones, July 2); Russell's word to Griffin (Murphy, *Fortas*, 358–59); Griffin's "cronyism" and Rockefeller's defense (*Rocky Mountain News*, June 28); Nixon's "fresh mandate" (*Chicago Sun-Times*, Aug. 15); Humphrey and Nixon on the filibuster, mid-Sept.; Porter's visit to Califano before Sept. 13; Hart to Manatos, July 16; Shaffer's count, Aug. 5.
- The Chicago convention's informal record: Tom Johnson on Merriman Smith (May 20), Reedy (July 24), Stephen Smith on the film (July 30), Jones to Johnson (Aug. 21, 24), Humphrey's plank cleared (Aug. 24), Connally to O'Brien (Aug. 26), the birthday speech (Califano to Johnson, Aug. 26), vanden Heuvel (Aug. 28), Watson's names for Vice President.
- Chennault after Nov. 5: Hoover to Bromley Smith, Nov. 7; Rostow, Nov. 8, Dec. 10; Smith, Nov. 27 (Anna Chennault Record, LBJ Library); an aide to Humphrey, Sept. 27 (Solberg, 394); Deepe's memorandum, Oct. 28.
- The Daily Diary of Apr. 7, 1968 (Catalog, scanned) for the hour Johnson signed the Baltimore proclamation (Longley 128: 10:15 p.m.).
- Whether the Gun Control Act's signing (Oct. 22, 1968) and the news conference of Oct. 24 are in the calendar.

Foreign:
- Goldberg to Johnson, Feb. 22, 1968 (NA 2, POL 33-6); the Navy's plan to retake the *Pueblo* and the F-105 mission; Ball's committee on the *Pueblo* (Ball, 436); the inquiries about North Korea's Dutch-built fishing ship (Lerner, 211).
- Rusk and Clifford to Bùi Diễm, Mar. 20 (FRUS VI doc. 140 n.3; Clifford, 508); McNamara on Kosygin's invitation, Nov. 11 (Christian, 145).

### Gavin, *Gold, Dollars, and Power* (the reading agent, Oct. 28, 2026; notes/book-checks/gavin-gold-dollars-and-power.md)

- National: Dillon before the Joint Economic Committee, Aug. 17, 1962: the daybook's committees file has the hearing under Aug. 16 (Daily Digest D475; the Digest's day against the hearing's to be read again). The memoranda above marked "a lead", most in UPA's microfilms or the presidential libraries (each with Gavin's note in the table). Gilpatric's UPI speech of Oct. 19, 1963: the text not read (the entry rests on Gavin, 109). Eisenhower's *Saturday Evening Post* article on the troops, Oct. 1963: the issue.
- Foreign: McNamara–von Hassel, May 1966: no record found. The text of de Gaulle's press conference of Feb. 4, 1965 (*Discours et messages*, IV). Johnson's telegram to Califano, Dec. 23, 1967, as Gavin quotes it, is not in FRUS (FRUS prints another message; the entry's Check). The date France left the gold pool, 1967. Fowler's European mission, Aug.–Sept. 1965: the dates and the record.
- To read: the 8 FRUS and Public Papers items found and in To check; the Bulletin's text of Rusk at Frankfurt read (Nov. 11, 1963, 726, 729), the text of Kennedy's Oct. 31, 1960 statement as Gavin gives it (Sorensen, 406).

### Moyar, *Triumph Forsaken* (the reading agent, Oct. 28, 2026; notes/book-checks/moyar-triumph-forsaken.md)

- Foreign: Diệm's request for American combat units, Oct. 13, 1961 (Saigon to State, RG 218, CJCS 091; Moyar 135 n.54); Galbraith to Kennedy, Nov. 21, 1961 (Pike collection; Pentagon Papers, USVNR bk. 11, 406–09); Khánh's rally for the march north, July 19, 1964 (*New York Times*, July 20, 24, 1964); Vũng Rô, Feb. 16, 1965, and Market Time (Moyar 357–58); Gen. Harold K. Johnson's report of Mar. 14, 1965 (NSF, VNCF, box 191, LBJ Library); the Conein–Đôn meeting at the bistro, July 4, 1963 (Moyar 226–27; Miller 284–86); Diệm's expulsions of Bigart and Sully, Mar. 1962.
- National: Kennedy's lunch with Sulzberger on Halberstam, Oct. 1963 (undated in Moyar, 253); McGeorge Bundy to Johnson, Oct. 1, 1964, on the peace talk of the campaign (NSF, Memos to the President, box 2, LBJ Library); McNamara with the Joint Chiefs, Nov. 2, 1964 (Greene Papers); Madame Nhu on CBS, Aug. 1, 1963 (the date; the transcript).
- To read: the 23 FRUS documents in To check (found, not read); Moyar's sequel, *Triumph Regained*, for Aug. 1965 on.

### Gibbons, *The U.S. Government and the Vietnam War*, Part IV, 1965–66 (the back-fill agent, Oct. 29, 2026; notes/book-checks/gibbons-u-s-government-and.md)

- The polls Gibbons quotes from the press (Gallup, Harris, the Research Council's for the White House, 1965–66): each from its release (*The Gallup Poll*, III; Harris's columns in the *Washington Post*), a row of Passed over each.
- The Foreign Relations Committee's executive-session transcripts of 1966 Gibbons cites as unpublished: whether the Historical Series has printed them since; each entry resting on one has it in "To check:".
- The Record pages the run did not reach: Javits's report of Jan. 28, 1966 (not found by its words); Mathias, Mar. 1966; Nelson, Mar. 1, 1966; Symington and McGovern, Mar. 21, 1966 (each a Check in its entry).
- House and Senate Armed Services on the supplemental, Jan.–Feb. 1966 (McNamara's 200,000; Russell's "we are not winning much"): the hearings' days.
- Selective Service's monthly draft calls, 1965–66, from its announcements.
- The religious bodies' statements (the National Council of Churches, Dec. 4, 1965; the Synagogue Council, Jan. 15, 1966; Clergy Concerned's founding): their days and texts.
- Aptheker, Lynd and Hayden in Hanoi, Dec. 1965–Jan. 1966: the trip's days (the *New York Times*).
- Ginsburgh's memorandum that Gibbons prints as of 1967 (the context gives 1966): its year.
- The Voteview numbers of the McGovern and Clark amendments of Aug. 18, 1966, derived from the Record's Nos. 210 and 212: to be read on Voteview.
- Mansfield's group with Kỳ, Thiệu and Trần Văn Đỗ, Dec. 1965 (State, Lot File 70 D 102): the days of the conversations.
- Westmoreland's Historical Briefings and his cordon plan of Jan.–Feb. 1966 (COMUSMACV 0907): Westmoreland Papers, Center of Military History.

### Palermo, *In His Own Right* (the reading agent, Oct. 28, 2026; notes/book-checks/palermo-in-his-own-right.md)

- The FBI's leak of the King wiretap papers, May 1968 (`cal.1968-05-17.robert-kennedy`): the paper, the columnist (Drew Pearson's?) and the day. DeLoach to Tolson, May 17, is the record Palermo cites; its contents not given.
- Wheeler to Reuss on Loan, Feb. 3, 1968, NSF Country File, Vietnam, Box 102, LBJ Library (106 n.29): an entry once read.
- The Young Democrats' national convention, Hollywood, Fla., Nov. 1967, and the White House's and DNC's steps there (70, nn.59–61): the days.
- Bailey's remarks to the DNC, Chicago, Jan. 8, 1968 (96 n.93), and the DNC's form letter of Feb. 20, 1968 (n.95): the words.
- Johnson's "grandstanding little runt," Apr. 1, 1968 (Shesol, *Mutual Contempt*, 441, as Palermo cites it): read Shesol.
- The House resolution of Mar. 18, 1968 (132 members): its number and sponsors in the Record (Palermo cites *The Pentagon Papers*, 591, the edition unnamed).
- The ADA board's meeting, September 1967, which voted down alternative candidates: the day.
- The National Conference for New Politics, Chicago, Labor Day weekend 1967: the days (the entry has Sept. 2–4, a Check).
- The Conference of Concerned Democrats, Chicago: Palermo gives Nov. 30, 1967 and "two days," the rally "of the weekend"; the days.
- The FBI File on Robert F. Kennedy (microform, series 1–4): when it was released, for the entries' "Made public".
- Guthman and Allen, *RFK: Collected Speeches* (1993), and Dooley, *Robert Kennedy: The Final Years* (1995), cited by the book and by the new entries' To check: no cards yet.

### Reeves, *President Kennedy: Profile of Power* (the reading agent, Oct. 29, 2026; notes/book-checks/reeves-president-kennedy.md)

- Entered by the second patch (book-reeves-2), and out of this list: Prescott Bush's amendment, Capehart, Keating's Record, Van Zandt, Griffiths, Gore, Eisenhower on the tax cut, the RNC's resolution, Goldwater on Tito, the galas, the Massachusetts convention, Tito's visit.
- Undated in the book or not verified: Eisenhower's *Saturday Evening Post* article and his "nuts" on the moon program (457–58); Symington on the tax bill (625: Audiotape 101.4, which PRDE and the Miller Center do not catalogue); Ervin's bill to cut Bernhard's pay (467: the Record); the *Herald Tribune* cancelled at the White House (304); Bartlett's drink, "can't give up ... and get reelected" (484); the meeting of Apr. 5, 1963 dated by the schedule (not identified).
- The Joint Committee on Internal Revenue Taxation's walkout at Surrey's appearance, Jan. 1961 (332): Reeves writes "Robert Byrd, a West Virginia Democrat"; the senator is Harry F. Byrd. The day.
- Adzhubei and Gagarin at the White House, by Reeves August and July 1961 (231): Adzhubei saw Kennedy Nov. 25, 1961 and Jan. 30, 1962; Gagarin's visit not verified.
- The taping system's installation, 1962 (304): the date.
- The many meetings Reeves dates only by the President's daily appointments log (the Kennedy Library): the log is not online; each such entry's day rests on Reeves.

### Selverstone, *The Kennedy Withdrawal* (the reading agent, Oct. 29, 2026; notes/book-checks/selverstone-kennedy-withdrawal.md)

- Phước Vĩnh taken by the PLAF, Sept. 18, 1961 (34); Taylor's warning cable, Oct. 24, 1961 (39); Galbraith to Kennedy, Nov. 20, 1961 (47): FRUS 1961–63, I.
- State's circular on the war as a Vietnamese war, Apr. 11, 1962 (68): FRUS 1961–63, II.
- The Clay Committee's report: Selverstone gives its release as Mar. 22, 1963 (111); cal.1963-03-24.foreign-aid.
- Krulak's inspection, June 25–July 1, 1963 (133); Felt's thousand-man plan to the Chiefs, July 21, 1963 (136); the Chiefs' revised composition, Nov. 4–5, 1963 (193); Felt's "no longer valid," Feb. 15, 1964 (221): the JCS files.
- Hilsman's tracks, Sept. 14–15, 1963 (157); Diệm's end of martial law, Sept. 16, 1963 (158): FRUS 1961–63, IV.
- De Gaulle's statement on Vietnam, Aug. 29, 1963 (157); Sihanouk's proposal of a conference, Nov. 30, 1963 (211).
- Defense's "reaffirmation" of the thousand, Nov. 20, 1963 (200): the release.

### From the CQ Weekly Report, 1968, and the Walker Report (read Oct. 31-Nov. 1, 2026; notes/book-checks/)

CQ Weekly Report, 1968-08-16:
- Nguyễn Thành Lê's statement on Nixon and the Republican platform: the day (CQ, Aug. 16, 1968, 2181). CQ Weekly Report, 1968-08-30:
- The shelling of Saigon and Biên Hòa, Aug. 22, 1968 (CQ, 2337): MACV's or the papers' account, the casualties.
- Nguyễn Thanh Lê's news conference, Aug. 26, 1968: the delegation's own text (CQ quotes a translation).

### Bissell, *Reflections of a Cold Warrior* (batch 3, Oct. 29, 2026; notes/book-checks/bissell-reflections-of-a-cold.md)
- The USIB ad hoc committee's "The Military Build-up in Cuba," summer 1961: its date (Bissell; FRUS 1961–63, X). Cuba.
- Dulles's unpublished paper on the Bay of Pigs (Dulles Papers, boxes 138, 244, Princeton): to read. Cuba: Bay of Pigs.

### The MACV Command Histories, 1964 and 1965 (batch 3, Oct. 29, 2026; notes/book-checks/macv-command-history.md)
- SEACOORD (the Southeast Asia Coordinating Committee): Taylor's proposal of September 1964 and Rusk's concurrence (History 1964, 166–67, nn.61–63): FRUS 1964–68, I and XXVIII, for the day. Vietnam.
- The Command History's Annex A (special operations, MACVSOG), 1964, published separately: not in the copy read; Marolda cites it for the raids of July 30–31 (`cal.1964-08-02.vietnam`).
- When each volume was made public (its declassification): the pages carry regrading stamps ("20 NOV 1975"; "Order Sec Army By TAG per 830624"); the date not settled, so no "Made public:" line was written.
- The command's organization, 1965: the 1st Logistical Command (Apr. 1), III MAF (May 7), USARV (July 20), Task Force Alpha (Aug. 1) and Field Force, Vietnam (Sept. 25): the History's chronology (479–81) and ch. II; whether the calendar should hold the command's structure as it holds the MACV–MAAG merger of 1964 (`cal.1964-05-15.vietnam-2`).
- MACV's public confirmation of North Vietnamese units: the 101st Regiment (July 15, 1965), five regiments (Nov. 7): the History's chronology only; the press releases (MACOI) and the *New York Times* of the next days.
- The Honolulu conferences of Sept. 28 and Dec. 10, 1965 (Sharp and Westmoreland): chronology only; FRUS 1964–68, III.
- The Marble Mountain and Chu Lai attacks of Oct. 27, 1965: chronology only.
- The 1966 volume (the DMZ, Attleboro, Masher, Crimp) was not among the copies: to fetch.
- The war table: figures the Histories print that the table lacks "then" (U.S. strength, casualties, Viet Cong and RVNAF strength, infiltration, 1964): the book-check file, "The war table (for the merger)", for tools/indicators/make_war_forces.py.

### McPherson, *A Political Education* (batch 3, Oct. 29, 2026; notes/book-checks/mcpherson-political-education.md)
- Panama, Jan. 1964: Fleming's call on the flags, the day; the International Commission of Jurists' hearing of the Army's case (McPherson 216–17, 221–22).

### Clifford, *Counsel to the President* (batch 3, Oct. 29, 2026; notes/book-checks/clifford-counsel-to-the-president-2.md)
- Bunker's personal message of May 23, 1968, on regression in the hamlets (Clifford, 540): FRUS 1964–68, VI.
- Kỳ to Bunker, Nov. 6, 1968, two months to settle the format (Clifford, 599; `cal.1968-11-06.vietnam-paris-2`); Bunker's report on Thiệu's objections, Oct. 17, 1968 (578; `cal.1968-10-17.vietnam-paris-2`): the telegrams, FRUS 1964–68, VII.

### Jones, *The Bay of Pigs* (batch 3, Oct. 29, 2026; notes/book-checks/jones-bay-of-pigs.md)
- The intercepted Soviet cable of early April 1961 Jones mentions (undated). Cuba: Bay of Pigs.
- Bowles's memorandum against the operation, as Higgins gives it (undated in Jones).
- Dulles's "even better than Guatemala" remark (undated).
- Bender's assurance to the brigade's officers (an operation's level, undated).
- Cubela, Sept. 5 and Sept. 25, 1963; Johnson's coup meeting, Apr. 7–8, 1964; AMLASH's end, June 1965: the Inspector General's report of 1967 and the 303 Committee's minutes. Cuba.

### Rusk, *As I Saw It* (batch 3, Oct. 29, 2026; notes/book-checks/rusk-as-i-saw-it-1990.md)
- Herter's MRBM offer, Dec. 1960 (Rusk 263); the Angola vote, Mar. 1961 (Rusk 274); Zhou's statement, May 10, 1966 (Rusk 289); Rusk to Dobrynin before the invasion, July 1968 (Rusk 361; FRUS 1964–68, XVII); Rusk at the General Assembly, Oct. 1968 (Rusk 361–62); Rusk's eyes-only cable, mid-Dec. 1966 (Rusk 468); Rusk at Montevideo, Nov. 1965 (Rusk 571); Johnson's recognition of the Dominican junta, Dec. 1963 (Rusk 370).

### Sorensen, *Kennedy* (batch 3, Oct. 29, 2026; notes/book-checks/sorensen-kennedy.md)
- The General Assembly's resolution on weapons in orbit, Oct. 17, 1963 (Sorensen, 743): an entry.

### Westmoreland, *A Soldier Reports* (batch 3, Oct. 29, 2026; notes/book-checks/westmoreland-soldier-reports.md)
- Nixon in South Vietnam, February 1964 (`cal.1964-02.republican-party-2`): the month; Nixon's own statements of the trip.
- Westmoreland against the Joint Chiefs' proposal on the dependents and the Marines (112), late 1964: the message.
- The White House's statement of June 1965 that the mission had not changed (135): its day; the Public Papers or the press secretary's briefing.
- The congressional committee on the M-16 in Saigon, mid-June 1967 (158): Ichord's subcommittee of House Armed Services, its report and dates.
- Mayborn and Bruce Clarke on the M-16 for Johnson, 1967 (202): the report.
- Schlesinger's letter to the *Washington Post*, Mar. 22, 1968 (335), for the owner's ruling.
- Johnson's answer on nuclear weapons, news conference of Feb. 16, 1968, 1968–69 Pub. Papers 230, at 234: the entry is `cal.1968-02-16.transition-and-staff` (one entry, the news conference); the answer to be added to its `c`, with `also: [vietnam-khe-sanh]`.
- The single manager for air, March 1968 (`cal.1968-03.vietnam-khe-sanh`): the day of the order (Momyer's) and of the cables to Wheeler and Sharp.
- Westmoreland's off-record briefing of August 1967 ("momentous decision") and his late-December interview (237–39, 312).

### Rusk, *As I Saw It* (batch 3, second run, Nov. 4, 2026; notes/book-checks/rusk-as-i-saw-it-1990.md)
- Rusk and Gromyko at Vienna, May 1965 (Rusk 358; FRUS 1964–68, XIV); Zhou Enlai's statement of May 10, 1966 (Rusk 289; its text; entered); the Montevideo incident, Nov. 1965 (Rusk 571; the day, the photograph; entered).

### Ball, *The Past Has Another Pattern* (batch 3, second run, Nov. 4, 2026; notes/book-checks/ball-past-has-another-pattern.md)
- The OECD's ratification, Mar. 16, 1961 (221); the political union scheme, Apr. 1962 (260); Mikoyan to Havana, Nov. 2, 1962 (308); the Congo of 1963-64 (322); Makarios's proposals, Nov. 1963 (338); Johnson at Honolulu, Feb. 1966 (427); Macmillan to Eisenhower, 1960, on a "peripheral alliance" (209: the record, FRUS 1958-60).

### Guthman and Shulman, eds., *Robert Kennedy in His Own Words* (batch 3, second run, Nov. 4, 2026; notes/book-checks/robert-kennedy-in-his.md)
- Houphouët-Boigny's visit to the United States, 1962 (275); the Dominican–Haitian dispute, spring 1963 (386); Bosch's fall, Sept. 25, 1963, and Martin's return (387).

### Guthman, *We Band of Brothers* (batch 3, second run, Nov. 4, 2026; notes/book-checks/guthman-we-band-of-brothers.md)
- Robert Kennedy in Poland, June 1964 (274–75).

### White, *The Making of the President 1968* (batch 3, second run, Nov. 4, 2026; notes/book-checks/white-making-of-the-president-1969.md)
- Dec. 21, 1967, Canberra: FRUS or the Australian record for Johnson's briefing of the cabinet.

### Paterson, *Contesting Castro* (batch 3, second run, Nov. 4, 2026; notes/book-checks/paterson-contesting-castro.md)
- The exercise near Puerto Rico, Apr. 1962, 40,000 troops: its name, island and days (`cal.1962-04.cuba`).
- Montecristi's raid (May 1962) and the DRE's (Aug. 1962): the days and targets.
- Castro's trip to the Soviet Union, late Apr. 1963: the days (Halperin, *Rise and Decline of Fidel Castro*, 210–46).
- Lansky's Riviera nationalized, Oct. 1960: under which act.
- Castro's support of the invasion of Czechoslovakia, 1968: the speech and its day.
- Alpha 66's raids of 1962; the Florida arrests and the raids of Aug.–Nov. 1963 (George Volsky's USIA reports, Draper Papers; FBI, Brennan to Sullivan, Nov. 4, 1963).
- Pawley's memoir, "William D. Pawley's Book" (unpublished; Anita Pawley): the days of the trips to Trujillo.

### Jones, *The Bay of Pigs* (batch 3, second run, Nov. 4, 2026; notes/book-checks/jones-bay-of-pigs.md)
- Cubela's trial, Mar. 1966: the days of the trial, the sentence and the commutation (*Washington Post*, Mar. 8, 11, 1966; Reuters, Mar. 8; FRUS 1964–68, XXXII, the editorial note at p. 743, not placed in the daybook).
- The 303 Committee's record of June 2, 1965 (Raborn's request): FRUS 1964–68, XXXII, doc. 302 n. 2 names it.

### Fursenko and Naftali, *Khrushchev's Cold War* (batch 3, second run, Nov. 4, 2026; notes/book-checks/fursenko-khrushchevs-cold-war.md)
- Aug.–Oct. 1960: Brown's and State's views on Souvanna; Eisenhower's dominoes (memoir) (329): the days (Eliades; *Waging Peace*, 607).
- The rest of the work, pp. 451–545, unread.

### Dobrynin, *In Confidence* (batch 3, second run, Nov. 4, 2026; notes/book-checks/dobrynin-in-confidence.md)
- Khrushchev's announcement of the cut of 600 million rubles in military spending, Dec. 13, 1963 (to the plenum; the Supreme Soviet, Dec. 16): not in the calendar (152).
- The civil air agreement with the Soviet Union, signed Nov. 4, 1966: its U.S.T. cite and an entry; the first Aeroflot flight to New York, July 15, 1968 (150).
- The undated talks of the book-check's Passed over, each with the FRUS volume to look in (1964–68, XIV); the pagination of the three earlier Dobrynin cites (the book-check).

### McNamara, *In Retrospect* (batch 3, second run, Nov. 4, 2026; notes/book-checks/mcnamara-in-retrospect.md)
- Lodge's report of Khánh's talk of May 4, 1964 (not in the daybook under the day).
- Taylor's cable to Rusk of April 1965, "No amount of bombardment" (McNamara, ch. 7; `cal.1965-04.vietnam-3`): its day and number.

### Califano, *The Triumph and Tragedy of Lyndon Johnson* (batch 3, second run, Nov. 4, 2026; notes/book-checks/califano-triumph-and-tragedy-of.md)
- Andreas Papandreou's arrest, Apr. 1967, and Johnson's word to the junta (243).

### Branch, *Parting the Waters* (batch 3, Oct. 29 and Nov. 3, 2026; notes/book-checks/branch-parting-the-waters.md)

- Ecuador: the military coup against President Carlos Arosemena, July 1963 (New York Times, July 12, 1963, 1, cited by Branch, 851 n.2); no thread for Ecuador found.
- Rallies for Birmingham in Birmingham, England, and Havana, May 1963 (Chicago Defender, May 11, 1963, 4, cited by Branch, 806 n.9).

### Branch, *Pillar of Fire* (batch 3, Oct. 29 and Nov. 3–4, 2026; notes/book-checks/branch-pillar-of-fire.md)

- Taylor's cable, "Khanh has a 50/50 chance of lasting out the year," and Khánh's state of siege, Aug. 7, 1964 (Gravel ed., *Pentagon Papers*, II, 329; III, 530–33).
- Rusk's cable, "a pervasive infusion of Americans" (Karnow, *Vietnam*, 361).
- Bundy from Saigon, Feb. 4, 1965, "a civil war within a civil war" (McNamara, *In Retrospect*, 170): the calendar's Feb. 4 entries not checked against it.
- Malcolm X in Paris refused, Feb. 9, 1965 (Legat, Paris, to Director, Feb. 11, 1965, FMX-233): France's record.
- Tanzania's tacit asylum to Moses, summer 1968 (int. Moses, Feb. 15, 1991): the government's record.

### Branch, *At Canaan's Edge* (batch 3, Oct. 29 and Nov. 3–4, 2026; notes/book-checks/branch-at-canaans-edge.md)

- Tiger Force, 101st Airborne, 1967–68: the dates of its operations in Quảng Ngãi and Quảng Tín and of the Army's inquiry (Toledo *Blade*, Oct. 19–22, 2003; Branch, 713).

### Nixon, *Six Crises* (batch 3, second run, Nov. 4, 2026; notes/book-checks/nixon-six-crises.md)

- Venezuela, December 1961: the newspaper Nixon calls "Clarion" (223 n.3), its name and the day of its suspension; the days of the demonstrations and the deaths.
- Peru, December 1961: where and how the two students' statement was made (231 n.4).
- The Kennedy administration's retention of Thompson at Moscow (248): the roster holds his tenure; no date given here.

### Bird, *The Color of Truth* (batch 3, Nov. 4, 2026; notes/book-checks/bird-color-of-truth.md)

- Indonesia, 1965-66 (Bird 351-354): the CIA's assessment of Jan. 3, 1966, and Komer's report to Johnson of Feb. 10, 1966 ("some 100,000 Communists have been killed"): to set against the Indonesia thread.

### Woods, *J. William Fulbright, Vietnam, and the Search for a Cold War Foreign Policy* (batch 3, Nov. 4, 2026; notes/book-checks/woods-j-william-fulbright-vietnam.md)

- Trần Văn Đỗ's and the South Vietnamese embassy's protest of Fulbright's charge, Feb.-Mar. 1967: the day (Fulbright to Đỗ, Mar. 3, 1967).
- Ness's letter from Cairo, early Feb. 1967: whether the *Baltimore Sun* of June 11, 1967 printed it (Made public?).

### Westmoreland, *A Soldier Reports* (batch 3, second and third readings, Nov. 3–4, 2026; notes/book-checks/westmoreland-soldier-reports.md)

- The State cable of Feb. 1965 on a "climax" (118): FRUS 1964–68, II.
- Vance to McNamara, July 17, 1965 (143): FRUS 1964–68, III.
- Westmoreland's requests for B-52 strikes, Mar. and June 1965 (137), and for the Army brigade and the Phú Bài battalion, Mar. 1965 (125): the messages.
- Westmoreland's letter to Khánh on the hostage captain, Sept. 1964 (79).

### The MACV Command Histories, 1964, 1965, 1967, 1968 (batch 3, second runs, Nov. 3–4, 2026; notes/book-checks/macv-command-history.md)

- The 1967 volume's J5 studies (1024-29), undated in the text: Crystal Ball, the casualties after a bombing halt, a token withdrawal, operations in Cambodia, American forces into Laos, Cambodian rice; their dates in the notes.
- The saga of Nguyễn Văn Bé (1967 vol., 669-72): the day of his return to his hamlet.
- The 1967 volume's Annexes B (civilian casualties), C (the Montagnards), D (international political developments and the constitution), I (the list of operations); the 1968 volume's Annexes A (Tet in retrospect) and B (the barrier) and its Chs. III, VI-XII: not read.
- Kỳ's decree making the Military Academy a four-year school, Dec. 13, 1966 (1967 vol., 181); Westmoreland's reply on the general reserve battalions, Mar. 3, 1967 (193).
- The 1966 volume (still not among the copies).
- SEACOORD (1964 vol., 166-67, nn.61-64): Saigon 870 (Sept. 16), 913 (Sept. 19), State 727 (Sept. 25), Saigon 1080 (Oct. 10), 1415 (Nov. 6), 1964: not in the daybook's FRUS; the State files.
- The television plan for South Vietnam (1964 vol., 76-77, 176): the Mission's TV subcommittee; its 1965 sequel.
- The 1964 volume: the sector intelligence centers before Bình Giã and Đại Ngãi (39); the airfields' change "when the 25th Division" moved (114); Northern Toll (178); the radio retrofit (179); the RVNAF promotion study (26).
- The 1965 volume: the PBRs' arrival (57); the Vietnamese Marines' five-year plan (70); the tailored corps concept, April (96); the Washington meeting on combined command, mid-March (100); the 2d Signal Group and the 18th Engineer Brigade (106); the Secretary of the Army's direction of Nov. 19 (115); the April reprogramming (125); "special strike zones" (188); Saigon's 1966 defense budget approved Jan. 17, 1966 (132).
- The *Muskingum* at Đà Nẵng, Oct. 30, 1964: what happened (the History has only CINCPACFLT's question).
- 1968 vol., Ch. III: the weapons first found or used (106-19) and the terror incidents (140-48), each with its page; the corps-by-corps attacks (155-95) not entered; the NLF's statement of Nov. 3 (40); Hanoi's flour request (52).
- 1968 vol., Ch. IV: the weapons programs' approvals (261-70), the mobilization decrees (270-75), the RVNAF's units and pay (281-308, 316-43); the Free World section (348-55) is not in the copy: another copy needed.
- 1968 vol., Ch. V: Combat Lancer's F-111As (Apr. 5, 10); Capt. Gerald O. Young's rescue (431); the merchant ships attacked in the channel to Saigon (Aug. 10-Dec. 4, 459-60); the Mobile Riverine Force's operations (466-72); Turnpike's first day (407, the columns garbled); the Đức Lập battle's size (403 against the pending entry of Aug. 23).
- 1968 vol., Ch. XI: New Castle, the prisoner study, the 142-page report, the cease-fire and verification studies, POSEC, the Long Range Planning Task Group (783-95): their days and subjects in J-5's monthly histories (the notes).
- 1968 vol., Ch. XII: the ICRC's telegram to Hanoi on 40 sick and wounded prisoners, Jan. 16 (859); Sgt. Buddy Wright's escape, Sept. 22 (849).
- The 1968 volume's unread chapters and annexes (above, "Where I stopped").

### Fursenko and Naftali, *Khrushchev's Cold War* (batch 3, third run, Nov. 4, 2026; notes/book-checks/fursenko-khrushchevs-cold-war.md)

- The rows above marked "lead," each with its page and note; chiefly: the Presidium's and Khrushchev's acts the work dates only to a month (the Minister of Agriculture, March 1963; Kozlov's stroke; the plot's beginnings, 1963; the boundary message, Dec. 31, 1963 or Jan. 1964; Khrushchev's Scandinavian and Egyptian days, May–June 1964, entered by month only).
- Khrushchev's Berlin speech, Jan. 16, 1963 (by FRUS 1961–63, V, doc. 280): the publication of the December letters (the work's "next day").
- The Volkogonov Collection, Library of Congress (Malinovsky's, Zakharov's, Ivanov's papers of Sept. 1962): its finding aid, for copies the series could cite.
- BBC Scotland's interviews of Shumkov and Chebrasov; David Coleman's transcripts of the ExComm of Nov. 14 and 16, 1962 (the work's note: to appear in vol. 4 of the Miller Center's *Presidential Recordings*, 619 n.58).

### Woods, *Fulbright: A Biography* (batch 3, Nov. 4, 2026; notes/book-checks/woods-fulbright.md)

- Trujillo's contract with Igor Cassini (Woods 307): the Dominican files Pincus photographed; Cassini's indictment's day (1963).
- The Thai Foreign Minister's statement of Dec. 1967: its day and words.

### Sorensen, *Kennedy* (batch 3, third run, Nov. 4, 2026; notes/book-checks/sorensen-kennedy.md)
- The Azores lease and Portugal's pressure (538 n.3); the four accidental penetrations of Soviet air space (541 n.1); Bolshakov's letter in a folded newspaper, a Berlin concession (554); Macmillan's anger at the Hawk offer to Israel (558); the Skipjack sale withdrawn (572); Diefenbaker's staff paper (575); the Pakistani Ambassador's tirade (664); Kennedy's letter to Diem, late summer 1963 (658); Acheson's letter after the crisis (719); the Joint Chiefs' written views on Laos (644–45); Macmillan's letter on testing, early 1962 (622).
- The pages 593–746 listed in the third run's Passed over as "not checked": a fourth run to set each against its day and cite or enter it (Laos and Vietnam, 639–61; China, India and Pakistan, 661–66; the missile crisis's dense days, 697–718; the aftermath, 719–28; the test ban's ratification and the wheat sale, 729–46; Berlin's later incidents, 593–600).

### Fursenko and Naftali, *"One Hell of a Gamble"* (batch 3, second run, Nov. 4, 2026; notes/book-checks/fursenko-one-hell-of-a.md)
- The rows of the book-check's Passed over marked "lead," each with its page and note; chiefly the KGB's and Presidium's acts the work dates only to a month or a season (Castro's talks with Alekseyev of May 1960 and Feb. and Mar. 1962; Castro's purge of the security services, Aug. 1960; the GRU in Havana, fall 1961; Moscow's monitoring of the landing, Apr. 15–18, 1961, from Alekseyev's cables of Apr. 17 and 18, file 88631, vol. 3, 169–71).
- The Second Declaration of Havana (Feb. 4, 1962, to check), quoted at 168: not in the calendar.
- A Taiwanese U-2 shot down over China, Sept. 8, 1962 (214): not in the calendar.
- Barghoorn's arrest, Oct. 31, 1963 (344): to check against the calendar.

### Novak, *The Agony of the G.O.P. 1964* (batch 3, third run, Nov. 4, 2026; notes/book-checks/novak-agony-of-the-g.md)
- The *Athens Post*'s interview with Goldwater before Greece's election of Nov. 1963 (243 n.4).

### Sorensen, *Kennedy* (batch 3, fourth run, Nov. 4, 2026; notes/book-checks/sorensen-kennedy.md)
- The Joint Chiefs' written views on Laos, late Apr. 1961 (644-45; FRUS XXIV); the neutral neighbors' refusal, 1961 (640-41); the warnings through the Warsaw talks, Mar. 1961 and June 1962 (642, 662; FRUS XXII); the Seventh Fleet and the war games in Thailand, spring 1963 (648); Madame Nhu's tour and remarks, Aug.-Nov. 1963 (657, 659); Menon's removal, the Nehru–Ayub statement, the air defense agreement for India (663-65; FRUS XIX); the NATO Council's backing, Oct. 1962 (705; FRUS XI); the letters of Nov. 19, 1962 to the allies on the IL-28s (720); Khrushchev's letter on Nixon's defeat (721); the MIG attack on the shrimp boat, Feb. 1963 (722); the end of jamming and the IAEA agreement, June 1963 (733); Kennedy and the Navy over the interception line, Oct. 24, 1962 (710); the Alphand meeting at Andrews, Mar. 26, 1961 (FRUS XXIV, doc. 40: not in the calendar; not in Sorensen).

### Thomas, *Robert Kennedy* (batch 3, fourth run, Nov. 4, 2026; notes/book-checks/thomas-robert-kennedy.md)
- Robert Kennedy's London stop on the way home from the Far East, late Jan. or Feb. 1964 (Thomas: February; the Bruces' dinner, Ann Fleming's letter in Amory, ed., *The Letters of Ann Fleming*).

### The gazetteer and the name entries from the readers' leads (Nov. 5, 2026; Cosmas and Asselin book-checks)

- Xóm Bàng (the ammunition depot of Rolling Thunder's first strike, `cal.1965-03-02.vietnam`, `cal.1965-03-01.vietnam-air-war-2`) and the Quảng Khê naval base (`cal.1964-07-03.vietnam-34a`, `cal.1965-03-02.vietnam`): not in the gazetteer, no Wikipedia article giving their coordinates found (en "Quảng Khê" is a commune of Lâm Đồng; vi.wikipedia puts the base "near the mouth of the Gianh River", and the Gianh River's article gives one point, not the mouth's). An Army Map Service sheet (L7014) or a USAF target list would place them; then tag those two entries.
- Nguyễn Văn Linh (COSVN's head, `cal.1961-03-14.vietnam-hanoi`), Hoàng Văn Hoan (`cal.1964-06-27.vietnam-hanoi`) and Trần Quốc Hoàn (Asselin's lead): the calendar names the first two in notes only and the third nowhere, so no name entry was made; add one when an entry's `c` names them.
- Lt. (j.g.) Karl Phaler's letter "from near Tuy Hòa" (`cal.1967-05.vietnam-congress`) left without `place:tuy-hoa`: the letter's place is approximate and the event is its receipt by Fulbright.

### Taylor, *Swords and Plowshares* (batch 4, Nov. 6, 2026; notes/book-checks/taylor-swords-and-plowshares.md)

- The joint provincial surveys' pilot in three provinces (250), and the CIA's Montagnard training (251). Undated, 1962. FRUS 1961-63, II.
- The State-Defense team sent round the NATO capitals on the surface-ship MLF (210). Undated. FRUS 1961-63, XIII.
- Quát's municipal and provincial elections, about 70 percent voting (343), and the relief of "Little" Minh as commander in chief (343). Undated in the book, spring 1965. The embassy's cables, FRUS 1964-68, II.
- Taylor's letter to Kỳ on priorities (345). Undated, late June 1965. FRUS 1964-68, III.

### Bernstein, *Guns or Butter* (batch 5, ninth run, Nov. 5–6, 2026; notes/book-checks/bernstein-guns-or-butter.md)

- Rusk at an Army hospital in Saigon (408; 1966, a year only); the children's views private.

- **The PRC's numbered "serious warnings" to the United States, 1960–69** (the owner, Nov. 18, 2026: "Option 1 with option 3 as a lead"). The Foreign Ministry spokesman's serial protests at U.S. warships and military aircraft entering the waters and airspace China claimed (off Fujian, Guangdong, the Xisha Islands), numbered from Sept. 1958 to past the 470th by 1969. The *Waijiao dashiji* vols. II–III print only each year's run, entered as a year-dated entry each year (`cal.1960-01-08.china` … `cal.1969-01-04.china`); the milestones they date (the 100th, May 26, 1960; the 200th, Apr. 26, 1962; the 400th, Apr. 5, 1966) are entries of their own. Each warning was printed in *Renmin ribao* (and *Peking Review*), with its day and the intrusion it answered: each its own entry when the papers are held.

### Qian Xiangli, *Lishi de bianju* (CUHK vol. 5, run v5-1964-65f, Dec. 9, 2026; notes/book-checks/qian-xiangli-lishi-de-bianju.md; notes/leftovers/cuhk-v5-1964-65f-audit.md)

- Mao to his nurse Wu Xujun 吴旭君, on the resistance to him and on whom he can trust with the handover. Qian (408) prints it with no date, not even the year. Where to look: Pang and Jin, *Mao Zedong zhuan, 1949–1976*, II, 1389–90 (cited by Qian 408).
- Pages the dec17-left readers left (patches `2026-12-21-dec17-pages-a`, `-b`, Dec. 21, 2026; merger's copy). From the run's notes in `notes/book-checks/` (`survey-of-international-affairs.md`, `keesings-contemporary-archives.md`, `watt-survey-of-international-affairs.md`):
  - Survey 1961, 257-58: Teller's showing that a large underground cavern could muffle explosions is given no date (`cal.1961.testing-3` and after). The Joint Chiefs' testimony (`cal.1961-02.testing`): the House subcommittee's printed hearing. N.Y. Times, May 21, 1961, and Documents on International Affairs, 1961, 465-73: not read.
  - Watt, Survey 1962, 279-80: the text of Gheorghiu-Dej's report (Dallin, *Diversity*, 370-77) gives its day (`cal.1961.comecon`); J. F. Brown, "Romania and Bulgaria", 108-11 (279 n.1): no card. Khrushchev's "division of labour" plans for Eastern Europe are given no date. A thread for Romania to propose.
  - Keesing's XIV, 19659: Youlou's suspension from priestly office is given no date (18149 B, `cal.1963-08-15.africa-4`); the calls to de Gaulle by unnamed eye-witness accounts (`cal.1963-08-15.africa-2`); a thread for Congo (Brazzaville) to propose (`congo-brazzaville`). 19644: the Defence Minister's name as the scan reads it, "Sung Un Kim" (`cal.1963-03-22.korea-leadership`). 19644 above the sub-item: the -a reader did not read it for units (the -b reader did). Vol. XIII, 19008 B (the Persian earthquake, Sept. 1962): not in the copy.
- Laos, 1960-61 (the Rust runs of Dec. 21-22, 2026, `notes/book-checks/rust-before-the-quagmire.md`): the records and sources Rust cites, not read.
  - Records: registered in `inbox/witnesses/2026-12-21-laos-1959-60-h.yaml`. FRUS 1958-60, XVI is online and would settle many "To check:"; its microfiche supplement (the Mar. 4-19 and June 7-8, 1960 telegrams; CINCPAC's of Aug. 17 and Sept. 30; Brown's of Aug. 17, 187 n.32; the despatch of Sept. 27, 197 nn.55, 57, 202 nn.1-2) is not. Fromer's memorandum of Jan. 19, 1960 (RG 59; 154 n.64; `cal.1960-01-21`). Parsons papers (JGPP, box 2, folders 56-57; box 13, folder 17), Brown's oral history (Feb. 1, 1968), Tobler to Saccio, Jan. 21, 1960 (RG 469): not held.
  - Lair's money flight to Savannakhet and the PARU teams (240-41; Lair interview, Dec. 11-13, 2001, Vietnam Center); Parmly's Paksane plan and Ipsen's howitzer training (240; Ahern, *Undercover Armies*, 301); undated in Rust. The Soviet reply to Thompson, "Force can always be met by force" (253): FRUS 1961-63, XXIV, and the Moscow telegrams of Jan. 1961.
  - To date: Twining's remark (210; `cal.1960-09-30.laos`); Eisenhower's of Nov. 9 (218; John S. D. Eisenhower, *Strictly Personal*, 285); the gas rationing, Sept. 21 by Rust against `cal.1960-09-20.laos-7`; the Gates interview (193 n.46) and Peggy Ann Brown's (185 n.28), undated; the source of the NSA alert of Dec. 14 and of Felt's order.
  - Later recollections for `gloss`, not yet put in: Brown's (184 n.27, 201 n.71), Parsons's "caught in the middle" (200).
  - Units in Rust still to tell are not leads: the lists under the runs r, q, j and "Image check" in the book-check file.
- Laos, 1960-61 (the Dommen, Toye, Urquhart and Stanford press runs of Dec. 21-22, 2026; `notes/book-checks/dommen-conflict-in-laos-1964.md`, `toye-laos.md`, `urquhart-hammarskjold.md`, `stanford-laos-1960.md`).
  - Records and texts not read: witnesses in Dommen's notes (146 n.1, 156 n.2, 170 n.3, 178 n.2, 189 n.4, 193 n.7, 240 nn.2-3; `sources/witnesses/by-work/dommen-conflict-in-laos-1964.yaml`); Appendix IV's texts against the Aug. 1960 entries; the Red Flag text behind Dommen 136 (`cal.1960-04-16.china-leadership`); the NCNA dispatch of Aug. 2, 1961 (136 n.3; `cal.1961-08-02.laos`); the source behind Souvanna's telegram of Dec. 11, 1960 (172); Burchett (1963) on the Loei helicopter (155 n.2). Sisouk Na Champassak, *Storm over Laos* (1961), and Zukrowski's interviews with Kong Le are not held.
  - To settle: the day of the April 1960 election (Dommen 129, 131-32, against `cal.1960-04-24.laos`); the Sam Neua NLHS candidate and the observer (132-33; the Hammarskjöld papers); the Savannakhet fraud charges and the Santiphab and National Union statements (133; *Lao Presse*, Apr. 25-29, 1960); the 1971 edition's pages against the 1964 copy.
  - Toye, not yet searched in the calendar (dated or loosely dated there): 135 (Souvanna chosen Assembly chairman, May 1960); 136 (Somsanith's approval, the deputy's words, June 6); 147 n.18 (the Aug. 17 Savannakhet communiqué); 151 (the U.S., French and British statement of Sept. 27); 152-53 (aid direct to Phoumi, about Oct. 17); 154-55 (clandestine radio aid; the artillery battalion "since September"; the Nov. 23 and 28 actions); 161 (Sihanouk on an enlarged Geneva conference; the British on a neutral Laos); 165-69 (the rocket-fitted Harvards; Harlech to Kennedy; the Fort Bragg inspection, year not given; Vang Vieng, against `cal.1961-04-23.laos`; the cease-fire of Apr. 28-May 3; the government's four-company attack).
  - Urquhart, not found in the calendar: the U.S. "would never back Souvanna" and Hammarskjöld's urging of the King through Zellweger (365, late Dec. 1960); the Thai "would prefer to intervene now" (363, Sept. 18, 1960); the Pathet Lao's "some three-fifths" at the April 1961 cease-fire (365); Hammarskjöld's annoyance at the leak of the Jan. 5, 1960 cable (358, undated).
  - Press copies: *Asian Recorder* 3779, the start of the Laos article of Feb. 5-11, 1961 (`cal.1960-12-28.china-2`); Keesing's after 17719 (the Soviet economic aid and U.S. aid resumption its headline names); *New York Times*, Jan. 6 and 9, 1961 (behind Facts on File). Siam's change of attitude to Vientiane, which Keesing's gives without a date in its Sept. 28-30 narrative: a dated Siamese statement.
  - Units still to tell are not leads: the lists in the book-check files (Dommen, pp. 139-176 and "Image check"; Urquhart, pp. 358-370).

### FRUS 1961–63, documents of March 1961, second set (Dec. 22–23, 2026; notes/book-checks/frus-1961-03-2.md, frus-1961-03-2-haiku.md)

- Named in the notes, not read (rows in the witness files): Warsaw telegrams 1255, 1262, airgram G-351 and Deptel 931 (XXII, doc. 11); Parsons to McGhee, Mar. 10 (XXII, doc. 12 n.3); Djakarta telegram 2154, Deptel 1368, AIRA C-109 of Oct. 26, 1960 (XXIII, doc. 152); Moscow telegram 2139 (XXIV, doc. 27 n.4); USUN telegram 2373 (XX, doc. 46 n.3); Chaban-Delmas on Algeria, Lot 66 D 149 (XIII, doc. 225 n.1); USUN telegrams and U.N. docs. S/4776, S/4785 on the Jerusalem parade (XVII, doc. 19).
- [1961 Pub. Papers 176]–81, the message on the Alliance for Progress, Mar. 14: not read (`cal.1961-03-14.latin-america-3`).
- X, doc. 59, the meeting of Saturday, Mar. 11, on Cuba (named in X, doc. 55 n.1); the Dobrynin and Hammer report of an export license (V, doc. 43).
- Checks open for another record: the days of the Armistice Commission's finding and of the U.S. approach (`cal.1961-03-16.middle-east-3`, `cal.1961-04-01.middle-east`); the places and days of the Special Group items of Mar. 8; `cal.1960-12.spain`; `cal.1961-02.cuba-bay-of-pigs`; the meeting near Novosibirsk for the talk on crab meat, the Congo and the U.N.

### FRUS documents of Dec. 1961, list 6 (Dec. 23-24, 2026; notes/book-checks/frus-1961-12-6-sonnet.md)

- I, doc. 321, n.2: Department telegram 556 on the defoliants: the FRUS editors found no copy of it (no copy).
- XXI, doc. 55, nn.1-2: EUR's memorandum of Oct. 3 and Johnson's of Dec. 11, 1961: not found (cal.1961-10-09.africa-algeria-morocco, cal.1961-12-11.africa-algeria-morocco).
- XX, doc. 164, n.2: no other record of Gullion's telephone talk with Kennedy found (cal.1961-12-15.congo-5).
- *Washington Post*, Dec. 14, 1961, on an operation the CIA papers do not name (X, doc. 283): not read (cal.1961-12-14.cuba-5).

## The Executive roster

- NSCID No. 1: the texts of 1958, 1964 and 1972 not in the file (`usib.yaml`). Open on archive.org, the CIA's CREST copies (Oct. 23, 2026): the text effective Feb. 17, 1972 (`CIA-RDP87B01034R000700020013-3`); a 1958 draft (`CIA-RDP85S00362R000600150011-7`, "Concurred in by the IAC 21 January"), with the drafts of 1957; for 1964 only Bundy's approval of the revisions, Mar. 27, 1964, "the President's decision of March 5, 1964 on the reorganization of the USIB" (`cia-readingroom-document-cia-rdp80b01676r000400180031-7`; the text exempt). FRUS 1964–68, XXXIII, doc. 196, n. 3: revised Jan. 18, 1961, and Mar. 4, 1964. Lay shown as the Board's Executive Secretary only for Mar. 1964, in a note.
- The NSC staffs, 1953–69 and 1969–74: most months and years taken from FRUS volume ranges.
- VA: "Morse, Bradford" (`va.yaml`, 1958–60) and the House rosters' "Morse, Frank B." (Mass., 87th–91st) are one man with two name entries; write them alike to join them (the book agent, Oct. 24, 2026: `cal.1967-07-10.vietnam` tags `name:morse-frank-b`).
- "Ruth S" (3 FRUS documents): not identified. Stalder, Pardee, Rossow: no given names found.
- Commander in Chief, Alaska: no holders (`commands.yaml`). Northeast Command: not entered. COMUSMACTHAI after Stilwell; Seventh Air Force after Mar. 1973 (`air-staff.yaml`); SACSA after 1969 (`jcs.yaml`): not entered.
- The Joint Staff's operations deputy and Research and Development rows: years only, from Directory snapshots.
- Acting secretaries not found: Labor, Sept.–Oct. 1953 (whether Mashburn acted throughout); Commerce, Feb. 15–29, 1972; Treasury, Jan. 20–22, 1969; the Army, Jan. 1961 and July 1965; the Navy, 1954; ISA, 1964; Interior, Jan. 1969.
- Acting officers not found: Federal Highway Administrator, Jan.–Mar. 1969; AEC chairman, the first day of 1958 and Jan. 26–Feb. 6, 1973; SEC chairman, Jan.–Apr. 1971, Feb. 2–Mar. 3 and May 16–Aug. 6, 1973 (sec.gov 403, AkamaiGHost, Oct. 23, 2026, twice: its policy asks an automated request to name a contact address, not sent; the Wayback Machine refused by this environment's egress); NLRB General Counsel, Dec. 20, 1954–Mar. 29, 1955; whether Saunders acted, 1970–71; whether anyone acted as FEA Deputy Administrator.
- Acting by statute only, not by record: Holcomb, EEOC, 1966 and 1967; Horn, Civil Rights Commission, 1972–74; Sauer, Export-Import Bank, 1973–74.
- The Directory against Wikipedia: FPC end dates for Wimberly, Nelson Lee Smith and Connole; FMC start dates for Stakem, Barrett, Patterson and Bentley; the FTC's Carson from 1948. The Directory used.
- The FEA Deputy Administrators: not entered.
- David S. Black: FPC to Sept. 13, 1966, Bonneville from Aug. 31 (`fpc.yaml`).
- State's law: the 1919 act's chapter; the sections for the Director General (60 Stat. 1000) and the Foreign Service Institute (§ 701, 60 Stat. 1018); the 1958 Code's sections beyond 5 U.S.C. §§ 151, 151a; Federal Register cites for E.O. 11041 and 11603 (APP linked instead).
- Harriman's delegation to the Geneva conference on Laos, 1961–62: not entered; no dates.
- AID, USIA and ACDA posts below the top, before 1961 and after 1969: thin.
- Vacancies with no acting officer: State's Under Secretary, 1970; the Counselor's gaps; several of the Director General's.
- Nominations not told apart from a withdrawn or unconfirmed one: Twining, Air Force Chief, 1953; Stassen's FOA confirmation of Aug. 1, 1953; W. H. Brown III, EEOC; Gould, Netherlands, withdrawn 1973; Roderick's 1954 dates (his financial-management entry's).
- Earlier nominations kept where later ones exist: Byroade, Allen (Near East), Tappin, Oliver, Mills, Laise, Cyr, Enders, Coombs, Powell, F. G. Meyer. Which was confirmed.
- Justice (Oct. 23, 2026: justice.gov answers again, its history pages holding none of this; the rest from the U.S. Reports on case.law, the Federal Register and the bound Record on govinfo, now in `justice.yaml`): Stern acted as Solicitor General (counsel lines, cases argued Mar. 11, 1953–Feb. 3–4, 1954); the Office of Legal Counsel named by Order No. 9-53, Apr. 3, 1953 (18 Fed. Reg. 2162); the Office of Legislative Affairs by Order No. 504-73 (38 Fed. Reg. 6893); McKevitt confirmed Feb. 1, 1973. Left: the order that first set up the Associate Attorney General, 1973 (the Schedule C post from Aug. 21, 1973, 38 Fed. Reg. 22465; § 0.6 revised by Order No. 543-73, 38 Fed. Reg. 29583), and Stern's first and last days.
- Postal Service: the Board's first chairman, 1971.
- Agriculture: the Inspector General's order; Edminster's and S. R. Smith's given names.
- HUD: how the Deputy Administrator was appointed; Mason as acting FHA Commissioner (only Wikipedia's cite of a CQ book of 1966).
- Treasury: the portfolios of Upton, Reed and Wallace.
- Interior: the order creating the Alaska Power Administration (narrowed to June 1967); the authority for the High Commissioner's nomination, 1969.
- The days of the ICC's rotations, 1953–55, and the National Mediation Board's; the recess commissions of Walsh, Mitchell, Wood and Bicks.
- Plum Book offices not settled: the Pay Board's and the Price Commission's members and executive directors (OCR garbled); GSA's service commissioners and Griffin; the Board of Parole; the Postal Rate Commissioners (no Senate record); Egeberg, HEW special assistant.
- McPherson (batch 3, Oct. 29, 2026; notes/book-checks/mcpherson-political-education.md): his swearing-in as Assistant Secretary of State (the book: his birthday, the night of Humphrey's selection, Aug. 26, 1964; the roster Aug. 23) and his move to the White House (the book: March 1965; the roster's special assistant from Aug. 1965).
- Navasky (batch 3, Oct. 29, 2026; notes/book-checks/navasky-kennedy-justice.md): Caplin's appointment as IRS Commissioner (Jan. 24, 1961) and Landis's resignation (September 1961), to place in the roster.

### Bissell, *Reflections of a Cold Warrior* (batch 3, second run, Nov. 4, 2026; notes/book-checks/bissell-reflections-of-a-cold.md)
- IDA's presidents (Norton to July 12, 1962; Bissell to 1964) are not federal offices: for the owner to say whether the roster should hold the federally funded research centers' heads.

### Califano, *The Triumph and Tragedy of Lyndon Johnson* (batch 3, second run, Nov. 4, 2026; notes/book-checks/califano-triumph-and-tragedy-of.md)
- Lee White to the Federal Power Commission, Mar. 1966 (140); Kerner to the Seventh Circuit, Mar. 1968 (220); Fowler's departure, Dec. 1968 (332).

### McPherson, *A Political Education* (batch 3, second run, Nov. 4, 2026; notes/book-checks/mcpherson-political-education.md)
- McPherson's swearing-in as Assistant Secretary of State (the book: his birthday, the night of Humphrey's selection, Aug. 26, 1964; the roster Aug. 23) and his move to the White House (the book: March 1965; the roster's special assistant from Aug. 1965).

### White, *The Making of the President 1960* (batch 3, second run, Nov. 4, 2026; notes/book-checks/white-making-of-the-president.md)

- Frank B. Ellis sworn in as Director of the Office of Civil and Defense Mobilization, Mar. 9, 1961 (White, 375, unnamed; the roster's date is Wikipedia's): a record of the oath.

### Westmoreland, *A Soldier Reports* (batch 3, second and third readings, Nov. 3–4, 2026; notes/book-checks/westmoreland-soldier-reports.md)

- Wheeler's letter of late Dec. 1967 naming Westmoreland "the obvious candidate" for Chief of Staff (361).

### The MACV Command Histories, 1964, 1965, 1967, 1968 (batch 3, second runs, Nov. 3–4, 2026; notes/book-checks/macv-command-history.md)

- MACV's staff and commanders by date, from the chronologies (1967, 1255-85; 1968, 1025-66) and the 1967 volume's Annex H (1207): the J-staff and field commanders' changes, not in the roster.

### Graham, *The Uncertain Triumph* (batch 4, Nov. 5–6, 2026; notes/book-checks/graham-uncertain-triumph.md)

- McPherson succeeds Lee White as special counsel, "early in 1966" (133): the day.

## Surveillance at home (Nov. 15, 2026; the owner's questions on King and the FBI; notes/threads.md, "Intelligence; Antisubversion")

Not found in the calendar; each from memory, to be found in a source before it is entered (R4, R50):
- The FBI's counterintelligence programs as opened: the Communist Party (Aug. 1956, before the span: its 1960s acts), the Socialist Workers Party (Oct. 1961), "White Hate Groups" (Sept. 1964). Church Committee, Book III, "COINTELPRO"; Hearings vol. 6.
- The 1962 sugar-lobby inquiry: wiretaps approved by Robert Kennedy on an Agriculture official, House Agriculture Committee staff and lobbyists for Dominican interests. Book III, warrantless electronic surveillance.
- The taps on Hanson Baldwin (*New York Times*) and his secretary and on Lloyd Norman (*Newsweek*) after their 1962 stories on Soviet missiles and the defense budget. Book III.
- The CIA's taps on the columnists Robert Allen and Paul Scott (Project Mockingbird, 1962–63). The Rockefeller Commission's report (1975); the CIA's "family jewels" (released 2007).
- The NSA's watch lists of Americans, from 1967 (King and Muhammad Ali among the first names; later Minaret). NSA, *American Cryptology during the Cold War*, Book III (declassified); the National Security Archive's briefing book on Minaret (2013); Book III, "National Security Agency Surveillance."
- The FBI's check of Agnew's telephone calls in the Chennault affair (Nov. 1968). Church Committee, Book II or III; Hughes, *Chasing Shadows*.
- The Justice Department's Interdivisional Intelligence Unit (Ramsey Clark, Dec. 1967). Book III; Clark's papers.
- Walter Jenkins's own word on the King material, if any: DeLoach's memoranda, Jan.–Feb. 1964 (Garrow, *The FBI and Martin Luther King, Jr.*).

- Herter and Home, Sept. 18, 1960: were the two matters of that day one sitting? Each printed document (FRUS 1958–60) cites its own memorandum of conversation in the Central Files; neither is reachable here.
- Macmillan on South Africa and a renewed Commonwealth debate, Kennedy's reply: Macmillan, *Pointing the Way*, 307, "Later on I mentioned this incident to the new President"; the page gives no year or day, so it falls between Mar. 1961 and Nov. 1963. Find the meeting (the Key West talks of Mar. 26, 1961 are the first; the Bermuda, Birch Grove or Nassau meetings are later) in the memoranda of conversation (FRUS 1961–63) before it is entered.

- *Guizhou ribao*, 1966: the naming of Qin Tianzhen (to `cal.1966.china-leadership-72`). From the short-list checks run, Dec. 17, 2026.
- *Renmin ribao* Oct.-Dec. 1966 and pp. 7-8 of the summer of 1966: not searched for Qin Tianzhen. From the same run.
- Mao nianpu, Aug.-Nov. 1970, for the day of Wang Dongxing's suspension (to `cal.1970.china-leadership-2`; the book-check file names its earlier id). From the same run.

- Yang Kuisong, *Zhonghua renmin gongheguo jianguo shi*: the card's year now reads 2009 (vol. 1 copyright page, first printing Sept. 2009; vol. 2 preface dated June 25, 2009); any entry citing it as 2010 in its text is to be found with `./bib works show`. From the drive-colophons run, Dec. 17, 2026 (`notes/book-checks/drive-colophons.md`, Leads).
- The press report of Nehru's remark on the U.N. and the Congo, before Feb. 15, 1961 (to `cal.1961-02-15.congo-9`; Kennedy quotes it, Papers p. 92). From the run feb-1961-elsalvador, Dec. 17, 2026.
- The Ways and Means Committee's printed hearings of Feb. 15, 1961 (to `cal.1961-02-15.jobs-and-wages-2`). From the same run.

- *Renmin ribao*, Sept. 11, 1963, 5; Sept. 29, 4-5; Oct. 7, 1 and 3 (Bellaouni, Kiouane and the other visitors); Oct. 8, whole; Oct. 9, 3-6 (Njoto): unread. From the run china-chronologies, Dec. 17, 2026.
- The CUHK open questions (r-cuhk-open-questions), all but Qian 494: the two Checks of v5-1962l; leadership-62 on Huang Yao (Drive `1rDuz4eenV6ntJH3KYAuD9wNpUsOIhMaD`); Wu Lengxi 779-84 (no Drive id found); the Fourteen Points date; the day of the Feb. 1964 border talks; china-propaganda-4 and *Renmin ribao*, Oct. 16, 1964. The Made public 1981 item (Deng Liqun) has no copy. From the same run.
- *Waijiao dashiji*, II, 132 (PDF 141), for Jan. 29, 1960 (U Chan Tun Aung). From the same run.
- Jin, *Chen Yun zhuan*, III, 1277, the passage before the reader's row: Xue Muqiao's account (*Xue Muqiao huiyilu*, 1996, 268) of Chen gathering old peasants at Qingpu; waits for a Sonnet reader. From the same run.

- Li Zhisui, reader 2m (patch `2026-12-17-li-zhisui-2m-leads`): held ops in `inbox/held/2026-12-10-li-zhisui-2m-held.yaml`, four glosses on entries reader 2l edits (`cal.1965-07.china-leadership-5`, `cal.1965-07.china-four-cleanups-9`, `-12`, `cal.1965-12.china-leadership-27`), each with `base: FRESH`; after 2l has merged, take the fresh rev, check the gloss, move the ops into a new patch, delete the held file. Not done: the `cal.1965-12-08.china-leadership` split (ruling 114). Next reader: English from p. 454, Chinese from p. 427. From notes/leftovers/li-zhisui-2m.md.

- Jackson, *Allen Welsh Dulles as DCI* (patch `2026-12-17-small-online-checks`): III, 146, the White House "may also have had a copy" of Murphy's manuscript before publication (Jackson does not say it did): Kaplan, 191 n.72 (Ewell's memorandum, Sept. 14, 1961, Taylor Papers) and the Bay of Pigs files at the Kennedy Library. III, 125-26, note 76 names a copy of Cabell's memorandum in Dulles's personal file: not read. The by-work edges for both Jackson cards, and cards for vols. 1, 2 and 5, remain to be made. Vol. 3 cites at pp. 115-124 and 148-160, and vol. 4 at 80-83 and 86-87, not re-checked.
- Romanian transcripts (b21-romanian): digitalarchive.umd.edu/document/122559 answered 403 and digitalarchive.wilsoncenter.org 502; the environment needs both hosts. The Checks on the Ceausescu entries of Dec. 1965-Jan. 1966 (Apostol's and Czesak's full names, the Polish emissary to Hanoi, the DRV's ambassador) stand unsettled. From the same run.
- Drea n.90 (b16): the by-work file `sources/witnesses/by-work/drea-mcnamara-clifford-and-the-2011.yaml` still holds two wrong edges (450 n.90c, 446 n.74b); the correct ones (450 n.90c -> x.1967-11.frus-editorial-note-xix-1062-63; 446 n.74b -> x.1967-06-08.frus-editorial-note-liberty-attack) are in `inbox/witnesses/2026-12-10-small-readings-x2.yaml`: replace, not add. From the same run.

- FRUS 1961-01 residue (patch `2026-12-17-frus-1961-01-residue`, Dec. 17-18, 2026): still unread, A/4711 pars. 36-42 (Feb. 7-10), sections III-VI, the annexes and the front matter; 106 Cong. Rec. 11112-11191 (the debate of May 26, 1960); FRUS XXV, doc. 78, the Council's "subsequently adopted many recommendations" (no day); XIV, docs. 176 and 187 n.2 (Kennedy's letters of Oct. 13, 1961 to Adenauer and de Gaulle, de Gaulle's reply of Oct. 21), for the October 1961 reader; the archival telegrams cited with no copy (the witness rows). The tree gives the X-XII microfiche supplement's "Made public" year as 1998 in 69 entries and 2021 in 24 (docs. 236-37 follow 2021): no rule settles it.

- UN records, 1960-61 (patch `2026-12-17-un-records-1960-61`, Dec. 17, 2026): where and on what day Khrushchev called the Security Council a spittoon: not in A/PV.904 pp. 706-09; a Soviet or U.S. press report of Oct. 12-13 would show it. The words "peace closer to catastrophe": whose and where (not in the places searched). E/SR.1116: the Chile earthquake debate was written up in the merged entries `cal.1960-07-08.united-nations-10` to `-22` (the run's note still lists it as to do). Resolution 806's meeting, Dec. 21 or 22. Unread: A/PV.901-903 and 905-906, A/PV.904 pp. 701-05 and 709 on, A/C.1/SR.1085 pp. 16 on, E/SR.1129's other pages, ECOSOC resolutions 752-788 (relied on the X7 audit), A/C.1/SR.1157 (no copy). The SR.1151 speeches (Camara, Brucan, Belaúnde, Santiso Gálvez, Roa's reply) and the A/PV.995 speeches of Zorin, Román, Jiménez, Brucan, Umaña Bernal, Sosa Rodríguez and Amadeo are read but not yet written as parts: for the next reader.

- *Department of State Bulletin*, 1960-61 (patch `2026-12-17-dsb-1960`, Dec. 17-18, 2026): pages not reached, for a new reader: Aug. 22, 1960, 267-98, the whole issue (the Eaton report on the Ten-Nation Committee, the Lodge-Padilla Nervo letters, the RB-47 and Powers notes, Thayer at Harvard, the Africa table, Eisenhower-Nkrumah, the message to Korean students, Proclamation 3356, the economic assistance report, A/4420, the treaty table; the reader's list is a guide, not a reading); Herter's Pittsburgh address of June 8, 1960 (June 27, 1960, 1015-17); Feb. 13, 1961, 230-42 (the rest of Herter's letter of transmittal and the Columbia River Treaty's text) and 207-17; Feb. 20, 1961, 258 (the rest of the U.S. note of Jan. 18 on the 11 airmen); July 11, 1960, 47 on; Nov. 14, 1960, 758; Sept. 5, 1960, outside 377-83; the Public Papers for Jan. 17, 1961 (the Columbia River Treaty). Merge note: `inbox/2026-12-17-w4-w5-leads.yaml` also edits `cal.1961-01-18.cuba-4`'s `n`; take its text with the Bulletin page as 219. The run has no press lines.

- U.N. doc. A/AC.73/3, petitions 16-49 and 57 (patch `2026-12-17-swa-petitions-1`, Dec. 17-18, 2026): Rehoboth, p. 184 (petition 57, June 12, 1960): Beukes says the Captain and Volksraad were "taken from us through Proclamation No. 9" and replaced by an Advisory Board; no page read gives the year or issuer. Look in the Union's Government Gazette for South West Africa (Rehoboth Gebiet proclamations), the Committee's reports on the Rehoboth Basters (A/4464, A/4191), Goldblatt, *History of South West Africa*. Outside the span if of the 1920s.
- Hoachanas, A/AC.73/3, 177: the year of the telephone exchange and line (read "1?5?" on the scan; the third digit 5; 1959 or later by "after removing me"); and the year of the small house built "in April" (176-177). A better copy: the mimeographed original of A/AC.73/3 (Dag Hammarskjold Library, Trusteeship Council records) or Kooper's petition 51.
- A/AC.73/3 petitions 58-60, 79 and 80 and pages outside 64-111, 118-166: unread by this run; they wait for `2026-12-17-swa-petitions-2`.

- S/PV.859 (patch `2026-12-17-swa-petitions-2`, Dec. 17-18, 2026): the copy's text ends at para. 71, p. 14, with the arrangement for the next morning and no hour of rising or of opening; another copy (the printed *Official Records* or the Library's scan) would give both.
- A/AC.73/SR.132, 133 and 155 (patch `2026-12-17-swa-petitions-2`): no copy; what the 132nd, 133rd and 155th meetings record on the petitions waits for a Sonnet reader with a copy (the Committee's hearing of Kooper at its 141st is in `cal.1960-07-25.united-nations-8`).
- S/PV.862 (patch `2026-12-17-swa-petitions-2`): the adoption of S/4328, May 27, and the votes on the Soviet amendments not read; documents.un.org carries it. `cal.1960-05-27.soviet-union-u2` states the votes by the Bulletin; a reader should confirm them from the record.
- "Mr. Chang" for Tsiang at the 858th, S/PV.858 p. 12 (patch `2026-12-17-swa-petitions-2`): surname only; no first name or register key. Where to look: the Yearbook of the United Nations, 1960, or the Council's list of representatives for the 858th.
- The Administrator's initials (patch `2026-12-17-swa-petitions-2`): Scott's letter of June 8 (A/AC.73/3, 238) reads "D.T. du P. Viljoen"; the register has E. T. du P. Viljoen. A Check stands in `cal.1960-06-08.africa-2`.
- BGBl. 1968 I 709 and 949 (the Seventeenth Amendment and the Article 10 Act): the Bundesgesetzblatt itself and the Bundestag's votes on both, in the Plenarprotokolle of 1968 (the entries rest on the 93rd session, n.10). (patch `2026-12-17-kabinett-1963`)
- The Bundestag's agriculture committee's protocols on the potato support and the Green Plan (PA-DBT 3111): not dated in the notes. (patch `2026-12-17-kabinett-1963`)
- *Kabinettsprotokolle 1961*, 252 f. (the 160th sitting, Sept. 20, 1961, TOP 2) and 132 (the 143rd, Mar. 22, 1961, TOP D) and 120 (the 141st, Mar. 3, 1961, TOP B): for a reader of the 1961 volume; my entries on those matters carry Checks. (patch `2026-12-17-kabinett-1963`)
- The continuations in the 1963 volume the notes name (the 63rd, 64th, 66th, 68th, 71st, 73rd, 74th, 77th, 80th, 82nd, 90th, 92nd, 96th, 99th, 101st sittings and the special sitting of Feb. 4) and in 1964's (the 111th, 112th, 113th, 141st): for the readers of those sittings. (patch `2026-12-17-kabinett-1963`)
- Seebohm's notes (Nachlass Seebohm N 1178/10e): Adenauer's and Schröder's remarks of Oct. 2 and Oct. 9, quoted by the editors; the notes themselves are not reachable. (patch `2026-12-17-kabinett-1963`)
- BT-Drs. IV/755, IV/809, IV/845 (the SPD interpellations on the *Spiegel* affair): the printed papers, for a reader of the Bundestag's Drucksachen. (patch `2026-12-17-kabinett-1962`)
- Bundesanzeiger no. 241 of Dec. 21, 1962 (the postal ordinances). (patch `2026-12-17-kabinett-1962`)
- The Dec. 21, 1962 and later sittings (59th ff.) are in the 1963 volume's reader's hands for those dates. (patch `2026-12-17-kabinett-1962`)
- The remaining footnote files of the 1962 volume (B 106, B 136, B 145 and others, cited by file number only) are open witnesses; only the six minutes are registered in the witnesses file. (patch `2026-12-17-kabinett-1962`)
- The Eleventh Congress of the PCI (Rome, Jan. 1966): no source in hand. Keesing's vol. XV (1965-66), Survey of International Affairs 1966 and L'Unità are not on the Drive or archive.org (searched: archive.org lists Keesing vols. 2 and 10 only); FRUS 1964-68 XII local text has no hit for the congress. To look: *Keesing's* Jan. 1966 (Italy), *L'Unità* Jan. 25-31, 1966, the party's Eleventh Congress documents, the Public Papers 1966 for the American side. (patch `2026-12-17-b29-italy-yugoslavia`)
- The four other memoranda of the Oct. 17, 1963 Kennedy-Tito talk (Algeria-Morocco, Yemen, Cuba, aid to underdeveloped nations), in Dept. of State, Presidential Memoranda of Conversation, Lot 66 D 149 (FRUS XVI doc 162, source note); not printed in the local FRUS text. (patch `2026-12-17-b29-italy-yugoslavia`)
- Gronchi's visit, Feb. 6-11, 1960: Pravda and Izvestia, the Soviet-Italian communique, the Italian press; the arrival day and the other days. Not in the Survey, Keesing (no vol. for 1960), the Bulletin or Macmillan. (patch `2026-12-17-b29-italy-yugoslavia`)
- Fanfani's talks of Aug. 2-5, 1961: the Rusk-Fanfani memorandum (Dept. of State Central Files 611.61/8-961); the Italian record of the talks; Pravda Aug. 1-6, 1961. (patch `2026-12-17-b29-italy-yugoslavia`)
- Khrushchev's trip of Aug. 20-Sept. 3, 1963: Pravda and Borba; the joint communique, if any; Khrushchev's speeches at Split and Velenje in full. (patch `2026-12-17-b29-italy-yugoslavia`)
- Skopje: *Borba* July 26-27, 1963; the Soviet Red Cross relief dates; FRUS 1961-63 XVI documents on the earthquake (not in the local text). (patch `2026-12-17-b29-italy-yugoslavia`)
- Kennan's resignation date: FRUS XVI doc 162 n.1 gives leaving Belgrade July 27, 1963; Reeves has "the end of 1962". Entry kn1; Kennan's diary and letters. (patch `2026-12-17-b29-italy-yugoslavia`)
- Brezhnev's plan of an automobile accident at Tito's Leningrad meeting, early June 1964 (S. Khrushchev, p. 704, PDF 755): not entered (the Semichastny entries of the calendar not searched for it); a lead for the next pass. (patch `2026-12-17-b29-italy-yugoslavia`)
- Orville Freeman's East European tour, Aug. 1963 (Keesing 19645): his other stops. (patch `2026-12-17-b29-italy-yugoslavia`)
- Bangkok 8316 (Dec. 30, 1966); Bangkok 9021; Embtel 2399; telegrams 1331 and 1351; the Rostow memorandum of July 26, 1968; Helmka and Hale on Thai bases; the Bangkok press for May 3, 1966 and Jan. 6, 1967. (patch `2026-12-17-b29-thailand`)

- W4/W5 leads (patch `2026-12-17-w4-w5-leads`, Dec. 17-18, 2026): Macmillan, *Pointing the Way*, pp. 236-284 (ch. 9 and before) unread, and its diary entries on Europe in 1960 begin earlier (the Kennedy lead at 307 is entered above); Eisenhower, *Waging Peace*, 533 n.19, the "handshake/abrazo" remark of the Caracas and Santiago stops: neither day nor year, look in Eisenhower's Papers; Pfeiffer III, the hour of the briefing at Pawley's and of the 439th NSC meeting (Apr. 1, 1960): the Esterline memorandum (CIA, DDP 0-1956) and Dulles's schedule; the Public Papers volume's checks: Keesing's 17980 (no copy on the Drive; the cite on `cal.1961-03-09.transportation` unchecked) and Bradshaw's guide before the span (no source on the Drive). The run has no press lines.

- *Cankao xiaoxi*, Jan. 21-22, 1960 (patch `2026-12-17-ckxx-1960-01-18`, Dec. 17-18, 2026; Jan. 18, pages 1-4, HTTP 404, unread: no such issue, it seems (the site's month index lists none, nor most Mondays of Jan.-Feb. 1960; the Jaquet-Francillon serial runs 续四 Jan. 17, 续五 Jan. 19; checked Dec. 19); Jan. 22, pages 2-4 and Jan. 23 on unread, the next reader starts at Jan. 22, p. 2, item 1): (1) the Hong Kong paper's dispatch (Jan. 21, 4) mentions Cameroon's independence and the inauguration of Liberia's President as past, undated; both are calendar matters whichever source dates them (the cites are on `cal.1960-01-01.africa` and `cal.1960-01-04.africa`): look in the Public Papers and the UN records for the days; (2) the full names of McNeil (Harvard), the Algerian ministers named in Chinese only, Upadhyaya, and the head of African affairs at State (韦耳博恩), which the entries carry as Checks; (3) the *Figaro* series of Dec. 22-25, 1959 (Jan. 21, 1), the primary witness of every part of the Jaquet-Francillon entries: not held; (4) whether Subandrio's reply of Jan. 19 went "next week" (Jan. 25-29): the Indonesian Foreign Ministry's release. The orphan ledger claims of a patch `2026-12-10-ckxx-19600121` (28 ids) are for the session: `./bib ledger drop 2026-12-10-ckxx-19600121 ID...` if the patch does not turn up.

- Fix-pages runs, Dec. 19, 2026 (patches `2026-12-19-fix-pages-a`, `-b`; notes/book-checks/department-of-state-bulletin.md and jin-chongji-chen-yun-zhuan.md): (a) Department of State Bulletin, Feb. 13, 1961, 244 and 246: `cal.1961-01-23.middle-east` gives the cite "243-44" twice in succession (an auditor's edit); the Recent Releases leaflets (Pubs. 6966-7105) are dated only by the issue; the Libya leaflet on 245 unread; the nine treaty texts not held (TIAS 3266, 4558, 4560, 4562, 4563, 4565, the ITU entry into force); Feb. 13, 230-42 unread. (b) Jin, III, 1277: Xue Muqiao's memoir (2006 ed., Drive `1342S6ADxk-oicl6aO1Aq47DIDkIK57Zo`; printed page = PDF page - 12) pp. 198-200 and 203 unread (the sows, the Shanghai committee, the 1961 Qingpu chapter); the memoir's 1996 first edition, p. 268, not on the Drive; Jin III, 1278 on (the sentence of 1277 on Hangzhou and Suzhou; Tongxiang and Changshu cites) unread; the record of the Jiangsu talk of July 26, 1961 (note 1) not held.
- Li Zhisui, *The Private Life of Chairman Mao* (patches `2026-12-19-li-zhisui-31-a`, `-31-b`, `-cites-a`, `-cites-b`, Dec. 19, 2026; merger's copy): (a) units a page treats and no source in hand dates, for the Chinese edition or another account: p. 15 (Li tried several times to leave and Mao called him back; his family's move out of Zhongnanhai); 110 (Mao's anxiety attacks, the African delegation); 121 (Mao laughs at an acrobat's accident in Shanghai); 127 (a staff member too close to Zhou, Lin Biao or Liu is dismissed; "Disaster comes by way of the mouth"); 129-30 (Jiang Qing on Mao's train once; thirteen flights after 1955-56, note at 643); 147-48 (Mao's payments to teachers, friends and women through Ye Zilong; Ye's gifts from the storeroom). (b) p. 92: Mao's later resignation as chairman of the republic partly from disaffection with the National Day and May Day celebrations (year not given); Ho Chi Minh "sixty-five" and the half million renminbi of fireworks on that evening (year not given); Mao's colds, insomnia, bronchitis and pneumonia around the celebrations (no years); Li's judgment that the 1965 National Day decision was not for the reason Mao gave (in the note of `cal.1965.china-mao`, not in its line). (c) Gloss (C16) for `cal.1960-05-01.china-leadership-7` and `cal.1960-10-01.china-leadership-11`: Li's "almost criminally wasteful ... when millions starved" (92); not yet set. (d) p. 16 (cited by `cal.1966.china-organization` as 15-16) unread. (e) cites runs: pp. 319 and 380 (Lushan 1959), 356 (generalizations on screening and refusals to be placed in time), 379 (Montgomery "again in 1961"), 403-04 (Jiang Qing asks who suggested the opera), 468-69 (the Beida visit), Chen Yun's later return (gloss of `cal.1962.china-leadership-36`, C16) are for a reader.

- Dec17-left runs (patches `2026-12-19-dec17-left-a`, `-b`, Dec. 19, 2026; merger's copy): (a) Keesing's vol. XIII, 19008 B (the Persian earthquake, Sept. 1962): not on the Drive; a Congo-Brazzaville thread (the entries sit in `africa`). (b) Lees, *Keeping Tito Afloat*: Bohlen's memorandum of Sept. 22, 1960, the Dillon record of that day, and the Goodpaster memoranda of Sept.-Oct. 1960 (FRUS 1958-60, Lees nn. 22-27), which would date the New York meeting from the record. (c) *Survey of International Affairs 1961*: Documents on International Affairs, 1961, 339-41, 345-51, 354-56 (witnesses, open); the Survey's "opened in Paris on 1 August" for the Foreign Ministers' meeting, against Aug. 5-6 in the calendar; the reinforcement figure of 40,000 (262) against the calendar's 37,000. (d) Watt, *Survey 1962*: Documents on International Affairs, 1962, Nos. 162, 166; p. 319 on, for Khrushchev's speech of Dec. 12 (the sentence on 318 runs on); p. 279 (Gheorghiu-Dej and the 22nd Congress, Oct. 1961): no Romanian thread; the Koucky item on 318 not verified. (e) Department of State Bulletin, Nov. 11, 1963, 738-39: the Bulletin's other Tito item at 759-60 not re-read. (f) Reeves, 635: the CIA's weekly Situation Appraisal for Oct. 17, 1963 (Reeves's note; the witness not named on the page); 636 on unread. (g) Schlesinger, *Journals*, 150: the Mar. 7, 1962 family remarks (community nurseries; the President's father and Teddy) have no thread: a decision for the owner. (h) UN records: where and on what day Khrushchev called the Security Council a spittoon (not in A/PV.904, 706-09); whose "peace closer to catastrophe"; E/SR.1116 from p. 27 (the Chile earthquake debate); the day of resolution 806's meeting (Dec. 21 or 22); the rest of A/PV.995 beyond 495 and the SR.1151 speeches read as parts by the next reader.

- Li Zhisui, *The Private Life of Chairman Mao* (patches `2026-12-19-li-zhisui-46-a`, `-46-b`, Dec. 19, 2026; merger's copy):
  - Reader 46a:
    - 66 | Nixon and Premier Tanaka received in the pool building (no year on the page); and the additions to the building (a reception room, a study, a bedroom), "Later" than 1955.
    - 122-24 | Mao's talk to Li on Emperor Zhou, Qin Shihuangdi, Wu Zetian, Sui Yangdi and Napoleon (no year).
    - 79 | Fidel Castro's boxes of Cuban cigars, Ceausescu's aged brandy, the shah of Iran's gold-and-silver cigarette case in Mao's storeroom ("Later I saw").
    - 50, 77 | Wang Dongxing a vice-minister of public security under Luo Ruiqing ("later"; no year).
    - 94-95 | the Cultural Work Troupe disbanded after Peng Dehuai's criticism of 1957, and the dancers from other troupes and from the Bureau of Confidential Matters who then "came to serve him" (no year).
    - 98 | Mao's anger at Wang Dongxing and Luo Ruiqing after the Beidaihe swim of 1955 "would fester for years, until he finally turned against them both" (no year).
    - 110 | Mao's anxiety attacks: in an open field; before an African delegation (no year).
    - 113 | Mao: "I am opposed to destroying Buddhist temples," said "even as Buddhist temples all over China were being demolished" (no year).
    - 120 | Mao to Li: "I graduated from the University of Outlaws" (no year). Snow's meeting: the Chinese edition (115) has Dec. 10, 1970; the run 31a's book-check file has Dec. 18, 1970; neither read in the Mao nianpu, and Snow's account (*The Long Revolution*, 175, by Li's note) is not on the Drive.
    - 121 | Mao laughs through an acrobat's accident at Shanghai (no year).
    - 127 | Mao's rule on a staff member too close to Zhou Enlai, Lin Biao or Liu Shaoqi (no year).
    - 129 | Jiang Qing travels on Mao's train only once (no year); 130, note: Li remembers thirteen flights with Mao after 1955-56 (no years).
    - 147-48 | Mao pays former teachers, friends and the women brought to him, through Ye Zilong; Ye's gifts from the storeroom (no year).
  - Reader 46b:
    - p. 66: Li places Mao's receptions of Richard Nixon and Premier Tanaka at the pool building, in the same sentence as its use from 1967 to 1976. Lead (C33): the calendar's March 1972 sections hold Nixon entries, and none cites p. 66 (only the Dec. 1966 move does). To check: the place of the Nixon entries against p. 66. Tanaka's Sept. 1972 visit is outside the calendar's sections.
    - p. 132: Wang Renzhong's fall "only after insulting Jiang Qing by making a public speech without her explicit approval." Lead (C33: no source in hand dates the fall; it comes after his 1966 post).
    - p. 143: Jiang Qing's indictments "during the Cultural Revolution ... would destroy careers and lives." A general statement with no act or date. Lead for a Jiang Qing entry if an act is named elsewhere.
    - p. 125: Li's later judgment that Mao "did not care" about the people dying in the famine. A later judgment (C16): a gloss for the famine entries, not a unit; not written in this run. Lead: gloss on `cal.1960.china-famine`.
    - p. 16 (to p. 17): the overdose of Li Zhen's death is on p. 17, outside this assignment. To check: p. 17, for `cal.1976.china-political-legal`.
    - p. 103 note: "unretouched photos of Mao smiling" show the blackened teeth. A photograph collection is not named. Lead, if a Mao photograph entry is wanted.

- Li Zhisui, *The Private Life of Chairman Mao*, English 151-300 (patches `2026-12-19-li-zhisui-151-a`, `-151-b`, Dec. 19, 2026; merger's copy): (a) units Li places only by "later" (reader a): 175 Mao "would later turn" on Liu; 191 Jiang Qing and the pet monkey; 205-06 Li read *Wild Lilies* "years after"; 207 Deng's vengeance, "much later"; 276 Zhang Chunqiao "later" of the Gang of Four; 283 grain exports to the USSR (1958-59, no year); 292-93 bugging devices later put in provincial guesthouses (Ye Zilong "later"). (b) Reader b, not entered, for a reader or the session: p. 235, Li's remark that in 1966 Mao launched the Cultural Revolution, calling the country's youth to rise up in criticism against their professors and the party (dated 1966 without a day; no clear match among the May-Aug. 1966 entries); pp. 233-35, Mao's Chengdu remarks on the young and on learning (year not given; if 1958, outside the span); p. 217, the "30 million enemies of the people" remark (1957 by context, outside the span). (c) Reader b read by eye only pp. 151-60, 183, 215-17, 235-36 and searched the rest for 1960-70 years; reader a read all 151-300. A Check is on `cal.1968-10-31.china-leadership` (Li's "1969" for the Twelfth Plenum, p. 183). From the run's notes in `notes/book-checks/zhisui-private-life-of-chairman-151-a.md` and `-b.md`.

- Chinese seasons (patches `2026-12-21-chinese-seasons-a`, `-b`, Dec. 21, 2026; merger's copy). From the run's notes in `notes/book-checks/`:
  - `cal.1960.china-leadership-22`: Yang Jisheng, *Mubei*, I, 165: Dou Minghai's sayings on the anti-right victories and Xi Daolong's transfer to Min county, and the Dingxi telephone conference, carry no date on the page; see Gansu sources. Dikötter (309) places the Lanzhou team in Feb. 1960 and the report a month later; the remark is undated.
  - *Mubei*, I, 461 (cited by no entry before the run): the Qingdao meeting of Aug.-Oct. 1960, the Apr.-May 1960 grain distribution meeting, Shu Tong's omission of Mao's one-finger passage: for a reader of I, 461.
  - `cal.1961.china-leadership-5`: whether the first printing of the quatrain (*Mao Zedong shici ji*) is open or internal: not checked. MacFarquhar III, 81 n.52a-b, 295 n.195a-d and 384 n.23a-d: not read on the page image.
  - Pu Weihua, 22: the occasion of Lin Biao's note on Luo (回京後根本不來見面) carries no date.
  - Qian Xiangli, 379: Mao's remarks on Jiang Qing to Hu Qiaomu and later to Zhou Yang carry no date; 424: Fu Lianzhang's report on Lin Biao's drug use and Mao's letter to Lin carry no date.
  - Li Zhisui, the Chinese edition, 386 n.4: Wang Guangmei's reports (July 1964 to the Hebei committee, Sept. 1964 to the Center) and Mao's criticism: check against the 1964 entries.

- The English of Chinese titles (patch `2026-12-22-zh-titles-1-sonnet`, Dec. 22, 2026; merger's copy). From `notes/book-checks/zh-titles-1.md` and the merge:
  - `cal.1963-09-28.indonesia-4`: 班内, the Balinese dance, has no English given; its Latin name is not found (*Renmin ribao*, Sept. 1963, the arts evening).
  - `cal.1961-06-20.china-zhou`: Qian Xiangli, 233, prints 吉達和她的父親; the film may be 达吉和她的父亲 (memory, unchecked).
  - `cal.1962.china-agriculture-2`: Qian Xiangli, 186, prints 楊偉明 and the line has 楊偉名; check pp. 187-188 and the register.
  - `cal.1963-09-08.south-asia`: 闪电报 given as "Blitz" from the sense of the name; the Check on the weekly's Latin name stands.
  - `cal.1963-09-06.latin-america`: the Costa Rican paper 时报 given as "Times"; its Spanish name is not identified.
  - The line of the Luotou 爐頭 brigade entry (May 1961; Yang Jisheng, *Mubei*, I, 479-481) romanizes 爐 as "Luo"; the note's title has "Lutou": check the line's form.

### Jackson, *Allen Welsh Dulles as DCI*, vols. 1, 2 and 5 (patches `2026-12-22-jackson-dulles-sonnet` and `-haiku`; merger's copy, Dec. 23, 2026)

- Howard Stoertz, "Intelligence Aspects of the Missile Gap" (1968), TCS 11848/68, with its attachments (the Proctor diary, Power's speech, the Penkovsky comments); R. Jack Smith, memorandum on the SAC problem, Aug. 11, 1962 (vol. 5, note 174); Symington, "Where the Missile Gap Went," *Reporter*, Feb. 15, 1962 (`cal.1962-02-15.press-and-broadcasting`).
- Kirkpatrick, *The Real CIA* (1968) (vol. 1, note 34): the Agency in the span.
- "NPIC - History of the Johnson Years" (vol. 2, 32 n.*), the NPIC Historical Officer's files, for 1963-69; the draft history of OSI (vol. 2, note 55), 1969; the Joint Study Group's report, Dec. 1960 (vol. 2, note 104; the Check on `cal.1960-12-15.intelligence`).
- The Director's semiannual report to the President's Board for April-September 1960 carries no date (`cal.1960.intelligence-4`).
- Dulles's routine and lieutenants are given for the whole term, 1953-61; the entries dated 1960 carry a Check.
- The press of late January 1960 behind the estimates' attack (vol. 5, 95-99 and notes: the *Washington Post* and *New York Times*, Jan. 23-30): not read.
- `cal.1960-04-05.soviet-union-u2`: Jackson (vol. 5, 113) has Tyura Tam photographed Apr. 5; whether this is the Apr. 9 flight of `cal.1960-04.soviet-union` (`perhaps:`). `cal.1960-02-05.soviet-union-u2`: whether the British flight of `cal.1960-02-05.europe-and-the-alliance-britain` (`perhaps:`).

### Names and politics of January 1960: Dallek, *Lone Star Rising*; *CQ Weekly*, Jan. 15 and 29 (patches `2026-12-22-jan-1960-names-sonnet` and `-haiku`; merger's copy, Dec. 23, 2026)

- Johnson's Jan. 6 statement, Jan. 21 and 23 speeches, Jan. 13-14 remarks to Clarence Mitchell and others, Feb. 5 speech, Policy Committee minutes of Jan. 12 and the talk with McCarthy that day (LBJ Library; Dallek, 562 nn.45-47, 564 n.53).
- The names of the twelve against Johnson, Jan. 12, rest on Douglas's account as *CQ* gives it; the conference minutes attach no roll (`cal.1960-01.congress`).
- The day of the Jefferson-Jackson Day dinner (`cal.1960-01-23.democratic-party`): the Jan. 23 and 24 newspapers.
- Whether Leslie Carpenter, the Texas journalist (Dallek, n.54), is the Carpenter of the *Arkansas Gazette* in `lists/cal/196003.yaml`.
- The North Carolina journalist (Dallek, 562) and Jenkins's New Mexico contact (564) are not named.
- *CQ Weekly*, Jan. 29, 141 on: Morton's statement of Jan. 21 on Eisenhower as campaign issue, and the pages after.
- *CQ Weekly*, Jan. 15, 98: a delegation of the Leadership Conference on Civil Rights, Jan. 13-14 (seen only as a thumbnail); 99: a history of the Senate caucus.

### Laos, 1960: the flagged entries and the lines told twice (patches `2026-12-22-hammarskjold-3-sonnet`, `-2-sonnet` and `laos-repeats-sonnet`; merger's copy, Dec. 23, 2026)

- The names in Gaillard's notes of Apr. 2, 1960 are partly poorly printed; "Union Lao party" there is taken to be the Union Nationale Lao (`cal.1960-04-08.laos-14`). Check them against a page image.
- Thip Southivong Norath (`cal.1960-04-08.laos-14`) and Thong Southivongnorath (`cal.1960-08-18.laos-10`): whether related or one man.
- U Nyun's cable UNAFE 742 (Hammarskjöld papers, 004351559,7000004, pp. 60-61) has units of Sept. 12, 1960 on p. 61 (Thanat, Pote Sarasin, Konthi, Vientiane radio) not checked against the calendar.
- Some notes print a cite or a "Check:" twice, left by earlier merges (`cal.1960-08-23.laos-2` among others): a script on `n` would find them. `cal.1960-05-12.laos` cites Rust, 165, twice.

### Huntsville and Marshall (patches `2026-12-22-huntsville-sonnet` and `-haiku`; merger's copy, Dec. 23, 2026)

- army.mil article 114900 (Kennedy at Redstone, the senators on the flight) and *Air & Space*, "How NASA Joined the Civil Rights Revolution" (the January 1964 hires, the contractors' group): HTTP 403.
- Global Nonviolent Action Database, Huntsville 1962 (Hank Thomas's arrival Jan. 3; the signs down in June): connection reset; `cal.1962-01.sit-ins`.
- *Southern School News*, July 1963, 5 (browser check only): Wallace's statement of June 12 on the Huntsville Center; `cal.1963-06-13.desegregation-schools`.
- Judge Grooms's order of May 21, 1963, on McGlathery: find the order or a newspaper of May 22.
- King Papers Project, Mar. 19, 1962, not searched; the Clio caption gives King's letter of advice no day; `cal.1962-03-19.king`.
- Webb and von Braun's recorded conversation before the June 8, 1965, tour (PBS): find the recording or transcript.
- The Miles College physics building and the *Jet* and *Defender* coverage; George Low's remarks; von Braun's request to the legislature for the university center: the pages read give no day.
- The Encyclopedia of Alabama's claim of a federal threat to move Marshall: no official record seen.
- The date of Johnson's directive behind `cal.1963-06-18.civil-rights-the-executive`.
- Cummings's later founding of the Huntsville-Madison County Community Action Committee (Dunar and Waring, 131 n.19; year not given).

### Witcover, *Resurrection of Richard Nixon*, pp. 255-360 (patches `2026-12-22-b18-witcover-res-3-sonnet` and `-haiku`; merger's copy, Dec. 23, 2026)

- New York Times, Mar. 1968 (Rockefeller mocks Nixon's pledge; the Mar. 20 report that he would run) and Semple's reports; Washington Star (McGrory, Apr.); Washington Post (Ward Just, May; Broder, May 16); Los Angeles Times (Irwin, May 17); Miami Herald, July 29, 1968: named by Witcover, not read.
- Townsend Hoopes, *The Limitations of Intervention* (1969); Johnson's television accounts of December 1969 and February 1970: not held.
### FRUS 1961–63 documents of Apr. 12–15, 1961 (patches `2026-12-22-frus-1961-04-3-sonnet` and `-haiku`; merger's copy, Dec. 23, 2026)
- FRUS 1961–63, XXV, doc. 387: the Soviet statement, made "on one occasion", that space meteorology is a welcome field: find the Soviet or State record and its day; `cal.1961-04-13.space-3`.
- FRUS 1961–63, X–XII supp., doc. 24: the days the Cuban Embassy documents were found in Peru and El Salvador; `cal.1961-04-13.latin-america-2`.
- FRUS 1961–63, XIV, doc. 17 n.1: the Scope Paper for the Adenauer meeting, *Declassified Documents*, 1978, 403B; `cal.1961-04-13.berlin-and-vienna-2`.
- FRUS 1961–63, XIV, doc. 19: Kroll, *Lebenserinnerungen eines Botschafters*, 483–489 ([[w.hans-lebenserinnerungen-eines-botschafters]]), for the days of the Crimea visit and Khrushchev's words; `cal.1961-04-23.berlin-and-vienna`.
- FRUS 1961–63, XIV, doc. 18: [[w.grewe-ruckblenden-1951-1976]], 461–470, on the Washington visit of Apr. 12–13.
- FRUS 1961–63, XIV, docs. 16 and 17 n.2; XIII, docs. 4 and 97: Acheson's talk with Adenauer at Bonn (Apr. 9) and the Apr. 12 conference at the State Department, not read in this run.
- FRUS 1961–63, XIV, doc. 98 n.4: memorandum of discussion on NATO and development aid, Apr. 12, Central Files 033.62A11/4-1261: not read.
### FRUS 1961–63 documents of Apr. 1–5, 1961 (patches `2026-12-22-frus-1961-04-1-sonnet` and `-haiku`; merger's copy, Dec. 23, 2026)
- FRUS 1961–63, XXIV, doc. 46: the Afghan prime minister Khrushchev awaited is not named; Moscow telegrams 2358 and 2362 not printed; `cal.1961-04-01.laos-7`.
- Chiang's letter of Apr. 1: whether the Kennedy Papers copy in POF, box 113a, and the one FRUS XXII, doc. 19, cites in the NSF China file are one; `cal.1961-04-01.china-2`.
- FRUS 1961–63, X, doc. 78: Mitchell's memorandum on the rules of engagement (National Defense University, Taylor Papers, Box 12); `cal.1961-04-02.cuba-bay-of-pigs`.
- FRUS 1961–63, XIV, doc. 14 nn.2–3: Acheson's memorandum of Apr. 3 and Home's of Apr. 4, not printed; `cal.1961-04-03.berlin-and-vienna-2`.
- FRUS 1961–63, XVI, doc. 2: Dean's letter of Mar. 31 to Tims, not found; Prague telegrams 277 and 333; `cal.1961-04-04.czechoslovakia`.
- Given names wanted: Lwandowski (perhaps the Lewandowski of Poland's U.N. mission, `cal.1961-04-18`) and Lachs (`cal.1961-03-30.testing-5`); Hajek, Vice Foreign Minister (`cal.1961-04-07.czechoslovakia`).
## Names' Checks, Jan. 1-10, 1960 (names-checks-1, merged Dec. 23, 2026)
### Sources not reached
- cal.1960-01-06.south-asia: the ministers' names rest on the English Wikipedia list; a dated list (Hansard, Ceylon *Daily News*) still needed.
- cal.1960-01-01.japan-and-korea-treaty: readings of 大山柳子 and 神田朝乃; the National Diet Library authority file.
- cal.1960-01-10.space-2: readings of 友田正信 and 井口潔; Japanese Wikipedia or the authority file.
- cal.1960-01-07.cuba-4: 古巴劳工联合会 is presumably the Confederación de Trabajadores de Cuba; not read.
- cal.1960-01-06.china-agriculture-17: the county printed 西礼县; a Gansu gazetteer.
- cal.1960-01-06.soviet-union-9: U Chan Tun Aung as Burma's Foreign Minister; no page reached.
- cal.1960-01-06.japan-2: that Toki Zenmaro headed the Japanese linguistic society and the delegation; a source of the span or a Japanese reference work. cal.1960-03.japan-2 still writes "Toki 土岐".
- cal.1960-01-10.congress: the given names of the House study group's other members beyond Kelly; the Committee's report or roster.
### Units not yet compared
- The whole items behind the entries of names-checks-1 were read only around the names (C1, C5).
## Laos, Aug. 1960 (hammarskjold-4, merged Dec. 23, 2026)
### Units not yet compared
- The Hammarskjöld letters pinned on these days run past them: Zellweger's and Granger's letters and memoranda of Aug. 25, Aug. 31, Sept. 1 and Sept. 30, and the Department's release of Sept. 10 (555-7000043, -7000045, -7000047, -7000048). Their other matter not compared with the calendar (cal.1960-08-19.laos-3, cal.1960-08-19.laos-8, cal.1960-08-18.vietnam-diplomacy, cal.1960-08-22.laos-11).
## FRUS of Mar. 26-31, 1961 (frus-1961-03-6, merged Dec. 23, 2026)
### Sources not reached
- cal.1961-03-25.laos-2: telegram 3950 to Paris, Mar. 25 (Kennedy to de Gaulle), and Tosec 27, de Gaulle's letter of Mar. 26 (FRUS 1961-63, XXIV, doc. 40, nn.1, 2).
- cal.1961-03-25.laos-3: Tosec 12 to Bangkok, Mar. 25 (XXIV, doc. 42, n.1); cal.1961-03-28.laos-4: Secto 25 (XXIII, doc. 3, n.1).
- cal.1961-03-25.laos-4: CM-156-61, Lemnitzer to McNamara (XXIV, doc. 45, n.1).
- cal.1961-04-01.congo: Tweedy's telegram 32898 to Leopoldville (FRUS 1964-68, XXIII, doc. 80).
- cal.1961-03-22.indonesia-2: the two attachments of Bissell's paper (XXIII, doc. 155), not printed.
- cal.1961-03-28.africa-algeria-morocco: Williams's paper on the Moroccan bases (XXI, doc. 112, n.1); cal.1961-03-22.africa-algeria-morocco: the memorandum of conversation, 751S.00/3-2261, and the ambassador's name.
- cal.1961-05-05.cuba: NSC Record of Action 2422-l; cal.1961.foreign-aid-11: the Science Advisory Committee panel's report, in the Supplement (IX, doc. 103).
- cal.1961-04-12.foreign-aid: 1961 Public Papers 258.
### Units no source read dates
- cal.1961-03-27.middle-east: whether the lunch of Mar. 28 on the two Iran papers met (XVII, doc. 27).
- cal.1961-03-31.latin-america: the date of the IDB's Rio de Janeiro conference.
- cal.1961-03-31.united-nations: whether Sadruddin Khan accepted the Deputy post.
## Laos, Oct. 1960 (hammarskjold-7, merged Dec. 23, 2026)
### Sources not reached
- cal.1960-10-24.laos-7: whether "Monsieur Chabert" is Paul Chabert, and the "Gaillard" of the letter (cal.1960-10-24.laos-6) John P. Gaillard.
## Laos, Nov. 1960 (hammarskjold-8, merged Dec. 23, 2026)
### Sources not reached
- cal.1960-11-05.thailand-2: the day Sarit opened negotiations with the Soviet Union; [[w.toye-laos]], 151, may date it.
## Laos, Sept. 1960 (hammarskjold-6, merged Dec. 23, 2026)
### Sources not reached
- cal.1960-09-28.laos-2: who the "Gen. Sing" at Luang Prabang is; left untagged.
## FRUS of Mar. 1-6, 11-15 and 21-25, 1961 (frus-1961-03-1, -3, -5, merged Dec. 23, 2026)
### Sources not reached
- List 1 (frus-1961-03-1): Dayal, *Mission for Hammarskjöld*, 224-225 (a telegram from Hammarskjöld); who "Chiriboga" (X, doc. 52) and "Fernandes" (XIII, doc. 324) are; Embtel 2154 (XXIII, doc. 143) and the New Guinea seven-point program; what Rubottom means by the "Palacios triumph and UCRI defeats" in the last two Argentine elections; the unprinted attachments listed under Read.
- List 3: Embassy telegrams 652 and 653 from Tegucigalpa (doc. 141 notes); telegrams 1186 Phnom Penh, 1509 and 526 Athens, 1895 Leopoldville, 1770 to USUN, 3513 Rome, 1533 Karachi, Topol 1296, Nusup 1083, despatch 422, letter I-18109/61, the Jan. 30 COCOM memorandum (460.509/2-161): registered as witnesses, not held.
- List 3: Identities and keys not settled: Abbas, Lubuma, Gbenye, Manzikala, Weregemere, Vanni, Pelen, Mulliken, Bacon, Sheppard, Moore, Garst, Reilly, Marshall; Jones of doc. 13 (Deputy Under Secretary for Administration, not G. Lewis Jones).
- List 3: Documents 206 and 93 named in notes were not read.
- List 5: Who the DCI of the Barnes checklist is, Marshall, Hughes, Newman and Weiss's first names (VII-IX supp. 371), Maffitt, Dumontet, Abbas, the British and French Ambassadors of Mar. 21: names the pages do not give.
- List 5: The days of: Quadros's exchange reform approval by the IMF; the Moscow lifting of censorship; Salazar's departure; the Berle meetings with Haitian exiles; the Ayub-Nehru talks in London; Harriman's talk with Daud in Rome; the New Democratic Party's founding and the Assembly's vote on the aid agreement.
- List 5: Whether Mar. 21 (Kennan's call) is right: the memorandum is dated Mar. 22 and says "yesterday".
- List 5: X-XII supp. docs. 49 and 249: the volume page for the Made-public year.
- List 5: Witnesses: the central-file and lot-file records named in the notes are open ("not held"); none is registered beyond the document rows, which gives the printed FRUS text as the copy.
## Laos, 1960 sample (hammarskjold-sample, merged Dec. 23, 2026)
### Sources not reached
- cal.1960-12-11.laos-2: Keesing's, 17976 (six planes, four howitzers).
### De Gaulle, *Discours et messages*, vol. IV (patches `2026-12-22-discours-4-1-sonnet` and `-haiku`; merger's copy, Dec. 23, 2026)
- The speeches and news conferences of 1964 and 1965 (printed pp. 157 on) are not read, those of Jan. 31 and July 23, 1964, and Feb. 4 and Sept. 9, 1965, among them; their entries cite the chronology only.
- Johnson's announcement of large reinforcements to Vietnam, which the chronology (p. xxiv) dates Apr. 18, 1965: none of that day found; Public Papers 1965 and FRUS 1964-68, II; `cal.1965-04-17.vietnam`.
- The farm regulations the Council adopted on Dec. 24, 1963 (p. xxi): the Community's Official Journal and *Bulletin*; `cal.1963-12-24.european-community`.
- The day of the vote of the 1963 law on strike notice in public services (p. 115 n.1): Journal officiel, lois, 1963; `cal.1963-07-29.france-10`.
- The Council of Ministers' communiqués of Sept. 12, 1962, Sept. 12, 1963, and Oct. 21, 1964, and Peyrefitte's speech of June 27, 1963 (not held): *La politique étrangère de la France* and the press of the day.
- The king de Gaulle answered at Athens: the volume names Constantine II, the calendar has King Paul reigning in Sept. 1963; the Greek or French press of May 16, 1963; `cal.1963-05-16.france`.
## FRUS reading list 1966-01-1 (frus-1966-01-1, merged Dec. 23, 2026)
- Telegram 1073 from Warsaw, Dec. 30, 1965 (FRUS 1964–68, III, 751–753), which Lodge answers in cal.1966-01-01.vietnam-diplomacy: not read.
- The Kennedy Round's procedures of March, July and Sept. 1965 are told in cal.1966-01-03.trade from Wyndham White's report alone: FRUS 1964–68, VIII's earlier documents for their records.
- Humphrey to Johnson, Jan. 5, 1966, on Taipei, and telegram 722 from Taipei, Jan. 3 (FRUS 1964–68, XXX, doc. 116 n.2): not read; cal.1966-01-01.taiwan.
- Shelepin's speeches at Hanoi, Jan. 1966 (FRUS 1964–68, XIV, doc. 146, para 8 and n.5): not read; cal.1966-01-07.vietnam-diplomacy-2.
- "Ambassador Roosevelt" in FRUS 1964–68, IX, doc. 116: tagged James Roosevelt with a Check; cal.1965-12-08.united-nations.
- Who Korea's Defense Minister and Deputy Premier were, Jan. 1966 (FRUS 1964–68, XXIX, pt. 1, docs. 69, 71), and which Bernstein (AID, Seoul): cal.1966-01-04.japan-and-korea-korean-troops, cal.1966-01-05.japan-and-korea-korean-troops-2.
- Which Jiménez was named Dominican Defense Minister (FRUS 1964–68, XXXII, docs. 154, 156): cal.1966-01-05.latin-america-dominican-republic-2, cal.1966-01-06.latin-america-dominican-republic-3.

## FRUS reading list 1966-01-2 (frus-1966-01-2, merged Dec. 23, 2026)
- Johnson's reply to Kosygin (FRUS 1964–68, XI, doc. 116) and the Bundy–Dobrynin memorandum of Jan. 18: not read; cal.1966-01-24.testing-npt, cal.1966-01-18.vietnam-pause-2.
- The Johnson–Udall recording (Tape F66.01), Barrios's letter to Johnson, and whether Barrios came Jan. 18: the Venezuela entries of Jan. 14–19.
- Telegrams 3897, 3912–3914 and 3992 from Paris (XYZ), and 1781 and 2228 (Moscow): not read.
- Whether the Lao government's statement on U.S. troops was issued (XXVIII, doc. 219, para. 12): cal.1966-01-13.laos-3.
- The date of the HU-16 downing and of the ship sinking (XXX, doc. 117); the given names of Generals Hsu and Wilson, Admiral Ni and Gentner.
- "Sturm" is tagged Paul J. Sturm and "General Harris" Hunter Harris on the surname; Watson of ABC has no given name.
- Telegram 4054 from Paris on Hornig's comments (XXXIV, doc. 1): not read.
- For an audit: IV, doc. 16, the Department's view that Bo probably lacks definitive instructions until Shelepin's Hanoi visit ends is in neither reader's entry (cal.1966-01-11.vietnam-diplomacy-2).
## Khrushchev 1964 stenograms (stenog-1964-1, merged Dec. 23, 2026)
- cal.1964-05-26.soviet-union-agriculture, cal.1964-06-27.soviet-union-agriculture: Pustovoit in *Pravda* and Davtyan in *Sel'skaya zhizn'*, cited by [[w.khrushchev-1964-stenogrammy]], 449 n.4, 450 n.16; not read.
- cal.1964-08-13.soviet-union-agriculture: the *Sunday Times* account of Thomson's talk (*Pravda*, Aug. 17), 454 n.56; the other *Pravda* reports of the Aug. 4–18 tour (454–55 nn.46, 59–74); not read.
- cal.1964-07-05: Sidak's appendix (no. 18), not found in RGANI (450 n.18).
- cal.1964-09-15.japan: the record of the talk of Sept. 15.
- cal.1964-10-13.soviet-union-2: whether the packet 223 variant is the text Fursenko quotes (register no. 8476).
- cal.1964-08-19, the Presidium's resolution on border principles: RGANI, f. 3, op. 18, d. 273, l. 1.
### Units not yet compared
- [[w.khrushchev-1964-stenogrammy]], 119–20 (the Sept. 18 sitting): none of the run's readers read them; check what the calendar tells of them.
- cal.1964-07-05, the 92-centner wheat of 1962–63 and Lyuba Li's 2,000 centners (78): neither variety nor crop named.
- Khrushchev at the Tyuratam range, late Sept. 1964 (175, n.45): told in cal.1964-10-03 by his own word; an entry of its own once dated from another source.
- Editors' notes: Hammer and Ford or Lenin in the 1920s (n.127) and Przhevalsky's travels (n.80) are outside the span.

## Civil rights hearings, S. 1731, Aug.-Sept. 1963 (s1731-3, merged Dec. 23, 2026)

### Sources not reached

- cal.1963-08-08.civil-rights-bill-7: whether the Judiciary Committee sat on Aug. 9 (recessed to 10:30 a.m.; no sitting printed): the Daily Digest.
- cal.1963-08-09.civil-rights-bill-2, cal.1963-08-13.civil-rights-bill-2, cal.1963-08-20.civil-rights-bill: the texts of Keating's and Ribicoff's amendments; Ribicoff's statement, 109 Cong. Rec. 14027; the remarks of Aug. 20, pp. 14547-48.
- cal.1963-08-22.civil-rights-bill: the committee print of the revised title VI, and its day.
- cal.1963-08-23.civil-rights-bill-2: the day of Ervin's floor speech on titles VI and VII: the Record, August 1963.
- cal.1963-08-23.civil-rights-bill: the day Satterfield's pamphlet was issued.
- cal.1963-08-23.civil-rights-bill-8: the builder, authority and day of the cancelled loan guarantee (387): the press, July-Aug. 1963.
- cal.1961.voting-rights: the Civil Rights Commission's 1961 Report, vol. 6, pp. 15-24, and its day.
- cal.1963-01-24.civil-rights-the-executive, cal.1963-03-27.civil-rights-the-executive: the New Orleans engineers' directive and revision (read only as Ervin quotes them).
- cal.1963-08-20.civil-rights-the-executive, cal.1963-08-23.civil-rights-the-executive: the contractor's letter, Ervin's telegram and letter to HHFA, the agency's letter to Sikes, the Elizabeth City specification ("page 6213").
- cal.1963-09-06.desegregation-schools, cal.1963-09-07.desegregation-schools-2: Baker's opinion; Allen's Malverne order and its day; which union threatened to strike: the New York papers of Sept. 6-7.
- cal.1963-08-02.desegregation-schools: the day the Balaban-Gottlieb suit was filed and its outcome (answer due Aug. 20).
- cal.1963-01-29.desegregation-schools: the Gary findings and order, due by Feb. 11, 1963 (315): the court's record.
- cal.1963-09-26.civil-rights-bill: Greene's letter to Kiernan (not printed).

### Units no source read dates

- *Briggs v. Elliott*, 132 F. Supp. 776, and the *Brown* decree of 1955: outside the span; named only.
- The federal hiring survey Kennedy cites (413), and whether Marshall's Birmingham visit "last May" is told in the May 1963 entries.
- Judge Marovitz (394): the record gives no first name; the register's Abraham L. Marovitz to be confirmed from the Senate's 1963 nominations.
- The Labor Department's jobless figures Ervin gives (419): check against the monthly figures of mid-1963.

## Department of Justice task force report on the King assassination (doj-king readers, merged Dec. 23, 2026)

- pp. 137-139: the Bureau's surreptitious entries (four or five after one approved at headquarters; a handwriting specimen) are undated: the field memos and the 1975 memorandum to the Director.
- p. 139: the SCLC informant's embezzlement is undated (HQ 134-11126-56, 57).
- pp. 129, 131, 135: Hoover's order to transcribe the surveillance at once; the scrutiny of Coretta King's travels; the Atlanta tape: no day given (HQ 100-106670-1024; HQ 44-38861-5654).
- p. 12, p. 186, p. 190: CBS's "The Assassins"; Haile's criticism and dismissal; Foreman's later commentary: undated.
- pp. 96-97, 102-103: the Albert J. Pepper money order from prison, John Ray's nine visits, Jerry Ray's loan, the Jimmie Owens sighting in St. Louis, Gonzales at the bartending school, Marie Martin on the funds, the father's overhearing: check which the calendar tells; undated ones need another source.
- Exhibit 15 (pp. 179-192), Ray's undated accounts: Jerry Ray's resignation, John Ray's arrest and bank-robbery case, McMillan's letters, the Woodbury, Hill and Hooker contacts; after the span's trial events, the Rosen, Oklahoma attorney and Baton Rouge inquiries.
- Exhibit A receipt (p. 193): the handwritten day does not settle on the image.
- Exhibit 1 (p. 150): the map carries no day. Exhibit 2 (p. 151): the second Mustang hour is blurred (4:43 or 4:45).
- The FBI file copy (mkl1a.pdf, mlk1b.pdf) has not been compared page by page with the Drive scan.
## FRUS of Apr. 6-11, 1961 (frus-1961-04-2, merged Dec. 23, 2026)
- cal.1961-04-07.defense-3: McNamara to the Joint Chiefs, Feb. 20, 1961 (doc. 23, Tab B) not found; no record of the proposed talk.
- cal.1961-04-12.cuba-bay-of-pigs: whether Cuba was discussed with the Congressional leaders; the cable attached to Barnes's memorandum (doc. 91) not found.
- cal.1961-04-10.indonesia-5: whether the Rusk-Luns talk went on "the following day" (doc. 163; cal.1961-04-11.indonesia may be it); the memorandum of Luns with Ball, Nitze and William Bundy, Apr. 11.
- cal.1961-04-08.britain-2: the rest of telegram 4751 (doc. 382) is not printed.
- cal.1961-04-07.europe-and-the-alliance: Vice President Johnson's speech to SHAPE is dated "April 62" in doc. 381.
- cal.1961-04-06.laos-4: telegram 1547 to Vientiane, Apr. 19, 1961.
- cal.1961-04-11.cuba-bay-of-pigs: the Mexican draft (USUN telegram 2804) and the Argentine draft (2808).
- cal.1961-04-06.united-nations-2: Geneva despatch 175 and UNHCR press release 638.
- cal.1961-04-06.latin-america: the telegrams and despatches Despatch 576 cites (Deptel 226; Embtels 342, 346; Desps. 330, 513, 642, 685).
- cal.1961-04-14.thailand: the date of Sarit's letter to Dulles; its extract is withheld.
### Persons
- Doc. 311: Robert S. McCollum of State, not the register's robert-j; left untagged.
- Doc. 57: "Abbas" and the Congolese minister "Bahizi" by surname only; doc. 180: the "Martin" of the Apr. 7 memorandum.

## FRUS 1961-63, Apr. 16-18, 1961 (`notes/frus-reading/1961-04-4.tsv`; merged Dec. 23, 2026)

- The unprinted records named in these documents' footnotes: in the witness registry and the entries' "To check".
- The press accounts of General Trudeau's report that Voutov refers to (`cal.1961-04-17.comecon-3`; FRUS 1961-63, XVI, doc. 3): not sought.
- FRUS 1961-63, X, doc. 140, XXIII, doc. 164 and XXV, doc. 360 are named by these documents and were not of the list.
- Subandrio's "recent" speech (`cal.1961-04-18.indonesia-2`) and the Acheson proposal R. H. Johnson answers (`cal.1961-04-18.indonesia-4`): no date given.
- The day of Robert E. McCann's release (`cal.1961-04-14.china`): not in FRUS 1961-63, XXII, doc. 22.
- First names not given: Visutr, Wang, Morosov; Admiral Clark is tagged from the tree (`cal.1961-04-10.cuba-bay-of-pigs-7`); Ambassador Ponce of Ecuador (`cal.1961-04-18.latin-america`) is untagged.

## Cankao xiaoxi, Jan. 22-24, 1960 (patches `2026-12-22-ckxx-1960-01-22-sonnet` and `-haiku`; merger's copy, Dec. 23, 2026)

### Sources not reached
- The date of the Saionji article in *Japan-China Trade* 日中贸易 (Jan. 22, 4; `cal.1960-01-17.china-foreign-2`): the magazine.
- The Japan-China talks broken off in 1958 and their $196 million (`cal.1960-01-19.japan-5`): the Kyodo or PRC record.
- The drilling contractors' meeting at Oklahoma City where GE shows its rig, and its day (`cal.1960-01-23.oil`): *The New York Times*.
- The National Airlines crash of Jan. 6, the airline and the place, and Julian Frank's insurance (`cal.1960-01-06.transportation`): the CAB report.
- The State Statistical Bureau's communiqué of Jan. 22 (`cal.1960-01-22.china-economy-2`): *Renmin ribao*, Jan. 23, is the primary record; it settles the output figure the two readers give differently.

### Units no source read dates
- Rayburn's remark on American forces radio (`cal.1960-01-22.defense`), *Time*'s cover issue (`cal.1960-01-19.japan-and-korea-treaty-8`) and the Taipei meat-ban statement (`cal.1960-01-22.taiwan`): the day.

### Persons
- Names the paper gives only in characters or without a first name, to be matched to Latin forms: Deshmukh (Panjabrao Deshmukh?), Dhebar, Flickinger, the Japanese scientists (`cal.1960-01-22.soviet-union-space-2`), the Burmese party leaders, Marroquín Rojas, Gavrov.
- cal.1960-01 Japanese scientists on the Soviet rocket (tag `hayashi`): the paper prints the commentator as 林克; perhaps Hayashi Katsuya 林克也, not confirmed.
## FRUS Oct. 1–4, 1961 (frus-1961-10-1, both readers, merged Dec. 23, 2026)
- cal.1961-10-02.vietnam: Deptel 337 (FRUS 1961–63, I, doc. 136), its day.
- cal.1961-10-03.berlin-and-vienna-3 and cal.1961-10-04.berlin-and-vienna-2: Clay's telegrams 601 and 640 (XIV, docs. 159, 161 n.3).
- cal.1961-10-03.middle-east-syria-2: Damascus 120 and 116 (XVII, docs. 111, 113).
- cal.1961-10-03.latin-america-dominican-republic-6: Martin's report; [[w.martin-overtaken-by-events]], 64–83.
### To settle
- cal.1961-10-02.austria: which Under Secretary of State met Steiner.
- cal.1961-09-29.taiwan: the telegram prints "Tsiang and Chen" where its note has Shen.
- A thread for Antarctica (the Antarctic Treaty's entries are under law-of-the-sea).
### Names
- cal.1961-09-26.south-asia: Etemadi of the Foreign Office (whether Nur Ahmad Etemadi).
### Untold, for a fresh pair
- XII-supp., doc. 273a (CIA Inspector General's survey): sec. B's dated acts beyond those entered, sec. F from par. 5, secs. G–O and the annexes.
- XIV, doc. 164: Rusk on a UN presence in Berlin and on East–West city cooperation; Gromyko's two variants on the GDR.
- XII, doc. 322: the CIBAO irrigation project. IX, doc. 227: the enlarged Community's population and exports.
- XXIII, doc. 420: Thanat on Communist propaganda against SEATO; Kennedy on redefining members' obligations without amendment.

## FRUS Jan. 1-8, 1964 (frus-1964-01-1, both readers, merged Dec. 23, 2026)

### Sources not reached
- The documents its footnotes name and do not print (telegrams to and from Bonn, Tel Aviv, Amman, Kuwait, Tehran, Cairo, Rabat, Djakarta, Manila, Saigon, Beirut, Rio; the memoranda, minutes and recording): each a row of the witness registry and behind "To check:".
- Komer's memorandum on Nasser's Port Said speech, FRUS 1961-63, XVIII, doc. 395 (cited by XVIII, doc. 4 n.4): `cal.1964-01-03.middle-east-2`.

### Units no source read dates
- Nasser's Port Said speech, cited by Komer (FRUS 1964-68, XVIII, doc. 4): its day.

### To settle
- `cal.1963-12-16.foreign-aid`: Bell at the NSC, Jan. 7, gives the act as signed Dec. 18 (FRUS 1964-68, XXVI, doc. 8); doc. 4 n.3 gives it as approved Dec. 16, as the calendar has it.
- The Special Group's dates for Chile (FRUS 1964-68, XXXI, doc. 245): the text Apr. 19, 1962, and Aug. 30, 1963; n.5 minutes of Apr. 26 and Sept. 6, 1962 (`cal.1962-04-19.latin-america`, `cal.1963-08-30.latin-america`, with a Check).

### Names
- "Kom," Japanese party figure (FRUS 1964-68, XXIX, pt. 1, doc. 332): `cal.1964-01-03.japan-and-korea-normalization`.
- Harper, president of the Aluminum Company of America, and Peterson of the Bank of America (FRUS 1964-68, XIV, doc. 2): first names; rows `harper`, `peterson`.
- Habib, the UAR's press attaché (XVIII, doc. 4): first name.
### De Gaulle, *Lettres, notes et carnets*, tome 8, the year 1960 (patches `2026-12-22-lnc-08-1960-sonnet` and `-haiku`; merger's copy, Dec. 23, 2026)
- The day of Prince François's death (the telegram of Oct. 11 only): the press; `cal.1960-10-11.france`.
- Whether the Six met in Paris on Dec. 5-6, 1960, as the memorandum of Dec. 5 proposes (pp. 417-18; the chronology is silent): FRUS; `cal.1960-12-05.europe-and-the-alliance`.
- Cyprus's independence (Aug. 1960): no calendar entry found for the act; a record to seek.
- The "Organisation des États" condemnation of Cuba the chronology dates July 28 (p. 478): which body and resolution.
- The Abwehr documents, the Delouvrier note of July 27, Debré's letter of Nov. 25 and Boislambert's of Aug. 4: witnesses registered, not read.
- The dossier behind de Gaulle's note to Tricot on a child named "de Gaulle" (p. 394 n.1): not in the copies read; `cal.1960-09.france-2`.
### FRUS 1961, the uncited documents of Apr. 19-21 (notes/frus-reading/1961-04-5.tsv; patches `2026-12-22-frus-1961-04-5-sonnet` and `-haiku`; merger's copy, Dec. 23, 2026)
- Sukarno's Washington talks, Apr. 24-25 (`cal.1961-04-20.indonesia` tells the visit as planned): FRUS 1961-63, XXIII, after doc. 169.
- The tabs to Bowles's memorandum on the visit (XXIII, doc. 168 n.1): not printed.
- Komer's memorandum to Rostow on Communist China (XXIII, doc. 169): "Not found" by the editors (n.4); Kennedy Library, NSF. `cal.1961-04-21.indonesia-2`.
- Ball's study of aid to India and Pakistan (XIX, doc. 14): not printed. `cal.1961-04-19.foreign-aid`.
- Who "FAMau" is, in the approval of the India aid recommendations: `cal.1961-04-22.foreign-aid`.
- Embtel 1533 from Karachi and the American officials' remarks Ayub cites, undated (XIX, doc. 15): `cal.1961-04-19.south-asia-2`.
- Whether Henry Raymont's reported execution was denied, and whether the Human Rights Commission met on Apr. 21 (X, doc. 160): `cal.1961-04-20.cuba-bay-of-pigs-16` and `-17`.
- Who "Dean" of the U.S. Mission is in USUN telegram 2944 (XXV, doc. 168 n.2): `cal.1961-04-20.united-nations`.

## Civil Rights Commission hearings, S. 1117 and S. 1219, May 21-23, 1963 (crc-1, five readers, merged Dec. 23, 2026)

Page cites are of w.civil-rights-commission-hearings-1963.
## CQ Weekly Report, Jan. 1, 1960 (cq-1960-01-01, Sonnet and Haiku readers, merged Dec. 23, 2026)

### Sources not reached
- Telegrams 1659 and 1673 (Saigon, May 2), 1368 (Phnom Penh, May 4) and 1979 (Bangkok, May 5), and the Harriman-Nehru memorandum of May 5: not printed (`cal.1961-05-02.laos-5`, `cal.1961-05-04.laos-2`, `cal.1961-05-05.laos-2`).
- The Chiefs' and service secretaries' memoranda attached to FRUS 1961-63, XXIV, doc. 75, and Lemnitzer's telegram 021215Z: not printed (`cal.1961-05-02.laos-7`, `-8`).
- The minutes of the 482d NSC meeting (`cal.1961-05-02.laos-9`); USUN telegram 3069, May 9 (`cal.1961-05-09.middle-east`).
- Harman's memorandum of Feb. 27, Tab A to FRUS 1961-63, XVII, doc. 39: not printed (`cal.1961-02-27.israel`).
- The Ball-Bowles telephone conversation of May 2, FRUS 1961-63, X, doc. 191 n.3 (`cal.1961-05-02.cuba-8`).
- *Pravda* of Apr. 28, 30 and May 1 and the Warsaw communique of Apr. 28: not read (`cal.1961-04-28.soviet-union`, `cal.1961-05-01.soviet-union`, `cal.1961-04-28.poland`).
- The President's textile statement in the *Public Papers, 1961*: its day (`cal.1961-05-02.trade`).
- Rusk's and Kennedy's appointment books, May 5 (`cal.1961-05.china`).
- FRUS 1961-63, X, doc. 182 (the Apr. 27 "Plan for Cuba") and I, doc. 42 (the task-force drafts): not of this list.

### To check
- Kroll's visit to Khrushchev, Apr. 23 or 24: the German or Soviet record (`cal.1961-04-23.berlin-and-vienna`).
- The *Times* correspondent who knew of the Gribble and Kirsch marriages (`cal.1961-05-02.soviet-union-culture`).
- The full name of Jeanneny (`cal.1961-05-03.cuba-bay-of-pigs-4`).

## *Cankao xiaoxi*, Jan. 26, 1960 (patches `2026-12-22-ckxx-1960-01-26-sonnet` and `-haiku`; merger's copy, Dec. 23, 2026)

### Sources not reached
- The originals of the translated items: *Newsweek*, Jan. 4, "Hound Dog" (`cal.1960-01-04.defense-2`; SAC's commander); *New York Times*, Jan. 11 (Truman), Jan. 21 editorial, the Hong Kong dispatches and Durdin; *L'Humanité*, Jan. 5-9 (Vidal) and Jan. 22-23; *The Times*, Husain's letter of Jan. 19 and Han Suyin's of December.
- The Indian press on Ne Win's visit (*Hindustan Times*, *Statesman*, *Indian Express*; `cal.1960-01-23.south-asia`) and the Rangoon *Guardian* (`cal.1960-01-23.burma`).
- Subandrio's reply to Chen Yi, its text promised for Jan. 27: the paper's Feb. 1 issue (`cal.1960-01-23.indonesia`).
- The U.S. or Peking record of the Quemoy shelling of Jan. 21 (`cal.1960-01-21.china-foreign-2`); the State Department record of the Jan. 19 principals' meeting on Peking and disarmament (`cal.1960-01-23.testing-5`).
- The editorials and columns quoted: *New York Times*, Apr. 19; *Chicago Tribune* and *Los Angeles Times*, Apr. 21; *Atlanta Constitution* (Reston), Apr. 20; *Lawrence Daily Journal-World*, Apr. 23; *Richmond News Leader*, Apr. 19; *U.S. News & World Report*, Apr. 29, 1963 (pp. 73-74, 156-63).
- The Mississippi advisory committee's report of Jan. 1963 and the Jackson ministers' statement of May 15 (pp. 104-106): cal.1963-01.mississippi, cal.1963-05-15.mississippi.
- The Sunday Times (London) interview with Robert Kennedy (p. 162, "October 22, 1962", a Monday): cal.1962-10-22.mississippi.
- The Justice Department's statements to House Appropriations (pp. 10, 165).
- Keating's public-defender bill, "the chairman of this subcommittee and I and others" (p. 11): no day or number; find the bill (cal.1963-05-21.civil-rights-bill-3).
- The appendix to the hearing (the States' attorneys general's opinions, p. 5; *Hannah v. Larche*, p. 30; *Gong Lum*, *Briggs*, p. 144): not read.

### Units no source read dates
- *Washington Post* (pp. 7, 163) and Raleigh *News & Observer* (p. 8) editorials on the Mississippi proposal: days.
- The North Carolina advisory committee's 250-page report (Pemberton, p. 66).
- The Commission's Newark hearing and the New Jersey committee's Camden and Trenton findings (pp. 61-65); the violence at Princeton (p. 64).
- H.R. 5456's day (p. 19); Hart's letters to department heads (p. 18); the Michigan AFDC ruling by HEW (pp. 23-24).
- The Washington policeman shot "within the last month or so" (p. 123); Indiana's social security funds withheld (p. 127); Richmond's ordinance and Kentucky's code (p. 134).
- The Mortgage Bankers Association's letter to the President (p. 154).
- Pravda's picture of a police dog (p. 50); Kennedy's campaign promise of a civil rights bill (p. 49).

### To identify
- "Senator Long" (p. 15); "Mr. White" (p. 85); the witness Courts (p. 107); Spaulding and Wheeler of Durham (p. 83); "Shell Air Force Base" (p. 175); "Harvey Grant" (p. 173); the South Carolina committee's June meeting (p. 172).
- Ervin's account of a witness "several years ago" (p. 107): the hearing and its day.

## Civil Rights Commission hearings, S. 1117 and S. 1219, June 5, 6 and 12, 1963 (crc-2, five readers, merged Dec. 23, 2026)

Page cites are of w.civil-rights-commission-hearings-1963.

### Sources not reached
- *New York Times*, June 11, 1963 (the 46 lawyers, p. 329; a New York police official's speech, p. 331) and the *Wall Street Journal* editorial of June 11 (p. 327).
- Luther Carter's interview with Burke Marshall (pp. 285, 287): paper and day.
- The American Law Division's letter to Ervin on cross-examination (pp. 322, 324); whether the hearing's appendix prints it (appendix, p. 335 on, not read).
- Pub. L. No. 87-264's extension of the Commission (75 Stat. 545) has no calendar entry: an entry from the statute, Sept. 21, 1961.
- The Commission's 1961 report (Voting, p. 139; Justice, pp. 112-13; final chapter, p. 95 on) and its release days.
- The *Congressional Directory*'s lists of the Commission (pp. 319-20, read by Bloch).

### To check
- The Japanese readings of 细川隆元 (Asahi Broadcasting, `cal.1960-01-22.testing-4`) and 秦正流 (*Asahi*, Moscow, `cal.1960-01-05.soviet-union-space`), against an authority.
- The Latin forms of 门胁, Japan's ambassador at Moscow (`cal.1960-01-27.japan-and-korea-treaty`), 加亚·阿马加 (`cal.1960-01-23.indonesia-2`) and 比斯基罗里 (`cal.1960-01-05.soviet-union-4`); the Indian paper 甘露市场报 (`cal.1960-01-27.south-asia-3`).
### Units no source read dates
- The Commission's Newark hearing (Case, p. 182); the Detroit hearing's days (cal.1960.civil-rights-the-executive-2).
- The President's words that he had no power to cut off aid "in a general way" (pp. 191, 211): occasion, presumably Apr. 24 (cal.1963-04-24.laos).
- Robert Kennedy's remark on Birmingham and Sanford's Good Neighbor Council (p. 216); the President's May message to the American Jewish Committee (p. 214).
- The Mississippi lawyer's and circuit clerk's answers to the Commission (pp. 195, 213).
- The suits in five impacted areas and the base schools in eight (Howe, pp. 262-63).
- Cooke's consultations on the Prince Edward County case (p. 287); Hannah's Atlanta anecdote (p. 244).
- Whether the Commission met June 18 (p. 257).

### To identify
- Schwulst of the Bowery Savings Bank (p. 242); the "William White" of p. 272 (taken as William S. White; column and date); "Mr. Hancock", Attorney General of Maine (pp. 288-89); Miss Rosenberg (p. 309).

## Civil Rights Commission hearings, S. 1117 and S. 1219, the appendix, pp. 335-471 (crc-3, three readers, merged Dec. 23, 2026)

Page cites are of w.civil-rights-commission-hearings-1963.

### Sources not reached
- *Equal Protection of the Laws in Public Higher Education*: its release month, and its year (cal.1961.civil-rights-the-executive-2: p. 354 heads it 1960).
- The 1961 report's volumes (w.rights-1961-report): their months of release (the 1961 parts of cal.1961.civil-rights-the-executive).
- Kornegay's sources (pp. 456-63): *Michigan Chronicle*, Jan. 25, 1961; *Detroit News*, Oct. 15 and 16, 1962; Brown's *Profile* (Feb. 1961); Henderson's hospital study (Oct. 1962); the Detroit Board of Education's *Equal Educational Opportunity* (Mar. 1962); the Commission on Community Relations study (June 1962); the Welfare Department's 1961 report.
- The volume of State Advisory Committees' reports for 1961 (cal.1961.civil-rights-the-executive-5): its title and month.

- The *Renmin ribao* editorials of Jan. 31 and Feb. 1, 1960 on the Burma agreements, to read against [[cal.1960-01-31.china-foreign]] and [[cal.1960-02-01.china-foreign]].
- *Esquire*, January 1960, the forecasts for the sixties ([[cal.1960-01.space-2]], [[cal.1960-01.transportation]], [[cal.1960-01.health]]).

### Persons

- Names not identified: 埃瓦德 (NASA Lewis; the second reader gives Ewald), 安赫利尼 (Buenos Aires police), 克伦普 and 奥巴克 (doctors), 德腊雅特 (Jakarta), 门胁 (Ambassador Kadowaki, given name).

## *Cankao xiaoxi*, Feb. 4 and 5, 1960 (patches `2026-12-23-ckxx-1960-02-04-sonnet` and `-haiku`; merged Dec. 23, 2026)

### Sources not reached

- The Public Papers, 1960-61, 144 (Feb. 3): check the news conference parts told from UPI ([[cal.1960-02-03.testing-npt]], [[cal.1960-02-03.berlin-and-vienna-3]]).
- The originals of the articles told from the paper's translation: Lippmann (Jan. 29), Harsch (Jan. 27), Legum (*Observer*, Jan. 3), the *Canadian Tribune* (Jan. 25), *Atlantic* (Feb.), *New York Times* (Feb. 1), *Newsweek* (Feb. 1), Bratislava *Pravda* (Jan. 31).
- The Nehru interview in the *Neue Ruhr Zeitung* ([[cal.1960-02-02.south-asia-11]]).
- The final Kerala count and the Communist vote after Feb. 3.
- The issue of *Missiles and Rockets* with Medaris's article ([[cal.1960-01-30.space]]).

### Names and titles to find

- 塞佩罗 (with Castro at the Havana exhibition); 仲 (Kyodo, Washington); 冈孝 (*Christian Science Monitor*, taken as Takashi Oka); 马利克 (*L'Opinion*); 路茨·沈贝伯 (*Neues Deutschland*); the Burmese papers 新光报 and 公正报; the Kathmandu 祖国报; 新印度时报; the weekly 新政治.
### Units no source read dates
- Churchill's speech on housing, as Kornegay quotes it (p. 459).
- The National Association of Real Estate Boards' code of ethics (p. 367).
- The assistant attorney general's naming the North Carolina advisory group the best (p. 466; cal.1963-05-23.civil-rights-bill-23): who, and the day.
- The President's definition of the Commission as "a national civil rights clearing house" (p. 467): occasion.
### To identify
- The second and third conferences on schools in transition: the page dates the second Mar. 1961 and the third Feb. 1961 (p. 358).
- "M.E.C.", the assistant who signs Gremillion's letter (p. 339); Virginia's attorney general (p. 344); Willner's given name (p. 376).
## FRUS of Oct. 5-6, 1961 (frus-1961-10-2, both readers, merged Dec. 23, 2026)
- Wight's draft and telegrams 965 (Leopoldville, Oct. 12) and 454 (Lisbon, Oct. 10) on Holden Roberto: Central Files 753N.00; `cal.1961-10-10.africa`, `cal.1961-10-10.africa-2`.
- Kennedy's informal message to Chiang through Bundy and Yeh: FRUS 1961-63, XXII, doc. 65 and before; `cal.1961-10-05.taiwan`.
- The draft paper "Limited Holding Actions in Southeast Asia" (attached to JCSM-690-61): RG 330, FRC 71 A 3470; `cal.1961-10-05.laos-4`.
- The news articles on the State conference of Aug. 16 (XXV, doc. 44 n.2: not found): the press; `cal.1961-08-16.civil-rights-the-executive`.
- Enthoven and Smith, *How Much Is Enough?*, 53-58, on McNamara's draft memoranda (VIII, doc. 50 n.0); VIII, doc. 50, sections VII-IX, not printed: `cal.1961-10-06.defense-2`.
- Petersen's preliminary trade ideas, attached to Schaetzel's memorandum, and Ray Vernon's notes: Central Files 411.0041/10-661; `cal.1961-10-06.trade`.
- The talk of Harriman and Pushkin, Geneva, Oct. 9: FRUS 1961-63, XXIV; `cal.1961-10-06.laos-4`.
- Who Lancaster of ARA/EST is, taken as the roster's Bruce M. Lancaster: the Department's Biographic Register; `cal.1961-10-06.latin-america`.
- The first day of Chomón's embassy in Moscow and of Núñez Jiménez's loss of industries: `cal.1961-10-06.cuba-6`, `cal.1961-10-06.cuba-7`.
## FRUS Jan. 9-13, 1964 (frus-1964-01-2, both readers, merged Dec. 23, 2026)
- The memorandum of conversation with Robinson, Ottawa, Jan. 4, 1964 (XII, doc. 314 n.3: not found): Canada's Department of External Affairs records; `cal.1964-01-09.canada`.
- The paper of questions Lodge read to Minh: Lodge II Papers, Box 123, Massachusetts Historical Society; `cal.1964-01-10.vietnam-saigon`.
- Rabat telegram 947 (not found): RG 59; `cal.1964-01-13.africa-algeria-morocco`.
- Rostow's memoranda of Nov. 28, 1962, and Nov. 1, 1963, told only as I, doc. 9 gives them: NSF and Policy Planning files; `cal.1964-01-10.vietnam`.
- The recordings F64.04 and F64.05, not heard (Miller Center, LBJ Library): `cal.1964-01-09.indonesia-2`, `cal.1964-01-10.robert-kennedy`, `cal.1964-01-10.indonesia`, `cal.1964-01-10.latin-america-panama-7`, `cal.1964-01-13.latin-america-panama-10`.
### Documents to read
- McCone's account of the White House meeting of Jan. 14 (FRUS 1964-68, XXVI, doc. 15): `cal.1964-01-14.robert-kennedy`.
- Mann's telegram CINCSO 110840Z (XXXI, doc. 372): `cal.1964-01-11.latin-america-panama-2`; and what record there is of Mann's talk with Chiari the night of Jan. 10: `cal.1964-01-10.latin-america-panama-8`.
- Lodge's 11 points of Jan. 1 (I, doc. 8 n.14): `cal.1964-01-01.vietnam-saigon-3`.
### Names
- Given names the documents do not give: Terruzzi, Chernev, Fleming, Quang, Lâm, Dao, Krause, York, Bogart (rows of those keys).
- Which John Richardson was to visit Macapagal (XXVI, doc. 11 n.2): `cal.1964-01-09.indonesia-2`.
## FRUS Jan. 14-16, 1964 (frus-1964-01-3, both readers, merged Dec. 23, 2026)
### Records not read
- The unprinted records registered from the documents' notes (Johnson Library memoranda and recordings, numbered telegrams, airgrams A-020 and A-294), each behind "To check:" in its entry.
- Rusk's recommendations of Dec. 11, 1963, and Taylor's report of Dec. 23 (FRUS 1961-63, XIX, docs. 342, 348): `cal.1963-12.south-asia`, `cal.1963-12-23.south-asia`.
- Parts II and III of the Jan. 15 air-transport memorandum (XII, doc. 91 is "Part I of III"): `cal.1964-01-15.italy`.
### Names
- Surnames alone: Velarde (`cal.1964-01-15.latin-america-panama-2`), Goodman (`cal.1964-01-16.civil-rights-the-executive`), Seone, so printed (`cal.1964-01-30.latin-america-peru`), Wright (`cal.1964-01-18.taiwan-5`).
- Whether the Lengema of Jan. 1964 is Marcel Lengema (`cal.1964-01-13.angola`); O'Sullivan's post at Leopoldville, taken as James L. O'Sullivan on FRUS's list.
- FRUS's list spells Modrzewski "Modrezewski" (key `modrezewski-franciszek`), and gives "Brzezinski" for Zbigniew Bidzinski (XVII, doc. 116).
### Dates to settle
- The signature of the Test Ban Treaty: FRUS 1964-68, XI, doc. 3 gives Aug. 10; `cal.1963-08-05.testing`.
- CQ, Jan. 15, 1960, 92, dates Rayburn's words on the convention chairmanship "Jan. 17," after the issue's own date (`cal.1960-01-15.elections-1960-nomination-8`).
- Gaitskell's visit: CQ gives Jan. 2-25 (Jan. 1, ii), Jan. 9-25 (Jan. 8, ii) and Jan. 16-25 (Jan. 15, iii) (`cal.1960-01-04.europe-and-the-alliance-britain`); a Gaitskell record would settle it.
- The given name of the O'Brien who offers the resolution on Representative Boyle's death (CQ, Jan. 15, 1960, 89; `cal.1960-01-06.congress-10`, tagged as Thomas J. O'Brien of Illinois).
## CQ Weekly Report, Jan. 22, 1960 (cq-1960-01-22, Sonnet and Haiku readers, merged Dec. 23, 2026)
- The fiscal 1961 Budget Message (Jan. 18; 1960–61 Pub. Papers): its words on budget procedure, added to `cal.1960-01-18.economy` from CQ, not read against it.
- The House Armed Services Committee's record of Jan. 21: CQ (133) gives only Gates and Twining (`cal.1960-01-21.defense-5`).
- The Special Investigations Subcommittee's report of Jan. 18 and its list of retired officers, known from CQ, 129-131 (`cal.1960-01-18.defense-5`): the report not read; no count of officers or firms taken from the list is checked.
- Whether the lamb grading meeting Benson announced for Jan. 20 was held and what came of it (CQ, 110; `cal.1960-01-20.farm`): later issues.
- S Con Res 16 and H Res 406, Byrd's and Cannon's single-package appropriation resolutions (CQ, 112; `cal.1960-01-22.congress-4`): the days introduced (Congressional Record).
### To settle
- CQ, iii, gives Lleras Camargo's visit as Apr. 5-14; `cal.1960-04-05.latin-america` has Apr. 5-8.
- CQ, iii, gives de Gaulle's visit as Apr. 22-30; the announcement of Jan. 6 has Apr. 22-25 (`cal.1960-01-06.europe-and-the-alliance-france`).
- CQ, 123, dates the New Year letters to Khrushchev Jan. 4 (`cal.1960-01-11.soviet-union-2`) and the Law Day proclamation Jan. 2 (`cal.1960-01-04.program`).
- Dirksen's marigold resolution is S Res 146 at CQ, 114, and S J Res 146 at 126 (`cal.1960-01-11.conservation`).
- CQ's budget table (103) prints new obligational authority by function and subfunction and the 1959 and 1960 columns, which `budgets/budgets.yaml` does not hold; the fiscal 1961 expenditure lines and total agree.
## FRUS of Sept. 5-7, 1961 (frus-1961-09-2, both readers, merged Dec. 23, 2026)
### National
- Rusk's call to the President after his 2:20 p.m. talk with Bundy, Sept. 5: no record found (FRUS 1961-63, VII, doc. 67 n.1); `cal.1961-09-05.testing-8`.
- The threads of NSAM 91 and of Rusk's memorandum on *Foreign Relations*: filed under White House; a thread for government records would suit them (`cal.1961-09-06.white-house`, `cal.1961-02-23.white-house-2`).
- NIE 11-8-61 (day not given; FRUS 1961-63, VII-IX supp., doc. 240): not read; `cal.1961-09-06.defense-soviet-forces-2`.
### Foreign
- Chiang's letter of Aug. 26 in its own words (XXII, doc. 59 n.2; the Supplement); `cal.1961-08-26.taiwan`.
- Macmillan's letters of Aug. 28 and Sept. 5 and his statement of Aug. 26 or 27 (VII, doc. 68).
- The White House memorandum of Aug. 7, Meyer's letter of Aug. 11 and Holmes's reply of Aug. 27 (XVII, docs. 94, 97, 102), only recalled in `cal.1961-09-07.middle-east-3`.
- The statement of Sept. 8 on Philippine war damages (1961 Pub. Papers 833) and the U.S. note of Sept. 8 on the air corridors (*Documents on Germany, 1944-1985*, 789-93): not read.
- *Documents on Disarmament, 1961*, 355-91: the statement of Sept. 5, Khrushchev's interview and statement, the Belgrade communiqué.
- The instruction Thompson carried out on Sept. 7 (Deptel 660, XIV, doc. 138): `cal.1961-09-07.berlin-and-vienna-3`.
- The Soviet ambassador at Belgrade, not named (XXIV, doc. 175 n.2); `cal.1961-09-06.laos`.
- Untold, for the audit: Gavin's warning to Couve that Moscow may charge the French would test for the U.S., Couve's answer, and Couve's assurance that the views would go to de Gaulle (VII-IX supp., doc. 49; `cal.1961-09-05.testing-4`).
## FRUS of Sept. 8-9, 1961 (frus-1961-09-3, both readers, merged Dec. 23, 2026)
## FRUS of Oct. 7-10, 1961 (frus-1961-10-3, both readers, merged Dec. 23, 2026)
### National
- Bundy's memorandum of Sept. 22 to the Atomic Energy Commission, not found by the editors (FRUS 1961-63, VII, doc. 79 n.1); `cal.1961-09-22.testing`.
- Ball to Kennedy and Stevenson's memorandum, Oct. 12 (VII, doc. 83 n.6); `cal.1961-10-12.testing-6`.
- *Documents on Disarmament, 1961*, 537-42, 568, 578-79: Stevenson's statement of Oct. 19 and resolutions 1648 and 1649; `cal.1961-10-19.testing`, `cal.1961-11-06.testing`, `cal.1961-11-08.testing`.
- Seaborg, *Journal*, II, 225-26 (the letter to Rusk); `cal.1961-10-07.testing-4`.
- Petersen's memorandum of Oct. 4 in the Petersen Papers (VII-IX supp., doc. 449); `cal.1961-10-04.trade`.
- Ewell's memoranda of Oct. 9-11, Taylor Papers, box 24 (XXII, doc. 69); `cal.1961-10-09.china`.
- SNIE 10-3-61 as printed in *United States-Vietnam Relations, 1945-1967*, Book 11, 313-21: a card wanted; `cal.1961-10-09.vietnam-3`.
### Foreign
- Rusk and Yeh, Oct. 11, memorandum of conversation (XXII, doc. 70 n.2; the Supplement); `cal.1961-10-11.china-3`.
- Telegrams 307 from Taipei, 239 and 240 to Taipei, Oct. 8, and 313, Oct. 11 (XXII, docs. 68 n.3, 70 n.1); `cal.1961-10-08.china`, `cal.1961-10-11.china-4`.
- Komer's memorandum on Syria, Oct. 10, to appear in the FRUS supplement (XVII, doc. 125); `cal.1961-10-10.syria`.
- Harriman's further telegram of Oct. 10 on the concrete issues (XXIV, doc. 201); `cal.1961-10-09.laos-4`.
- The telegrams EMTEL 176 and USARMA CX16 from Quito (X-XII supp., doc. 94); `cal.1961-10-07.latin-america-ecuador`.
- Makarios's statement of Aug. 21 and the Cyprus government's study (XVI, doc. 251 n.7); `cal.1961-10-06.cyprus`.
- Nitze's covering memorandum to Rusk, Oct. 9 (I, doc. 149 n.1); `cal.1961-10-09.vietnam-2`.

## FRUS Jan. 17-21, 1964 (frus-1964-01-4, both readers, merged Dec. 23, 2026)

### Records not read
- Telegrams and airgrams the documents name and do not print (Lisbon, Karachi, Addis Ababa, Mogadiscio, Bonn, London, Saigon, Washington): rows in the witness registry; National Archives, RG 59.
- Taylor's memorandum of Oct. 15, 1963, on paramilitary programs, not found by the editors (FRUS 1964-68, XXVIII, doc. 1 n.4); `cal.1964-01-17.laos`.
- Bell's memorandum of Jan. 10 on $20 million more of military aid, not found attached (IX, doc. 2 n.1); `cal.1964-01-17.foreign-aid`.
- The Chilean proposals Jessup reported approved (XXXI, doc. 246 n.4): the 303 Committee's files; `cal.1964-01-18.latin-america`.
- Ayub Khan, "Pakistan-American Alliance," *Foreign Affairs*, vol. 42, 195-203; `cal.1964-01-17.south-asia`.
- *Documents on Disarmament*, 1963, 654-65 and 1964, 5-7: Khrushchev's letter of Dec. 31 and the reply; `cal.1964-01-18.testing-4`.
- Seaborg, *Journal*, vol. 7, 229-31, 261-62: the Jan. 17 draft and the White House release on the reactors; `cal.1964-01-18.testing`.
- The conversation of Laotian matters Lodge sent separately, not found (I, doc. 14 n.3); `cal.1964-01-20.vietnam-34a`.
- SNIE 11-5-65 and NIE 94-63; `cal.1965-01-22.soviet-union`, `cal.1964-01-18.latin-america`.

### Dates to settle
- Whether the African foreign ministers met in late February on Portugal; `cal.1964-01-17.africa`.
- The day of the British and Turkish Foreign Ministers' meeting; `cal.1964-01-14.london-turkish-ministers`.
## FRUS of Sept. 8-9, 1961 (frus-1961-09-3, both readers, merged Dec. 23, 2026)
- The full SNIE 11-11-61 is read (VII-IX supp., doc. 50, `cal.1961-09-07.testing-3`); the brief's added points are joined there (VII, doc. 69).
- 26 Fed. Reg. 8425, the G.S.A. tin disposal plan (IX, doc. 343 n.3); `cal.1961-09-06.trade`.
- The initial report on NSAM 101's item D (IX, doc. 191): not in this reading; `cal.1961-10-06.united-nations`.
### Foreign
- The initial report on NSAM 101's item D (IX, doc. 191): not in this reading; `cal.1961-10-06.united-nations-2`.
- *Department of State Bulletin*, Aug. 28, 1961, 356-60 (Dillon at Punta del Este); T.I.A.S. 4908; despatch 338 from Tokyo.
- Sulzberger, *The Last of the Giants*, 788-805, and Salinger, *With Kennedy*, 191-94, against XIV, doc. 146; `cal.1961-09-10.berlin-and-vienna`, `cal.1961-09.berlin-and-vienna`.
- Rio: despatch 140 (Aug. 22), telegram 1499 (Apr. 27), telegrams 696 and 702 (Sept. 6), not printed (XII, doc. 214).
- Laos: London telegrams 956 (Sept. 5) and 1093 (Aug. 31), telegram 283 to Bangkok (Sept. 2), not printed (XXIV, doc. 177).
- Schlesinger's memorandum of Sept. 7 is told (`cal.1961-09-07.latin-america`); the Aug. 31 Burnstan memorandum and Foley's of Aug. 30 are not printed.
- Williams's visit to Northern Rhodesia (XXI, doc. 323): its day not given.
- Names given by surname only: Bond (Rio, XII, doc. 214), Saleh (XXIII, doc. 186), Johnson (XXIV, doc. 177); the German Ambassador in Moscow, unnamed (XIV, doc. 145).
### Threads
- `somalia` and `latin-america-brazil` come from another session: the Somali entries wait in `africa`, the Brazilian in `latin-america`.
## FRUS Sept. 1-4, 1961 (frus-1961-09-1, Sonnet and Haiku readers, merged Dec. 23, 2026)
### National
- *Public Papers, 1961*, 530, dates the communications satellite statement July 24 (told so, `cal.1961-07-24.space`).
- *Documents on Disarmament, 1961*, 351 (VII, doc. 63); `cal.1961-09-03.testing`.
- Seaborg, *Journal*, II, 129, 131 (VII, docs. 63-64); `cal.1961-09-02.testing-4`, `cal.1961-09-05.testing-16`.
- Whether the principals met on Sept. 7 on the forces (XIV, doc. 140); `cal.1961-09-04.berlin-and-vienna-4`.
### Foreign
- Beam and Wang, Warsaw, Aug. 15: only as Wang recalls it on Sept. 1 (XXII, doc. 57, and docs. 51-53 of the volume, not read here); `cal.1961-09-01.china-3`.
- Not printed: USUN telegram 580, Aug. 30 (XXI, doc. 177 n.4); Brussels telegram 328 (XX, doc. 102 n.2); Djakarta telegram 370 (XXIII, doc. 185 n.1).
- The British Guiana action program pouched to London, Sept. 2, not found (XII, doc. 253 n.2); `cal.1961-09-04.latin-america`.
- Visits planned: Saleh, Sept. 24-27 (`cal.1961-09-02.indonesia-2`); Stahr to Spain in November (`cal.1961-09-01.spain-2`).
## FRUS Sept. 10-13, 1961 (frus-1961-09-4, Sonnet and Haiku readers, merged Dec. 23, 2026)
### National
- XIV, doc. 147 n.4: *Declassified Documents*, 1980, 320C and 321A (Bundy's draft and the paper on the peace conference); `cal.1961-09-12.berlin-and-vienna-5`.
- XIX, doc. 42 n.1: Bowles to Gilpatric, July 22, 1961, not found; `cal.1961-09-13.south-asia`.
### Foreign
- *American Foreign Policy: Current Documents, 1961*, 647-48 (the Belgrade appeal) and 656-58 (Khrushchev's reply of Sept. 16); `cal.1961-09-12.berlin-and-vienna-3`, `cal.1961-09-16.berlin-and-vienna-3`.
- Mahoney, *JFK: Ordeal in Africa* (1983), 172, the assurance to Gbedemah; `cal.1961-09.ghana`.
- Greece: the elections of Oct. 29 (XVI, doc. 318), for another reader.
- Names to identify: Shah Wali (XIX, doc. 41); the Greek Foreign Minister of XVI, doc. 317; Seki of the Japanese Foreign Office.
## FRUS Sept. 14-15, 1961 (frus-1961-09-5, Sonnet and Haiku readers, merged Dec. 23, 2026)
### National
- Congo: the Belgian Ambassador of XX, docs. 109 n.7 and 111, not named; `cal.1961-09-14.congo-7`, `cal.1961-09-15.congo-6`.
- XIV, doc. 148 n.2: Lemnitzer's notes of the Sept. 14 meeting (Lemnitzer Papers, Box 29); `cal.1961-09-14.berlin-and-vienna-5`.
- VII, doc. 72 n.5: Foster Plan drafts 6 and 9 and Smith's summary (Taylor Papers); `cal.1961-08-30.testing-5`.
- XXIV: docs. 167, 171, 180 and 188 not in this reading (Harriman's objections, State's paper of about two weeks before, Pushkin's views from Rome, the Craig summary); `cal.1961-09-14.laos-2` to `-5`.
### Foreign
- The full texts behind "To check:" on the Sulzberger interview, Khrushchev's speeches of Sept. 8 and 10, the Soviet Foreign Ministry's announcement of Sept. 14 (*Pravda*, Sept. 15).
- XIV, doc. 136 (Rusk's Aug. 31 statement to Smirnovsky), not in this reading; `cal.1961-09-14.berlin-and-vienna-8`.
- XXIII, doc. 190 n.5: Robert Johnson's earlier paper on West New Guinea, not identified.
- Not printed: telegrams Bangkok 321, 352, 363; Brussels 453; Léopoldville 401, 405, 638; Belgrade 485 and 507; Saigon 333 and 414.
## FRUS Sept. 16-18, 1961 (frus-1961-09-6, Sonnet and Haiku readers, merged Dec. 23, 2026)
### National
- The hour of Hammarskjöld's crash (before or after midnight, Ndola and Greenwich): XX, doc. 116 gives "that evening"; `cal.1961-09-18.congo`.
- Records behind "To check:" and not held: the Cordier-Bunche memorandum (CF 1957), Cleveland's memorandum of Kennedy's call (332.70G/9-1661), Gullion's letter to Hammarskjöld (RG 84), Vedeler's memorandum, Hodges's memorandum of Sept. 22.
- XII, doc. 370 n.: the Haiti contingency paper of May 29; IX, doc. 302: Senate Internal Security Subcommittee hearings on export trade; doc. 302 n.1: Hoghland to Kitchin, Oct. 9.
- IX, doc. 117 n.: Labouisse's farewell text (Oct. 6), RG 286; XXIII, doc. 9 n.: Bowles's letters of May 22-23.
### Foreign
- *American Foreign Policy: Current Documents, 1961*, 832-35 and 844-47 (the Katanga statement, Linner's report, the U.N. commission), 1022 (Harriman's Rangoon statement), 124-26 (Slim).
- *Public Papers of the Secretaries-General*, V, 569-71 (the message to Tshombe); *Documents on Disarmament, 1961*, 439-58, 476.
- XIV, doc. 153 n.: the Four-Power Working Group report of Sept. 13, the foreign ministers' communiqué of Sept. 16 (WFMMC-15), the BER-3 decisions of Sept. 18.
- XXIV, doc. 184 n.2 and doc. 185: Harriman with King Savang (Vientiane 486) and with Phoumi; XXII, doc. 61: Chen Cheng's return and the GRC record; XVI, doc. 98 n.1: telegram 323.
- FRUS documents named and not in the run: XX, doc. 112; XXI, doc. 384 (dates for `cal.1961-09-16.africa`); XVI, doc. 96.
## FRUS Sept. 19-21, 1961 (frus-1961-09-7, Sonnet and Haiku readers, merged Dec. 23, 2026)
### National
- SNIE 22-61 (May 11) and NIE 11-4-61, Annex A (Aug. 24): told from a title and a note, the texts not read; `cal.1961-05-11.france`, `cal.1961-08-24.defense-soviet-forces`.
- The letters and memoranda of VII-IX supp., doc. 392 (Freeman, Bowles, Rusk, Patton, Waters, Andrews), not found: RG 286 or the Agriculture Secretary's files; `cal.1961-05-05.foreign-aid` and after. Who "Mr. Bell" is (`cal.1961-09-20.foreign-aid-4`); whether "Mr. Waters" is Herbert J. Waters of the aid agency (from memory, not checked; the row `waters`).
- VIII, doc. 44 and Jackson, *Dulles*, vol. 5, 135: joined as one White House meeting; `cal.1961-09.defense-2`.
### Foreign
- *Public Papers of the Presidents: John F. Kennedy, 1961*, 611-13, the Prado communiqué, not read; `cal.1961-09-21.latin-america-peru`.
- Ali Mohammed, Deputy Prime Minister of Afghanistan, stands untagged in `cal.1960-08-22.china-leadership-9` (row `ali-mohammed-2`).
## FRUS Sept. 22-26, 1961 (frus-1961-09-8, Sonnet and Haiku readers, merged Dec. 23, 2026)
### Sources not reached
- FRUS 1961-63, XXIII, docs. 433 and 435, further records of the Thanat talk: `cal.1961-09-23.thailand`.
- FRUS 1961-63, VIII, doc. 50, to which doc. 46 is Appendix I: `cal.1961-09-23.defense`.
- Ball, *The Past Has Another Pattern*, 222-259, on the Congo, not read; for a gloss: `cal.1961-09-23.congo`.
### Names not settled
- Which "Wood" drafted the Sept. 26 plan for ambiguous aggression (XXIV, doc. 188 n.2): `cal.1961-09-26.laos-2`, untagged.
- General Frontistis's first name: `cal.1961-09-24.europe-and-the-alliance-2`.

## CQ Weekly Report, July 1, 1960 (run cq-1960-07-01, merged Dec. 23, 2026)

### a-sonnet

#### Dates and figures to settle

- North Carolina runoff (cal.1960-06-25.governors-nc): CQ gives June 28 and 352,739 to 275,495; the *Manual* June 25 and 352,133 to 275,905. Check entered; State canvass.
- Humphrey's withdrawal (cal.1960-05-10.elections-1960-2): CQ p. 1142 May 11, p. 1143 May 10. Check entered.
- CQ p. 1128 gives June 29 for the Senate Finance report of H.R. 5547; the other reader's entry is cal.1960-06-24.economy-2. Check entered.
- Two entries from the fact sheets (Humphrey's homes, drugstore and pastimes; Church's health) may be private matter under C10: for the merger or auditor.
- CQ gives David H. Henderson; the Congress roster David N. Henderson (North Carolina 3rd).
- H.R. 12740: CQ gives passage June 23 and amendments dated June 24 (p. 1127). *Congressional Record*.
- Senate kill of a community antenna television bill, May 18 (p. 1124): the bill and vote, *Congressional Record*.
- Idaho runoff count unofficial, 870 of 886 precincts (p. 1141): the State canvass.
- Floor actions entered from CQ carry "To check: the *Congressional Record*" for the day.

### a-haiku

- Latin America: the Amistad bill is filed under `latin-america` (there is no Mexico thread). A Mexico thread would take the Amistad and bracero items together; the owner should decide.
- Sports: the S. 3483 items are filed under `congress`. A sports thread would hold them; the owner should decide.
- The Mitchell opposition to the bracero extension is mentioned in the text, but its date is not fixed in the copy's text; a "Check: the day" is needed before it is told.
- Check: the Johnson, Pelly and Morton exchange and the pocket-veto analysis (p. 1117) are cited on cal.1960-06-29.congress; the words of the exchange are not yet added, pending the day it is told.
- The pay-raise veto date: the Boxscore says 6/29/60, the text June 30 (entries use June 30).
- The Sugar Act (H.R. 12311): the calendar's cuba-7 entry says the House "takes up" the bill on June 30; no passage vote is in the calendar for that day. Check the day and vote of House passage.
- Wyoming: Thomson faces a Republican primary for the Senate on Aug. 16 (p. 1117); the returns entry for that primary should be linked when made.
- The full title of H.R. 12731 (Regulatory Agency Rules), and the Cannelton Sewer Pipe reporter citation, are marked "Check" in the patch.
- Latham and Anderson letters: both are "By June 28"; the exact days of the letters are not in the copy's text and are marked "Check: the day".
- Dupe warnings at patch-check (71) are merge-time similarity warnings: most name a different thread or a different event on the same day. The "one event?" warnings were reviewed against the calendar; the adds are distinct events.

### b-haiku

1. CQ's pointer to its own p. 1061 for the background of HR 10455 (p. 1132): not followed here; the earlier report is not in the tree.
2. The study papers behind the June 20 task-force report: CQ dates each paper to no month; it gives the four months of study as a whole. The report's entry carries the study as a whole; a dated paper, if the owner wants them, would need the papers themselves.
3. Nixon's first of two major policy speeches "in two days" (CQ, p. 1140, which names the second, June 21, at St. Louis, entered): the first is not named on these pages. Not told; it needs the earlier issue's account.
4. Church's 1960 roll calls (the mutual security bill, the civil-rights final passage) whose dates CQ gives only as "1960": not told until the dates are on the record.
5. CQ's voting-score tables and Church's voting record: a study by CQ, not a dated act. No guide keeps them; for the owner.
6. The Congressional Record items CQ cites for the Treasury–Post Office bill (p. 1132): "To check" on the entry; not read.
7. The Lehman, Doyle and Simpkins identifications: the people rows added to `sources/people.yaml` (Lehman, Prendergast, Doyle, Duffy, Henderson, Simpkins, Parker, Cunningham and Kennedy as the treasurer, in the reader's tree). Verification of each against the people registry is for the merger.

### c-haiku

- Doyle, June 23, 1960 (printed 1148): CQ says six named people asked him to take the job (Monroney, Carroll, Lehman, Mrs. Roosevelt, Mrs. Meyer, Finletter), which he did not yet hold on June 23. Only the `check` on `cal.1960-06.elections-1960-6` is in the patch. The asking, dated "by June 23", is to be added there by `add-words` once the six have register rows (the senators are not yet in `sources/people.yaml`).
- The Feb. 28 article's magazine is not named by CQ (a lead for the magazine; the entry says so).
- The OCR text on PDF 34-41 is checked on the image in every date, figure and quotation told above.

### d-haiku

- The House Republican Policy Committee task force's study (printed p. 1136): its release day and its full text, from that page, not read in this run.
- CQ's Fact Sheets on Stevenson, Humphrey, Gore and Church (summary, printed pp. 1142–57): CQ's own studies; kept per `notes/guide/elections.md`, not entered here.
- Hoffman's first name, for the register.

### e-haiku

- An oceanography thread: the law-of-the-sea thread holds the S 2692 entries; the page's Navy and Interior authorizations are a separate story if the owner opens one.
- An air-pollution thread proposal: the conservation thread holds the entries; the Kuchel and Roberts material sits there.
- Cross-references to other Weekly Report pages (not read here): 1079 (air pollution), 1061 and 1082 (housing and lead-zinc), 948 (agency terms), 855 and 976 (Murphy), 1037 (HR 12231 House), 1111 and 1109 (land-grant and reforestation), 1065, 1063, 987, 875, 1106, 1085, 1119, 1172, 1174, 1176, 618, 806, 831, 988, 1525, 251, 403, 438, 491, 560, 629, 735, 1078.
- The Williams anti-junket history: 1954, 1958, 1959 and the 1960 House rejection.
- Witnesses: none written (no primary records were cited from outside the Weekly Report).

### f-haiku

- Minimum wage (June 22, June 27, June 28): a-haiku's entry `cal.1960-06-22.jobs-and-wages` should carry CQ 1170-1171 (the minority views, Roosevelt's and Dent's words). Not my entry: it belongs to a-haiku.
- The Eisenhower address of June 26 in full is at CQ p. 1159 (not my page).
- The Sugar Act House roll call of June 30 is not on the page; the July 8 Weekly Report was not read.
- The Senate Finance report number (S. Rept. 1767) and the day of the report are on a page not read in full here; the Check is in the entry.

### g-haiku

- Gore, career summary (CQ 1156–1157): committee assignments (House: Banking and Currency, then Appropriations; Senate: Rules, Public Works, now Finance, Foreign Relations, Joint Atomic Energy). CQ's own committee lists are kept by `notes/guide/committees.md`; not entered here.
- CQ's voting participation and support scores, the 1953–1959 table and Gore's party unity figure ("about 80 percent"), CQ's own studies (1156): kept by the guide for CQ's scores; I did not check which guide that is, so not entered here.
- The Status of Appropriations table, 86th Congress, 2nd session (1157): CQ's table; `notes/guide/budgets-bills.md`.
- Gore's early-1960 proposals incorporated in the Feb. 11 proposal (CQ 1157): done as add-words to `cal.1960-02-11.testing`, with the Gore tag.
- The Manila joint communique's place and its June 15 meeting: left to the merger's `follows`, as entered.
- PDF 44 to 46 (Presidential report, the Korea address and communique, the June 27 speech): read in the OCR, not on the page image. The Thailand "tomorrow" is a Check (above).
- Bills introduced after the page: HR 12661 onward on PDF 50 (printed 1164) and the rest of the House health list: the next reader's.
- Gore's undated career summary ("His main legislative interests have been reciprocal trade, atomic energy, highway legislation, agriculture, election reform and TVA ...", 1156): no date; no unit under C6. Not entered.
### Akten zur Auswärtigen Politik der Bundesrepublik Deutschland 1961, documents 2-54 (patches `2026-12-22-aapd-1961-1-sonnet` and `-haiku`; merger's copy, Dec. 23, 2026)
- Document 26 (Carstens's record of Jan. 24, 1961: Beitz reports to Adenauer on Warsaw; talks with Poland to go through Copenhagen) is not on the run list; [[w.aapd-1961]], no. 26, 110-111, for a later run.
- The gazetteer has no Maria Laach (Seehotel), where the meeting of Jan. 20, 1961 was held; [[w.aapd-1961]], no. 23, 91 n.3.
- The day of the threat Zhou Enlai made to Subandrio, which is entered in the Feb. 1 entry of the talk; [[w.aapd-1961]], no. 33, 140-141. A record of Zhou's talks with him would give it.
- The day of Rolf Toussaint's talk with van Scherpenberg on sending a Justice Ministry man to the Prague talks; what was weighed is entered in Osterheld's information of Jan. 25, 1961; [[w.aapd-1961]], no. 48, 198 n.4.
- The Kroll telegram no. 1 (Jan. 2) and Spreti's Jan. 4 cable (sent Jan. 4 in Havana): the Havana times are not in the text layer's header; the time of sending is open.
- Spaak's and Burgess's records of the Jan. 11 meeting, and Plehwe's telegram no. 29: not in the series; the entry says "To check".
- Brentano's and Adenauer's marks on the Maria Laach memo (doc. 23): several "r[ichtig]" marks; one passage marked by Adenauer is unclear in the text layer and is a Check.
- The Feb. 9 Adenauer–de Gaulle talk and the larger circle of the same day (doc. 41, not my unit): the two records should be read together by the reader of doc. 41.
- Duckwitz's Apr. 27, 1961 draft plan (cited for doc. 23): not in this run.
- The Bomboko list to the Léopoldville cabinet (Jan. 12): a lead for the Congo reader.
- Klein's Jan. 11 request and the Gesamtdeutscher Ausschuss (doc. 22): the Klein record is not in hand.
### De Gaulle, *Lettres, notes et carnets*, tome 10, the years 1964 and 1965 (patches `2026-12-22-lnc-10-1964-sonnet` and `-haiku`; merger's copy, Dec. 23, 2026)
- The messages de Gaulle answers (Chiang, Dec. 24, 1963; Khrushchev, Dec. 31, 1963, and Feb. 7, 1964; Macapagal, Jan. 22; Sihanouk, Apr. 22 and Aug. 8; Johnson, June 4 and Aug. 6; Souvanna Phouma, June 26; Erhard, July 16 and Dec. 16; Zhou Enlai, Oct. 17): told from the replies; the texts not read.
- The letters and messages of 1965 de Gaulle answers (Adenauer, Apr. 5; Erhard, Apr. 7; Bourguiba, Apr. 27; Eshkol, May 3; Kekkonen, May 12; Nyerere, Sept. 4; Balewa, Sept. 16; the Shah, delivered Sept. 27; Kaunda, Nov. 2): witnesses registered, unread.
- Louis Vallon's amendment on worker shareholding (the editor's note 51, to May 10, 1964): the year is not on these pages; the 1965 law.
- The Petit-Clamart attempt (note 10), Massu's adoption of two children (note 61) and Parlier becoming de Gaulle's physician on Lichtwitz's death (note 66): no source read dates them.
- The French courts' conviction of General Oufkir in his absence after the Ben Barka affair (the account of 1965): the court record.
- Names to settle: the man of the note of Jan. 9, 1965 (the Petit-Clamart plotter in Switzerland); de Lattre; Jacquier's and Laboulaye's given names; the ministers in the draft list of Dec. 23, 1965; "Grankiewicz" (chronology, Sept. 1965).
- The draft government list of Dec. 23, 1965: most names are unconfirmed in the book.
- The speech of Jan. 27, 1965 at Delhi and the draft Franco-American treaty of Feb. 23, 1965: when and whether sent or given.
- The Nov. 1964 telegram to Algiers: its day and the candidate's name are blank in the book.
### De Gaulle, *Discours et messages*, vol. 5, the year 1966 (patches `2026-12-22-discours-5-1966-sonnet` and `-haiku`; merger's copy, Dec. 23, 2026)
- The messages of Johnson (Dec. 31, 1965) and de Gaulle's reply (Feb. 9, 1966), which the editor says will not be made public (note 41): whether either was later published.
- The text of the Franco-Soviet Declaration of June 30, 1966 (note 76): not read.
- The day and place of the Polynesian nuclear test de Gaulle watched (the chronology gives it within Sept. 3-15), and the days of the visits to Port-Vila and Guadeloupe.
- The days of Couve de Murville's visit to Sofia (the Oct. 13 toast) and of the Bulgarian foreign minister's and deputy premier's visits to Paris.
- No thread for Nepal or Belgium: the entries stand in `south-asia` and `europe-and-the-alliance`.
- Jacques Tauraa and Gaston Flosse (French Polynesia): for the people register's next pass.
- The gazetteer's rows for French territories (Djibouti, Nouméa, Papeete, Pirae, Taravao, Port-Vila) carry `in: fr`; the territory parents in `sources/polities.yaml` are for the session.
### De Gaulle, *Discours et messages*, vol. 5, the year 1967 (patches `2026-12-22-discours-5-1967-sonnet` and `-haiku`; merger's copy, Dec. 23, 2026)
- The witnesses the editor's notes name (`inbox/witnesses/2026-12-22-discours-5-1967-sonnet.yaml`; Populorum progressio and the Ottawa communiqué of July 25 among them): none read.
- *Populorum Progressio* and the Council of Ministers' communiqué of June 2: texts to check against the entries (`cal.1967-03-26.italy`, `cal.1967-06-02.france`).
- The day of Lemnitzer's and Ailleret's examination of the troops' cooperation (`cal.1966-12-21.europe-and-the-alliance`; note 6).
- Pisani's vote on the censure motion: note 52 gives May 22, note 13 and the chronology May 18; the calendar keeps May 18.
- No thread for Ireland or Dahomey: the entries of Nov. 3 (Lynch) and Nov. 21 (Soglo) stand under `france`.
### De Gaulle, *Discours et messages*, vol. 5, the year 1968 (patches `2026-12-22-discours-5-1968-sonnet` and `-haiku`; merger's copy, Dec. 23, 2026)
- Ceaușescu's welcome, toast and addresses of May 14-18, which de Gaulle answers (`cal.1968-05-14.comecon` and after): their words are not in the source; look in *Scînteia* and Agerpres.
- Demirel's toast of Oct. 26 (`cal.1968-10-26.turkey`) and Lübke's of Feb. 3 (`cal.1968-02-03.west-germany`): not in the source.
- El Baccouche (`cal.1968-04-04.france`): the Libyan premier's name as usually spelled.
- Exchange control (`cal.1968-05.economy-franc`): the day it began, May 29 (note 66) or May 31 (chronology).
- March of May 29 (`cal.1968-05-29.france-2`): the route, Bastille to Saint-Lazare (note 46) or Nation to République (the May 30 headnote).
- The days of the four recognitions of Biafra (Ivory Coast, Gabon, Tanzania, Zambia), undated in note 68 (`cal.1968-09-09.france-8`).
- Note 96 gives Oct. 12-22, 1968 for Apollo 8's flight round the moon: the flight of those weeks is Apollo 7 (`cal.1968-10-11.space`, Oct. 11-22); nothing told from the note.
- The Viansson-Ponté article of Mar. 15 and the other witnesses the notes name (`inbox/witnesses/2026-12-22-discours-5-1968-*.yaml`): none read.
- Mémoires de guerre (notes 14, 15, 40, 41, 70, 71): no card.
- Name entries (Part III) proposed: Michel Droit, Pierre Viansson-Ponté.
- No thread for Madagascar, Zambia or Nigeria: their entries stand under `france`, `africa`.
## Documents diplomatiques français 1960, tome I, nos. 1-42 (ddf-1960-1a, merged Dec. 23, 2026)
- `cal.1960-01-21.africa-7`: the day of the Ladgham talk (the Tunisian note of Jan. 28 gives Jan. 21, Boegner Jan. 22); look in Tunisian records.
- `cal.1960-01.africa-algeria-morocco-2`: the day of Massu's and Challe's denials; *Le Monde*, Jan. 19-20, 1960.
- `cal.1960-01-13.africa-algeria-morocco-2`: the Libyan prime minister's name; not in the pages read.
## Documents diplomatiques français 1960, tome I, nos. 43-72 (ddf-1960-1b, merged Dec. 23, 2026)
- `cal.1960-02-13.ghana-2`, `cal.1960-02-23.ghana`: the hour of the freeze of French assets and the day it took effect; *Ghanaian Times*, Feb. 13-24, 1960.
- `cal.1960-02-01.west-germany`: note 121 n.2 dates Bonn telegram 414 "19 février", after the Feb. 2 telegram; the archive's telegram.
- `cal.1960-01-07.united-nations-2` and the other Hammarskjöld itinerary entries: DDF 124 n.1 and the UN cables differ on the days at Brazzaville, Usumbura and Nairobi.
- `cal.1960-01.testing`: the day and occasion of Macmillan's words at Accra on the tests.
- `cal.1960-02-12.austria`: the premier who received Kreisky, not named in the note (Debré assumed).
- `cal.1960-01-25.testing-2`: the days of the demonstrations in Tunisia, Libya and Ghana around the Tunis conference (DDF no. 53 gives a day, Jan. 31, for Morocco only).
- `cal.1960-02-11.ghana`: the Accra telegrams 157-160 and 166-167 of Feb. 13, not printed; the only source seen for the threats at the Arena.
- `cal.1960-02-02.berlin-and-vienna-3`: the West German memorandum of Feb. 2 itself, known here through the Quai's note of Feb. 11; German archives.
- `cal.1960-02-05.congo-3`: the Belgian interior minister is "Lefèvre" in the text (141, 144), "Lefèbvre (René)" in the volume's index.
- `director-pleskot`: Pleskot's given name; the volume's index gives none ("diplomate tchécoslovaque").
- DDF no. 55, printed 144: De Schryver means to stress in due course that a Belgo-Congolese financial aid agreement would be highly desirable; check that `cal.1960-02-05.congo-4` tells it.
- Guinea has no thread (C4): entries on Sékou Touré's government are filed under `africa`.

## Documents diplomatiques français 1960, tome I, nos. 75-106 (ddf-1960-1c, merged Dec. 23, 2026)

- `cal.1960-02.soviet-union-2`, `cal.1960-02.indonesia`: *L'Année politique 1960*, 13ff, 387, 408-409, 421-427 (the Algiers sequels, the summit preparation, the test talks, Khrushchev's tour); the day of the Ambon stone and press conference.
- `cal.1960-03-02.africa-algeria-morocco`: no. 98 n.2 prints the Belgrade telegram as "29 mars", after the telegram that retransmits it; the archive.
- `cal.1960-02-16.tunisia-2`, `cal.1960-02-25.tunisia-2`: the date of French note 401 (Feb. 5 in the Tunisian note, Feb. 3 in the reply, Feb. 4 at no. 51).
- `cal.1960-02-13.tunisia`, `cal.1960-02-23.tunisia`: the names of Tunisia's ambassadors at Paris and The Hague.
- Full names not given: Belle (ambassador at Djakarta), Ben Ammar (Tunisia, Bonn), Dr. Frank (Auswärtiges Amt), de la Chevalerie (chargé at Tunis).
- `cal.1960-03-10.west-germany`: which Sulzberger (*New York Times*).
- `cal.1960-03-08.berlin-and-vienna-3`: the tripartite document of Apr. 4, 1959 (no. 102 n.2), not held.
- *Le Monde*, Jan. 5, Feb. 16-19 and 26, Mar. 6-7 and 12, 1960: cited by the volume, not read.

## De Gaulle, Lettres, notes et carnets, tome 9, the year 1963 (lnc-09-1963, merged Dec. 23, 2026)
- `cal.1963-02-07.philippines`: the volume prints "Peilhez, vice-président des Philippines" (pp. 423); written as Emmanuel Pelaez on the merger's assignment; check a Philippine source.
- `cal.1963-03-01.france-2`: the ambassador to Brazil is printed "Baeyers" (p. 319); the calendar writes Baeyens.
- Surnames only, left without name tags or register rows (no full name in the pages read): Giraud, Gosset, Baynas, Chabrand, Gérard, Damour, Vidal, Montoussé, Paucot, Merceron, Toutée, Vaxelaire, Ponchardier, Millet, Kergaravat, Rossard, de Pampelonne, General Détroyat.
- Documents the editor's notes of 1963 point to, unread (no witness rows made): the Military Court of Justice's suppression (n.11); the reform of the Paris region, 1964 and 1968 (n.18); page 120 of Garçon's *L'Avocat et la morale* (n.24); the reproduction of the statement on Kennedy by radio, television and press (n.104); the NATO Standing Group (n.86).
## FRUS documents of May 5-9, 1961 (frus-1961-05-2, Sonnet and Haiku readers, merged Dec. 23, 2026)
- `cal.1961-05-04.laos`, `cal.1961-05-06.laos`: whether the May 4 State-Defense draft of FRUS XXIV, doc. 82, is the draft plan of the May 4 entry (`perhaps`); Kennedy Library, NSF, Countries, Laos.
- `cal.1961-05-19.vietnam-2`, `cal.1961-05-05.thailand-3`: FRUS XXIII, doc. 404 n.2, gives an NSC meeting of May 19 on Vietnam (the 484th) and a presidential approval of May 5; they do not agree well; check the NSC file.
- `cal.1961-05-04.vietnam-6`: Harriman's telegram 1473 (Declassified Documents, 1975, p. 318B), not read.
- `cal.1961-05-06.middle-east-2`: the draft letters and inserts are in the FRUS XVII supplement, not read; the letter to Nasser is XVII, doc. 47.
- `cal.1961-05-05.korea`, `cal.1961-05-04.middle-east`: FRUS X, doc. 205, gives NSC Actions 2420 and 2421 by heading only.
## *Cankao xiaoxi*, Feb. 6 and 7, 1960 (patches `2026-12-23-ckxx-1960-02-06-sonnet` and `-haiku`; merged Dec. 23, 2026)
### Sources not reached
- India's reply of Feb. 5: the Ministry's White Paper, to settle whether the note and Nehru's letter are one delivery (`cal.1960-02-05.south-asia`, `cal.1960-02-05.china-leadership`).
- The Congolese parties' communiqué: *Le Drapeau Rouge*, Jan. 29, for the day it was issued (`cal.1960-01-29.congo`).
- The originals behind the reprints: Constantine Brown, *Evening Star*, Jan. 26; Francis Stevens, *U.S. News & World Report*, Feb. 1; *Christian Science Monitor*, Jan. 13; George Anderson, *Combat*, Feb. 1.
- The agency originals (Reuters, AFP, UPI, AP, Kyodo, VOA, Antara, the Indian and Pakistani papers) are not held.
### Names and titles to find
- 塞尔 (taken as Robert H. Thayer), 哈苏纳 (Hassouna), 豪尔 (the Brazilian deputy), 皮纳 (the new Dominican minister), 谢尔诺夫 (Chernov); 希勒, 披治, 艾斯汀 (the health forecasters); the papers named only in Chinese (团结报, 印度民族日报, 今天报, 领袖报, 国民报, 红旗报, 新生晚报, 大晚报, 工商晚报, 星岛晚报).
- `cal.1960-02-02.canada`: the page names the 加拿大劳工进步党 (Labor-Progressive Party) as one of the two guiding bodies; the line has the Canadian Labour Congress.
### Akten zur Auswärtigen Politik der Bundesrepublik Deutschland 1961, documents 26, 55-78 (patches `2026-12-23-aapd-1961-2-sonnet` and `-haiku`; merger's copy, Dec. 23, 2026)
#### Sources not reached
- PA/AA files (B 130, VS-Bd. and B 2 among them) cited by the notes of documents 55-78; each is behind "To check:" on its entry and a row in the witness file.
- Stiftung Bundeskanzler-Adenauer-Haus, Bestand III/25 and III/59: the records of Adenauer's talks with Harriman, Iksel and Steel.
- Kennedy's letter to Adenauer of Feb. 23, 1961, B 32 (Referat 305), Bd. 135; [[cal.1961-02-23.europe-and-the-alliance-3]] rests on the volume's account.
- Sihanouk's interview in *Die Zeit*, Feb. 1961: [[cal.1961-02-20.cambodia]] rests on Bidder's telegram as the volume cites it.
- Dillon's memorandum of Jan. 13 and Rusk's letter of Feb. 1 (FRUS 1961-63, IX, docs. 40-41): [[cal.1961-01-13.europe-and-the-alliance-federal-republic]].
- Dirk U. Stikker, *Bausteine für eine neue Welt* (1966), p. 388 (Menaggio, Sept. 9, 1960): not in the series.
#### Units not yet compared
- The reopening of the test-ban talks: the volume gives Mar. 21 (p. 326 n.22) and Harriman Mar. 18 (p. 326); [[cal.1961-03-06.testing]].
#### Persons
- "Professor Rostow" in Norstad's account of the Acheson group (p. 270): which Rostow; [[cal.1961-02-26.europe-and-the-alliance-5]].
- No row and no tag for Illies (C. Illies & Co., Hamburg): the volume gives no first name.
### De Gaulle, *Lettres, notes et carnets*, tome 10, January to June 1966 (patches `2026-12-23-lnc-10-1966-sonnet` and `-haiku`; merger's copy, Dec. 23, 2026)
#### To check
- Whether de Gaulle's account of Johnson's message of Dec. 29, 1965 (the editor's n.10) is of the message FRUS 1964-68, III, doc. 278 n.3 says went to Paris as telegram 2899: [[cal.1965-12-31.vietnam]] was added to on that footing.
- The letters of Jan. 5 and Feb. 5, 1966 to Johnson and the reply the *Discours et messages* volume dates Feb. 9 ([[cal.1966-02-09.france]]): perhaps one unit.
- The editor's note to the letter of Apr. 27, 1965 (Mar. 10, 1966, for leaving the integrated organization), cited on [[cal.1966-03-07.europe-and-the-alliance]]: in the 1965 part, not reread.
- Struye, "président du Sénat belge", is tagged as Paul Struye; the chronology gives no first name ([[cal.1966-03-25.europe-and-the-alliance]]).
- Captain Henri Cailliau: identity against a family source.
#### Witnesses
- The editor's notes name copies of handwritten letters (nn.34, 37-39), a typed text with manuscript changes (n.51) and a procès-verbal with changes (n.53). The Haiku reader's report names a witness file of five rows; it did not reach this tree.
#### Threads
- Wanted: Belgium ([[cal.1966-03-25.europe-and-the-alliance]]) and Luxembourg ([[cal.1966-01-08.europe-and-the-alliance]]).
## Documents diplomatiques français 1960, tome I, nos. 109-139 (ddf-1960-1d, merged Dec. 23, 2026)
- `cal.1960-03-19.africa-7`: Potekhin's recent interview on Africa; the two *Kommunist* numbers Dejean quotes (no. 3, Feb. 1960, and no. 4, Mar. 1960; `cal.1960-02.soviet-union-4`, `cal.1960-03.soviet-union-2`).
- `cal.1960-03-19.africa-8`: the General Staff studies on Soviet penetration of Ethiopia (Apr. 4) and Guinea (Apr. 12, 1960), not printed (no. 121 nn.).
- `cal.1960-03-15.britain`: Tiné's account of Rambouillet on Zulueta's indications, the second record of Mar. 12-13 (no. 128 n.2, not in the file).
- `cal.1960-03-24.berlin-and-vienna-5`, `cal.1960-03-24.europe-and-the-alliance-3`: the day of Chauvel's talk with Lloyd (nos. 128, 131: "the other day"); Lloyd's or Chauvel's papers.
- `cal.1960-02-11.europe-and-the-alliance-2`: Norstad's letter of Feb. 11 itself, known here from no. 131 n.1.
- `cal.1960-03-09.europe-and-the-alliance`: London telegrams 849-852 of Mar. 10, not printed.
- `cal.1960-03-25.berlin-and-vienna-6`: Alphand's dispatch 472/P.A.N. of Apr. 4 (no. 149, another run's) on the same subcommittee; "Logan", the British delegate (no. 132 n.3), not named in any line.
- `cal.1960-03-23.africa-algeria-morocco-7`: the Information Minister's communiqué on the Algeria tour, circular 2560/IP of Mar. 8 (no. 125), not printed; compare `cal.1960-03-07.africa-algeria-morocco`.
- `cal.1960-03-29.soviet-union`: the text of Khrushchev's Reims speech; *L'Année politique 1960*, 425-26.
- `cal.1960-04-07.ghana`: the Accra conference's proceedings and resolutions.
- `cal.1960-03-30.morocco`, `cal.1960-03-30.morocco-2`: the Rabat telegrams 1677 and 1680-1681 of Mar. 30, not published.
- `cal.1960-03-31.morocco`: Aouad's full name.
- Guinea and Togo have no thread: their entries are filed under `africa`.
## De Gaulle, Lettres, notes et carnets, tome 11, the year 1967 (patches `2026-12-23-lnc-11-1967-sonnet` and `-haiku`; merger's copy, Dec. 23, 2026)
#### Sources not reached
- The witnesses of nn. 25, 60, 64, 73 and 130 (Peyrefitte, Feb. 24; Wilson, May 24; Bourguiba, June 9; Ayub Khan's message; Ben-Gurion, Dec. 6): none read, none held; Ayub's: a Pakistani record to find (`cal.1967-07-15.middle-east-six-day-war-aftermath-2`).
- The other letters and messages de Gaulle answers (Wilson, Kosygin, Gowon, Boumediene, Suharto, Tito among their authors), not printed in the volume.
- Harriman's letter brought by Sainteny (`cal.1967-01-20.vietnam-diplomacy`): the Harriman or Sainteny papers.
- Roger Barberot's study of Algeria of Mar. 23 (`cal.1967-03-23.africa-algeria-morocco`), not in the volume.
- The volume's other years.
#### To check
- `cal.1967-03-27.france`: Jacques Chastenet's *En avant vers l'Orient*: the title and date of the book.
#### Persons
- Jusuf, the Indonesian minister of `cal.1967-10-12.indonesia` (row `minister-jusuf`): full name not given.
#### Threads
- Wanted: Andorra (`cal.1967-10-22.france`, `cal.1967-10-23.france`), Belgium (`cal.1967-11-08.france`), India (`cal.1967-05-11.south-asia`).
## FRUS documents of May 5-9, 1961 (frus-1961-05-2, Sonnet and Haiku readers, merged Dec. 23, 2026)
- `cal.1961-05-04.laos`, `cal.1961-05-06.laos-4`: whether the May 4 State-Defense draft of FRUS XXIV, doc. 82, is the draft plan of the May 4 entry (`perhaps`); Kennedy Library, NSF, Countries, Laos.
- `cal.1961-05-19.vietnam-2`, `cal.1961-05-05.thailand-3`: FRUS XXIII, doc. 404 n.2, gives an NSC meeting of May 19 on Vietnam (the 484th) and a presidential approval of May 5; they do not agree well; check the NSC file.
- `cal.1961-05-04.vietnam-6`: Harriman's telegram 1473 (Declassified Documents, 1975, p. 318B), not read.
- `cal.1961-05-06.middle-east-2`: the draft letters and inserts are in the FRUS XVII supplement, not read; the letter to Nasser is XVII, doc. 47.
- `cal.1961-05-05.korea`, `cal.1961-05-04.middle-east`: FRUS X, doc. 205, gives NSC Actions 2420 and 2421 by heading only.
## *Cankao xiaoxi*, Feb. 6 and 7, 1960 (patches `2026-12-23-ckxx-1960-02-06-sonnet` and `-haiku`; merged Dec. 23, 2026)
### Sources not reached
- India's reply of Feb. 5: the Ministry's White Paper, to settle whether the note and Nehru's letter are one delivery (`cal.1960-02-05.south-asia`, `cal.1960-02-05.china-leadership`).
- The Congolese parties' communiqué: *Le Drapeau Rouge*, Jan. 29, for the day it was issued (`cal.1960-01-29.congo`).
- The originals behind the reprints: Constantine Brown, *Evening Star*, Jan. 26; Francis Stevens, *U.S. News & World Report*, Feb. 1; *Christian Science Monitor*, Jan. 13; George Anderson, *Combat*, Feb. 1.
- The agency originals (Reuters, AFP, UPI, AP, Kyodo, VOA, Antara, the Indian and Pakistani papers) are not held.
### Names and titles to find
- 塞尔 (taken as Robert H. Thayer), 哈苏纳 (Hassouna), 豪尔 (the Brazilian deputy), 皮纳 (the new Dominican minister), 谢尔诺夫 (Chernov); 希勒, 披治, 艾斯汀 (the health forecasters); the papers named only in Chinese (团结报, 印度民族日报, 今天报, 领袖报, 国民报, 红旗报, 新生晚报, 大晚报, 工商晚报, 星岛晚报).
- `cal.1960-02-02.canada`: the page names the 加拿大劳工进步党 (Labor-Progressive Party) as one of the two guiding bodies; the line has the Canadian Labour Congress.
### Witcover, *Resurrection of Richard Nixon*, pp. 13-82 (patches `2026-12-22-b18-witcover-res-1-sonnet` and `-haiku`; merger's copy, Dec. 23, 2026)
- The psychoanalysis suggestion about Nixon and its denial, late 1962 to 1968 (34): no day or year.
- The Jan. 1964 Minnesota Poll and Harris Survey (70; `cal.1964-01.opinion-2`, `-3`): the polls' own releases.
- Named by Witcover, not read: U.S. News & World Report's interview (56), the Saturday Evening Post article (75), the Dallas Morning News of Nov. 22, 1963 (59-60); Wise and Ross, *The Invisible Government* (48 n.; `cal.1960.cuba-bay-of-pigs-25`).
### Ambrose, *Nixon*, vol. I, pp. 535-674 (patches `2026-12-22-b18-ambrose-1-sonnet` and `-haiku`; merger's copy, Dec. 23, 2026)
- Eisenhower's suggestion of Gruenther (546 n.48): the diary date, 7/29/59 or 1960; `cal.1960-07.elections-1960-21`.
- Phelan on the Hughes loan, *The Reporter*, 1960 (598-99): the article and its date.
- Greenfield's phrase, *The Reporter*, 1960 (569), and Kennedy's landslide joke (587): no day.
- The newspapers and papers Ambrose's notes cite for 1960-62: not read.
## CQ Weekly Report, Nov. 8, 1963 (cq-1963-11-b, Sonnet reader, merged Dec. 23, 2026)
- The Oct. 31 news conference entries: add the Public Papers cites (1963 volume).
- `cal.1963-10-31.defense`, the Senate's Oct. 22 passage of H.R. 6500: CQ's $43,608,000 difference; check the figure.
- District of Columbia matters have no thread (entries under states-and-cities), nor federal administrative procedure (under transition-and-staff): threads to propose.
- p. 1918, Connally's "against the lynching of any man ... also against a lynching of the Constitution": no day or year on the page (entered on `cal.1963-10-28.congress-3`): date it from a record.
- p. 1925, the table of public laws: the Haiku reader did not read it on the image; check each October signing day against the image.
- p. 1919, the 1960 Philadelphia figures (Kennedy's 331,544; the three Negro wards' 39,542, 81.4 percent): not checked against the 1960 entries.
- `cal.1963-10-31.elections-1964` is about 250 words over several topics: divide or cut (C8, C9).
### FRUS 1961, the uncited documents of Apr. 19-21 (notes/frus-reading/1961-04-5.tsv; patches `2026-12-22-frus-1961-04-5-sonnet` and `-haiku`; merger's copy, Dec. 23, 2026)
- Sukarno's Washington talks, Apr. 24-25 (`cal.1961-04-20.indonesia` tells the visit as planned): FRUS 1961-63, XXIII, after doc. 169.
- The tabs to Bowles's memorandum on the visit (XXIII, doc. 168 n.1): not printed.
- Komer's memorandum to Rostow on Communist China (XXIII, doc. 169): "Not found" by the editors (n.4); Kennedy Library, NSF. `cal.1961-04-21.indonesia-2`.
- Ball's study of aid to India and Pakistan (XIX, doc. 14): not printed. `cal.1961-04-19.foreign-aid`.
- Who "FAMau" is, in the approval of the India aid recommendations: `cal.1961-04-22.foreign-aid`.
- Embtel 1533 from Karachi and the American officials' remarks Ayub cites, undated (XIX, doc. 15): `cal.1961-04-19.south-asia-2`.
- Whether Henry Raymont's reported execution was denied, and whether the Human Rights Commission met on Apr. 21 (X, doc. 160): `cal.1961-04-20.cuba-bay-of-pigs-16` and `-17`.
- Who "Dean" of the U.S. Mission is in USUN telegram 2944 (XXV, doc. 168 n.2): `cal.1961-04-20.united-nations`.
### FRUS 1961, the uncited documents of Apr. 22-26 (notes/frus-reading/1961-04-6.tsv; patches `2026-12-22-frus-1961-04-6-sonnet` and `-haiku`; merger's copy, Dec. 23, 2026)
- Kennedy Library, National Security Files, USIA, box 290: who Edgar D. Brooke's deputy director of policy and plans was (XXV, doc. 121).
- Circular telegram 1662, Central Files 737.00/4-2361 (X, doc. 171).
- COMSECONDFLT telegram 232129Z, Apr. 23; Lisbon telegram 795, Apr. 25; the Nitze memorandum of Apr. 26 (RG 330, Cuba 381); King's report of May 3; Rome telegram 4320; the June 8 memorandum of the Schlesinger, Knight and Blue talk; Komer's memorandum of June 9: cited, none read.
- The Kohler one-page memorandum of Apr. 21 (XIV, doc. 21 n.3); the Congo notes of Apr. 22 (XX, doc. 60 n.2).
- XXI, doc. 254: the matter of Ball's memorandum to Dulles, not declassified (870B.2569/4-2661).
- XIII, doc. 102: General de Gaulle's statement on national defense, which the source does not identify; the French record.
#### Units no source read dates
- When Menzies told Sukarno he wanted West Irian settled peacefully (XXIII, doc. 172).
- The day of King's meetings in Italy (`cal.1961-04.italy-2`).
- The day of Echandi's two conversations reported in despatch 625 (`cal.1961-04-25.latin-america-costa-rica`).
- The day of Kasavubu's request to stop arms to Tshombe (`cal.1961-04-25.congo-2`).
- The dated acts of the CIA chronology (X-XII supplement, doc. 259) and of the air narrative (X, doc. 180) against the calendar's entries of their days: not checked act by act.
- The printing year of the FRUS 1961-63, X-XII microfiche supplement: the tree gives 1998 and 2021, and neither `tools/bib/vis.py` nor `sources/provenance.yaml` settles it.
### FRUS 1961, the uncited documents of Apr. 27-30 (notes/frus-reading/1961-04-7.tsv; patches `2026-12-22-frus-1961-04-7-sonnet` and `-haiku`; merger's copy, Dec. 23, 2026)
- The records of the Monrovia conference (May 8-12) and the Coquilhatville round table: FRUS XX, XXI for May (`cal.1961-05-08.africa`, `cal.1961-04-28.congo`).
- *Documents on Disarmament, 1961*, 142-143: the words of the President's May 5 statement (`cal.1961-05-05.testing`).
- *Public Papers, 1961*, 345-346: the May 2 textile statement (`cal.1961-05-02.trade`).
- The approved SNIE 85-61: not found, told from the draft (`cal.1961-04-28.cuba-3`).
- The Bronez memorandum: not declassified (`cal.1961-04-27.japan`).
- The five papers for the Apr. 27 NSC, Lot 66 D 95 and RG 330: not held (`cal.1961-04-27.cuba`).
- The final of Kennedy's reply to Macmillan drafted May 16: not found (`cal.1961-05-16.testing`).
- Who the Plimpton, Strong, Ludlow and Palmer of the Apr. 27 refugee meeting were (Strong tagged as Robert C. Strong, Director of Near Eastern Affairs, FRUS names index, not the document's own identification; Palmer not tagged) (`cal.1961-04-27.middle-east`).
## FRUS 1961, the uncited documents of May 1-4 (`notes/frus-reading/1961-05-1.tsv`; patches `2026-12-22-frus-1961-05-1-sonnet` and `-haiku`; merger's copy, Dec. 23, 2026)
- Telegrams 1659 and 1673 (Saigon, May 2), 1368 (Phnom Penh, May 4) and 1979 (Bangkok, May 5), and the Harriman-Nehru memorandum of May 5: not printed (`cal.1961-05-02.laos-5`, `cal.1961-05-04.laos-2`, `cal.1961-05-05.laos-2`).
- The Chiefs' and service secretaries' memoranda attached to FRUS 1961-63, XXIV, doc. 75, and Lemnitzer's telegram 021215Z: not printed (`cal.1961-05-02.laos-7`, `-8`).
- The minutes of the 482d NSC meeting (`cal.1961-05-02.laos-9`); USUN telegram 3069, May 9 (`cal.1961-05-09.middle-east`).
- Harman's memorandum of Feb. 27, Tab A to FRUS 1961-63, XVII, doc. 39: not printed (`cal.1961-02-27.israel`).
- The Ball-Bowles telephone conversation of May 2, FRUS 1961-63, X, doc. 191 n.3 (`cal.1961-05-02.cuba-8`).
- *Pravda* of Apr. 28, 30 and May 1 and the Warsaw communique of Apr. 28: not read (`cal.1961-04-28.soviet-union`, `cal.1961-05-01.soviet-union`, `cal.1961-04-28.poland`).
- The President's textile statement in the *Public Papers, 1961*: its day (`cal.1961-05-02.trade`).
- Rusk's and Kennedy's appointment books, May 5 (`cal.1961-05.china`).
- FRUS 1961-63, X, doc. 182 (the Apr. 27 "Plan for Cuba") and I, doc. 42 (the task-force drafts): not of this list.
### To check
- Kroll's visit to Khrushchev, Apr. 23 or 24: the German or Soviet record (`cal.1961-04-23.berlin-and-vienna`).
- The *Times* correspondent who knew of the Gribble and Kirsch marriages (`cal.1961-05-02.soviet-union-culture`).
- The full name of Jeanneny (`cal.1961-05-03.cuba-bay-of-pigs-4`).
## *Cankao xiaoxi*, Jan. 26, 1960 (patches `2026-12-22-ckxx-1960-01-26-sonnet` and `-haiku`; merger's copy, Dec. 23, 2026)
- The originals of the translated items: *Newsweek*, Jan. 4, "Hound Dog" (`cal.1960-01-04.defense-2`; SAC's commander); *New York Times*, Jan. 11 (Truman), Jan. 21 editorial, the Hong Kong dispatches and Durdin; *L'Humanité*, Jan. 5-9 (Vidal) and Jan. 22-23; *The Times*, Husain's letter of Jan. 19 and Han Suyin's of December.
- The Indian press on Ne Win's visit (*Hindustan Times*, *Statesman*, *Indian Express*; `cal.1960-01-23.south-asia`) and the Rangoon *Guardian* (`cal.1960-01-23.burma`).
- Subandrio's reply to Chen Yi, its text promised for Jan. 27: the paper's Feb. 1 issue (`cal.1960-01-23.indonesia`).
- The U.S. or Peking record of the Quemoy shelling of Jan. 21 (`cal.1960-01-21.china-foreign-2`); the State Department record of the Jan. 19 principals' meeting on Peking and disarmament (`cal.1960-01-23.testing-5`).
### Units no source read dates
- Amritananda's visit to China, before Jan. 18 (`cal.1960-01-18.china-foreign-4`).
### To check
- Iseki Yūjirō's section chief (远藤藤又男) against a Japanese source (`cal.1960-01-19.japan-6`).
## *Cankao xiaoxi*, Jan. 27 and Feb. 1, 1960 (patches `2026-12-23-ckxx-1960-01-27-sonnet` and `-haiku`; merger's copy, Dec. 23, 2026)
- Eisenhower's address to the "Dinner With Ike" rallies, Jan. 27: the [American Presidency Project text](https://www.presidency.ucsb.edu/documents/address-los-angeles-the-nationwide-republican-dinner-with-ike-rallies), not read (`cal.1960-01-27.republican-party`).
- The Commons debates at Ottawa (Green, Jan. 22) and London (Rodgers to Atkins, Jan. 27); the *Congressional Record*, Jan. 29 (Mansfield, Javits).
- Subandrio's letter of Jan. 23 in the Indonesian release (`cal.1960-01-23.indonesia`); the Soviet text of Gromyko's memorandum to Japan (`cal.1960-01-27.japan-and-korea-treaty`); the originals of the translated items.
### To check
- The Japanese readings of 细川隆元 (Asahi Broadcasting, `cal.1960-01-22.testing-4`) and 秦正流 (*Asahi*, Moscow, `cal.1960-01-05.soviet-union-space`), against an authority.
- The Latin forms of 门胁, Japan's ambassador at Moscow (`cal.1960-01-27.japan-and-korea-treaty`), 加亚·阿马加 (`cal.1960-01-23.indonesia-2`) and 比斯基罗里 (`cal.1960-01-05.soviet-union-4`); the Indian paper 甘露市场报 (`cal.1960-01-27.south-asia-3`).
## *Cankao xiaoxi*, Feb. 2 and 3, 1960 (patches `2026-12-23-ckxx-1960-02-02-sonnet`, `-haiku`, `-merge`, `-merge-threads`; merged Dec. 23, 2026)
- The *Renmin ribao* editorials of Jan. 31 and Feb. 1, 1960 on the Burma agreements, to read against [[cal.1960-01-31.china-foreign]] and [[cal.1960-02-01.china-foreign]].
- *Esquire*, January 1960, the forecasts for the sixties ([[cal.1960-01.space-2]], [[cal.1960-01.transportation]], [[cal.1960-01.health]]).
### Persons
- Names not identified: 埃瓦德 (NASA Lewis; the second reader gives Ewald), 安赫利尼 (Buenos Aires police), 克伦普 and 奥巴克 (doctors), 德腊雅特 (Jakarta), 门胁 (Ambassador Kadowaki, given name).
## H. Rept. 88-914 on the civil rights bill (hrep914, a Sonnet and two Haiku readers, merged Dec. 23, 2026)
- Days and holdings of the cases the report names by year only: Slack, Combined Century Theaters, Dinkens, Kennedy v. Lynd, Kennedy v. Bruce, In re Coleman, U.S. v. U.S. Klans, and the days of Johnson v. Virginia, Wright v. Georgia and NLRB v. Reliance Fuel (the reporters; `cal.1960.court`, `cal.1961.court`, `cal.1962.court`, `cal.1963.court`, `cal.1961.freedom-rides`).
- Days of the laws given by number: P.L. 86-571, 86-610, 87-276, 87-582, 88-74 (Statutes at Large; `cal.1960.health`, `cal.1960.health-2`, `cal.1961.school-aid`, `cal.1962.health`, `cal.1963.farm`).
- 109 Cong. Rec. 9586-9603 (June 4, 1963, the floor proceedings Meader cites); `cal.1963-06-04.civil-rights-bill-2`.
- H.R. Rep. No. 995, 87th Cong., and Kennedy's letter to Celler it quotes (`cal.1961-08-18.civil-rights-the-executive`); Robert Kennedy's statement of Oct. 15, 1963 (`cal.1963-10-15.civil-rights-bill`).
- Days of testimony the report quotes without one: an NAACP official and Pastore (Senate Commerce), the Teamsters official, Celebrezze and Spottswood Robinson (`cal.1963-12-02.civil-rights-bill-10`, `-11`; the hearing volumes).
- The witnesses of the Subcommittee No. 5 hearing days entered from the report's list of days alone (pt. 1 of the hearings).
- Poff and Cramer's "April 17" for the words of the Apr. 24 news conference (`cal.1963-04-24.civil-rights-the-executive-2`).
## House Rules hearings on H.R. 7152, pt. 2 (rules-2, the three Sonnet readers, merged Dec. 23, 2026)
### National
- Judiciary Committee hearings on the bill, 1963, pts. III (pp. 2438-39) and IV (pp. 2693, 2703, 2728-31), as Forrester quotes them.
- The Justice Department's explanation of the bill, dated Dec. 1963: the text not held (`cal.1964-01-21.civil-rights-bill-19`; whether it is Tuck's leaflet).
- Celebrezze's testimony to Subcommittee No. 5 (Meader cites pp. 1506-1572 of pt. 2); not dated by the pages read.
- Arthur Krock's column quoted by Fountain (pt. 2, 603), its day not given (*New York Times*).
- Hearings of the Manpower Utilization Subcommittee on the Defense equal employment office (pt. 2, 579).
- The State that signed the fair housing agreement and the SCOPE issue of Jan. 20, 1964 (418); the House passage of the counsel bill for indigent defendants, its day (422); the Greenville repeal, its day (442); H.R. 980, H.R. 4544, the H.R. 405 report.
- Congressional Record, July 29, 1963, for who inserted the citations of NAACP leaders (488).
- The Philadelphia court order on the Mummers Parade, and *U.S. News* on Dilworth (488, 496); Gastonia's all-America city award (450).
## House Rules hearings on H.R. 7152, pt. 2 (rules-2, the four Haiku readers, merged Dec. 23, 2026)
### National
- The days, not given by the pages read, of: the Colorado sit-in at the Governor's office (323); Powell's White House visit on fair employment (332-33); Monroe County's Hill-Burton refusal and the Michigan dependent-children matter (355); Poff's "voluntary desegregation in my district" (377); Judge Michie's remand of the Danville cases (395-96); Truman's remark on enforcing civil rights laws (428-29).
- The Attorney General's answer on the Mrs. Murphy exemption (375), from the Judiciary hearings; not read.
- Colmer's Bedford, Ind., and Area Redevelopment anecdotes, "a few years ago" (469-70, 503).
- The Calvary Baptist pastor of Roswell, N.M., not named (584).
## FRUS of Oct. 11-12, 1961 (frus-1961-10-4, both readers, merged Dec. 23, 2026)
- The Leopoldville station's telegrams of July 29 (1748; FRUS 1964-68, XXIII, doc. 91) and Oct. 3 (2180; see doc. 98 n.2), and Headquarters' cable of Sept. 11 (11649, not found); `cal.1961-10-12.congo-3`.
- The letter on atmospheric tests Kennedy approved, and the day of the approval (VII-IX supp., doc. 61 encloses it unprinted); `cal.1961-10-12.testing-3`.
- NSC Action No. 2439 (XVI, doc. 46); `cal.1961-10-13.yugoslavia-2`.
- NSAM 104 (I, doc. 162): the Oct. 13 entries to be read against it; `cal.1961-10-13.vietnam-14`.
- Kennan's Despatch 41 and telegram 493 (XVI, doc. 97) and telegram 435, known here through XVI, docs. 45 and 102; `cal.1961-10-12.yugoslavia`.
- The Bogota Embassy's telegram 229 on the Vichada incident, and its day; `cal.1961-09.latin-america-colombia`.
### Names
- "Dato" Fenner, police commissioner in Malaya (I, doc. 159): the full name; `cal.1961-10-12.vietnam-11`.
## FRUS of Oct. 13-15, 1961 (frus-1961-10-5, both readers, merged Dec. 23, 2026)
- Adenauer to Kennedy, Oct. 4 (Kennedy Library; XIV, doc. 176 n.3); `cal.1961-10-04.berlin-and-vienna-3`.
- Seaborg's letter of Oct. 30 and the NSC memorandum of Nov. 2 (VII, 210-14 and 217-22); `cal.1961-10-30.testing-2`, `cal.1961-11-02.testing`.
- NSAM 94 (XIV, doc. 148); `cal.1961-09-14.berlin-and-vienna-15`.
- The Leopoldville dispatch of Oct. 12 is XXIII (1964-68), doc. 97; CIA telegrams 2180 and 2273 (Job 78-00435R) unread.
- The Oct. 13 White House meeting on Taylor's directive: whether the 491st NSC sitting (I, doc. 163 n.2; JFK Log Book); `cal.1961-10-13.vietnam-2`.
- Bundy's Smilax 3 messages (XXII, doc. 71 n.0 and doc. 72 n.1); `cal.1961-10-11.taiwan`.
- Estimates 5-20 for the Taylor mission, not printed (I, doc. 168 n.1); `cal.1961-10-15.vietnam-2`.
- Subandrio's statement planned in Djakarta on the Dutch resolution: whether and when made; `cal.1961-10-13.west-new-guinea`.
- Extracts of Kennedy's letter in Grewe, *Rückblenden*, 506-07; `cal.1961-10-13.berlin-and-vienna-2`.
## FRUS Jan. 22-24, 1964 (frus-1964-01-5, both readers, merged Dec. 23, 2026)
- NSAM 220 (XXXII, doc. 226 n.3; FRUS 1961-63, XI, doc. 277): no calendar entry found; `cal.1964-01-24.cuba-2`.
- The National Estimates memorandum to McCone of Jan. 2 (Harriman Papers); `cal.1964-01-22.vietnam-34a-5`.
- The Department of State's Feb. 4 covering memorandum and the full Morocco final report (XXIV, doc. 100), and NSAM 232's text (FRUS 1961-63, XXI, 231-32); `cal.1964-01-24.africa-algeria-morocco-2`, `cal.1963-04-05.morocco-nsam-232`.
- JCS telegram 4506 and McNamara's Jan. 31 summary (Johnson Library, Panama Riots, Vol. II, Part F); `cal.1964-01-31.latin-america-panama`.
- *American Foreign Policy: Current Documents, 1964*, 432-34 (the Pearson-Johnson communiqué), 526-27 (the T-39 notes); `cal.1964-01-22.canada-3`, `cal.1964-01-29.soviet-union`.
- State to Lisbon, telegram 444 (FRUS 1964-68, XXIV, doc. 414) and telegrams 455 and 605, airgram A-328; `cal.1964-01-24.africa`, `cal.1964-01-30.portugal`.
- Rusk's information on cross-frontier terrorism in Africa (XII, doc. 147 n.7): not identified; `cal.1964-01-24.portugal-3`.
- Rusk's meeting with Pak (XXIX, pt. 1, doc. 3); `cal.1964-01-29.korea`.
- Embassy Moscow telegram 2221 and Bonn's 457 (XV, docs. 5 and 6); `cal.1964-01-24.soviet-union`.
- Rusk's letter to Butler proposing preliminary talks with Peck (XXVII, doc. 105); `cal.1964-01-24.cambodia-2`.
- The 303 Committee's records of its June 4 meeting (XII, doc. 92 n.2); `cal.1964-06-04.italy`.
### Dates to settle
- The day of U Thant's statement on Portuguese Africa; `cal.1964-01-24.portugal-4`.
- The day of Venezuela's complaint against Cuba to the OAS (XXXII, doc. 226); `cal.1964-01-24.cuba-6`.
## FRUS of Oct. 16-18, 1961 (frus-1961-10-6, both readers, merged Dec. 23, 2026)
### National
- General Craig of the Taylor mission (I, doc. 173): the given name; the calendar has William A. Craig (`cal.1961-08-14.laos`), the Defense roster William H. Craig; `cal.1961-10-18.vietnam-3`.
- Which Mr. Smith of the mission (I, doc. 173); `cal.1961-10-18.vietnam-3`.
- Kennedy's dinner of Oct. 17: FRUS (XVI, doc. 189 n.4) has a State dinner at the Finnish Embassy, Schlesinger's journal a dinner alone at the White House; `cal.1961-10-17.finland`, `cal.1961-10-17.program`.
- The foreign aid criteria paper issued Oct. 26 (IX, doc. 124); `cal.1961-10-17.foreign-aid-2`.
### Foreign
- Cline's Smilax 6, the verbatim presentation, in the FRUS microfiche supplement; `cal.1961-10-16.taiwan`.
- The joint communique, Department of State Bulletin, Nov. 6, 1961, 761; `cal.1961-10-16.finland`.
- Rusk's news conference of Oct. 18, where the Algerian question was expected (the *Bulletin*); `cal.1961-10-18.africa-algeria-morocco`.
## FRUS Jan. 25-29, 1964 (frus-1964-01-6, both readers, merged Dec. 23, 2026)
### Records not read
- Oral histories on the Tuesday lunches, not dated even to the year (William P. Bundy, Helms, Read, Rusk, Bromley Smith, Rostow; Johnson Library); `cal.1964-02.transition-and-staff-nsc`.
- Humphrey, "Tuesday Lunch at the Johnson White House", *Diplomatic History* 9 (1984), 81-101; same entry.
- *Declassified Documents*, 1975, 58C, prints part of the Saigon telegram of Jan. 28; `cal.1964-01-28.vietnam-saigon`.
- Deptel 658 to Tel Aviv, repeated as USUN 1870, the points for the reply to Eshkol, undated (XVIII, doc. 11 n.4); `cal.1964-01-25.israel`.
### Dates to settle
- The day of Erhard's Bonn press conference on an early summit on political union; `cal.1964-01-25.european-community-2`.
- Whether Rusk's meeting with Ormsby Gore (XXXIII, doc. 442 n.2) is the noon talk with Ball (XVI, doc. 2 n.3); `cal.1964-01-25.cyprus-7`.
- Whether Bruce's 5:45 call is the one `cal.1964-01-28.cyprus` has by Ball's account; `cal.1964-01-28.cyprus-5`.
- When the exercise DELAWAR, named in XXII, doc. 4, was held; `cal.1964-01-28.middle-east-iran-arms-2`.
## FRUS reading list 1966-01-3 (frus-1966-01-3, merged Dec. 23, 2026)
- The days of the Haradh Conference and of Faisal's visit to Iran (FRUS 1964–68, XXI, doc. 386): the volume's Yemen chapter; Mecca radio and the Cairo press, Nov.–Dec. 1965; cal.1965-08-24.middle-east-yemen, cal.1966-01-20.middle-east-yemen.
- The date of the report of the White House Conference on International Cooperation, with its "challenge inspections" (XI, doc. 112).
- The days of Shelepin's visit to Hanoi and the text of the communiqué (IV, docs. 29, 30): Nhân Dân and the Soviet press, Jan. 1966; cal.1966-01.vietnam-diplomacy-3.
- Taylor's Rusk–Gromyko record of Oct. 1, 1965 (XI, doc. 97), and the drafts of NSAM 341 (National Defense University, Taylor Papers, Box 63, Folder E): not read.
- Which Vu was the DRV consul general at Rangoon (IV, doc. 33); whether "Pak" of XXIX, pt. 1, doc. 73 is Park Chung Hee (the register's tag, not confirmed by the copy).
## FRUS reading list 1966-01-4 (frus-1966-01-4, merged Dec. 23, 2026)
- Bruce Diaries, Jan. 27, 1966 (Lot 64 D 327); the memorandum of the lunch talk, DEF 6 UK: not read.
- The Investigation of Korean-American Relations, appendixes, vol. I (1978), 544-545: not read.
- "Lynd Urges Talks With Viet 'Front'," Washington Post, Jan. 25, 1966, A7: not read; it should settle which Lynd and the day.
- Cong. Rec. vol. 112, 897-898, against the entry's 844.
- The President's letter of Sept. 1, 1965, on Libya (XXIV/d76): text and addressee not found.
- Taiwan: telegram 728 (Jan. 19), circulars 1387 and 1390 (Jan. 22–23), telegram 741 (Jan. 23), telegram 813 from Taipei (Jan. 29; the registry row x.1966-01-29.taipei-813 is open, not held, read false). Cited in cal.1966-01-24.taiwan and cal.1966-01-29.taiwan; not printed in the copy.
- Britain: the lunch memorandum on the Defense Review, Jan. 27 (RG 59, DEF 6 UK; FRUS XII, doc. 255 n.4); Bruce's diary for Jan. 27 (Department of State, Bruce Diaries; cited in doc. 255 n.3, used in cal.1966-01-27.britain-14).
- NATO: the lunch memorandum, Jan. 27 (RG 59, DEF 6 UK; FRUS XIII, doc. 126 n.4).
- Bonn and Brussels: Bonn telegram 2185 (Jan. 26) and Ecbus 639 (Jan. 27), both cited in FRUS XIII, doc. 125 n.2.
- Middle East: the Hare–Hoopes memorandum of Jan. 17 recommending the Jordan and Israel sale, with its draft for the President (FRUS XVIII, doc. 262), and the AID dissent (doc. 265 nn.2–3).
- Vietnam air war and diplomacy: Bangkok telegram 374 from Rangoon, Jan. 27 (in Herring, Secret Diplomacy of the Vietnam War, p. 139); Herring pp. 138–139 for the Jan. 24 Rangoon telegram 370; Vientiane telegram 870 of Feb. 8 on the charge's demarche (FRUS IV, doc. 51 n.10).
- Moscow: telegram 1817 (Jan. 24), airgrams A-1132 (Jan. 18), A-1158 (Jan. 21), A-1183 and A-1186 (Jan. 25), telegram 1186 (FRUS XIV, doc. 150 n.2).
- Cyprus: Ankara telegram 841 (Jan. 26; FRUS XVI, doc. 221 n.2); the USUN telegram 3297 (Jan. 26; FRUS XVI, doc. 220 n.2).
- Singapore: the Waller–Berger memorandum of Dec. 30, 1965 (not found, FRUS XXVI, doc. 271 n.4); telegram 419 to Singapore, Nov. 17 (doc. 271 n.3).
- Peru: the IPC guidelines (Tab B, Jan. 28), suggested letter (Tab A) and IPC summary (Tab C) in FRUS XXXI, doc. 475; the Johnson Library's Daily Diary for Feb. 3 (doc. 475 n.6).
- Congo: the place of the Brown memorandum is not given (cal.1966-01-28.congo, "Check: the place").
- Space: the Enke letter of Jan. 21 from Paris (FRUS XXXIV, doc. 124 n.2; not found) and the economic study (n.3; not found).
- Foreign aid: Rusk's Jan. 31 memorandum's attachments in the Perkins Committee file, Johnson Library, NSF box 17 (not read).
## FRUS reading list 1966-02-1 (frus-1966-02-1, both readers, merged Dec. 23, 2026)
- The unprinted records named in the footnotes, in the witness file and in the entries' "To check".
- The Gronouski letter in the Exdis file that XXX 124 answers, and the day of his first meeting with Wang.
- XXX 124: the names "Wang" and "Sir George" (given no further).
- Entries with a "Check" for a day or place to be settled from other records.
- Embtel 2195 (Jan. 31, Djakarta): cited in doc. 190; not in the copy. A copy is needed.
- McGhee telegram 2343 (Feb. 4): cited in the McGhee run; not read.
- The Secretary-General's four-power guarantee text, USUN 3340: cited in doc. 222; not read.
- Stephanopoulos "dark forces" speech (undated, Sept. 1965 context): cited in the Cyprus note (doc. 223); the date is unknown.
- Wilson–Kaunda agreement of Feb. 15: referred to in doc. 529; the text is not in the copy.
- Canadian warhead agreement texts: cited by doc. 114; not read.
- Gronouski first-meeting report and eavesdropping report: cited by doc. 124; not found in the copy.
- Deptel 629 (Feb. 3): cited in doc. 222.
- Embtel 858: cited in doc. 222.
- Hopson remarks: named in the India doc. 289; not in the copy.
- Humphrey's trip to Delhi: the date is not given in the copy.
- The Eban/Stephanopoulos Acheson plan of 1964: cited in the Cyprus doc. 223; not read.
- Johnson's Jan. 31 message text (to De Gaulle): cited in doc. 67; not in the copy.
- CIA Research Memorandum 0483/66 (cited as "To check" in the Jan. 5 Vietnam entry): not read.
## FRUS reading list 1966-02-2 (frus-1966-02-2, both readers, merged Dec. 23, 2026)
- The unprinted records named in the footnotes, in the witness file and in the entries' "To check".
- Humphrey, Feb. 12-14: the day of the audience with the King (FRUS XXVII, doc. 309 and n.1) and of the northeast stopover; *The Education of a Public Man*, 332 (cal.1966-02-12.thailand, cal.1966-02-16.thailand).
- Komer to Williams, Feb. 9, on Ethiopia (FRUS XXIV, doc. 309, another list); the date of Haynes's covering memorandum (doc. 310 n.5) is not given (cal.1966-02-11.ethiopia).
- The passages the volumes cut: FRUS IV, doc. 71 (U.S.-Indian relations, closing remarks), XVIII, doc. 270 (unrelated matters); Johnson Library Tape F66.04.
- FRUS XXXIII, docs. 254 and 263 (CIA on NSAM 341, Sept. 1966): not read (cal.1966-09.intelligence).
## FRUS reading list 1966-02-3 (frus-1966-02-3, both readers, merged Dec. 23, 2026)
- The unprinted records named in the footnotes, in the witness file and in the entries' "To check" (among them Komer to Johnson, Feb. 14; Embassy Bonn 2492; the Bethe Panel report of Feb. 28; Mann to Hooper; FRUS XXIV, doc. 310).
- De Gaulle's press conference of Feb. 21, the text: *American Foreign Policy: Current Documents*, 1966, 316-17, 381-83; *Discours et messages*, V, 6-23 (cal.1966-02-21.france-7).
- XIII, doc. 132: the press release, *Department of State Bulletin*, Mar. 7, 1966, 368 (cal.1966-02-18.europe-and-the-alliance-2).
- NIE 36-66 and NIE 80/90-66: the Discussion sections are not printed (cal.1966-02-17.middle-east-2, cal.1966-02-17.latin-america).
- FRUS XXIII, doc. 464: the 303 Committee's other subjects are omitted (cal.1966-02-17.congo).
- Herz's letter gives no date for Mansur's assassination and names a colleague only as "Alan" (FRUS XXII, doc. 120; cal.1966-02-21.iran).
- Identities not settled: the JUSMG chief in Spain, Gen. Wilson and General Prado (XII, doc. 195); George of G/PM and Baker of EUR (X, doc. 115).
## FRUS reading list 1966-02-4 (frus-1966-02-4, both readers, merged Dec. 23, 2026)
- The unprinted records the documents' notes name are in the witness registry, not held (among them Bowdler to Johnson, Feb. 10; Cutter to Jones, Feb. 21; circular telegram 1531; telegrams 379, 405, 496 and 525 on Jordan).
- XXXI, doc. 479 n.3: the Eder article, *New York Times*, Feb. 10, 1966, to be read (cal.1966-02-10.latin-america-peru-3). The day Belaúnde's letter came, and its text (cal.1966-02-21.latin-america-peru-2).
- XII, doc. 258: Douglas-Home's article, *Sunday Express*, Feb. 27, 1966, to be read (cal.1966-02-27.britain-2).
- XXXIV, doc. 146: the *New York Times* story from Cairo, Feb. 28, 1966, to be read (cal.1966-02-28.middle-east-2); Goldberg's talk with the Egyptian ambassador, no day; the U.S.-Israel desalting announcement Wiesner recalls, its day.
- XXX, doc. 127: Koren's memorandum is not declassified; its subject not known (cal.1966-02-23.china).
- XI, doc. 118 n.4: the changes in the U.S. draft non-proliferation treaty (cal.1966-02-25.testing-npt).
- XII, doc. 256 n.2 (not on this list): Wilson's two messages of the week of Feb. 14-18 on aircraft sales and the defence review.
- XIV, doc. 152: the days of the Sinyavsky-Daniel trial (cal.1966-02-14.soviet-union-culture).
- Kintner's appointment: the announcement (cal.1966-02-27.transition-and-staff).
- Identities not settled: Ambassador Alireza at Cairo, Kurzman, Minister Ton, McGuire of the Paris Embassy.
## FRUS reading list 1966-03-1 (frus-1966-03-1, both readers, merged Dec. 23, 2026)
- The unprinted records the documents' notes name are in the witness registry, not held.
- The press secretary Robert H. Fleming is tagged `fleming-robert-h`, whose frus-names rows show a vice consul at Accra and a governor of the Canal Zone: whether one key holds more than one man wants a look.
- XXVIII, doc. 227 is dated Mar. 23, 1966, not Mar. 2 as `notes/frus-reading/1966-03-1.tsv` lists it.
- Identities not settled: General Ma of the Lao air force (cal.1966-03-23.laos); Barrett of State (XXXIII, doc. 62; cal.1966-03-08.transition-and-staff-3); the Chinese ambassador Wang's full name (cal.1966-03-04.china).
## FRUS reading list 1966-03-2 (frus-1966-03-2, both readers, merged Dec. 23, 2026)
- Cooper's memorandum of March 1965 on a Vietnam "czar", attached to his of Mar. 5, 1966, not printed (FRUS 1964-68, IV, doc. 90 n.5).
- Bundy's talks with Chiang Kai-shek and Chiang Ching-kuo, Mar. 11-12: telegrams 965 and 972-974 from Taipei, not printed (XXX, doc. 132 n.2).
- The 303 Committee meeting of Mar. 28, 1966: no record found (XXXII, doc. 163 n.3).
- The President's choice on Bowdler's proposed message to Peralta is not marked on the copy (XXXI, doc. 88).
- Identities not settled: the NATO acting Secretary General "Roberts" (XIII, doc. 139); "Ambassador Stewart" (XXXII, doc. 163); "Thompson", who set out the Cambodian invitation for Komer (XXVII, doc. 178 n.2); "General Peterson" of the Iran survey (XXII, doc. 123).
## FRUS reading list 1966-03-3 (frus-1966-03-3, both readers, merged Dec. 23, 2026)
- The draft statement before Johnson on NATO and France on the morning of Mar. 16 is not found, probably a draft of doc. 146 (XIII, doc. 143 n.2); no record of the 11:05 a.m. meeting (cal.1966-03-16.france-2).
- Valenti's handwritten notes, the only record of the Mar. 17 meeting on the reply to de Gaulle (XIII, doc. 143): LBJ Library (cal.1966-03-17.france-5).
- Not declassified: Taylor to U. Alexis Johnson, Mar. 22 (XXXIII, doc. 248); Komer to Johnson, Mar. 23 (XXV, doc. 302).
- Given by surname or title alone: General Chae and General Rhee (XXIX, pt. 1, doc. 82); Shami (XXI, doc. 394). The Sultan of XXVI, doc. 204 is taken for Hamengkubuwono IX, which the document does not say.
## FRUS reading list 1966-03-4 (frus-1966-03-4, both readers, merged Dec. 23, 2026)
- The day of the Crown Prince's birth: FRUS XXII, doc. 127 gives only the age, told in the note of cal.1966-03-30.iran; a record of 1960.
- Nasser's speech of Mar. 22, 1966: text and place (the press; FBIS) (cal.1966-03-22.middle-east-yemen-2).
- State's telegram 5347 of Mar. 24 on Yemen: not printed (XXI, doc. 396 n.4; cal.1966-03-24.middle-east-yemen).
- Papers of Mar. 29-31 not declassified in the print: Wilson to Johnson, Mar. 29 (XIII, doc. 149); State to Madrid, Mar. 30 (XII, doc. 196); Raborn to Johnson, Mar. 31 (XXXII, doc. 167).
- Johnson's drafted reply to Ankrah (Apr. 8-11): Johnson Library (cal.1966-04-11.ghana).
- Colombia, Mar. 20, 1966: the final count (cal.1966-03-20.latin-america-colombia).
- Wyndham White's last statement to the Contracting Parties before Mar. 30: day not given (VIII, doc. 308 n.2).
- The strategy and talking-points papers for the Gandhi visit (XXV, doc. 304 n.2) and the Vice President's report on his talk with Woods (doc. 306 n.3, "Not found").
## CQ Weekly Report, Jan. 1, 1960 (cq-1960-01-01, Sonnet and Haiku readers, merged Dec. 23, 2026)
- National Education Association, *Estimates of School Statistics, 1959-60*, the source of the $5,160 teacher salary (CQ, Jan. 1, 1960, 18-20; `cal.1960-01-01.school-aid-5`): not read, not in the series' files.
### To settle
- The House at the opening of the session: CQ (1) gives 281 D, 153 R, 3 vacancies; `cal.1960-01-06.congress` has 280-153-4 (a Check there).
- The election to succeed Alvin R. Bush: CQ (1) gives April 4; `cal.1960-04-26.specials` has Apr. 26 (a Check there).
- Lleras Camargo's state visit: CQ (ii) gives Apr. 5-14; `cal.1960-04-05.latin-america` has Apr. 5-8 (a Check there).
### No calendar home
- The 86th Congress's membership rosters as the session opened (CQ, Jan. 1, 1960, 2-4): `congress/` and `committees.yaml` cover the 87th-93rd only; the owner to say whether the 86th is added.
## CQ Weekly Report, Jan. 8, 1960 (cq-1960-01-08, Sonnet and Haiku readers, merged Dec. 23, 2026)
- The Jan. 4 report of the Senate special subcommittee on Soviet power (Moss, Gruening, Muskie), told from CQ, 56-57 (`cal.1960-01-04.soviet-union-4`): the report itself not read.
- The ADA's program statement of Jan. 4, told from CQ, 60 (`cal.1960-01-04.congress`): the statement itself not read.
- *The Machinist*, Jan. 7, 1960 (`cal.1960-01-07.labor-3`): the issue not at hand.
- The State provisions barring the eight governors CQ's correction names (CQ, Jan. 8, 1960, 59; `cal.1960-01-01.governors`; `elections/term-limits.yaml`): not read.
### To settle
- CQ, Jan. 8, 1960, 50, prints New Jersey's Senate challenger as "Robert B. Morris" (`cal.1960-01-08.elections-1960-33`); remembered, not checked: the former Internal Security Subcommittee counsel was Robert J. Morris.
- Whether Byrnes did become the Republicans' chief spokesman on Ways and Means after Simpson's death, which CQ only expects (CQ, Jan. 8, 1960, 54; `cal.1960-01-07.congress-2`): later issues.
## CQ Weekly Report, Jan. 15, 1960 (cq-1960-01-15, Sonnet and Haiku readers, merged Dec. 23, 2026)
- The *Washington Post*'s report of Jan. 13 that military authorities at Berlin turn down press requests about Bonn officials accused of Nazi affiliations, told only from the question put to Eisenhower (CQ, Jan. 15, 1960, 85; `cal.1960-01-13.west-germany`): the Post not read.
- The Senate Foreign Relations Committee's record of Jan. 18: whether the hearing on over-all foreign policy that CQ lists (iii) is Allen Dulles's closed session (`cal.1960-01-18.soviet-union-3`).
- PL 86-326, the 99-year lease for the Agua Caliente reservation: CQ, Jan. 15, 1960, 76, gives no day of enactment (Statutes at Large, vol. 73); to confirm that it falls before the span.
### To settle
- CQ, Jan. 15, 1960, 92, dates Rayburn's words on the convention chairmanship "Jan. 17," after the issue's own date (`cal.1960-01-15.elections-1960-nomination-8`).
- Gaitskell's visit: CQ gives Jan. 2-25 (Jan. 1, ii), Jan. 9-25 (Jan. 8, ii) and Jan. 16-25 (Jan. 15, iii) (`cal.1960-01-04.europe-and-the-alliance-britain`); a Gaitskell record would settle it.
- The given name of the O'Brien who offers the resolution on Representative Boyle's death (CQ, Jan. 15, 1960, 89; `cal.1960-01-06.congress-10`, tagged as Thomas J. O'Brien of Illinois).
## FRUS Sept. 27-28, 1961 (frus-1961-09-9, Sonnet and Haiku readers, merged Dec. 23, 2026)
- [1961 Pub. Papers 627-29](https://www.govinfo.gov/content/pkg/PPP-1961-book1/pdf/PPP-1961-book1.pdf), the Kennedy-Frondizi communiqué, the primary record: `cal.1961-09-26.latin-america`. Pp. 618-26, the Sept. 25 address: `cal.1961-09-28.berlin-and-vienna-2`.
- XX, doc. 111, n.1, to which doc. 125 sends for Brussels telegram 453: `cal.1961-09-27.congo`.
- Embassy telegrams 180, 181, 220, 229 and 230 from South Africa (XXI, doc. 387 n.2): contents not given: `cal.1961-09-28.africa`.
- Goodwin's Northern Virginia Sun column (XII, doc. 33, not attached): its date and what it says: `cal.1961-09-28.latin-america-2`.
- The Washington Assessment Team's report on Central America (XII, doc. 84 n.2, not found): `cal.1961-04.latin-america-2`.
### Names not settled
- "Moore of Wilson Packing Co.", de la Torre (XII, doc. 173) and Sengier (XX, doc. 125): first names not given; `cal.1961-09-26.latin-america-2`, `cal.1961-09-27.latin-america-3`, `cal.1961-09-27.congo`.
## Documents diplomatiques français 1960, tome I, nos. 151-174 (ddf-1960-1f, merged Dec. 23, 2026)
### Not held
- Unprinted papers the notes name (witness rows): Washington telegrams 1666-1671 (Mar. 23), 1885-1887 (Apr. 4), 1984-1986 (Apr. 10) and 1547-1549 (Mar. 16); Alphand's letter of Mar. 25; Paris telegrams 4709-4710 (Apr. 5) and 1384-1387 (Apr. 9); the Apr. 7 notes for the McCone audience; the Saigon embassy note of Apr. 12 and Manac'h's letter of Apr. 19; Rabat telegrams 1669-1673 (Mar. 28) and 1845-1847 (Apr. 11); Tunis telegrams 1433-1448 (Apr. 14); the GPRA communiqué of Apr. 11.
## FRUS Oct. 19-21, 1961 (frus-1961-10-7, Sonnet and Haiku readers, merged Dec. 23, 2026)
## FRUS May 9-13, 1961 (frus-1961-05-3, Sonnet and Haiku readers, merged Dec. 23, 2026)
- IX, doc. 110 (Bowles's reply to Freeman) and Freeman's May 5 memorandum in the supplement: not read by these readers: `cal.1961-05-12.foreign-aid`.
- The NATO communiqué of May 10 (*American Foreign Policy: Current Documents, 1961*, 483-85): `cal.1961-05-08.europe-and-the-alliance`.
- XIII, doc. 338 (the conversation with Nogueira): `cal.1961-05-08.europe-and-the-alliance-2`.
- XIV, doc. 19 (Khrushchev's talk with Kroll), not read by these readers: `cal.1961-05-08.berlin-and-vienna-2`.
- IX, docs. 93 and 112 (the military-aid meetings of Feb. 25 and May 26): `cal.1961-05-26.foreign-aid-4`.
- The memoranda on Bernhard's proposal in the Kennedy Library (XXIII, doc. 174 n.3): `cal.1961-05-03.west-new-guinea`.
### Names not settled
- Palmer and Jones (VII-IX supp., doc. 441) and Wade of the NSC Coordinating Staff (XXIII, doc. 69): first names not given; left untagged: `cal.1961-05-11.trade`, `cal.1961-05-09.cambodia`.
## FRUS of May 13-16, 1961, the uncited documents (frus-1961-05-4, Sonnet and Haiku readers, merged Dec. 23, 2026)
### Foreign
- XIII, doc. 7 (Hallstein with Freeman, May 17), named by XIII, doc. 6 n.0: `cal.1961-05-16.european-community`.
- Bangkok telegram 2053 of May 14, not printed (XXIII, doc. 407 n.3; Central Files, 751J.00/5-1461): `cal.1961-05-15.thailand`.
- Secto 116, the co-chairmen's proposed statement, not read (XXIV, doc. 89 n.1): `cal.1961-05-14.laos-2`.
- Sulzberger's column of April 3 and the days of Nasser's invitations from Cuba, Mexico, Brazil and Venezuela (XVII, doc. 48): no source read gives the days.
### National
- A presidential directive set the weapons to be transferred to military custody in fiscal 1960 and 1961, leaving less than 10 percent of the stockpile in AEC control (VII-IX supp., doc. 11); no day or year given, and it may be of 1959: `cal.1960-02-03.defense-6`.
- Whether Heeney delivered the aide-memoire at 6 p.m. on May 15 (XXV, doc. 486 n.1); the time field is unset: `cal.1961-05-15.law-of-the-sea`.
- *American Foreign Policy: Current Documents, 1961*, 355-57 (the Brazil loan announcement), 947-48 (the Taipei communique), 1003 (the Geneva statement), not read.
## *Cankao xiaoxi*, Feb. 9 and 10, 1960 (patch `2026-12-23-ckxx-1960-02-09-sonnet`; merger's copy, Dec. 23, 2026)
### National
- Eisenhower's remarks at the Veterans of Foreign Wars building, Public Papers 1960-61, not read: `cal.1960-02-08.white-house`.
- The House Appropriations defense subcommittee hearings, fiscal 1961, not read: `cal.1960-02-08.defense-2`, `cal.1960-02-08.defense-3`, `cal.1960-01-29.defense-3`.
- The House Science and Astronautics Committee hearing, not read: `cal.1960-02-03.defense-7`.
- The Committee on Un-American Activities' annual report, not read: `cal.1960-02-07.antisubversion`.
### Names not settled
- Chinese-only forms carried in pinyin with a Check (Wikipedia or Wikidata matching not done): Moorman, Bohannon (surgeon), Lessing, the Toronto and auto-contract names, the Burmese ministers and National United Front leaders.
- `sources/people.yaml` and the tree hold both `sekou-toure` and `toure-ahmed-sekou` for one man: `cal.1960-01-30.guinea`.
## *Cankao xiaoxi*, Feb. 11 and 12, 1960 (patch `2026-12-23-ckxx-1960-02-11-sonnet`; merger's copy, Dec. 23, 2026)
### Sources not reached
- The papers FRUS cites and no run has read are behind "To check:" in their entries and in the witness registry (the Athens, London, Belgrade and Tunis telegrams, the McGarr briefing notes, JCSM-731, the Steeves contingency paper).
- Bowles's separate report on the meetings of chiefs of mission at Lima and San José (XII, doc. 34), and the days of the meetings: `cal.1961-10-19.latin-america-2`.
- Taylor, *Swords and Plowshares*, 239, on the tour of Oct. 21 (no card): `cal.1961-10-21.vietnam`.
- The Nhu-Rostow talk, no record found (I, doc. 182 n.2): `cal.1961-10-19.vietnam-4`.
- The Special Group minutes of Oct. 20, Kennedy Library (X, doc. 268 n.0): `cal.1961-10-20.cuba`.
- XXI, doc. 179 n.3: Walmsley's telegram 601: `cal.1961-10-26.africa`.
### Names not settled
- Bennett of the Athens embassy, and Rallis and Pipinelis of the cabinet (XVI, docs. 320-321, surnames alone): `cal.1961-10-19.greece`, `cal.1961-11-06.greece`.
- Bryant, Hyler, Freestone and Brig. Gen. La (I, doc. 179): `cal.1961-10-20.vietnam-2`.
- "Kim," "Tran qui Buu," "Lt. Col. Thao," "Maitre Dzu," marginal notes of I, doc. 181, and "Durby": `cal.1961-10-20.vietnam-7`, `cal.1961-10-20.vietnam-6`.
## FRUS Jan. 29-31, 1964 (frus-1964-01-7, Sonnet and Haiku readers, merged Dec. 23, 2026)
### Sources not reached
- The telegrams, memoranda and reports FRUS cites and no run has read are behind "To check:" in their entries and in the witness registry.
- *Department of State Bulletin*, Feb. 24, 1964, 300-302, Bunker's statement to the OAS Council: `cal.1964-01-31.latin-america-panama-2`.
- Webb's interim report of Dec. 13, 1963, not found (XXXIV, doc. 22 n.3): `cal.1963-12-13.space`.
### To settle
- `cal.1960-04-05.europe-and-the-alliance-3`: the record gives two statements of the French position on the influence mines (DDF I, no. 153, 419-20); PREM 11/3001 for the British account.
- `cal.1960-04-15.australia-new-zealand-2`: the record makes China three times the Soviet area (no. 174, 497); a New Zealand account of the audience.
- `cal.1960-04-03.cambodia`: DDF gives King Suramarit's death as Apr. 5 (no. 165, 458 n.2), Chen Yi condoles on Apr. 3; a Cambodian record would settle it.
- `cal.1960-04-11.vietnam-4`: the Senate committee speaker printed as "Pearson" (no. 165, 459).
- `cal.1960-04-13.berlin-and-vienna-3`: "solution C" is annexed to the DDF record (no. 170, 480); whether FRUS 1958-60, IX, doc. 123 gives the same text.
- `cal.1960-04-12.south-asia-2`: whether FRUS 1958-60, IX, doc. 121 has all DDF no. 170, 475-76 gives on India's reactor (the entry's Made public rests on FRUS).
- `cal.1960-03-28.morocco`: "M. Brent", director of the I.C.A. mission in Morocco; neither the note nor the volume's index gives a given name.
## Akten zur Auswärtigen Politik der Bundesrepublik Deutschland 1961, nos. 83-109 (aapd-1961-3, Sonnet and Haiku readers, merged Dec. 23, 2026)
### Not held
- Adenauer, *Erinnerungen* 1959-1963, 91-98 (the talk with Kennedy of Apr. 12).
- Grewe, *Rückblenden*, 464 (Brentano with Rusk, Apr. 12).
- Brandt, *Begegnungen*, 85-90 (Mar. 13).
- DzD IV/6, 428-435: Brandt's statement and the *Meet the Press* transcript of Mar. 13.
- FRUS 1961-63, Western Europe and Berlin, microfiche supplement, docs. 57 (Brandt with Rusk, Mar. 14) and 58 (Acheson to Kennedy, Apr. 3).
- Stikker, *Bausteine*, 383-387.
- The Strauss memorandum of Apr. 6, 1961 (VS-Bd. 1996 (301); [[w.aapd-1961]], no. 104, 484-485); the German planning files of Grewe's Berlin telegrams (B 130, Bd. 3586 A (II 1); Bd. 2266 B (I A 5); nos. 97, 103 n.21).
### For a later run
- [[w.aapd-1961]], no. 100 (Finletter in the NATO Council, Mar. 29) and no. 76 n.9 (the European Parliament's proposal of May 17, 1960).
- [[w.aapd-1961]], nos. 85 n.13 (the working group's report of Mar. 24, `cal.1961-03-24.europe-and-the-alliance`) and 139-142 (the Oslo meeting of May 8-10, `cal.1961-05-08.europe-and-the-alliance`).
## de Gaulle, *Lettres, notes et carnets*, t. 11, July-December 1966 (lnc-11-1966, Sonnet, merged Dec. 23, 2026; notes/book-checks/lnc-11-1966-sonnet.md)
### Not held
- `cal.1966-07-03.testing`: the first French test in the Pacific, July 1966, its day and kind, against the chronology's "first H-bomb" of July 3; a primary record of the French test center.
- `cal.1966-11-03.laos`: Clarac's telegram on Kong Le's asking asylum at Bangkok (n.22; witness x.1966-11.clarac-telegram-on-kong-le-asylum): the place and day.
### To settle
- Undated in the editor's notes 4, 13, 15, 24, 28, 29, 36, 37: d'Astier a "progressive" journalist; Auburtin's works on de Gaulle; Perroux's standing; Dansette on the ORTF program committee; Levy-Solal the family's doctor; Charles-Roux at *Elle* and *Vogue* and with Druon on *Les Rois maudits*; Conte a former deputy and secretary of state.
- Given names not in the volume: Dauge, Dlimi, Mondjo, Picquet, Tirant.
- No thread yet for Denmark (`cal.1966-10-04.france`); Dahomey, Togo, Upper Volta, Chad, the Central African Republic, Senegal, Niger, Cameroon, Madagascar, Gabon and Congo (Brazzaville) wait under Africa.
## Akten zur Auswärtigen Politik der Bundesrepublik Deutschland 1961, nos. 115-140 (aapd-1961-4, Sonnet and Haiku readers, merged Dec. 23, 2026)
### Not held
- Kroll, *Lebenserinnerungen*, 483-87, and *Chruschtschows Westpolitik*, III, 135-51 (the Gagra talk; [[w.aapd-1961]], no. 124, 562 n.3).
- Grewe, *Rückblenden*, 464-68, and FRUS 1961-63, XIV, doc. 18 (no. 134, 593 n.2).
- FRUS 1961-63, XIV, doc. 23; Microfiche Supplement, docs. 1 and 64; DDF 1961, I, 531-35, 578-80, 592-95 (the three powers' planning and the Oslo talk; no. 137, 607 n.2, 608 n.5).
- DzD IV/6, 550 (Khrushchev to Lippmann; no. 139, 617 n.5).
- *The Times*, May 2, 1961, 13, "NATO Under Fire From Inside" (no. 132, 588 n.9).
- Carstens's minute StS 22/61 of Apr. 20 and Ritter's note of May 3 (no. 127, 574 nn.2-3); Grewe's telegrams 991 (May 2) and 1105 (May 17) (no. 137, 607 n.3); Brentano's Drahtbericht 64 from Oslo (no. 139, 617 n.4). Known from the edition's notes only.
### For a later run
- The day of the American-Soviet agreement to resume the Ten-Nation Committee on July 30 (no. 140, 623 n.7; Dok. 83, n.16): the disarmament entries of Mar. 30 may take it.
- [[w.aapd-1961]], nos. 141-142 (the sessions of May 9 at Oslo; no. 140, 630 n.33).
- [[w.aapd-1961]], no. 126 (Jansen on Portugal, Apr. 28): only its note 20 is told (`cal.1961-05-03.west-germany`).
- [[w.aapd-1961]], no. 133 (Duckwitz against aid to Israel): only its notes 14-15 are told (`cal.1961-05-06.west-germany`, `cal.1961-05-23.west-germany`).
- *Auswärtiger Ausschuß 1957-1961*, 1197-1201 (the secret sitting of Apr. 27; no. 124, 565 n.15): check the card before citing.
## Documents diplomatiques français 1960, tome I, nos. 141-149 (ddf-1960-1e, merged Dec. 23, 2026)
### Not held
- Unprinted: the Moscow telegrams of Mar. 31, Apr. 1, 5, 22 and June 16 (no. 148 nn.), the NATO mission telegrams 173, 195 and 211 (no. 149 nn.), the instruction of Mar. 29 to Tunis (no. 141 n.3): witness rows filed.
- The book on Khrushchev's visit to France and its title (no. 148, 406 n.2).
### To settle
- `cal.1960-04-02.europe-and-the-alliance-france`, `cal.1960-04-02.france-5`: the writer and day of the margin notes on the atomic accord as filed (no. 146, 401 nn.1-2, 402 n.1).
- `cal.1960-04-01.guinea`: the day of the Guinean money reform and of the Community states' protest on coffee (no. 146, 391; "a month ago", "a few days ago").
- `cal.1960-03-28.europe-and-the-alliance-france` and `-2` ("no meeting of minds in the first conversation" on Germany): the French record has no Germany talk on Mar. 23, so the first conversation on Germany is Mar. 24's.
- `cal.1960-04-03.europe-and-the-alliance-france`: the day of the communiqué (the volume prints it dated Apr. 2, no. 146, 396; FRUS 1958-60, IX, doc. 122 n.3 gives Apr. 3).
## de Gaulle, *Lettres, notes et carnets*, t. 9, the year 1961 (lnc-09-1961, Sonnet, merged Dec. 23, 2026; notes/book-checks/lnc-09-1961-sonnet.md)
- The fourth French nuclear test (de Gaulle to Macmillan, May 1, `cal.1961-05-01.testing`): its date and a French record of it.
- The Kurdish insurrection in Iraq (the chronology, 411; `cal.1961-06.iraq`): only the month; a day and a fuller record.
- `cal.1961-04-26.africa-algeria-morocco-3`: Zeller's day of surrender (the introduction, 14, has him with Challe; the chronology, 410, names Challe alone).
- `cal.1961-09-29.tunisia`: Paris (the volume, 12) or Bizerte (FRUS 1961-63, XXI, doc. 179 n.2) as the place of signature.
## Akten zur Auswärtigen Politik der Bundesrepublik Deutschland 1961, nos. 147-162 (order 1; aapd-1961-5, Sonnet, merged Dec. 23, 2026)
### Not held
- The PA/AA files (B 130, B 150, VS-Bd., B 32 and others) and the Stiftung Bundeskanzler-Adenauer-Haus Bestand III/50 and III/59 named by the notes: each is a "To check:" on its entry and a witness row.
- DBPO III/VI, doc. 222 (Thompson's briefing, May 25); *Dokumente zur Europäischen Sicherheitspolitik*, ch. 10, doc. 16 (Kissinger and de Rose).
- Adenauer, *Briefe 1959-1961*, 278-79, 282 (nos. 156, 162), a work not in the series.
### To settle
- Which Alsop wrote "The Two-Headed Monster" (Feb. 15, 1961; no. 162, 727 n.28).
- Michajlow of the Soviet embassy in East Berlin: no first name in the volume's index, so no row in `sources/people.yaml` and no name tag (`cal.1961-06-05.berlin-and-vienna-3`).
- Kroll calls Thompson's talk with Khrushchev "yesterday" on May 25; the note dates it May 23 (no. 161, 718 n.2).
- The Novosibirsk talk is Mar. 9 by the notes, Mar. 10 by Grewe (no. 162, 727).
## Documents diplomatiques français 1960, tome I, nos. 175-206 (order 1; ddf-1960-1g, Sonnet, merged Dec. 23, 2026; notes/book-checks/ddf-1960-1g-sonnet.md)
### To settle
- `cal.1960-04-14.elections-1960-nixon`: the note dates the telegram Apr. 8 and the reception Apr. 14 (no. 204, 569 n.1); Washington telegrams 2150-2154.
- `cal.1960-04-25.soviet-union-2`: the note dates the Baku speech Apr. 24, the telegrams Apr. 25.
- `cal.1960-04-27.czechoslovakia`: the telegram of 8 a.m. speaks of that morning's talk as telegram 269, which no. 183 n.3 dates Apr. 16.
- `cal.1960-05-02.tunisia`: the overflight "yesterday" may be May 1.
- `cal.1960-05-27.africa-algeria-morocco`: whether the cantonal elections were held; *Année politique* 1960, 294-295.
- `cal.1960-04-02.africa`: the day of the Mali accords (FRUS Apr. 2; DDF I, no. 206, 582 n.1, Apr. 4).
### For a later run
- DDF I, 562 n.1 (the footnote of no. 200, at 533 and 562): the Algerian Bureau's white paper in New York, May 6, and Bérard's comment on it, May 10; not yet told.
## de Gaulle, *Lettres, notes et carnets*, t. 11, the year 1968 (lnc-11-1968, Sonnet, merged Dec. 23, 2026; notes/book-checks/lnc-11-1968-sonnet.md)
### To settle
- `cal.1968-09-04.congo`: the editor's note (1968 n.72) dates Kasavubu's deposition June 2, 1966; the calendar's `cal.1965-11-25.congo` has Mobutu's taking over on Nov. 25, 1965. No entry repeats the note's date.
- `cal.1969-10-30.france`: the letter to Chevalier is printed among those of 1968 with the year 1969; the book's title is printed "Même à cheveux blancs", perhaps for "Môme". A facsimile or another printing.
### For a later run
- De Gaulle's speech at Villers-Cotterêts, July 1968 (added to `cal.1968-07-18.france`): text and day; [[w.gaulle-discours-et-messages-5]].
- `cal.1968.middle-east`: who came from Lebanon to the Élysée in 1968 and when; the Élysée audiences, *Le Monde*.
- The July 30 note as published in *Le Figaro*, Aug. 29, 1968: not read.
- Colonel Rémy's article "Un vœu pour cette nouvelle année, le maréchal Pétain à Verdun" (1968 n.103): not found.
## Akten zur Auswärtigen Politik der Bundesrepublik Deutschland 1961, nos. 164-204 (order 1; aapd-1961-6, Sonnet, merged Dec. 23, 2026; notes/book-checks/aapd-1961-6-sonnet.md)
### Not held
- PA/AA, B 130, VS-Bd., B 2 and department files cited by the notes: each is a "To check:" on its entry or a witness row.
- FRUS 1961-63, XIV, docs. 42, 45, 46 and 49, and the Berlin microfiche supplement, doc. 76: named by the notes, not read in this run.
### To settle
- The hour of several acts of June 1961; the day of Sahm's marginal notes on no. 185.
- `cal.1961-05-24.belgium`: King Baudouin's visit, May 24-27 (de Gaulle, *Lettres*, t. 9, 410) or May 23-25 (*Akten*, no. 185, 806 n.3).
- Whether Sandys's talk with Kyprianou (XXXIII, doc. 452) is that of Feb. 3: `cal.1964-02-05.cyprus-3`.
- Whether Kohler's approach to Gromyko "in November" (XXXIV, doc. 63) is the talk of Dec. 3: `cal.1963-11.space`.
- IX, doc. 200, prints "Buddy" for the man on the telephone; taken as McGeorge Bundy, whom the editors list and no Buddy: `cal.1964-02-04.trade`.
## FRUS Oct. 26-27, 1961 (frus-1961-10-9, Sonnet and Haiku readers, merged Dec. 23, 2026)
### Sources not reached
- The telegrams, memoranda and letters the footnotes name, unread: behind "To check:" in their entries and in the witness registry.
- Kennan to Kohler, July 31, 1961, and its June paper, which FRUS's editors did not find (XVI, doc. 106 n.4): `cal.1961-07-31.yugoslavia`.
- Young's memorandum to Sarit, July 28 (XXIII, doc. 414): `cal.1961-07-28.thailand`.
- Parts II-VII of the Policy Planning aid report (IX, doc. 124 n.0; RG 286): `cal.1961-10-26.foreign-aid`.
- Memoranda of Kohler's briefing of Grewe, Alphand and Hood, and Lemnitzer's notes (XIV, doc. 197 n.2): `cal.1961-10-27.berlin-and-vienna-6`.
- "Mr. Foster" at State with Burdett (XII, doc. 260), and "Kerr", "Costanza", "Gatewood" and "Marcy, GTI" at the Iran Task Force (XVII, doc. 133): `cal.1961-10-26.latin-america-british-guiana-3`, `cal.1961-10-26.iran`.
- The date of the Rusk-Kreisky exchange on association with the Common Market (XIII, doc. 20): `cal.1961-10-17.finland-2`.
## FRUS Oct. 28-31, 1961 (frus-1961-10-10, Sonnet and Haiku readers, merged Dec. 23, 2026)
### Sources not reached
- The telegrams, memoranda and letters the footnotes name, unread: behind "To check:" in their entries and in the witness registry.
- Thompson's proposal from Moscow, which has its own day (XIV, doc. 194 n.4): `cal.1961-10-28.berlin-and-vienna-4`.
- Rusk's letter of Aug. 1 to Berger (XXII, doc. 238), told only as recalled: `cal.1961-10-28.korea`.
- Kennedy's remarks on Bowles, Nov. 29 and Dec. 12 (*Public Papers* 1961, 759, 798): `cal.1961-11-29.transition-and-staff`, `cal.1961-12-12.transition-and-staff`.
- The day Holmes recommended, in Washington, aid geared to Amini's program (XVII, doc. 134): `cal.1961-10-28.iran-3`.
- The day of Lombardi's speech in the Chamber (the Italian record): `cal.1961-10-18.italy-2`.
## FRUS Sept. 30-Oct. 4, 1961 (frus-1961-10-1b, Sonnet and Haiku readers, merged Dec. 23, 2026)
### Sources not reached
- The Inspector General's 70-page memorandum of the meeting with the branch's three top officers (cited by X-XII supp., doc. 273a, Attachment of Nov. 20, par. 2), CIA: `cal.1961-04.cuba-bay-of-pigs-20`.
## FRUS Nov. 1-2, 1961 (frus-1961-11-1, Sonnet and Haiku readers, merged Dec. 23, 2026)
### Sources not reached
- The U.S. statement on the Soviet note to Finland, its day (*Department of State Bulletin*, Nov. 20, 1961, 866), and telegram 182 from Helsinki with the note's text: `cal.1961-10-30.finland`.
- Ball's address of Nov. 1 (*Department of State Bulletin*, Nov. 20, 1961, 831-37): `cal.1961-11-01.trade`.
- Ball's statement of Nov. 16 and the communique of Nov. 17 (*Department of State Bulletin*, Dec. 18, 1961, 1014-20): `cal.1961-11-16.foreign-aid`.
- Seaborg, *Journal*, II, 348-52; Burris's notes of Nov. 2 (Johnson Library, Vice President's National Security File): `cal.1961-11-01.testing-2`, `cal.1961-11-02.testing-3` and on.
- The President's statement of Nov. 2 (*Documents on Disarmament, 1961*, 566-67): `cal.1961-11-02.testing`.
- The Thai white paper on relations with Cambodia (not found by FRUS): `cal.1961-11-02.thailand`.
- Remarks on U Thant's appointment (*American Foreign Policy: Current Documents, 1961*, 82-86): `cal.1961-11-03.congo`.
- Airgram A-324 from Rome: `cal.1961-11-01.italy`.
- The day of Kennedy's assurance to Fanfani on a center-left coalition (XIII, doc. 292): `cal.1961-09.italy`.
- The U. Alexis Johnson-Harriman telephone call of Nov. 1, no record found (XXIV, doc. 215 n.1): `cal.1961-11-01.laos-3`.
- The author of the Senate Foreign Relations Committee's Africa study, not named on the page; the reader remembers, unchecked, that Northwestern's head of African studies was Melville Herskovits: `cal.1960-02-01.africa-3`.
## *Kang Sheng nianpu*, 1960-63, pp. 269-331 (run kang-sheng, two Sonnet readers and a Haiku reader; merged Dec. 23, 2026)
- Kang Sheng yanlun xuanbian, II, 51-52, not held (p. 273 n.1133).
- Kang Sheng to Wei Wenbo, Aug. 11 and 21, 1960, the originals of the Xiling Seal Society's 2019 auction, not seen: `cal.1960-08-21.china-leadership-2`.
- Yan Mingfu, "Cong wo qinli de ji jian shi kan Kang Sheng", not held (p. 270 n.1109): `cal.1960-02-05.soviet-union-3`.
- Li Erzhong's notebooks (2014), the 1961 speech on theory work; no card (p. 295 n.1323).
- The June 1967 Shanghai rebel pamphlet printing Kang Sheng's remarks on the Liu Zhidan case; no card (p. 308 n.1391).
- Wu Lengxi's memoir, Liu Shaoqi's report of Feb. 1963, and the Russian record of the session of July 19, 1963 (Shen Zhihua, vol. 10) (pp. 314-24, nn.1440, 1450, 1489).
- Zhou Lunling, article on Zhou Ruchang and Kang Sheng, *Zhonghua dushu bao*, Aug. 21, 2013 (pp. 299-301).
- Wang Zilin's writings (2006), III, on Kang Sheng's visits to the China Bookstore; no card (p. 308 and after).
- The Deng Xiaoping nianpu is cited by the book in a paging unlike `w.deng-xiaoping-nianpu-1904`'s; those cites not checked page for page.
### Units no source read dates
- The appointments of Wang Li and Fan Ruoyu (1963, 1964) rest on no named record (p. 314 nn.1438-39): `cal.1963-07.china-propaganda-2`, `cal.1964-07.china-foreign`.
## FRUS of May 16-18, 1961, the uncited documents (frus-1961-05-5, Sonnet reader, merged Dec. 23, 2026)
### Foreign
- XXIV, doc. 93 n.1-3 and doc. 94 n.1: Tosec 120, Secto 125, Vientiane 36 and US/MC/21 not printed (Central Files 751J.00; Conference Files CF 1868).
- XIX, doc. 21 nn.1-2: Kabul telegrams 1048 and 1053; the day of the Byroade-Naim talk (cal.1961-05-13.south-asia-3).
- XII, doc. 112 n.5: the Venezuelan proposal's day and place (cal.1961-05-09.latin-america-2): New York telegrams 3072 and 3089.
- VII, doc. 24: the inquiries to embassies on the reaction to a test resumption and their replies, March-May (Central Files 600.0012 and 397.5611-GE).
- XIII, doc. 421 n.0: the Ottawa memoranda on Southeast Asia, China, the Common Market, civil defense, the Congo, Nasser, West New Guinea, space, Khrushchev, disarmament and Cuban recruitment; only their matters are told.
- XIII, doc. 421 n.0: Diefenbaker, *One Canada*, 169-171, 182-184 ([[w.diefenbaker-one-canada]]), and the communique in the *Department of State Bulletin*, June 5, 1961, 843.
### National
- IX, doc. 109: Parts I-V (pp. 1-45) of Marshall's report not printed.
- VII-IX supp., doc. 235: Schlesinger's memorandum of May 18, subject unknown (6 pages not declassified).
- XVII, doc. 49 n.1: the Iran task force's draft of May 15 (FRUS microfiche supplement).
## FRUS reading list 1963-05-1 (frus-1963-05-1, merged Dec. 23, 2026)
- Vietnam: the reaction of Phillips and his staff to the agreement on control of counterinsurgency financing (III, doc. 101 n.5, pointed to by doc. 102 n.3); not in this list. cal.1963-05-01.vietnam-pacification.
- Vietnam: the regional reports attached to Phillips's memorandum, not found (III, doc. 102 n.2; Hoover Institution, Lansdale Papers).
- China: NIE 13-63's Discussion and annexes, not printed; the text of SNIE 13-2-63 (FRUS 1961–63, VIII). cal.1963-05-01.china, cal.1963-07-24.china-nuclear.
- Africa: the body of the Defense paper on Africa and any record of the Georgetown discussion of May 25, 1963. cal.1963.africa-8.
- Guinea: Sékou Touré's letter to Kennedy (XXI, doc. 266). cal.1963-05-01.guinea.
- White House: the other items of the staff meeting of May 1 and of the Special Group (CI) of May 2 (National Defense University, Taylor Papers; Special Group files, Lot 68 D 51).
- Trade: Rey's time as a Belgian minister (IX, doc. 275, which calls Rey a former Minister).
### FRUS 1961-63, documents of May 3-6, 1963 (patch `2026-12-22-frus-1963-05-2-sonnet`; merger's copy, Dec. 23, 2026)
- XIII, doc. 372: the text has Eisenhower "in Spain in 1960"; remembered that the visit was December 1959. Check against the record.
- XVIII, doc. 236: the April 26 letter (doc. 220) and the Meir talk (doc. 121), not read in this run.
- The unprinted records in `inbox/witnesses/2026-12-22-frus-1963-05-2-sonnet.yaml` and the entries' "To check".
- III, doc. 106 points to doc. 130 (the press guidance of May 21), XI, doc. 334 to doc. 330 (the Standing Group of Apr. 30): not in this run's list.
- XIII, doc. 193, "Rockefeller/Nixon nuclear ploy": what it was is not said.
- "Col. An" and "Shafqat" (of Pakistan's Foreign Office): given names to be found. The new "an" row is held apart from the other registers' men named An.
- XIX, docs. 291 and 288: Sandys's letter and Macmillan's May 3 Commons statement are told only as far as these telegrams give them.
## FRUS of May 11-14, 1963 (frus-1963-05-4, merged Dec. 23, 2026)
### Sources not reached, units no source read dates, names
- XIII, doc. 449 n.7: American Foreign Policy: Current Documents, 1963, 371–374 (the Hyannis Port communiqué); no card.
- XIII, doc. 449 source note: Pearson, *Mike*, III, 100–102, 111–113; Charles Ritchie, *Storm Signals*, 48–49: second accounts of May 10–11; no card for either.
- XIII, doc. 449: Kennedy's letter to Macmillan on the MLF (doc. 195).
- IX, doc. 167: Komer to Bundy, May 16 (doc. 168); NSC 2447; doc. 140, doc. 141.
- XVIII, doc. 244: NSAM 231 and Talbot's Apr. 3 memorandum to Rusk (doc. 199 n.3); doc. 247: SNIE 30-2-63 (doc. 239).
- XI, doc. 339: docs. 334, 337, 340; the Lot 65 D 438 April 24 paper; May 15 Johnson to Brubeck covering memorandum (a covering paper; its attachment is the April 24 paper).
- VI, doc. 100: Khrushchev's Apr. 29 message (doc. 98), another reader's; the calendar's `cal.1963-04-29.testing` tells Dobrynin's message.
- XXII: the record of the May 9 NSC meeting on Korea (Nitze's account only is told).
- Names not fixed by the documents: Hellyer, Jodoin, Constant, Madhere, Auguste, Baguidy, Fouchet, Boucicaut, Burton (register rows carry the surname alone).
## FRUS reading list 1963-05-5 (frus-1963-05-5, merged Dec. 23, 2026)
- The records behind "To check:" (the Embassy telegrams, memoranda and SNIE 30-3-63 named in the notes; each registered as a witness). Where: the files the FRUS notes give.
### Unsettled
- `cal.1963-05-16.guinea`: whether "the Governor" is Williams or Harriman; the Central Files or the Guinea file.
- `cal.1963-05-17.trade`: FRUS notes "Pelt" of the Dutch embassy as Adrian S. Pelt of the World Federation of U.N. Associations.
- `cal.1963-05-15.economy-2`: "Simon" in Rostow's memorandum, as printed.
## FRUS May 18–21, 1963 (frus-1963-05-6, Sonnet reader, merged Dec. 23, 2026)
### Records and hands to read
- The unprinted records named in the footnotes, in the witness file and the entries' "To check:".
- FRUS 1961–63, VI, doc. 102 (Khrushchev on Cooper's flight); IX, doc. 130 (NSC Action 2447); XXV, doc. 438 (NSAM 201); XVIII, doc. 218 (State's report on Iran); VII, docs. 275, 285.
- [[w.seaborg-kennedy-khrushchev-and-the]], 201–6, for the days of the talks before the Moscow visit.
### No day in any source read
- Eisenhower's administration decided not to develop very high yield weapons (VII–IX supp., doc. 185): the year is not given (cal.1963-05-20.defense-4).
### Identity and names (Check in the entries)
- "Dang" and "Sy" (province chief and deputy), "Thuong" (police chief): names in full (III, doc. 129).
- M. Gillet and Mr. Thomson at Ottawa (XV, doc. 189); "Mr. Johnson" at the May 21 meetings (VII, doc. 288; XI, doc. 341).
## FRUS documents of May 22-25, 1963 (frus-1963-05-7, merged Dec. 23, 2026)
- FRUS 1961-63, III, doc. 123 (Harkins to Diệm, about May 18): not in this list; the letter's day to be set from it (`cal.1963-05-18.vietnam-2`).
- FRUS 1961-63, I, doc. 181: the earlier contingency memorandum III 133 replaces, not in this list.
- The unprinted records in `inbox/witnesses/2026-12-22-frus-1963-05-7-sonnet.yaml` and the entries' "To check:".
- Halberstam, *New York Times*, May 14, 1963: that it is the article III 135 means.
- The day of Ball's approval (X-XII supp., doc. 206; `cal.1963-05-22.latin-america-mexico`) and of the Buddhist leaders' press conference (III 131; `cal.1963-05-18.vietnam-saigon-5`).
- The days of the Hyannis Port talk of Kennedy and Pearson: the Public Papers; `cal.1963-05-22.canada-4`, dated by Butterworth's report of May 22.
## The Ideological Commissions book, printed pp. 222–383 (ideol-1, Dec. 23, 2026; [[w.ideologicheskiye-komissii-tsk-kpss]])
- Unpublished speeches of the Dec. 24 and 26, 1962 sittings: Govorov (cal.1962-12-24.soviet-union), Starikov and Kazakova (cal.1962-12-26.soviet-union): RGANI f. 72, op. 1, d. 3, as the book's footnotes give the leaves.
- p. 255 and n.2: the propaganda resolution is given as of Dec. 30, 1959, and as Jan. 9, 1960 (cal.1960-01-09.soviet-union-17): check against the CPSU resolutions volume.
- p. 236 n.: the Secretariat date of the book-trade resolution is printed as May 31, 1961, beside a 1960 publication (cal.1960-05-31.soviet-union): check against the archive list.
- *Voprosy ideologicheskoi raboty* (Moscow, 1961), 293–95: the text of the Smena resolution of Jan. 6, 1960 without items 3–6 (cal.1960-01-06.soviet-union-10): not held.
- p. 376: Ilyichev's "recently adopted" cinema resolution (cal.1962-12-26.soviet-union-20): not the Mar. 6, 1963 one of note 57; note 44's of 1962 is likely.
- p. 379 n.25: the Polytechnic Museum poetry evenings resume "in the 1960s": wanted, a source dating it.
- p. 375: Stravinsky's visit to Leningrad (cal.1962-12-26.soviet-union-19): wanted, its day.
- p. 353: the Moscow group at Leningrad the stenogram names "Андрей Никонов, Бюргер" (cal.1962-12-26.soviet-union-8) is not identified.
- Press pieces dated from the book's notes and not read: Katsman, *Pravda*, Dec. 16, 1962; Averchenko's feuilleton, *Pravda*, Dec. 21; Bogoslovsky and L'vov, *Komsomol'skaya pravda*, Nov. 2; Kassil, *Pravda*, Nov. 18; the young people's letter, *Komsomol'skaya pravda*, Dec. 21.
## The Ideological Commissions book, printed pp. 384–525 (ideol-2, Dec. 23, 2026; [[w.ideologicheskiye-komissii-tsk-kpss]])
- Unprinted speeches and the Jan. 24, 1964 papers (not in the TsKhSD fund, 459 n.): RGANI f. 72, op. 1, d. 16 (Nov. 27–28, 1963), d. 20 (the draft speech and memorandum; "Iskusstvo i narod"), d. 25 (the unedited stenogram of May 1964).
- The day of Ilyichev's June 1963 plenum report (cal.1963-06-21.soviet-union; 457 n.3 gives June 21, the plenum sat June 18–21): the plenum stenogram.
- *Pravda*, Nov. 20 and 27 and Dec. 1, 1963 (457–58 notes): not read.
- *Oktyabr'*, 1963, no. 2 (Zubkov on Tovstonogov's *Gore ot uma*); the Secretariat decision of May 14, 1963 on the Literary Institute (458 n.23); Hardy in *Ogonek*, 1963, no. 43, and *Teatr*, 1963, no. 5: not held.
- The ban on the film *Prinimayu boy* (Mikaelyan), said on Nov. 28, 1963 to be days old: the body and date.
- The Warsaw theatre congress of Surkov's account (439–445): the International Theatre Institute's record.
- Rozov's *Dorogi* at the Mossovet Theater with the minister Popov (409) and Panfyorov's one staged play (425): no year given.
- Films named at the sittings and not dated: Karl Formen's *Pobediteli* (1963), the *Fitil'* journal.
## Khrushchev 1964 stenograms (stenog-1964-2, the Sonnet readers' patches, merged Dec. 23, 2026)
- The Czechoslovak party plenum of Oct. 21–22, 1964, where Novotný was to report ([[w.khrushchev-1964-stenogrammy]], 295; announced only): *Rudé právo*.
- The Hungarian Politburo of Oct. 21 and Central Committee of Oct. 23, 1964 (297; announced only): *Népszabadság*.
- The French Communist Politburo's communiqué as published Oct. 22 (299): *L'Humanité*.
- RGANI, f. 2, op. 1, d. 749, l. 79 (477–78 n.218): the edited report.
- Zhou Enlai's year and more of work with Zakharov in Peking (352): the page gives no date.
## Khrushchev 1964 stenograms (stenog-1964-2, the Haiku readers' patches and the merger's pages, merged Dec. 23, 2026)
- cal.1964-04.poland: the day of the April 1964 An-2 talk and the specialists' note ([[w.khrushchev-1964-stenogrammy]], 475 n.185): not given.
- cal.1964-10-15.cuba, cal.1964-10-14.cuba: *Pravda*, Oct. 15 and 16, 1964, not read (484 n.75).
- The Hungarian press of Oct. 19, 1964, for Kádár's words at the Budapest station (298): *Népszabadság*.
- The consultative meeting of Mar. 1–5, 1965 and the refusals to take part ([[w.khrushchev-1964-stenogrammy]], 485 n.96): check that the calendar tells them.
## Documents diplomatiques français, 1962, I, first part (ddf-1962-1-r01, Sonnet and Haiku readers, merged Dec. 23, 2026)
- DDF 1961, I, no. 8 (Casablanca) and II, nos. 98, 99, 167: named by the volume's notes, not read: `cal.1961-01-03.africa-3`, `cal.1961-09-01.africa-algeria-morocco-2`, `cal.1961-11-08.vietnam-2`.
- The Cairo meeting preparing Belgrade: DDF 1962, I, no. 2, 5 gives February; remembered, not checked: June 1961 (`cal.1961-02.africa-algeria-morocco-2`; DDF 1961, II, nos. 98-99).
- The Dar es Salaam conference of African peoples, Jan. 1961: the volume's list alone gives it; place and month unchecked (`cal.1961-01.africa-4`).
- The number of the Addis Ababa conference of June 1960: DDF 1962, I, no. 2, 4 n. calls it the second, the line the third (`cal.1960-06-14.africa`).
## FRUS Sept. 29-30, 1961 (frus-1961-09-10, Sonnet and Haiku readers, merged Dec. 23, 2026)
- FRUS 1961-63, VI, doc. 21, the full text of Khrushchev's letter of Sept. 29, with the seven paragraphs on Laos that XIV, doc. 162 and VII, doc. 76 do not print (`cal.1961-09-29.soviet-union`).
- *United States-Vietnam Relations*, bk. 11, 258-290, the INR paper of Sept. 29 (`cal.1961-09-29.vietnam-4`).
- *Declassified Documents*, 1984, 232, and 1978, 144B and C: the Paris talk of Sept. 30 (`cal.1961-09-30.berlin-and-vienna-4`).
- Luns's speech on West New Guinea (FRUS 1961-63, XXIII, doc. 194): its day and text (`cal.1961-09-29.west-new-guinea`).
- NIE 11-61 on the USSR (VII, doc. 78): date not declassified (`cal.1961-09.soviet-union-4`).
- The Panofsky panel's report: its date and text (VII, doc. 77; `cal.1961-09-29.testing-3`).
- Thompson's border-control system: FRUS 1961-63, I, doc. 132 (`cal.1961-09-29.vietnam-3`).
- Bowles to Kennedy, paras. 7-12 and the enclosed statement, not printed (XII, doc. 85), and the Internal Security Assessment and Programming Team's report (`cal.1961-04-27.latin-america-3`).
- Department telegrams 767-769 to Brussels (XX, doc. 128); Gullion's telegrams 814 and 823 (XX, doc. 127).
- Rusk-Meyer telephone memorandum, Sept. 29, 7:51 p.m. (XVII, doc. 113 n.2).
- Mansfield's statements on two Germanies: days and words (`cal.1961-09-29.berlin-and-vienna-4`).
- XII, doc. 85 dates the decision to form the team to May 1961, but its talks ran from Apr. 27 (`cal.1961-05.latin-america-6`).
- XXI, doc. 234: Calhoun's full name, taken as the register's Chad F. Calhoun (`cal.1961-09-29.ghana`).

## CQ Weekly Report, July 8, 1960 (cq-1960-07-08, two Sonnet readers, merged Dec. 23, 2026)

- cal.1960-05-18.foreign-aid: H.R. 5's House vote is not given on p. 1180; look at CQ p. 873 or voteview.
- cal.1960-07-02.cuba: CQ dates the Finance Committee's report of S.J. Res. 217 July 1 (p. 1182), the calendar July 2; check against S. Rept. 1833.
- cal.1960-07-06.press-and-broadcasting-2 and its parts: the Public Papers' text (pp. 552-62) should carry these cites too; it also settles cal.1960-07-06.testing-2's "three countries" against CQ's "free countries".
- Fulbright's speech on the U-2 of June 29 (CQ p. 1166), told only as Wiley's July 1 answer recalls it (cal.1960-07-01.soviet-union-u2): give it its own entry from the July 1 issue or the Record.
- Albert Lea, Minnesota (cal.1960-02-19.labor-disputes): no gazetteer key.

## CQ Weekly Report, July 15, 1960 (cq-1960-07-15, two Sonnet readers, merged Dec. 23, 2026)

- David, Goldman and Bain, *The Politics of National Party Conventions*, quoted p. 1233; not read.
- CQ Convention Guide (supplement to the Weekly Report of June 24, 1960), p. 15, the permanent rules (p. 1225); not read.
- The end of CQ's convention chronology: CQ Weekly Report, July 22, 1960 (p. 1232).
- The Senate's 61–30 vote on technical assistance to desegregated districts and 30–56 vote on the depletion allowance: no day given (cal.1960.voting-rights, cal.1960.economy-tax-adjustment); see the Record.
- Eisenhower's vetoes and messages of July 6-14 and statements of June 20-July 1 (p. 1260): the *Public Papers*, 1960-61, to be cited first on their entries.
- The minority report on civil rights (pp. 1249-1250) names "a certain county" of Georgia and no court case: the case is not identified.

## CQ Weekly Report, July 22, 1960 (cq-1960-07-22, two Sonnet readers, merged Dec. 23, 2026)

- Nixon's endorsement of the Percy committee's report (p. 1316): undated there, goes with the October 1959 report; outside the span unless a later date is found.
- The Security Council's records would settle the hour and sitting behind CQ's "night session" of July 21 (p. 1305; cal.1960-07-21.congo-9).
- The Stella bill and the other laws of June 27 to July 5: Statutes at Large cites not read (govinfo STATUTE-74).
- H.R. 12587, 12628, 12706 and 12452: CQ lists bills "similar to" them without giving their matter (the July 8 or 15 issue; the Record).
- The day of the House vote on the Sugar Act extension on which Curtis voted (cal.1960-07-22.cuba-4).
- "American Strategy and Strength", the House Republican Policy Committee task force's report: not read (cal.1960-06-20.defense).

## CQ Weekly Report, July 29, 1960 (cq-1960-07-29, two Sonnet readers, merged Dec. 23, 2026)

- Fletcher Knebel's copyright story of July 15 (cal.1960-07-01.elections-1960-kennedy-2): the Cowles newspapers.
- The AFL-CIO's "Political Memo from COPE" dated July 18 (cal.1960-07-18.labor-2).
- Lodge's RB-47 statement of July 25 (cal.1960-07-25.soviet-union): the Security Council's verbatim record (S/PV), for the day and words.
- Proclamations 3358 and 3359 and Executive Order 10882: 25 Fed. Reg. 6945, 7145, 6869.
- Rockefeller's July 8 memorandum to the platform committee (text at Weekly Report, July 22, 1960, p. 1312); cal.1960-07-09.elections-1960-5 may be the same paper, dated a day apart.
- The Boxscore of July 29 gives days a day or more apart from the calendar's for six actions (Checks on cal.1960-03-28.school-aid, cal.1960-03-30.voting-rights, cal.1960-04-25.foreign-aid, cal.1960-06-15.school-aid, cal.1960-06-27.jobs-and-wages, cal.1960-07-02.cuba): the Daily Digest settles them.

## FRUS May 9-13, 1961 (frus-1961-05-3, Sonnet and Haiku readers, merged Dec. 23, 2026)
- IX, doc. 110 (Bowles's reply to Freeman) and Freeman's May 5 memorandum in the supplement: not read by these readers: `cal.1961-05-12.foreign-aid`.
- The NATO communiqué of May 10 (*American Foreign Policy: Current Documents, 1961*, 483-85): `cal.1961-05-08.europe-and-the-alliance`.
- XIII, doc. 338 (the conversation with Nogueira): `cal.1961-05-08.europe-and-the-alliance-2`.
- XIV, doc. 19 (Khrushchev's talk with Kroll), not read by these readers: `cal.1961-05-08.berlin-and-vienna-2`.
- IX, docs. 93 and 112 (the military-aid meetings of Feb. 25 and May 26): `cal.1961-05-26.foreign-aid-4`.
- The memoranda on Bernhard's proposal in the Kennedy Library (XXIII, doc. 174 n.3): `cal.1961-05-03.west-new-guinea`.
### Names not settled
- Palmer and Jones (VII-IX supp., doc. 441) and Wade of the NSC Coordinating Staff (XXIII, doc. 69): first names not given; left untagged: `cal.1961-05-11.trade`, `cal.1961-05-09.cambodia`.
## FRUS of May 13-16, 1961, the uncited documents (frus-1961-05-4, Sonnet and Haiku readers, merged Dec. 23, 2026)
### Foreign
- XIII, doc. 7 (Hallstein with Freeman, May 17), named by XIII, doc. 6 n.0: `cal.1961-05-16.european-community`.
- Bangkok telegram 2053 of May 14, not printed (XXIII, doc. 407 n.3; Central Files, 751J.00/5-1461): `cal.1961-05-15.thailand`.
- Secto 116, the co-chairmen's proposed statement, not read (XXIV, doc. 89 n.1): `cal.1961-05-14.laos-2`.
- Sulzberger's column of April 3 and the days of Nasser's invitations from Cuba, Mexico, Brazil and Venezuela (XVII, doc. 48): no source read gives the days.
### National
- A presidential directive set the weapons to be transferred to military custody in fiscal 1960 and 1961, leaving less than 10 percent of the stockpile in AEC control (VII-IX supp., doc. 11); no day or year given, and it may be of 1959: `cal.1960-02-03.defense-6`.
- Whether Heeney delivered the aide-memoire at 6 p.m. on May 15 (XXV, doc. 486 n.1); the time field is unset: `cal.1961-05-15.law-of-the-sea`.
- *American Foreign Policy: Current Documents, 1961*, 355-57 (the Brazil loan announcement), 947-48 (the Taipei communique), 1003 (the Geneva statement), not read.
## FRUS documents of May 30-31, 1963 (frus-1963-05-9, Sonnet reader, merged Dec. 23, 2026)
- FRUS 1961–63, III, docs. 131 and 138 (Nolting's suggestion of a public declaration to Diệm, and the day of it: cal.1963-05-30.vietnam-saigon-2; the Department's telegram 1159).
- FRUS 1961–63, XII, doc. 430: Rusk and Berckemeyer, May 10.
- FRUS 1961–63, XII, doc. 168 n.2 (the Lavalle Committee).
- American Foreign Policy: Current Documents, 1963, 855–856: the text of the May 29 communiqué.
- FRUS 1964–68, XXI, doc. 51 (the April 1963 Gulf talks, cal.1963-04.middle-east-3).
### Units no source read dates
- Trueheart's and Nolting's approaches to the Papal Nuncio and to Diệm's confessor (told by the May 31 report).
- The arrest of the students entering Peru from Bolivia with arms (cal.1963-05-31.latin-america-peru-3).
- Adoula's letter asking bilateral aid, which the editors say has not been found (cal.1963-05-31.congo).
## FRUS documents of May 7-10, 1963 (frus-1963-05-3, Sonnet reader, merged Dec. 23, 2026)
- The request to the ambassadors on peacekeeping rates (circular 1526, CA-9150; XXV, 254): told within the May 10 line; its day is in FRUS 1961-63, XXV, docs. 250 and 243, not read.
- Commander Kline (DOD), Mr. Mills (State), Dykes, Pozinsky: identities.
- XII, 379: "the Secretary General ruled" at the end of the May 8-10 Security Council discussion: whether U Thant; the Council's record.
- XVIII, 239: the Intelligence Board's concurrence dated April 10 against the May 8 estimate.
## Documents diplomatiques français 1960, tome I, nos. 151-174 (ddf-1960-1f, merged Dec. 23, 2026)
### Not held
- Unprinted papers the notes name (witness rows): Washington telegrams 1666-1671 (Mar. 23), 1885-1887 (Apr. 4), 1984-1986 (Apr. 10) and 1547-1549 (Mar. 16); Alphand's letter of Mar. 25; Paris telegrams 4709-4710 (Apr. 5) and 1384-1387 (Apr. 9); the Apr. 7 notes for the McCone audience; the Saigon embassy note of Apr. 12 and Manac'h's letter of Apr. 19; Rabat telegrams 1669-1673 (Mar. 28) and 1845-1847 (Apr. 11); Tunis telegrams 1433-1448 (Apr. 14); the GPRA communiqué of Apr. 11.
- `cal.1960-04-05.europe-and-the-alliance-3`: the record gives two statements of the French position on the influence mines (DDF I, no. 153, 419-20); PREM 11/3001 for the British account.
- `cal.1960-04-15.australia-new-zealand-2`: the record makes China three times the Soviet area (no. 174, 497); a New Zealand account of the audience.
- `cal.1960-04-03.cambodia`: DDF gives King Suramarit's death as Apr. 5 (no. 165, 458 n.2), Chen Yi condoles on Apr. 3; a Cambodian record would settle it.
- `cal.1960-04-11.vietnam-4`: the Senate committee speaker printed as "Pearson" (no. 165, 459).
- `cal.1960-04-13.berlin-and-vienna-3`: "solution C" is annexed to the DDF record (no. 170, 480); whether FRUS 1958-60, IX, doc. 123 gives the same text.
- `cal.1960-04-12.south-asia-2`: whether FRUS 1958-60, IX, doc. 121 has all DDF no. 170, 475-76 gives on India's reactor (the entry's Made public rests on FRUS).
- `cal.1960-03-28.morocco`: "M. Brent", director of the I.C.A. mission in Morocco; neither the note nor the volume's index gives a given name.
## Akten zur Auswärtigen Politik der Bundesrepublik Deutschland 1961, nos. 83-109 (aapd-1961-3, Sonnet and Haiku readers, merged Dec. 23, 2026)
### Not held
- Adenauer, *Erinnerungen* 1959-1963, 91-98 (the talk with Kennedy of Apr. 12).
- Grewe, *Rückblenden*, 464 (Brentano with Rusk, Apr. 12).
- Brandt, *Begegnungen*, 85-90 (Mar. 13).
- DzD IV/6, 428-435: Brandt's statement and the *Meet the Press* transcript of Mar. 13.
- FRUS 1961-63, Western Europe and Berlin, microfiche supplement, docs. 57 (Brandt with Rusk, Mar. 14) and 58 (Acheson to Kennedy, Apr. 3).
- Stikker, *Bausteine*, 383-387.
- The Strauss memorandum of Apr. 6, 1961 (VS-Bd. 1996 (301); [[w.aapd-1961]], no. 104, 484-485); the German planning files of Grewe's Berlin telegrams (B 130, Bd. 3586 A (II 1); Bd. 2266 B (I A 5); nos. 97, 103 n.21).
### For a later run
- [[w.aapd-1961]], no. 100 (Finletter in the NATO Council, Mar. 29) and no. 76 n.9 (the European Parliament's proposal of May 17, 1960).
- [[w.aapd-1961]], nos. 85 n.13 (the working group's report of Mar. 24, `cal.1961-03-24.europe-and-the-alliance`) and 139-142 (the Oslo meeting of May 8-10, `cal.1961-05-08.europe-and-the-alliance-3`).
## de Gaulle, *Lettres, notes et carnets*, t. 11, July-December 1966 (lnc-11-1966, Sonnet, merged Dec. 23, 2026; notes/book-checks/lnc-11-1966-sonnet.md)
### Not held
- `cal.1966-07-03.testing`: the first French test in the Pacific, July 1966, its day and kind, against the chronology's "first H-bomb" of July 3; a primary record of the French test center.
- `cal.1966-11-03.laos`: Clarac's telegram on Kong Le's asking asylum at Bangkok (n.22; witness x.1966-11.clarac-telegram-on-kong-le-asylum): the place and day.
- Undated in the editor's notes 4, 13, 15, 24, 28, 29, 36, 37: d'Astier a "progressive" journalist; Auburtin's works on de Gaulle; Perroux's standing; Dansette on the ORTF program committee; Levy-Solal the family's doctor; Charles-Roux at *Elle* and *Vogue* and with Druon on *Les Rois maudits*; Conte a former deputy and secretary of state.
- Given names not in the volume: Dauge, Dlimi, Mondjo, Picquet, Tirant.
- No thread yet for Denmark (`cal.1966-10-04.france`); Dahomey, Togo, Upper Volta, Chad, the Central African Republic, Senegal, Niger, Cameroon, Madagascar, Gabon and Congo (Brazzaville) wait under Africa.
## FRUS Oct. 19-21, 1961 (frus-1961-10-7, Sonnet and Haiku readers, merged Dec. 23, 2026)
- The papers FRUS cites and no run has read are behind "To check:" in their entries and in the witness registry (the Athens, London, Belgrade and Tunis telegrams, the McGarr briefing notes, JCSM-731, the Steeves contingency paper).
- Bowles's separate report on the meetings of chiefs of mission at Lima and San José (XII, doc. 34), and the days of the meetings: `cal.1961-10-19.latin-america-2`.
- Taylor, *Swords and Plowshares*, 239, on the tour of Oct. 21 (no card): `cal.1961-10-21.vietnam`.
- The Nhu-Rostow talk, no record found (I, doc. 182 n.2): `cal.1961-10-19.vietnam-4`.
- The Special Group minutes of Oct. 20, Kennedy Library (X, doc. 268 n.0): `cal.1961-10-20.cuba`.
- XXI, doc. 179 n.3: Walmsley's telegram 601: `cal.1961-10-26.africa`.
- Bennett of the Athens embassy, and Rallis and Pipinelis of the cabinet (XVI, docs. 320-321, surnames alone): `cal.1961-10-19.greece`, `cal.1961-11-06.greece`.
- Bryant, Hyler, Freestone and Brig. Gen. La (I, doc. 179): `cal.1961-10-20.vietnam-2`.
- "Kim," "Tran qui Buu," "Lt. Col. Thao," "Maitre Dzu," marginal notes of I, doc. 181, and "Durby": `cal.1961-10-20.vietnam-7`, `cal.1961-10-20.vietnam-6`.
## FRUS Jan. 29-31, 1964 (frus-1964-01-7, Sonnet and Haiku readers, merged Dec. 23, 2026)
- The telegrams, memoranda and reports FRUS cites and no run has read are behind "To check:" in their entries and in the witness registry.
- *Department of State Bulletin*, Feb. 24, 1964, 300-302, Bunker's statement to the OAS Council: `cal.1964-01-31.latin-america-panama-2`.
- Webb's interim report of Dec. 13, 1963, not found (XXXIV, doc. 22 n.3): `cal.1963-12-13.space`.
- The date of the grenade attack in Aden, which XXI, doc. 51, only recalls: `cal.1964-01-30.middle-east-6`.
- The date of the microwave beam on the Moscow embassy (X, doc. 8): `cal.1961.intelligence-6`.
- Whether the Attorney General's briefing of Jan. 28, 9:50 a.m. (XXXIII, doc. 448), was on Cyprus or on his Asian trip: `cal.1964-01-28.cyprus-4`.
- "Colonel Lam" (I, doc. 20): FRUS's editors take him to be Lâm Văn Phát: `cal.1964-01-29.vietnam-saigon-3`.
- "Wang" at Warsaw (XXX, doc. 10), "Wilson" at Saigon (I, doc. 20), "Richard Murphy" (XXI, doc. 222), "Assistant Secretary Johnson" (VIII, doc. 2): `cal.1964-01-29.china`, `cal.1964-01-30.vietnam-saigon`, `cal.1964-01-20.middle-east`, `cal.1964-03-30.economy`.
## FRUS Apr. 1-8, 1966 (frus-1966-04-1, Sonnet and Haiku readers, merged Dec. 23, 2026)
- XXVII, doc. 180: the memorandum on efforts to reactivate the ICC, not attached (NSF, Memos to the President, Rostow, vol. I): `cal.1966-04-02.cambodia`.
- XXXIII, docs. 75 and 80, and Mosher and Harr, *Programming Systems and Foreign Affairs Leadership*, 146-57, on the Hitch Committee: `cal.1966-06.transition-and-staff`.
- XXX, doc. 142, to which doc. 138 n.3 sends for Cline's own account of the talk with Chiang: `cal.1966-04-05.taiwan`.
- XXII, docs. 124 and 126, the Shah's and Johnson's letters that doc. 128 sends to: `cal.1966-04-07.middle-east-iran-arms`.
## Akten zur Auswärtigen Politik 1962, docs. 1-13 (aapd-1962-r01, Sonnet and Haiku readers, merged Dec. 23, 2026)
- Kroll, *Lebenserinnerungen*, 525-27, 537 f. (quoted in docs. 2 and 9), for Kroll's talks of Nov. 9 and Dec. 1961: `cal.1961-11-09.berlin-and-vienna`, `cal.1961-12-27.berlin-and-vienna`.
- FRUS 1961-63, XIV, 692 f. (Adenauer to Dowling, Dec. 18, 1961) and 727 (Rusk, Jan. 5, 1962), cited by the volume, not read: `cal.1961-12-18.west-germany-2`, `cal.1962-01-05.berlin-and-vienna-5`.
- Saliger's undated note on Smirnov's remarks of Dec. 19 (no. 1, 4 n.4), VS-Bd. 318 A: `cal.1961-12-19.west-germany`.
- The Soviet memorandum of Dec. 27, its text (DzD IV/7, 1211-22).
- Carstens, Drahterlass Nr. 4, Jan. 2, 1962 (no. 5, 48 n.4): content not printed, no entry yet; VS-Bd. 3489.
## FRUS documents of May 26-29, 1963 (frus-1963-05-8, Sonnet reader, merged Dec. 23, 2026)
### Foreign
- Kennedy's meeting with Wright, May 27 (cal.1963-05-27.taiwan-2): no record found by FRUS; the Appointment Book (Kennedy Library).
- The memorandum of the President's May 29 talk with the NATO ministers (cal.1963-05-29.europe-and-the-alliance): Central Files, NATO 8-2.
- Telegrams 1799 and 1150 (Laos, May 29), 1035 and 1012 (Afghan-Pakistani talks), Madrid 1224 (cal.1963-05-22.spain): not printed; Central Files.
- The Afghan-Pakistani joint communiqué, planned for May 29 or after (cal.1963-05-28.afghanistan-2): a press or Department record of its issue.
- The von Hassel interview, *Frankfurter Allgemeine Zeitung*, May 24, 1963 (cal.1963-05-28.europe-and-the-alliance-8): the paper itself.
- David Halberstam, *New York Times*, May 29, 1963, 5 (cal.1963-05-29.vietnam-saigon-5): TimesMachine.
- Johnson to Taylor, May 28 (cal.1963-05-28.korea): five pages not declassified; DEF 15 S KOR-US.
### National
- NSAM 247's answers and the June 16 McNamara-Rusk memorandum (cal.1963-06-16.spain): Lot 72 D 316.
## Dva tsveta vremeni, vol. II, pp. 165-231, 386-439, 514-576 (dva-2a, 2b, 2c, Sonnet readers, merged Dec. 23, 2026)
### The Soviet Union
- cal.1962-04-18.soviet-union-agriculture-2: the draft cites an interview in which Kennedy told an American journalist the US might use nuclear weapons first (II, 183-84), undated. From memory, unchecked: Stewart Alsop, *Saturday Evening Post*, late March 1962. Look in that issue and the press conferences after it.
- cal.1963-03-25.soviet-union-agriculture: comment 33 (II, 761) dates Korolev's attached note Sept. 19, 1963, after Khrushchev's note of Mar. 25. Look in RGANI, f. 52, op. 1, d. 357, ll. 101-11.
- Brodsky's trial and Khrushchev's promotion of *One Day in the Life of Ivan Denisovich*, named by the editors with no year of their own (II, 439).
- cal.1963-06.soviet-union-space: the launch day of Vostok-5 (II, 765).
- Whether *Pravda* printed the Murmansk and Arkhangelsk speeches of July 1962 and the Apr. 12, 1961 resolution.
- cal.1962-11-27.soviet-union-culture: Romm's explanation to the Central Committee, RGANI, f. 5, op. 55, d. 51, ll. 10-21, not held.
- cal.1962-12-01.soviet-union-leadership: the Manège visit in [[w.gerchuk-krovoizliyanie-v-moskh-ili]], not read.
- Ukraine and Belorussia zonal conferences of 1961-62 (II, 775): the Minsk conference of Byelorussian farm workers (cal.1961.soviet-union-agriculture) has no day; RGANI, f. 52, op. 1, dd. 325 ff., or the Minsk press.
## Dva tsveta vremeni, vol. II, pp. 576-757 (dva-2d, 2e, 2f, Sonnet readers, merged Dec. 23, 2026)
### The Soviet Union
- cal.1961-05.soviet-union-culture: comment 97 (II, 774) has Kerbel's Marx monument unveiled in May 1961; from memory, unchecked: October 1961. Look in Pravda or Keesing's.
- cal.1962-12-17.soviet-union-culture-5: whether the Leger exhibition opened at the Pushkin Museum on Dec. 29, 1962 (Sovetskaya kultura or Pravda, Dec. 30).
- cal.1963-02-18.soviet-union-culture: the meeting for which the February 1963 drafts were dictated, its day and what Khrushchev delivered (from memory, unchecked: Mar. 7-8, 1963). Look in Pravda and this volume's notes.
- Apparat TsK KPSS i kul'tura, 1958-1964 (Moscow, 2005), 587, on Yevtushenko abroad (cal.1963-01-08.soviet-union-culture): not held.
- cal.1962-08-23.soviet-union-leadership: Prezidium TsK KPSS, I, 259, cited by the editors and not read.
- cal.1962-07-24.soviet-union-leadership: the printing in Istochnik, 2003, no. 6, 139-47, not read.
- cal.1963-07-18.soviet-union-leadership-2: RGANI, f. 52, op. 1, d. 346, ll. 167-75, the letter on the 1964-65 and 1966-70 plans (II, 777 n.20), not held.
- cal.1964-03-27.soviet-union-agriculture: RGANI, f. 52, op. 1, d. 362, ll. 134-35, the draft on liquid fertilizers (II, 777 n.24), not held.
- The reference comparing the Japanese and Dutch urea plants, attached to the note of Sept. 22, 1964, and not in the file (II, 746).
### H. Res. 789, Rules, June 30, 1964 (Dec. 23, 2026; notes/book-checks/rules789-sonnet.md)
- The executive sessions of June 30, 1:42-1:50 and from 5 p.m. (`cal.1964-06-30.civil-rights-bill`): not printed in the hearing; Whalen cites a transcript in the National Archives.
- McCulloch's comparative analysis of the House and Senate bills and the *Chicago Tribune*'s page setting out the Senate's changes (the hearing, 16; `cal.1964-06-30.civil-rights-bill-17`, `-18`): neither held.
- Smith's House floor amendment that McCulloch would back only if openly offered (`cal.1964-02-10.civil-rights-bill`, a Check): the day and the amendment; the Record, Jan. 31-Feb. 10.
- The Rules Committee members' protest at the wheat-cotton procedure (`cal.1964-04-08.farm`, a Check): the day; the Record and the Rules minutes, Mar. 24-Apr. 8.
### *Legislative History of Titles VII and XI* (Dec. 23, 2026; notes/book-checks/leghista-sonnet.md, leghiste-sonnet.md)
- cal.1961.jobs-and-wages-7: the Colorado court ruling in Green v. Continental Airlines (2159); the source gives the ruling but not its date. Look: the Colorado reports and 372 U.S. 714.
- cal.1961.jobs-and-wages-7: a northern commercial and industrial association's study of businessmen's experience of State laws, in the committee's files (2159); date and title not given.
- cal.1961.jobs-and-wages-6: the dates of the hearings and of each witness's testimony on H.R. 10144 (2155-59). Look: the printed hearings, 87th Cong.
- cal.1962-02.jobs-and-wages: seven States' amendments adding age to their fair employment laws, and the Labor Department's study of their effect (2161); the source dates neither.
- cal.1964-04-08.jobs-and-wages: the day the Senate Labor Committee reported S. 1937 (9, 3010). Look: S. Rep. 88-867.
- cal.1964-04-10.civil-rights-bill-4 (pending): Robertson's speech of Apr. 10 and Douglas's reply, told from Robertson's account of May 4; read 110 Cong. Rec. from 7513.
- The May 4 speech (pp. 3447–52) prints no name for its speaker; he calls the junior Senator from Virginia himself, so the lines give Robertson, with a Check. 110 Cong. Rec. 9917–19 would settle it.
- pp. 3381–82: no name is printed; the text runs on from Johnston's reading on p. 3380, so the line gives Johnston, with a Check; the Record's page is not given.
- p. 3396, the passage on New York: no name is printed before the next Thurmond heading; given to Talmadge, with a Check. 110 Cong. Rec. 8649–57.
### *Legislative History of Titles VII and XI*, pp. 3061-3257 (Dec. 23, 2026; notes/book-checks/leghistb-sonnet.md, leghistc-sonnet.md)
- cal.1963-04-22.civil-rights-bill: rests on the account in Wirtz's memorandum; 372 U.S. 714 not opened.
- 110 Cong. Rec. not opened for any speech reprinted on these pages.
- cal.1964-03-05.civil-rights-bill: the date of Bryant's decision (Feb. 26 or Mar. 5, 1964). Look: the decision, FEPC No. 63 C-127, or the Chicago papers.
- cal.1964-05-25.civil-rights-bill-4: the first names of the acting chairman (R. I. Myers in the transcript, Robert Myers in the Tribune) and of Aderman (Maurice; Morris in the Tribune).
- cal.1964-01-15.civil-rights-bill-4: the text of Hill's Senate speech of Jan. 15, 1964, known through Clark and Reuther.
- The Senate Employment and Manpower subcommittee hearings, 1963 (cal.1963-07-29.civil-rights-bill, cal.1963-07.civil-rights-bill-3; Spitz July 29, the p. 134 table, Pitney-Bowes at p. 210): days and names.
- Haynes Johnson's "The Negro in Washington", *Washington Star*, about 1961 (cal.1961.press-and-broadcasting-2): the parts' dates.
- The first fair-employment bill with an age clause reported by House Education and Labor (Pucinski; cal.1964-02-08.civil-rights-bill-9): the year.
- cal.1964-02-08.civil-rights-bill-31: the day of Johnson's prayer-meeting remark on church and state (Bennett of Florida, Feb. 8, "several days ago").
- The President's Commission on the Status of Women, *American Women* (1963), p. 30: not read.
## Legislative History of Titles VII and XI, pp. 3258-3372 (leghistd, merged Dec. 23, 2026)
- The date of the governors' "Third Annual Conference" (Clark's list, 3344; Senate hearings, p. 287): cal.1964-04-08.civil-rights-bill-79.
- The date of McCulloch's letter to Representative May (110 Cong. Rec. 2542; 3370).
- Arthur Krock's New York Times column Fountain quotes (3368): date and text.
## FRUS documents of Nov. 3-5, 1961 (frus-1961-11-2, Sonnet reader, merged Dec. 23, 2026)
### Foreign
- FRUS 1961-63, XIX, doc. 56: cites "Telegram 262 from Tunis" and Afghan and Pakistani telegrams unread (witnesses, "not held"; cal.1961-11-02.afghanistan-3).
- Galbraith, *Ambassador's Journal*, 246-47 (cited by FRUS 1961-63, I, doc. 215): a work of the span with its own dated entries; whether the series holds it (cal.1961-11-06.south-asia).
### National
- Gromyko's answer to Thompson's approach, awaited by FRUS 1961-63, XIV, doc. 203 (cal.1961-11-03.berlin-and-vienna-5).
## FRUS documents of Nov. 6-7, 1961 (frus-1961-11-3, Sonnet reader, merged Dec. 23, 2026)
### Foreign
- Kennedy's letter of Nov. 2 to Ayub (recalled in cal.1961-11-06.afghanistan): FRUS 1961-63, XIX, doc. 55; no calendar entry found under Nov. 2.
- Galbraith, *Ambassador's Journal*, 248 (cited by FRUS 1961-63, I, doc. 218 n.1), on the Nehru talk (cal.1961-11-07.south-asia): not read.
### National
- The Mason report of 1960 (cal.1961-11-06.foreign-aid): its date and title.
- "Jordan" at Rusk's meeting of Nov. 6, taken as William J. Jorden (cal.1961-11-06.vietnam-7): Rusk Appointment Book, Johnson Library.
## FRUS documents of Nov. 8-9, 1961 (frus-1961-11-4, Sonnet reader, merged Dec. 23, 2026)
### Foreign
- Kroll, *Lebenserinnerungen*, 524-535, and Grewe, *Rückblenden*, 516-518: for what they add on Kroll's talk, Grewe's recall and the discussions at Bonn, whose days FRUS 1961-63, XIV, doc. 210 does not give; the AAPD for the day of the talk (cal.1961-11-09.berlin-and-vienna-8).
### National
- Lemnitzer's journal, L-419-71, for the State meeting of Nov. 7 (cal.1961-11-07.vietnam-15).
- Taylor's account of the Norstad meeting and summaries of Norstad's Pentagon talks of Nov. 6-7, Taylor Papers, Box 37 (cal.1961-11-07.berlin-and-vienna-7).
- The seven lines not declassified in FRUS 1961-63, XIV, doc. 205, item 4.
- Bell's budget memorandum on atmospheric testing: not found by FRUS's editors (VII, doc. 94 n.1; cal.1961-11-09.testing).
## FRUS documents of Nov. 10-13, 1961 (frus-1961-11-5, Sonnet reader, merged Dec. 23, 2026)
- cal.1961-11-13.vietnam-15: Wheeler's memorandum to Lemnitzer on carrying out the draft, its date not given in the note (United States-Vietnam Relations, 1945-1967, Book 11, 368-99; FRUS I, doc. 247 n.3).
- cal.1961-11-12.vietnam-2: the copy of SNIE 10-4-61 Rostow marked for Kennedy, not found (FRUS I, doc. 238 n.2).
- cal.1961-11-10.afghanistan: Merchant's memorandum to Rusk of Nov. 11, not found (FRUS XIX, doc. 61 n.1).
- cal.1961-11-13.japan: Tokyo's telegram 1349, its date (Oct. 29) only in the file number 411.9441/10-2961, on the delegation's major issues, not printed (FRUS IX, doc. 232 n.3).
## FRUS Feb. 7-8, 1964 (frus-1964-02-2, Sonnet and Haiku readers, merged Dec. 23, 2026)
- The telegrams, memoranda, recordings and letters the footnotes name, all unread: registered as witnesses and behind "To check:" in their entries.
- Congressional Record, Feb. 7, 1964 (Senate): Mansfield on Guantánamo and Kuchel's support: `cal.1964-02-07.cuba-6`.
- *Department of State Bulletin*, Mar. 23, 1964, 446-448: Khrushchev's letter on Cyprus and Johnson's reply, whose day no source read gives: `cal.1964-02-07.cyprus-5`.
- Documents 228, 241 and 287 of the volumes, cross-referenced by XXXII, docs. 232, 238 and XXXIII, doc. 288, not in the copy read.
- The French announcement of Feb. 7 of the truck deal with Cuba and its terms: `cal.1964-02-07.cuba-11`.
- Britain's request on Aden in "recent US-UK talks" (XXI, doc. 52), not dated: `cal.1964-02-07.middle-east`.
- Whether Ball's talk with Kyprianou of XVI, doc. 8, was on Feb. 8 or 9: `cal.1964-02-08.cyprus-6`, `cal.1964-02-09.cyprus`.
- XXXIII, doc. 456, dates Sandys's talk with Kyprianou Feb. 5; the entry's other Check is open: `cal.1964-02-05.cyprus-3`.
- Mau, Diem's old Foreign Minister "back in the same job" (I, doc. 37 and n.3): `cal.1964-02-07.vietnam-saigon`.
### Names not settled
- Oanh at Finance (I, doc. 37): `cal.1964-02-07.vietnam-saigon`.
- "Howard", "Jackson", "Thomas" and John Kelly at the Sulky meeting (XI, doc. 6 n.3): `cal.1964-02-07.testing`.
- Iraq's Prime Minister, not named (XXXIV, doc. 177): `cal.1964-02-07.iraq`.
### Other
- Mengzi (I, doc. 37) has no gazetteer key: `cal.1964-02-07.vietnam`.
- Lowenfeld to Ball on Iraq petroleum, Oct. 24, no year given (XXXIV, doc. 177 n.4).
## FRUS Feb. 13-14, 1964 (frus-1964-02-4, Sonnet reader, merged Dec. 23, 2026)
- cal.1964-02-13.vietnam-congress (I, doc. 43) and cal.1964-02-14.vietnam-3 (doc. 44): the Policy Planning Council's draft report and table of contents, State, S/P Files, Lot 70 D 199, Vietnam. Rusk Appointment Book, Johnson Library, for the meeting of Feb. 14.
- The U-235 entries of Feb. 11 to 14: Seaborg, Journal, VII, 363–400.
- The Erhard entries of Feb. 13: McGhee, At the Creation of a New Germany, 138–39; telegrams 2883 and 2885 from Bonn.
- The Kashmir entries of Feb. 13: telegrams 1529 and 1530 from Karachi, Feb. 14.
- cal.1964-02-14.japan (Reischauer to Hilsman): two pages not declassified.
- cal.1964-02-13.defense-3 (NSAM 283): the texts of NSAMs 131 and 163.
### Names not settled
- "Curtis" (with Timmons), "Davidson", Raymond's full name (XXXII, doc. 326); "Dean" with Rusk on Feb. 14 (XVI, doc. 14).
## FRUS Feb. 15-19, 1964 (frus-1964-02-5, Sonnet reader, merged Dec. 23, 2026)
- XXXIII, doc. 464: the questions and answers of Ball's background briefing, Feb. 18, not printed (cal.1964-02-18.cyprus).
- XXXI, doc. 522: the estimate's last section, "The Outlook for the Leoni Administration," left out of the print, cited in the document (cal.1964-02-19.latin-america-venezuela).
- *Department of State Bulletin*, Feb. 10 and Mar. 16, 1964: Alexis Johnson's Jan. 20 speech and Rusk's Feb. 27 news conference (cal.1964-01-20.middle-east-2, cal.1964-02-27.cuba).
- Komer, "The UAR/Israeli Missile Problem," cited in XVIII, doc. 13 as attached, not printed (cal.1964-02-15.israel; witness row).
- State's paper on Portuguese African Territories, cited in XII, doc. 149 n.2 (cal.1964-02-18.africa-3; witness row).
- Tokyo telegrams 2390 and 2400 on the ROK-Japan settlement, cited in XXIX, pt. 1, doc. 337 n.3.
### Names not settled
- "WW", who opens the GATT agriculture committee at Geneva, Feb. 18; the telegram gives initials only (cal.1964-02-18.trade; FRUS 1964-68, VIII, doc. 228).
## FRUS Feb. 20-21, 1964 (frus-1964-02-6, Sonnet reader, merged Dec. 23, 2026)
- I, doc. 50: the CAS team's third appraisal, another reader's; compare its figures with Harkins's (cal.1964-02-21.vietnam-macv).
- The discussion paper attached to the record of the Cuba meeting, not printed (Johnson Library, NSF, Country File, Cuba, OAS Resolution, Vol. II) (cal.1964-02-21.cuba-4).
- FRUS 1961-63, XII, Microfiche Supplement, Mexico: the memorandum on Colorado River salinity, cited by XXXI, doc. 346 n.5 (cal.1962-06-29.latin-america).
- *Public Papers* 1963-64, II, 1117-1122: Johnson at Chamizal, cited by XXXI, doc. 346 n.3 (cal.1964-09-25.latin-america).
- *Public Papers* 1963-64, I, 81-83: the Johnson-Goulart letters, for their days and words (cal.1963-12.latin-america-brazil).
- *Public Papers* 1963-64, I: Johnson's and López Mateos's remarks at Los Angeles, Feb. 21, beyond the Vietnam passage (cal.1964-02-21.vietnam).
## FRUS Feb. 22-25, 1964 (frus-1964-02-7, Sonnet reader, merged Dec. 23, 2026)
- The Saturday Evening Post column by Stewart Alsop saying Hilsman opposed attacks on the North (cal.1964-02-24.press-and-broadcasting): issue and day. Where to look: the magazine, Feb. 1964.
- The Saigon stadium bombing in which Americans were killed and wounded (mentioned in I, 59): a search of February's entries for the stadium found none. Where to look: FRUS 1964-68, I; the Saigon press of Feb. 1964.
- cal.1964-02-24.cyprus-5: what U.N. doc. S/5554 (Feb. 15) prints; FRUS calls it the Thant Plan's text, though cal.1964-02-15.cyprus has Britain going to the Council that day. Where to look: the Security Council's documents.
- NSAM 256 is July 31, 1963 in XXVIII, 5 and July 30 in an existing witness row (x.1963-07-30.nsam-256-july-30-1963). Where to look: the NSAM itself.
- cal.1964-02-21.syria: the day and words of Hafiz's statement on shelling Israeli installations. Where to look: the Damascus press and FBIS.
- FRUS 1964-68, I, doc. 62 (an editorial note) prints the year of William Bundy's appointment as 1966.
## FRUS Feb. 26 and 27, 1964 (frus-1964-02-8, Sonnet reader, merged Dec. 23, 2026)
- FRUS 1961-63, XVI, docs. 15 (Davis's talking paper on Hungary) and 23 (Manescu and Rusk) (cal.1962-10.hungary, cal.1963.romania).
- FRUS 1961-63, XX, pp. 95-98: Nkrumah and Kennedy (cal.1964-02-26.ghana-5).
- FRUS 1961-63, IX, pp. 733-40: the Export Control Review Board (cal.1963-08-15.trade, cal.1963-09-19.trade).
- FRUS 1964-68, XXIV, doc. 245: Ribeiro's call on Johnson (cal.1964-03-11.ghana).
- Airgram A-212 from Bucharest, Feb. 28, 1964: Crawford's full report (cal.1964-02-24.romania).
- *Documents on Disarmament, 1964*, pp. 53-55: the Polish plan (cal.1964-02-24.testing).
- *Department of State Bulletin*, Mar. 16, 1964: Rusk's press conference of Feb. 27 (cal.1964-02-27.cuba).
## FRUS Nov. 14-16, 1961 (frus-1961-11-6, Sonnet reader, merged Dec. 23, 2026)
### Sources not reached
- Clifton's memorandum of Dec. 14 to Lemnitzer (cal.1961-12-14.vietnam-2); the Special Group minutes of Nov. 22 (cal.1961-11-22.congo); Kennedy's reply of Nov. 21 to Macmillan, Lot 66 D 204 (cal.1961-11-21.testing).
- *Department of State Bulletin*, Dec. 4, 1961, 918-22: Rusk's news conference of Nov. 17 (cal.1961-11-17.vietnam-3).
- Salinger, *With Kennedy*, 199-200, on the Adzhubei interview (cal.1961-11-13.soviet-union).
## Akten zur Auswärtigen Politik der Bundesrepublik Deutschland 1961, nos. 115-140 (aapd-1961-4, Sonnet and Haiku readers, merged Dec. 23, 2026)
### Not held
- Kroll, *Lebenserinnerungen*, 483-87, and *Chruschtschows Westpolitik*, III, 135-51 (the Gagra talk; [[w.aapd-1961]], no. 124, 562 n.3).
- Grewe, *Rückblenden*, 464-68, and FRUS 1961-63, XIV, doc. 18 (no. 134, 593 n.2).
- FRUS 1961-63, XIV, doc. 23; Microfiche Supplement, docs. 1 and 64; DDF 1961, I, 531-35, 578-80, 592-95 (the three powers' planning and the Oslo talk; no. 137, 607 n.2, 608 n.5).
- DzD IV/6, 550 (Khrushchev to Lippmann; no. 139, 617 n.5).
- *The Times*, May 2, 1961, 13, "NATO Under Fire From Inside" (no. 132, 588 n.9).
- Carstens's minute StS 22/61 of Apr. 20 and Ritter's note of May 3 (no. 127, 574 nn.2-3); Grewe's telegrams 991 (May 2) and 1105 (May 17) (no. 137, 607 n.3); Brentano's Drahtbericht 64 from Oslo (no. 139, 617 n.4). Known from the edition's notes only.
### For a later run
- The day of the American-Soviet agreement to resume the Ten-Nation Committee on July 30 (no. 140, 623 n.7; Dok. 83, n.16): the disarmament entries of Mar. 30 may take it.
- [[w.aapd-1961]], nos. 141-142 (the sessions of May 9 at Oslo; no. 140, 630 n.33).
- [[w.aapd-1961]], no. 126 (Jansen on Portugal, Apr. 28): only its note 20 is told (`cal.1961-05-03.west-germany`).
- [[w.aapd-1961]], no. 133 (Duckwitz against aid to Israel): only its notes 14-15 are told (`cal.1961-05-06.west-germany`, `cal.1961-05-23.west-germany`).
- *Auswärtiger Ausschuß 1957-1961*, 1197-1201 (the secret sitting of Apr. 27; no. 124, 565 n.15): check the card before citing.
## Documents diplomatiques français 1960, tome I, nos. 141-149 (ddf-1960-1e, merged Dec. 23, 2026)
### Not held
- Unprinted: the Moscow telegrams of Mar. 31, Apr. 1, 5, 22 and June 16 (no. 148 nn.), the NATO mission telegrams 173, 195 and 211 (no. 149 nn.), the instruction of Mar. 29 to Tunis (no. 141 n.3): witness rows filed.
- The book on Khrushchev's visit to France and its title (no. 148, 406 n.2).
### To settle
- `cal.1960-04-02.europe-and-the-alliance-france`, `cal.1960-04-02.france-5`: the writer and day of the margin notes on the atomic accord as filed (no. 146, 401 nn.1-2, 402 n.1).
- `cal.1960-04-01.guinea`: the day of the Guinean money reform and of the Community states' protest on coffee (no. 146, 391; "a month ago", "a few days ago").
- `cal.1960-03-28.europe-and-the-alliance-france` and `-2` ("no meeting of minds in the first conversation" on Germany): the French record has no Germany talk on Mar. 23, so the first conversation on Germany is Mar. 24's.
- `cal.1960-04-03.europe-and-the-alliance-france`: the day of the communiqué (the volume prints it dated Apr. 2, no. 146, 396; FRUS 1958-60, IX, doc. 122 n.3 gives Apr. 3).
## *Cankao xiaoxi*, Feb. 9 and 10, 1960 (patch `2026-12-23-ckxx-1960-02-09-sonnet`; merger's copy, Dec. 23, 2026)
- Eisenhower's remarks at the Veterans of Foreign Wars building, Public Papers 1960-61, not read: `cal.1960-02-08.white-house`.
- The House Appropriations defense subcommittee hearings, fiscal 1961, not read: `cal.1960-02-08.defense-2`, `cal.1960-02-08.defense-3`, `cal.1960-01-29.defense-3`.
- The House Science and Astronautics Committee hearing, not read: `cal.1960-02-03.defense-7`.
- The Committee on Un-American Activities' annual report, not read: `cal.1960-02-07.antisubversion`.
- Chinese-only forms carried in pinyin with a Check (Wikipedia or Wikidata matching not done): Moorman, Bohannon (surgeon), Lessing, the Toronto and auto-contract names, the Burmese ministers and National United Front leaders.
- `sources/people.yaml` and the tree hold both `sekou-toure` and `toure-ahmed-sekou` for one man: `cal.1960-01-30.guinea`.
## *Cankao xiaoxi*, Feb. 11 and 12, 1960 (patch `2026-12-23-ckxx-1960-02-11-sonnet`; merger's copy, Dec. 23, 2026)
- Herter's news conference of Feb. 8, the transcript in the *Department of State Bulletin*, not read: `cal.1960-02-08.berlin-and-vienna-3`.
- The publication day of Suzanne Labin's book (Feb. 12, 4; original French title not checked): `cal.1960-02-12.china-foreign`.
### Figures
- The Secretary and Chief of Staff of the Air Force backing Power are not named (Feb. 11, 3; House testimony published Feb. 8): `cal.1960-02-08.defense-6`.
- Nehru's Lok Sabha figures sum to about 1.2 million rupees against the headline's 120,000 (Feb. 12, 4; Lok Sabha debates, Feb. 9): `cal.1960-02-09.india-4`.
- The author of the Senate Foreign Relations Committee's Africa study, not named on the page; the reader remembers, unchecked, that Northwestern's head of African studies was Melville Herskovits: `cal.1960-02-01.africa-3`.
## The Ideological Commissions book, printed pp. 222–383 (ideol-1, Dec. 23, 2026; [[w.ideologicheskiye-komissii-tsk-kpss]])
- Unpublished speeches of the Dec. 24 and 26, 1962 sittings: Govorov (cal.1962-12-24.soviet-union), Starikov and Kazakova (cal.1962-12-26.soviet-union): RGANI f. 72, op. 1, d. 3, as the book's footnotes give the leaves.
- p. 255 and n.2: the propaganda resolution is given as of Dec. 30, 1959, and as Jan. 9, 1960 (cal.1960-01-09.soviet-union-17): check against the CPSU resolutions volume.
- p. 236 n.: the Secretariat date of the book-trade resolution is printed as May 31, 1961, beside a 1960 publication (cal.1960-05-31.soviet-union): check against the archive list.
- *Voprosy ideologicheskoi raboty* (Moscow, 1961), 293–95: the text of the Smena resolution of Jan. 6, 1960 without items 3–6 (cal.1960-01-06.soviet-union-10): not held.
- p. 376: Ilyichev's "recently adopted" cinema resolution (cal.1962-12-26.soviet-union-20): not the Mar. 6, 1963 one of note 57; note 44's of 1962 is likely.
- p. 379 n.25: the Polytechnic Museum poetry evenings resume "in the 1960s": wanted, a source dating it.
- p. 375: Stravinsky's visit to Leningrad (cal.1962-12-26.soviet-union-19): wanted, its day.
- p. 353: the Moscow group at Leningrad the stenogram names "Андрей Никонов, Бюргер" (cal.1962-12-26.soviet-union-8) is not identified.
- Press pieces dated from the book's notes and not read: Katsman, *Pravda*, Dec. 16, 1962; Averchenko's feuilleton, *Pravda*, Dec. 21; Bogoslovsky and L'vov, *Komsomol'skaya pravda*, Nov. 2; Kassil, *Pravda*, Nov. 18; the young people's letter, *Komsomol'skaya pravda*, Dec. 21.
## The Ideological Commissions book, printed pp. 384–525 (ideol-2, Dec. 23, 2026; [[w.ideologicheskiye-komissii-tsk-kpss]])
- Unprinted speeches and the Jan. 24, 1964 papers (not in the TsKhSD fund, 459 n.): RGANI f. 72, op. 1, d. 16 (Nov. 27–28, 1963), d. 20 (the draft speech and memorandum; "Iskusstvo i narod"), d. 25 (the unedited stenogram of May 1964).
- The day of Ilyichev's June 1963 plenum report (cal.1963-06-21.soviet-union; 457 n.3 gives June 21, the plenum sat June 18–21): the plenum stenogram.
- *Pravda*, Nov. 20 and 27 and Dec. 1, 1963 (457–58 notes): not read.
- *Oktyabr'*, 1963, no. 2 (Zubkov on Tovstonogov's *Gore ot uma*); the Secretariat decision of May 14, 1963 on the Literary Institute (458 n.23); Hardy in *Ogonek*, 1963, no. 43, and *Teatr*, 1963, no. 5: not held.
- The ban on the film *Prinimayu boy* (Mikaelyan), said on Nov. 28, 1963 to be days old: the body and date.
- The Warsaw theatre congress of Surkov's account (439–445): the International Theatre Institute's record.
- Rozov's *Dorogi* at the Mossovet Theater with the minister Popov (409) and Panfyorov's one staged play (425): no year given.
- Films named at the sittings and not dated: Karl Formen's *Pobediteli* (1963), the *Fitil'* journal.
## Buchanan, The Greatest Comeback, pp. 1-161 (b18-buchanan-1, merged Dec. 23, 2026)
- The witnesses of pp. 48-97 (Broder, Oct. 21, 1966; Wicker's Washington story; Schlesinger's essay; Nixon's "If Mob Rule Takes Hold"): to read.
- Broder, Washington Post, Sept. 7, 1966, against the Herald Tribune's Aug. 25 account (cal.1966-08-24.republican-party).
- Romney-Goldwater letters in the New York Times (cal.1967-11-28.republican-party-2).
- John Whitaker's reminiscences, for Nixon's lecture on the plane (p. 34).
Undated in the book, for another source:
- Nixon's gossip and the senator stories told before Pat and Tricia Nixon (p. 109); "Don't send me a problem without sending me the solution" (p. 149); "Or am I wrong?" (p. 140).
- Buchanan and Anderson with Friedman, McCracken, Burns and Greenspan; Crane's regular calls (pp. 137-138).
- McCarthy to Buchanan on a citizen's three duties (p. 147); Kissinger, by Haig, "Nixon's gone mad" (p. 137); Reagan's remark on Capote (p. 144); Pegler on Pearson (p. 143).
- Kempton on Nixon and Eisenhower, "part of my youth" (p. 158); Navasky on New York intellectuals; Nixon and Keyes; Nixon's habits toward Jews, Catholics, gays, professors (pp. 154-156).
- Nixon's appointments of Stein and Burns (p. 154): the dates from the record.
- Nixon's eulogy of Mar. 30, 1969, and Eisenhower's death: the Public Papers.
- "Loyalists he knew were gay" (pp. 155-156), a trait with no date.
## FRUS Oct. 22-25, 1961 (frus-1961-10-8, Sonnet and Haiku readers, merged Dec. 23, 2026)
- The telegrams, memoranda and letters FRUS cites and no run has read are behind "To check:" in their entries and in the witness registry.
- Libya's Prime Minister, not named (XXI, doc. 93): `cal.1961-10-20.africa`.
- "Deputy Fleiderer" (XIV, doc. 188): `cal.1961-10-24.berlin-and-vienna-4`.
- The U.S. political adviser at Berlin, not named (XIV, doc. 192): `cal.1961-10-17.berlin-and-vienna-2`.
## FRUS Feb. 1-6, 1964 (frus-1964-02-1, Sonnet and Haiku readers, merged Dec. 23, 2026)
- The telegrams, memoranda, recordings and letters the footnotes name, all unread: registered as witnesses and behind "To check:" in their entries; Herter's talk with Freeman and Ball of Feb. 5 has no record found (VIII, doc. 226 n.2): `cal.1964-02-05.trade`.
- Webb's four-page letter on space cooperation (XXXIV, doc. 22, read by another run): `cal.1964-02-04.space`.
- The GATT Ministers' decision that cereals, meats and dairy go into commodity agreements (VIII, doc. 226), not dated there: `cal.1964-02-06.trade-2`.
- The agenda and minutes of the Special Group (CI) of Feb. 7 (XXXI, doc. 72 nn.2, 4): `cal.1964-02-07.honduras-special-group`.
- Rusk's statement on Panama of Feb. 7, *Department of State Bulletin*, Feb. 24, 1964, 274-75: `cal.1964-02-07.latin-america-panama`.
- Whether Sandys's talk with Kyprianou (XXXIII, doc. 452) is that of Feb. 3: `cal.1964-02-05.cyprus-3`.
- Whether Kohler's approach to Gromyko "in November" (XXXIV, doc. 63) is the talk of Dec. 3: `cal.1963-11.space`.
- IX, doc. 200, prints "Buddy" for the man on the telephone; taken as McGeorge Bundy, whom the editors list and no Buddy: `cal.1964-02-04.trade`.
## FRUS Apr. 9-18, 1966 (frus-1966-04-2, Sonnet and Haiku readers, merged Dec. 23, 2026)
- Ball to Johnson, Apr. 10, and Bator to Johnson, Apr. 11 and 12, 1966 (LBJ Library): `cal.1966-04-09.france-3`, `cal.1966-04-12.europe-and-the-alliance-2`.
- [1966 Pub. Papers 416-424], the joint statement of Apr. 15 (422-424): the statement's substance, for `cal.1966-04-14.latin-america-mexico`.
- *American Foreign Policy: Current Documents, 1965*, 483-484, the message to the USSR of Apr. 7, 1965: `cal.1965-04-07.west-germany`.
- XIII, doc. 149 (Wilson's letter to Johnson on the nuclear question), not on this list: `cal.1966-04-12.europe-and-the-alliance-2`.
- VIII, doc. 90, and the minutes of the principals' meeting of Apr. 19 (not found by FRUS): `cal.1966-04-18.economy`.
- IV, doc. 126 (Rusk to Johnson, Apr. 24): `cal.1966-04-24.vietnam`.
### Dates and facts not settled
- The days of Sadat's visit to the United States, of the Kuwaiti Ruler's stay in Cairo and of the Bunker mission to Yemen (XXI, doc. 399): `cal.1966-04-12.middle-east-yemen`.
- Whether the Canberra ministerial talks met at the end of June: `cal.1966-04-11.australia-new-zealand-4`.
- The day of Gromyko's warning to Rusk (XV, doc. 145): `cal.1966-04-13.west-germany-2`.
- The day of the Dutch ambassador's call on nuclear sharing (XIII, doc. 155): `cal.1966-04-11.europe-and-the-alliance`.
## FRUS Apr. 19-26, 1966 (frus-1966-04-3, Sonnet and Haiku readers, merged Dec. 23, 2026)
- X, doc. 113 (Thompson to McNaughton, the proposed exchange on control of nuclear weapons), not on this list, and the JCS memorandum of Feb. 26 (not found by FRUS): `cal.1966-04-19.testing-2`.
- 77 Stat. 857 and 80 Stat. 1018 (govinfo): `cal.1964-01-06.foreign-aid`, `cal.1966-10-15.foreign-aid`.
- *Documents on Disarmament, 1965*, 115-116: `cal.1965-04-29.testing`.
- Telegrams 3182 and 3188 from Moscow (the Mott case) and Embtel 2939 (Soldatov), cited by XIV, doc. 158: `cal.1966-04-18.soviet-union`.
- Goldberg's memorandum of Apr. 8 (not found by FRUS, XXX, doc. 141): `cal.1966-04-08.china-2`.
### Dates and facts not settled
- The day of Gromyko's speech at the Twenty-third Congress: `cal.1966-04.soviet-union`.
- The day C. K. Yen was elected Vice President: `cal.1966.taiwan`.

## FRUS Apr. 27-30, 1966 (frus-1966-04-4, Sonnet and Haiku readers, merged Dec. 23, 2026)

### Sources not reached

- The unprinted records behind "To check:" on this list's entries, with their rows in the witness registry.
- FRUS 1964-68, VIII, doc. 87 (the memorandum "Tax on Tourist Travel", date not given by doc. 92), and Humphrey to Fowler, Apr. 19, 1966 (not found by FRUS; perhaps Fowler Papers, Box 46): `cal.1966-04-29.economy`.
- X, doc. 99 (the August 1965 anti-submarine report): `cal.1966-04-28.defense`.
- XXIX, pt. 2, doc. 67 (Reischauer to Rusk, three pages not declassified): `cal.1966-04-27.japan`.
- XXV, doc. 326 n.2 (Rostow's memorandum of Apr. 26 on the Apr. 25 meeting), to settle whether `cal.1966-04-26.south-asia` is `cal.1966-04-25.pakistan-2`.

### Dates and facts not settled

- The day of the Arab defense ministers' meeting in Cairo (before May 13) and whether Nasser gave the May Day speech: `cal.1966-04-29.israel`.
- The day of the Ottawa consultations (May 16 or 17): `cal.1966-04-27.united-nations-3`, `cal.1966-04-28.united-nations`.
- The day of 303 Committee reference B (Document 157): `cal.1966-04-30.latin-america-dominican-republic`.

## FRUS May 1-5, 1966 (frus-1966-05-1, Sonnet and Haiku readers, merged Dec. 23, 2026)

### Sources not reached

- The unprinted records behind "To check:" on this list's entries, with their rows in the witness registry.
- The text of Nasser's May Day speech (and its place; the Cairo press, FBIS), XXI, docs. 266 and 401: `cal.1966-05-01.middle-east-yemen`.
- The body of NIE 60-66 (XXIV, doc. 1, not printed): `cal.1966-05-05.africa`.
- The dates of the Kuwaiti foreign minister's visits to Saudi Arabia and the UAR, and of the Saudi defense minister's visit to the U.S. (XXI, doc. 400): `cal.1966-04-30.saudi-arabia`.
- The Pope's English account of the Gromyko talk (XII, doc. 304 n.2: not found): `cal.1966-04-27.soviet-union`.

### Dates and facts not settled

- Whether Barnes or Adams saw Prime Minister Tell on May 1 (XVIII, doc. 287 n.2 against para. 2; telegram 665 from Amman): `cal.1966-05-01.jordan`.
- Adams's full name and Sir Roderick's surname (XVIII, doc. 287): `cal.1966-05-02.jordan-2`, `cal.1966-05-02.jordan-4`.
- The days of the military survey team's visit to Iran (XXII, doc. 133 n.3; the Komer Files): `cal.1966-03-22.middle-east-iran-arms`.
- The OAS committee's days at Panama (XXXI, doc. 39; the *Bulletin*): `cal.1966-02.latin-america`.
- Whether the Fisher letter to Kosygin was sent (XI, doc. 126): `cal.1966-05-02.testing-missile-talks`.

## FRUS reading list 1966-05-2 (frus-1966-05-2, merged Dec. 23, 2026)

### Sources not reached

- FRUS 1964–68, XXXII, doc. 172 (the 303 proposal on Balaguer), not in the reading that cites it: `cal.1966-05-05.latin-america-dominican-republic`.
- The sentence on Cuba omitted from the 303 Committee minutes (FRUS 1964–68, XXXII, doc. 173); to be found in the Johnson Library record of the committee.
- Madame Chiang's efforts in the United States (FRUS 1964–68, XXX, doc. 146), undated in the cable; FCT 9218 and 9219, "not found".
- The Hamilton–Bator report (FRUS 1964–68, XXXIII, doc. 75), referred to in doc. 74: not read.
- The covering memorandum under which Helms sent the CIA paper of FRUS 1964–68, IV, doc. 132: not in the copy.

### Dates and facts not settled

- Whether the 303 Committee met May 5 or May 9 (FRUS 1964–68, XXXII, doc. 173: the minutes' "held on May 9" against their date): `cal.1966-05-05.latin-america-dominican-republic`.
- Whether the Pakistani ambassador "Ahmed" is Ghulam Ahmed, and AID's Bill Hall is William O. Hall: `cal.1966-05-07.pakistan`, `cal.1966-05-09.civil-rights-the-executive`.

## FRUS reading list 1966-05-3 (frus-1966-05-3, merged Dec. 23, 2026)

### Sources not reached

- Johnson's "second Presidential letter" to Turkey's prime minister (FRUS 1964–68, XVI, doc. 232 n.4: not found), its date and text: `cal.1966-05-14.cyprus`.
- Turkey's aide-mémoire on Cyprus to the U.S. and Britain, and Britain's reply (FRUS 1964–68, XVI, docs. 230, 232): `cal.1966-05-14.cyprus`. Thant's four-power guarantee proposal (XVI, doc. 220 n.2).
- The German note to France on French troops (*American Foreign Policy: Current Documents, 1966*, 340–342): `cal.1966-05-13.europe-and-the-alliance-5`.
- McCoy, *The Politics of Heroin*, 293–294, and Stevenson, *The End of Nowhere*, 219, on Ma's removal: `cal.1966-05-14.laos`.
- Church's report to Johnson of May 19 (Johnson Library; XIII, doc. 163 n.3): `cal.1966-05-19.europe-and-the-alliance-2`.
- The records of McNaughton's and Yarmolinsky's talks with Blair (I-23466/66) and telegram 2122 to Manila (XXVI, doc. 331 n.2): `cal.1966-05-12.philippines-2`, `cal.1966-05-13.philippines`.

### Dates and facts not settled

- Which Senator Long agreed to serve on the veterans commission panel (XXVI, doc. 331): `cal.1966-05-12.philippines`.
- General Peterson's first name: `cal.1966-02.middle-east-iran-arms`.
- The hour Johnson saw Meyer on May 13: noon (Critchfield) or 1 p.m. (the Diary): `cal.1966-05-13.middle-east-iran-arms`.
- The day of Pearson's statement on China, "the other day" (XXX, doc. 149): `cal.1966-05-14.canada`.

## FRUS reading list 1966-05-4 (frus-1966-05-4, merged Dec. 23, 2026)

### Sources not reached

- The Hitch Committee's report to Rusk (FRUS 1964–68, XXXIII, doc. 99, not in the list): `cal.1966-05-23.transition-and-staff`.
- The British aide-mémoire of Thomson's Washington visit (XIII, doc. 168): `cal.1966-05-23.europe-and-the-alliance`.
- Acheson's memorandum (XIII, doc. 163): `cal.1966-05-18.europe-and-the-alliance-2`.
- The justification of the Iran sale, not printed (XXII, doc. 141 n.2): `cal.1966-05-21.middle-east-iran-arms-2`.
- The text of Zhou's four points (*American Foreign Policy: Current Documents, 1966*, 666; XXX, doc. 153 n.2): `cal.1966-04-10.china-leadership-4`.
- *Renmin ribao*, Mar. 29 and Apr. 6, 1966, as State quotes them (XXX, doc. 153): `cal.1966-03-29.china`, `cal.1966-04-06.china`.
- The Thompson–Dobrynin memoranda on the other subjects (S/AL Files, Lot 67 D 2; XIV, doc. 160 n.1): `cal.1966-05-19.soviet-union`.

## FRUS reading list 1966-05-5 (frus-1966-05-5, merged Dec. 23, 2026)

### Sources not reached

- Feldman's reports of April 1964 (FRUS 1964–68, XVIII, docs. 36 and 37): `cal.1964-04.israel`.
- Tehran telegram 1594, May 25, the detailed annual review (XXII, doc. 145 n.3): `cal.1966-05-24.middle-east-iran-arms`.
- Barbour's memorandum, airgram A-1000, May 27 (XVIII, doc. 293 n.3): `cal.1966-05-24.israel`.
- Gronouski's record, airgram A-877, May 30, and telegram 2071, May 26 (XXX, doc. 155 nn.2–3): `cal.1966-05-25.china-foreign`.
- Foster's Geneva cable, Disto 2210, "not found" (XI, doc. 131 n.2): `cal.1966-05-25.testing-npt`.
- Telegram 6902 to London, "not found" (XXXIV, doc. 46 n.2): `cal.1966-05-24.space-2`.
- Johnson's calls of Feb. 25 and Mar. 2 (IX, doc. 49 n.2; tapes 6502.07 and 6603.01; "6502.07" for a 1966 call looks a 1965 number): `cal.1966-02-25.foreign-aid`.
- Bowles's cable on India and the bomb (XXXIII, doc. 170): `cal.1966-05-25.transition-and-staff-nsc`.
- The Johnson Daily Diary, May 27 (XXXIII, doc. 171): `cal.1966-05-27.transition-and-staff-nsc`.

### Names and identifications

- "Lora" (PR), "Dean" and "Harding" (Warsaw), "Tasmin": who.
- XXXI, doc. 481 prints the hour as "20 p.m."; none set: `cal.1966-05-27.latin-america-peru`.
## CQ Weekly Report, Feb. 5, 1960 (Sonnet and Haiku readers, merged Dec. 23, 2026)
- CED, *Paying for Better Public Schools* (Feb. 1, 1960; CQ, 194): not read; `cal.1960-02-01.school-aid`.
- The National Planning Association study of U.S. and Latin American economic policies (CQ, 210): not read; `cal.1960-01-31.latin-america`.
- S. Rept. 1044, Senate Select Small Business Committee's annual report (CQ, 210): not read; `cal.1960-01-28.economy-2`.
- Joe T. Patterson, "attorney general of Georgia" by CQ, 211: the State whose attorney general testified; `cal.1960-02-01.voting-rights`.
## CQ Weekly Report, Feb. 12, 1960 (Sonnet and Haiku readers, merged Dec. 23, 2026)
- The Republican leaders' own words after meeting Eisenhower on Feb. 9 (CQ, 236, 240): the *New York Times*, Feb. 10, not read; `cal.1960-02-09.defense-6`.
- Pechman's and Hellmuth's views (CQ, 220-22) may be from the Ways and Means Tax Revision Compendium of 1959, outside the span; CQ gives no date: `cal.1960-02-12.economy-9`, `-10`, `-11`.
## CQ Weekly Report, Feb. 19, 1960 (Sonnet reader, merged Dec. 23, 2026)
- Church's letter of Jan. 8 to Herter on a test ban: not read (FRUS 1958-60, III, or the Church papers); `cal.1960-01-08.testing-2`.
- Hennings's memorandum to Senate Rules on law professors' views: not read (the committee's hearings); `cal.1960-02-19.voting-rights-7`.
- Blatnik's table of water-pollution grants (*Congressional Record*, Feb. 1960): not read.
## CQ Weekly Report, Feb. 26, 1960 (Sonnet reader, merged Dec. 23, 2026)
- Reports and studies the pages name, not read: H. Rept. 1280, 1281 and 1282; S. Rept. 1084 and 1095; Exec. Rept. 1 and 2 (86th Cong.); the New York City Bar committee's report on conflicts of interest (`cal.1960-02-22.transition-and-staff`); the University of Oregon study for Senate Foreign Relations (`cal.1960-02-11.latin-america-2`).
- CQ, 316, has the Thai visit begin June 20, the tree June 28: settle against the Public Papers; `cal.1960-02-17.thailand-3`.
## CQ Weekly Report, Mar. 4, 1960 (Sonnet reader, merged Dec. 23, 2026)
- The Congressional Record pages for the civil rights debate quotations CQ gives (Feb. 15-Mar. 3; CQ, 331-332) are not given in the issue.
- cal.1960-03-02.voting-rights: CQ's text (331) and its chart (374) differ on the Long tabling; the Record roll call would settle it.
- cal.1960-03-04.elections-1960-primaries-7: CQ, Mar. 18, 444, also reports one Morse district delegate and four self-pledged in Cleveland, for that issue's reading.
## CQ Weekly Report, Mar. 11, 1960 (Sonnet reader, merged Dec. 23, 2026)
- H. Rept. 1258, dated Feb. 9 by CQ, 428, against a Feb. 6 release: the report itself not read (the Serial Set); `cal.1960-02-06.press-and-broadcasting`.
- cal.1960-03-09.space-2: the House vote on H.R. 10809 is 399-10 at CQ, 400, and 398-11 at 432; settle from 106 Cong. Rec.
- cal.1960-03-11.congress-5: the Teamsters' outlay is $242,951.95 at CQ, 404, and $242,915.95 at 408; settle from the lobby reports as printed in the Congressional Record.
- cal.1960-03-02.welfare-2: H.R. 10388 (CQ, 421) is probably a misprint for 10838; the Record's list of bills introduced would settle it.
## CQ Weekly Report, Mar. 25, 1960 (Sonnet reader, merged Dec. 23, 2026)
- *Public Papers, 1960-61*: the export message and Eisenhower's other statements CQ reports at pp. 491-492, not read in the volume; cite there; `cal.1960-03-17.trade`.
## Akten zur Auswärtigen Politik 1962, run r02 (aapd-1962-r02, a Sonnet reader, merged Dec. 23, 2026)
- The "Poodle Blanket" paper and whom it was discussed with (`cal.1961-11-26.berlin-and-vienna`): Paul H. Nitze, *From Hiroshima to Glasnost*, 202-205.
- The talk with Messmer in New York, Nov. 29, 1961 (`cal.1961-11-29.berlin-and-vienna`): DDF 1961, II, 672-675.
- Stikker's weighted-vote idea of early 1961 (`cal.1962-01-23.europe-and-the-alliance-2`): Stikker, *Bausteine für eine neue Welt*, 386.
- Adenauer's letter to Macmillan of Jan. 22, 1962 (`cal.1962-01-22.berlin-and-vienna`): Adenauer, *Briefe 1961-1963*, 80.
- Strauss's visit of November 1961: Franz Josef Strauß, *Erinnerungen*, 357.
- The Bundestag's foreign affairs committee on the Soviet memorandum of Dec. 27 (`cal.1962-01-25.west-germany-2`): *Auswärtiger Ausschuss des Deutschen Bundestages 1961-1965*, I, 49-62.
- The Council of Jan. 17 and the White House talk of Jan. 18, 1962: FRUS 1961-63, XIII, 353-355, and XIV, 767 (XIV, doc. 273, notes on the Berlin meeting of Jan. 18).
## Documents diplomatiques français, 1962, I, run r03 (ddf-1962-1-r03, a Sonnet reader, merged Dec. 23, 2026)
- Buron, *Carnets politiques de la guerre d'Algérie* (1965), 191-235, and Malek, *L'Algérie à Évian* (1995), 211-30, on Les Rousses (DDF 1962, I, no. 65, 200 n.1): neither in the series; `cal.1962-02-12.africa-algeria-morocco`.
- DDF 1961, I, no. 286, and II, no. 54, on the Évian conference and the Lugrin talks (cited by DDF 1962, I, no. 65, 200 n.1), not read: `cal.1961-05-20.africa-algeria-morocco`, `cal.1961-07-20.africa-algeria-morocco`.
- Which Vance held Central African affairs at State in March 1962: the volume says Cyrus; FRUS 1961-63, XX, doc. 148 has Sheldon B. (persons list): `cal.1962-03-01.congo`.
## FRUS of Nov. 18-21, 1961 (frus-1961-11-8, merged Dec. 23, 2026)
- The unprinted records behind the new entries (`sources/witnesses/1961.yaml`): the unedited draft of the Kennedy-Adenauer memorandum, the Adenauer briefing and the 5 p.m. memorandum (Lot 65 D 366, CF 1994); Telegram 1517 from Moscow (`cal.1961-11-20.berlin-and-vienna-4`); the Silver memorandum (`cal.1961-11-17.vietnam-9`).
- The talks with Balaguer (FRUS 1961-63, XII, doc. 330, citing Martin, *Overtaken by Events*, 82-83): `cal.1961-11-20.latin-america-dominican-republic`.
- Whether Rusk's "November 18 press statement" on Finland (FRUS 1961-63, XVI, doc. 201, n.1) is his press conference of Nov. 17 (*Department of State Bulletin*, Dec. 4, 1961, 924): `cal.1961-11-18.finland`, `cal.1961-11-17.latin-america-dominican-republic-5`.
## FRUS Feb. 28 and 29, 1964 (frus-1964-02-9, Sonnet reader, merged Dec. 23, 2026)
- The unread records the footnotes cite (witness rows of this patch), above all Moscow telegrams 2690 and 2693 (cal.1964-02-28.soviet-union).
- FRUS 1964-68, XVI, docs. 15-20, on the Inonu-Papandreou plan (cal.1964-02-29.cyprus-2).
- The day of McCloy's vague word from Nasser that the UAR planned no extensive missile force (XVIII, doc. 22): McCloy's missions to Cairo (cal.1964-02-29.egypt-3).
- When CINCSTRIKE/USCINCMEAFSA was designated and CINCARIB redesignated USCINCSO; X, doc. 16 gives neither day (cal.1964.defense-2).
- The day of Johnson's approval of Bundy's memorandum, XIV, doc. 13 (cal.1964-02-29.space).
- cal.1963-10-17.space dates the General Assembly's resolution on weapons in orbit Oct. 17; XI, doc. 15 n.3 has Resolution 1884 adopted Oct. 18 (the identification "apparently"). Where to look: a third record.
## FRUS Mar. 1-3, 1964 (frus-1964-03-1, Sonnet reader, merged Dec. 23, 2026)
- The day of Wilson's talk with Rusk before Mar. 2 (XII, 227, n.5; `cal.1964-03-02.britain-3`): RG 59, Central Files 1964–66, POL 12 UK.
- The day of the Ball–Bundy telephone conversation on the trade conference (XXXIII, 290, n.2; `cal.1964-03-03.trade`): Ball Papers, Johnson Library.
- The day Stevenson made the statement on airlift for the Cyprus force (XXXIII, 475, n.3; `cal.1964-03-23.cyprus`): Department of State Bulletin, Mar. 23, 1964, 465–66.
- The day of Johnson's talk with Makarios "last year" (XII, 227, n.4; `cal.1964-03-02.britain`): FRUS 1961–63, XVI, doc. 263, against `cal.1962-08-30.middle-east-johnson-trip`.
- Who Chamberlain is at the Mar. 3 meeting (XI, 17; `cal.1964-03-03.testing`): Seaborg, Journal, vol. 8.
- Whether "General Phouma" in Rusk's message is Phoumi Nosavan (I, 64; `cal.1964-03-01.laos`).
- Telegram 870 from Phnom Penh is dated Mar. 3 in XXVII, 110, n.3, and Mar. 4 in XXVII, 111 (`cal.1964-03-03.cambodia-2`): Central Files, POL 27–13 CAMB.
## FRUS of Nov. 22, 1961 (frus-1961-11-9, Sonnet reader, merged Dec. 23, 2026)
- NSAM 56, on paramilitary requirements (named by FRUS 1961-63, VIII, doc. 59, as "Document 33"): `cal.1961-11-22.defense-4`.
- The marginal notes on the NEA copy of the Talbot memorandum (XVII, doc. 144, n.0: Lot 64 D 40), content and date not given: `cal.1961-11-22.israel`.
- The date of the draft Bethe Report (VII, doc. 96, cited by doc. 100): `cal.1961-11-22.testing-3`.
- The Nov. 21 talks and military briefing, only recalled in XIV, doc. 221: `cal.1961-11-22.berlin-and-vienna-10`.
- The 1965 median (340) of the Nov. 9 missile estimate lies above its range (250-325) in VIII, doc. 57, Annex I: `cal.1961-11-09.defense-soviet-forces`.
## FRUS of Nov. 23-27, 1961 (frus-1961-11-10, Sonnet reader, merged Dec. 23, 2026)
- The day and place of the Kekkonen-Khrushchev talks and luncheon, and the communiqué's text (New York Times, Nov. 26, 1961): `cal.1961-11-25.finland`.
- The content of the Hong Kong Observer article of Nov. 8, 1961 that Diệm read from (FRUS 1961-63, I, doc. 278): `cal.1961-11-25.vietnam-7`.
- Gilpatric's defoliant memorandum: Declassified Documents, 1978, p. 50B (FRUS 1961-63, I, doc. 275, n.2): `cal.1961-11-21.vietnam-2`.
## FRUS of Nov. 28-29, 1961 (frus-1961-11-11, Sonnet reader, merged Dec. 23, 2026)
- SNIE 13-3-61, Nov. 30, the Johnson Library's estimate, not read (FRUS 1961-63, XXIV, doc. 238): `cal.1961-11-30.china-2`.
- Macmillan, *Pointing the Way*, 415-425: the Nov. 24-26 talks and the Nov. 27 letter (XIV, doc. 225, n.2): `cal.1961-11-24.france`, `cal.1961-11-27.britain`.
- Lansdale's handwritten letter to Gen. Samuel T. Williams, Hoover Institution, Williams Papers (I, doc. 293): `cal.1961-11-28.vietnam-8`.
- Telegram 927 and airgram A-391 from Warsaw, the 107th Beam-Wang talk (XXII, doc. 78, n.1): `cal.1961-11-28.china`.
- The Collins of Lansdale's memorandum (XXIII, doc. 81), the drafter Wortzel (XVI, doc. 49) and the drafter Gatch (XIX, doc. 64): FRUS's lists of persons for these documents name none of them: `cal.1961-11-29.cambodia`, `cal.1961-11-29.poland`, `cal.1961-11-29.afghanistan`.
## FRUS of Nov. 30, 1961 (frus-1961-11-12, Sonnet reader, merged Dec. 24, 2026)
- The records behind each "To check:" of the run's entries (Central Files, Kennedy Library, DCI files, Bowles Papers, Seaborg's journal, Taylor Papers).
- O'Brien, *To Katanga and Back*, 320-26, and Urquhart, *A Life in Peace and War*, 179-84, on the Nov. 29 incident at Elisabethville, no cards in the series: `cal.1961-11-29.congo-2`.
- Whether FRUS's "Jerry Johnson" is Gerald W. Johnson (VII, doc. 104): `cal.1961-11-30.testing-4`.
- The "Spender" whose plea swayed Rusk (XXIII, doc. 206): `cal.1961-11-30.west-new-guinea-3`. The Argentine Foreign Minister of XII, doc. 121, not named: `cal.1961-11-30.cuba-3`.
- The year of McCone's talk with Kennedy on Tibet, "January 7" (XXII, doc. 79, n.5): `cal.1962-01-07.china-tibet`.
- Duncan, Assistant Secretary of Agriculture, and the Secretariat's Mr. Chai, named by surname only: `cal.1961-11-30.trade`, `cal.1961-11-30.middle-east-johnson-plan-7`.
## FRUS of Dec. 1-4, 1961 (frus-1961-12-1, Sonnet reader, merged Dec. 24, 2026)
- The Bermuda memorandum of Dec. 22 (FRUS 1961-63, VII, 278-281), Schlesinger's paper (282-287) and Kaysen's (297-306), for the volume's readers: `cal.1961-12-21.europe-and-the-alliance`, `cal.1961-12-30.testing`, `cal.1962-01-17.testing`.
- Telegrams 1520, 1840, 1651 and 1932, the first Thompson-Gromyko talks (FRUS 1961-63, XIV, 709-751): `cal.1961-12-28.berlin-and-vienna-3`.
- Gilpatric to the Joint Chiefs, Dec. 1 (RG 330); Rostow's record of Kamel, Dec. 6 (Kennedy Library); Bagley to Taylor, Dec. 1 (Taylor Papers, T-185-69), unread: `cal.1961-12-01.testing-5`, `cal.1961-12-06.egypt-4`, `cal.1961-12-01.vietnam-macv-3`.
- Verhaegen, *Congo 1961*, 565-569: Gizenga's speech of Nov. 29: `cal.1961-11-29.congo-5`.
- Adenauer's letter to Kennedy after the Dec. 9 talk with de Gaulle (FRUS 1961-63, XIV, doc. 229): `cal.1961-12-09.west-germany`.
## CQ Weekly Report, Feb. 12, 1960 (Sonnet and Haiku readers, merged Dec. 23, 2026)
- The Republican leaders' own words after meeting Eisenhower on Feb. 9 (CQ, 236, 240): the *New York Times*, Feb. 10, not read; `cal.1960-02-09.defense-6`.
- Pechman's and Hellmuth's views (CQ, 220-22) may be from the Ways and Means Tax Revision Compendium of 1959, outside the span; CQ gives no date: `cal.1960-02-12.economy-9`, `-10`, `-11`.
## CQ Weekly Report, Feb. 19, 1960 (Sonnet reader, merged Dec. 23, 2026)
- Church's letter of Jan. 8 to Herter on a test ban: not read (FRUS 1958-60, III, or the Church papers); `cal.1960-01-08.testing-4`.
- Hennings's memorandum to Senate Rules on law professors' views: not read (the committee's hearings); `cal.1960-02-19.voting-rights-7`.
- Blatnik's table of water-pollution grants (*Congressional Record*, Feb. 1960): not read.
## CQ Weekly Report, Feb. 26, 1960 (Sonnet reader, merged Dec. 23, 2026)
- Reports and studies the pages name, not read: H. Rept. 1280, 1281 and 1282; S. Rept. 1084 and 1095; Exec. Rept. 1 and 2 (86th Cong.); the New York City Bar committee's report on conflicts of interest (`cal.1960-02-22.transition-and-staff`); the University of Oregon study for Senate Foreign Relations (`cal.1960-02-11.latin-america-2`).
- CQ, 316, has the Thai visit begin June 20, the tree June 28: settle against the Public Papers; `cal.1960-02-17.thailand-3`.
## CQ Weekly Report, Mar. 4, 1960 (Sonnet reader, merged Dec. 23, 2026)
- The Congressional Record pages for the civil rights debate quotations CQ gives (Feb. 15-Mar. 3; CQ, 331-332) are not given in the issue.
- cal.1960-03-02.voting-rights: CQ's text (331) and its chart (374) differ on the Long tabling; the Record roll call would settle it.
- cal.1960-03-04.elections-1960-primaries-7: CQ, Mar. 18, 444, also reports one Morse district delegate and four self-pledged in Cleveland, for that issue's reading.
## CQ Weekly Report, Mar. 11, 1960 (Sonnet reader, merged Dec. 23, 2026)
- H. Rept. 1258, dated Feb. 9 by CQ, 428, against a Feb. 6 release: the report itself not read (the Serial Set); `cal.1960-02-06.press-and-broadcasting`.
- cal.1960-03-09.space-2: the House vote on H.R. 10809 is 399-10 at CQ, 400, and 398-11 at 432; settle from 106 Cong. Rec.
- cal.1960-03-11.congress-5: the Teamsters' outlay is $242,951.95 at CQ, 404, and $242,915.95 at 408; settle from the lobby reports as printed in the Congressional Record.
- cal.1960-03-02.welfare-2: H.R. 10388 (CQ, 421) is probably a misprint for 10838; the Record's list of bills introduced would settle it.
## CQ Weekly Report, supplement of Aug. 12, 1960 (cq-1960-08-05, a Sonnet reader, merged Dec. 23, 2026)
### Sources not yet read
- The days of the Senate's votes tabling the Commission on Equal Job Opportunity (48-38) and the desegregation aid (61-30) (cal.1960-07-29.republican-party-8): Voteview, 86th Congress, 1960.
- Lodge's St. Patrick's dinner speech of Mar. 17 (cal.1960-03-17.elections-1960-religion) and his June remarks on the United Nations (cal.1960-06.united-nations): the *New York Times* for the days.
## de Gaulle, *Lettres, notes et carnets*, 11: January to April 1969 (lnc-11-1969, Sonnet reader, merged Dec. 23, 2026)
- 1969 n.47: the editor on de Gaulle's view of the voting age (twenty, or eighteen on emancipation or enlistment with consent), given as a standing view under no year or season (the Peyrefitte letter, cal.1969-03-24.france).
- The Sudan coup of General Nemeiry, entered May 25 (cal.1969-05-25.africa; the chronology prints it under Apr. 25): the day wants a record, in a chronology of Sudan or FRUS 1969-76.
- The Soames interview of Feb. 4, Wilson's disclosure of it and Nixon's visit of Feb. 28 to Mar. 2: FRUS 1969-76 (Western Europe), the *Public Papers* and Hansard, not read.
- The speeches of 1969 (Jan. 31 to Feb. 2 in Brittany, Mar. 11, Apr. 10, Apr. 25): *Discours et messages*, V, not read.
- Threads wanting: Sudan, Central African Republic, Mauritius, Madagascar (entries filed under Africa).
## Documents diplomatiques français, 1960, I, nos. 221-235 (ddf-1960-1h, Sonnet reader, merged Dec. 23, 2026; notes/book-checks/ddf-1960-1h-sonnet.md)
### Dates and figures to fix
- The day of the sentences on Bachelard and Rossignol in Guinea (cal.1960-05.guinea-2): the Conakry telegrams of Apr. 21 and the July 19 circular (713-714) may give it.
- The day, about March 1960, of the State Department's published documents on West Berlin (702; cal.1960-03.berlin-and-vienna): the Department's *Bulletin*.
- The Polish deputy premier in Washington (652; cal.1960-05-15.west-germany-3): who, and when.
### Sources to read
- Guinea's answer to the chargé's communication (715): DDF 1960, I or II, later documents.
## De Gaulle, Discours et messages, vol. IV, 1964 (discours-4-1964, Sonnet reader, merged Dec. 23, 2026; notes/book-checks/discours-4-1964-sonnet.md)
### Records not yet read
- Reynaud's letter to the Prime Minister, Jan. 11, 1960 (p. 165 n.4; cal.1960-01-11.france).
- The Jeanneney commission's report, Dec. 1963 (p. 172 n.1; cal.1963-12.france-2).
- *L'Express*'s "Monsieur X" articles, autumn 1963 (p. 182 n.1; cal.1963.france-3).
- *Mémoires de guerre*, I and II, at the pages the volume's notes give (pp. 171, 200, 234, 244, 245).
### Dates and facts to settle
- King Hussein's visit: the letters' chronology has Nov. 11-19, the speeches welcome him at Orly Nov. 17 (cal.1964-11-11.middle-east).
- The day of the Paris anniversary speech: the volume heads it Aug. 26, its headnote twenty years after the return to Paris (cal.1964-08-25.france).
- The volume misdates Erhard's Washington stand (p. 230 n.2, "June 12, 1963"), the putsch against Diem (p. 236 n.1, "July 23, 1963") and Nassau (p. 229 n.4, "Dec. 21, 1965"); Checks on the entries.
- The day the Franco-Mexican 750-million-franc credit agreement was signed (p. 193 n.5).
- The day of the King of Laos's expected visit to Paris (p. 173).
## Akten zur Auswärtigen Politik der Bundesrepublik Deutschland 1961, nos. 209-232 (aapd-1961-7, Sonnet reader, merged Dec. 23, 2026; notes/book-checks/aapd-1961-7-sonnet.md)
### Records not yet read
- AAPD 1961, no. 175: Rusk's information to the NATO Council, June 5 (p. 898 n.3; cal.1961-06-05.berlin-and-vienna-4).
- FRUS 1961-63, XIII, docs. 108 and 110: Stikker in Washington, June 14-16 (p. 902 n.17; cal.1961-06-14.europe-and-the-alliance).
- DzD IV/6, 1227-30: the West German answer of July 12 (p. 918 n.2; cal.1961-07-12.berlin-and-vienna-3).
- The American memorandum on Berlin policy of July 21, and Grewe, *Rückblenden*, 484-86 (p. 979 n.3; cal.1961-07-21.berlin-and-vienna-2).
- FRUS 1961-63, XIV, doc. 89, "Berlin: A Political Program": its day in July not given by the volume (p. 980 n.8; cal.1961-07.berlin-and-vienna-5).
- Baring, *Außenpolitik in Adenauers Kanzlerdemokratie*, and Bundestag, Stenographische Berichte, XLIX, 9766 (p. 990 n.30).
- The unread papers, speeches and studies the notes name are rows of the run's witness file.
## Akten zur Auswärtigen Politik der Bundesrepublik Deutschland 1961, nos. 233-255 (aapd-1961-8, Sonnet reader, merged Dec. 23, 2026; notes/book-checks/aapd-1961-8-sonnet.md)
### Records not yet read
- AAPD 1961, no. 248, 1053-1054: Adenauer's note of the Aug. 3 talk at Cadenabbia with Strauss and Carstens (in no list of this run; nos. 258, 259 and 264 carry the sequels).
- *Besondere Bemühungen*, 39-40: the release of Toussaint, Schmidt and Hitzegrad (cal.1961-12.czechoslovakia-2).
- Adenauer, *Briefe 1959-1961*, 76-77 and 299; *Chruschtschows Westpolitik*, III, 314-355; *Ulbricht, Chruschtschow und die Mauer*, 93-94.
- DDF 1961, II, 242-262, and FRUS 1961-63, XIV, docs. 95-97: the French and American records of the Aug. 5-6 meetings (cal.1961-08-05.berlin-and-vienna).
- DzD IV/6, 1503 and 1529: the East Berlin decision of Aug. 4 and order of Aug. 9 (cal.1961-08-09.east-germany).
## De Gaulle, Discours et messages, vol. 5, the year 1969 (discours-5-1969, Sonnet reader, merged Dec. 23, 2026; notes/book-checks/discours-5-1969-sonnet.md)
- The toasts and speeches de Gaulle answers (Parodi, Bertoli, Nixon's replies): the volume gives none of their words.
- *La Nation*, Feb. 27, 1969; the Council of Ministers' communiqué of Mar. 19; the Council of State's opinion on the referendum bill: registered, not held (`cal.1969-02-27.france-2`, `cal.1969-03-19.france-2`, `cal.1969-03-17.france`).
- The president of the Franco-Soviet Grand Commission: the editor gives "M. Kirriline" (n.3), no first name (`cal.1969-01-07.france`).
- The offices of Brezhnev, Kosygin and Podgorny (n.5): not dated by the editor.
- Boganda and Dacko preceded Bokassa as President of the Central African Republic (n.16): no date given (`cal.1969-02-11.africa`).
- Threads wanting: Mauritius and the Central African Republic; their entries are filed under `africa`.
## De Gaulle, Discours et messages, vol. IV, 1965 (discours-4-1965, Sonnet reader, merged Dec. 23, 2026; notes/book-checks/discours-4-1965-sonnet.md)
- The Vienna conference on color television: its date and outcome (p. 349 n.1; `cal.1965-03-22.soviet-union`).
- The adjustment of the Common Market crisis in spring 1966 (p. 381 n.1), for the 1966 reader.
## Documents diplomatiques français 1960, tome I, nos. 208-220 (ddf-1960-1i, Sonnet reader, merged Dec. 23, 2026; notes/book-checks/ddf-1960-1i-sonnet.md)
### Records not yet read
- Department of State *Bulletin*: the text of the statement of May 7 (cal.1960-05-07.soviet-union-u2-6).
- The unprinted papers the notes name (Moscow 693-703, 1874-1879 and 1908-1911; Addis Ababa 338-341 and the Imperial Palace memorandum; the BERCON TRI-D papers, Bonn dispatch 773 and the 1959 airlift plans) are rows of the run's witness file.
- The Commission's papers: who issued the May 2 note (cal.1960-05-02.european-community).
- NATO: the date and record of the February meeting (cal.1960-02.europe-and-the-alliance-4).
- Raoul-Duval's comments on the May 12 talk, promised for a later telegram (cal.1960-05-12.tunisia).
### Dates and facts to settle
- The date of the Franco-Ethiopian port and railway accord (no. 210, 606 n.2; cal.1960-05-11.somalia).
- The Somali premier's name at Mogadishu (cal.1960-04-23.somalia).
## FRUS May 28-31, 1966 (frus-1966-05-6, Sonnet and Haiku readers, merged Dec. 23, 2026)
- FRUS 1964-68, XXV, doc. 337 (Gandhi's letter Johnson answers): `cal.1966-05-30.india`.
- FRUS 1964-68, XVI, doc. 232, on the Greek-Turkish talks; XVIII, doc. 291 (Goldberg's refugee proposal): `cal.1966-05-31.cyprus`, `cal.1966-05-31.middle-east`.
- FRUS 1964-68, XII, doc. 252 (the December meeting Wilson recalls): `cal.1966-05-24.vietnam-air-war-3`.
- Johnson's remark to the NSC staff on the "hard line" toward Cambodia: no source read gives its day (`cal.1966-05-28.cambodia`).
- The State memorandum "Downplaying Faisal's Visit", unsigned and undated: `cal.1966-05-30.saudi-arabia`.
- The 17 paragraphs of XVIII, doc. 295, not printed: `cal.1966-05-28.egypt`.
- Wiesner's letter to Johnson on linking the two desalting projects (XXXIV, doc. 148): no date given.
- Goldberg's approach to the Israelis on the refugees: no record found (`cal.1966-06-03.middle-east`).
- The given names of the Falange's Romero and General Thắng.
## FRUS documents of Nov. 3-5, 1961 (frus-1961-11-2, Sonnet reader, merged Dec. 23, 2026)
### Foreign
- FRUS 1961-63, XIX, doc. 56: cites "Telegram 262 from Tunis" and Afghan and Pakistani telegrams unread (witnesses, "not held"; cal.1961-11-02.afghanistan-3).
- Galbraith, *Ambassador's Journal*, 246-47 (cited by FRUS 1961-63, I, doc. 215): a work of the span with its own dated entries; whether the series holds it (cal.1961-11-06.south-asia).
### National
- Gromyko's answer to Thompson's approach, awaited by FRUS 1961-63, XIV, doc. 203 (cal.1961-11-03.berlin-and-vienna-5).
## FRUS documents of Nov. 6-7, 1961 (frus-1961-11-3, Sonnet reader, merged Dec. 23, 2026)
### Foreign
- Kennedy's letter of Nov. 2 to Ayub (recalled in cal.1961-11-06.afghanistan): FRUS 1961-63, XIX, doc. 55; no calendar entry found under Nov. 2.
- Galbraith, *Ambassador's Journal*, 248 (cited by FRUS 1961-63, I, doc. 218 n.1), on the Nehru talk (cal.1961-11-07.south-asia): not read.
### National
- The Mason report of 1960 (cal.1961-11-06.foreign-aid): its date and title.
- "Jordan" at Rusk's meeting of Nov. 6, taken as William J. Jorden (cal.1961-11-06.vietnam-7): Rusk Appointment Book, Johnson Library.
## FRUS documents of Nov. 8-9, 1961 (frus-1961-11-4, Sonnet reader, merged Dec. 23, 2026)
### Foreign
- Kroll, *Lebenserinnerungen*, 524-535, and Grewe, *Rückblenden*, 516-518: for what they add on Kroll's talk, Grewe's recall and the discussions at Bonn, whose days FRUS 1961-63, XIV, doc. 210 does not give; the AAPD for the day of the talk (cal.1961-11-09.berlin-and-vienna-8).
### National
- Lemnitzer's journal, L-419-71, for the State meeting of Nov. 7 (cal.1961-11-07.vietnam-15).
- Taylor's account of the Norstad meeting and summaries of Norstad's Pentagon talks of Nov. 6-7, Taylor Papers, Box 37 (cal.1961-11-07.berlin-and-vienna-7).
- The seven lines not declassified in FRUS 1961-63, XIV, doc. 205, item 4.
- Bell's budget memorandum on atmospheric testing: not found by FRUS's editors (VII, doc. 94 n.1; cal.1961-11-09.testing).
## FRUS documents of Nov. 10-13, 1961 (frus-1961-11-5, Sonnet reader, merged Dec. 23, 2026)
- cal.1961-11-13.vietnam-15: Wheeler's memorandum to Lemnitzer on carrying out the draft, its date not given in the note (United States-Vietnam Relations, 1945-1967, Book 11, 368-99; FRUS I, doc. 247 n.3).
- cal.1961-11-12.vietnam-2: the copy of SNIE 10-4-61 Rostow marked for Kennedy, not found (FRUS I, doc. 238 n.2).
- cal.1961-11-10.afghanistan: Merchant's memorandum to Rusk of Nov. 11, not found (FRUS XIX, doc. 61 n.1).
- cal.1961-11-13.japan: Tokyo's telegram 1349, its date (Oct. 29) only in the file number 411.9441/10-2961, on the delegation's major issues, not printed (FRUS IX, doc. 232 n.3).
## FRUS Feb. 7-8, 1964 (frus-1964-02-2, Sonnet and Haiku readers, merged Dec. 23, 2026)
- The telegrams, memoranda, recordings and letters the footnotes name, all unread: registered as witnesses and behind "To check:" in their entries.
- Congressional Record, Feb. 7, 1964 (Senate): Mansfield on Guantánamo and Kuchel's support: `cal.1964-02-07.cuba-6`.
- *Department of State Bulletin*, Mar. 23, 1964, 446-448: Khrushchev's letter on Cyprus and Johnson's reply, whose day no source read gives: `cal.1964-02-07.cyprus-5`.
- Documents 228, 241 and 287 of the volumes, cross-referenced by XXXII, docs. 232, 238 and XXXIII, doc. 288, not in the copy read.
- The French announcement of Feb. 7 of the truck deal with Cuba and its terms: `cal.1964-02-07.cuba-11`.
- Britain's request on Aden in "recent US-UK talks" (XXI, doc. 52), not dated: `cal.1964-02-07.middle-east`.
- Whether Ball's talk with Kyprianou of XVI, doc. 8, was on Feb. 8 or 9: `cal.1964-02-08.cyprus-6`, `cal.1964-02-09.cyprus`.
- XXXIII, doc. 456, dates Sandys's talk with Kyprianou Feb. 5; the entry's other Check is open: `cal.1964-02-05.cyprus-3`.
- Mau, Diem's old Foreign Minister "back in the same job" (I, doc. 37 and n.3): `cal.1964-02-07.vietnam-saigon`.
- Oanh at Finance (I, doc. 37): `cal.1964-02-07.vietnam-saigon`.
- "Howard", "Jackson", "Thomas" and John Kelly at the Sulky meeting (XI, doc. 6 n.3): `cal.1964-02-07.testing`.
- Iraq's Prime Minister, not named (XXXIV, doc. 177): `cal.1964-02-07.iraq`.
### Other
- Mengzi (I, doc. 37) has no gazetteer key: `cal.1964-02-07.vietnam`.
- Lowenfeld to Ball on Iraq petroleum, Oct. 24, no year given (XXXIV, doc. 177 n.4).
## FRUS Feb. 13-14, 1964 (frus-1964-02-4, Sonnet reader, merged Dec. 23, 2026)
- cal.1964-02-13.vietnam-congress (I, doc. 43) and cal.1964-02-14.vietnam-3 (doc. 44): the Policy Planning Council's draft report and table of contents, State, S/P Files, Lot 70 D 199, Vietnam. Rusk Appointment Book, Johnson Library, for the meeting of Feb. 14.
- The U-235 entries of Feb. 11 to 14: Seaborg, Journal, VII, 363–400.
- The Erhard entries of Feb. 13: McGhee, At the Creation of a New Germany, 138–39; telegrams 2883 and 2885 from Bonn.
- The Kashmir entries of Feb. 13: telegrams 1529 and 1530 from Karachi, Feb. 14.
- cal.1964-02-14.japan (Reischauer to Hilsman): two pages not declassified.
- cal.1964-02-13.defense-3 (NSAM 283): the texts of NSAMs 131 and 163.
- "Curtis" (with Timmons), "Davidson", Raymond's full name (XXXII, doc. 326); "Dean" with Rusk on Feb. 14 (XVI, doc. 14).
## FRUS Feb. 15-19, 1964 (frus-1964-02-5, Sonnet reader, merged Dec. 23, 2026)
- XXXIII, doc. 464: the questions and answers of Ball's background briefing, Feb. 18, not printed (cal.1964-02-18.cyprus).
- XXXI, doc. 522: the estimate's last section, "The Outlook for the Leoni Administration," left out of the print, cited in the document (cal.1964-02-19.latin-america-venezuela).
- *Department of State Bulletin*, Feb. 10 and Mar. 16, 1964: Alexis Johnson's Jan. 20 speech and Rusk's Feb. 27 news conference (cal.1964-01-20.middle-east-2, cal.1964-02-27.cuba).
- Komer, "The UAR/Israeli Missile Problem," cited in XVIII, doc. 13 as attached, not printed (cal.1964-02-15.israel; witness row).
- State's paper on Portuguese African Territories, cited in XII, doc. 149 n.2 (cal.1964-02-18.africa-3; witness row).
- Tokyo telegrams 2390 and 2400 on the ROK-Japan settlement, cited in XXIX, pt. 1, doc. 337 n.3.
- "WW", who opens the GATT agriculture committee at Geneva, Feb. 18; the telegram gives initials only (cal.1964-02-18.trade; FRUS 1964-68, VIII, doc. 228).
## FRUS Feb. 20-21, 1964 (frus-1964-02-6, Sonnet reader, merged Dec. 23, 2026)
- I, doc. 50: the CAS team's third appraisal, another reader's; compare its figures with Harkins's (cal.1964-02-21.vietnam-macv).
- The discussion paper attached to the record of the Cuba meeting, not printed (Johnson Library, NSF, Country File, Cuba, OAS Resolution, Vol. II) (cal.1964-02-21.cuba-4).
- FRUS 1961-63, XII, Microfiche Supplement, Mexico: the memorandum on Colorado River salinity, cited by XXXI, doc. 346 n.5 (cal.1962-06-29.latin-america).
- *Public Papers* 1963-64, II, 1117-1122: Johnson at Chamizal, cited by XXXI, doc. 346 n.3 (cal.1964-09-25.latin-america).
- *Public Papers* 1963-64, I, 81-83: the Johnson-Goulart letters, for their days and words (cal.1963-12.latin-america-brazil).
- *Public Papers* 1963-64, I: Johnson's and López Mateos's remarks at Los Angeles, Feb. 21, beyond the Vietnam passage (cal.1964-02-21.vietnam).
## FRUS Feb. 22-25, 1964 (frus-1964-02-7, Sonnet reader, merged Dec. 23, 2026)
- The Saturday Evening Post column by Stewart Alsop saying Hilsman opposed attacks on the North (cal.1964-02-24.press-and-broadcasting): issue and day. Where to look: the magazine, Feb. 1964.
- The Saigon stadium bombing in which Americans were killed and wounded (mentioned in I, 59): a search of February's entries for the stadium found none. Where to look: FRUS 1964-68, I; the Saigon press of Feb. 1964.
- cal.1964-02-24.cyprus-5: what U.N. doc. S/5554 (Feb. 15) prints; FRUS calls it the Thant Plan's text, though cal.1964-02-15.cyprus has Britain going to the Council that day. Where to look: the Security Council's documents.
- NSAM 256 is July 31, 1963 in XXVIII, 5 and July 30 in an existing witness row (x.1963-07-30.nsam-256-july-30-1963). Where to look: the NSAM itself.
- cal.1964-02-21.syria: the day and words of Hafiz's statement on shelling Israeli installations. Where to look: the Damascus press and FBIS.
- FRUS 1964-68, I, doc. 62 (an editorial note) prints the year of William Bundy's appointment as 1966.
## FRUS Feb. 26 and 27, 1964 (frus-1964-02-8, Sonnet reader, merged Dec. 23, 2026)
- FRUS 1961-63, XVI, docs. 15 (Davis's talking paper on Hungary) and 23 (Manescu and Rusk) (cal.1962-10.hungary, cal.1963.romania).
- FRUS 1961-63, XX, pp. 95-98: Nkrumah and Kennedy (cal.1964-02-26.ghana-5).
- FRUS 1961-63, IX, pp. 733-40: the Export Control Review Board (cal.1963-08-15.trade, cal.1963-09-19.trade).
- FRUS 1964-68, XXIV, doc. 245: Ribeiro's call on Johnson (cal.1964-03-11.ghana).
- Airgram A-212 from Bucharest, Feb. 28, 1964: Crawford's full report (cal.1964-02-24.romania).
- *Documents on Disarmament, 1964*, pp. 53-55: the Polish plan (cal.1964-02-24.testing).
- *Department of State Bulletin*, Mar. 16, 1964: Rusk's press conference of Feb. 27 (cal.1964-02-27.cuba).
## FRUS 1961-63, May 18-23, 1961 (`notes/frus-reading/1961-05-6.tsv`; frus-1961-05-6, merged Dec. 23, 2026)
- XII, 243 prints only part of the April 6 Rusk-Home talk, lines of it not declassified (cal.1961-04-06.latin-america-british-guiana); X, 223, the covert assets (items 1-3), and XXII, 326, the text, not declassified.
- cal.1961-05-19.japan: the subject of Gilpatric's memorandum to Connally; RG 330, OSD Files, FRC 64 A 2382, 471.6-Japan.
- cal.1961-05-19.laos-5: the substance of the Rusk-Thanat talk; Secretary's Memoranda of Conversation, Lot 65 D 330.
- cal.1961-05-14.congo: the 21 resolutions; Verhaegen, *Congo 1961*, 74-94.
- cal.1961-05-13.vietnam-johnson-asia-2: Manila despatch 732, May 29.
- cal.1961-05-19.laos: whether Rust's quotation (XXIV, 203) is of the same telegram as XXIV, 95.
## *Cankao xiaoxi*, Feb. 13 and 14, 1960 (patch `2026-12-23-ckxx-1960-02-13-sonnet`; merger's copy, Dec. 23, 2026)
### Records not read
- The originals of the reprinted pieces: *Kung Sheung Daily News*, Jan. 25; *Bangkok Post*; *Eastern World*, February; *Revue de Défense Nationale*, January; *Newsweek*, Jan. 25; *U.S. News & World Report*, Feb. 1, and its Betancourt interview; *El Siglo*, Santiago, Jan. 5; the *Indian Express*; the Indian atlas.
- The Columbia-Harvard study for the Senate Foreign Relations Committee.
- Names carried from Chinese with a Check: the consul general Gaur, Ujčić, the Austrian actress (艾伦丝德拉莎), Kumykin, Zayas, Arteaga, Francisco Lima, the Puno province 安卡内, the Japanese patent institute; no Wikipedia or Wikidata matching done.
## FRUS 1961-63, May 23-25, 1961 (`notes/frus-reading/1961-05-7.tsv`; frus-1961-05-7, merged Dec. 23, 2026)
- Telegram 1579 from Seoul (XXII, doc. 222 and n.2): Green's proposed lines; not printed there, its day not given. cal.1961-05-24.korea; Central Files 795B.00.
- SNIE 22-2-61 (XXI, doc. 45): only the heading is printed, three pages not declassified, the subject not given. cal.1961-05-23.africa-algeria-morocco.
- The appendixes to the strike force memorandum (X-XII supp., doc. 263): the CIA paper of Nov. 3, 1960 and the minutes of Dec. 8, 1960, not printed with it.
## FRUS 1961-63, May 25-27, 1961 (`notes/frus-reading/1961-05-8.tsv`; frus-1961-05-8, merged Dec. 23, 2026)
- Freeman to Bowles, June 30 (VII-IX supp., doc. 385; named in IX, doc. 111 n.3): on `notes/frus-reading/1961-06-9.tsv`, for that batch.
- McCloy's May 25 memorandum to Rusk; Coerr to Rusk, June 26 (738.00/6-2661); the Haiti contingency paper of May 26-29 (Lot 61 D 298); the Arab leaders' replies in the Supplement's Arab-Israeli compilation (XVII, doc. 54 n.1): not read.
- Telegrams 1414, 1433, 1752, 1788, 1794, 2306 and Bonn 1971, and KRA 309: not read; told only as the footnotes report them.
- The Staebler-Croach written report on Dimona (XVII, doc. 53 n.1): not found.
- Rostow to Kennedy, May 26 (I, pp. 157-158): not read; its words are given from V, doc. 78.
- Whether the May 24 talk on China (XXII, doc. 28) is the private talk of cal.1961-05.china (cal.1961-05-24.united-nations, `perhaps`).
## *Cankao xiaoxi*, Feb. 16 and 17, 1960 (patch `2026-12-23-ckxx-1960-02-16-sonnet`; merger's copy, Dec. 23, 2026)
- Feb. 17, 3: a garbled fragment on melanin and cancer cells is run into the item on the U.S. Embassy at Havana and the *New York Times*; no date or source can be read from it: the Feb. 17 printed issue.
- Feb. 16, 4: the British scientist Margerison's article on China's atomic program (`cal.1960-02-13.china-nuclear-2`): the London paper of about Feb. 13.
- Feb. 17, 1: Nehru's letter of Feb. 5 and the note of Feb. 12 (`cal.1960-02-05.china-leadership`): the Indian White Paper.
## FRUS 1961-63, May 27-31, 1961 (`notes/frus-reading/1961-05-9.tsv`; frus-1961-05-9, merged Dec. 23, 2026)
- OSD memorandum for the record (XXII, doc. 327): its subject, the page not declassified; WNRC, RG 330, FRC 71 A 6489. cal.1961-05-29.japan.
- Department telegrams 3127 and 3145 to Rome on tripartite talks (XXI, doc. 273 n.4: "Neither found"): the line to Rome is not told apart. cal.1961-05-29.ethiopia.
- One paragraph of the Kennedy-de Gaulle talk (XXIV, doc. 103; 5 1/2 lines) not declassified. cal.1961-05-31.laos-2.
- The Discussion section of SNIE 42-2-61 (XXII, doc. 224), printed in the Supplement: not read. cal.1961-05-31.korea-leadership-3.
- The tabs not attached to XIII, doc. 229, among them the JCS view on submarine propulsion and Fulbright's letter. cal.1961-05-29.france.
- No source read dates: Kennedy's confirmation to the British of Eisenhower's assurance on consultation before nuclear use; de Gaulle's press conference on the U.N. and War College speech on NATO and the army (a press or French source would). cal.1961-05-29.france.
- No source read dates the earlier U.S. offer of tripartite military talks (XIII, doc. 228). cal.1961-05-27.france-2.
- No source read dates the Benelux arrangement limiting Japanese textile exports or the informal circulation of the U.S. textile paper (VII-IX supp., doc. 442). cal.1961-05-29.trade-2.
## *Kang Sheng nianpu*, 1964-65, pp. 332-377 (run kang-sheng, three Sonnet readers and a Haiku reader; merged Dec. 23, 2026)
- Wang Zilin guji banbenxue wenji, (3), 84-89: the diary on Kang's China Bookstore visits, `cal.1964-01-02.china-leadership-10` and the like.
- Li Li, '*Wenwu* yuekan shang de Kang Sheng yinji', and *Wenwu* 1964, no. 1: `cal.1964-01.china-propaganda-2`.
- Sun Chao and Zhou Yan, *Wenge qian de Kang Sheng*, 262-264: Kang's speech of May 30, `cal.1964-05-30.china-propaganda-3`.
- "Kang Sheng cang yan liangci cunfang Gugong de qingkuang": the inkstones, `cal.1964-04-27.china-leadership-10`.
- *Fu Baoshi nianpu* (enlarged), 461: Fu's letter to Kang and Cao, `cal.1964-07-17.china-propaganda`; would settle "Made public".
- *Jianguo yilai Liu Shaoqi wengao*, XII, 83-84: the June 28, 1964 report and Liu's note.
- The auction originals of Kang's letters (China Guardian 2009, 2015; Xiling 2019; Huayi 2017) and the houses' catalogues: `cal.1965-02-21.china-leadership-11`, the letters of Apr. 10, Oct. 15-16 and Nov. 7, 1965.
- Chervonenko's record of Apr. 21, 1965 (Russian collection of Sino-Soviet documents, XI; no card): `cal.1965-04-26.china-moscow`.
- Mu Xin, *Ban "Guangming ribao" shinian zishu*, 147: `cal.1965-08-17.china-propaganda`.
- Chen Xiaolu, *Jinian Chen Yi* (1991), 473 (no card): `cal.1965-10-04.china-foreign`.
- The Latin forms of 西达尔托约, 曹德崇, 文琴佐·卡洛, 雷克斯·霍利斯, 杰·满生; the readings of 浅川谦次 and 桥本幸男 (printed 桥木幸男 at p. 376).
### Passed over, not judged
## *Cankao xiaoxi*, Feb. 18 and 19, 1960 (patch `2026-12-23-ckxx-1960-02-18-sonnet`; merger's copy, Dec. 23, 2026)
- Feb. 18, 4: unread beyond the continuation of India's note; the copy lacks the page.
- India's White Paper text of the note of Feb. 12, the primary witness of `cal.1960-02-12.india-13` and its parts: not read.
- Aitchison's collection, editions of 1909 and 1929, which the note cites for the 1914 agreement (`cal.1960-02-12.india-17`).
- Originals of the foreign press items (*Borba*, *Frankfurter Allgemeine Zeitung*, the Delhi papers and others): not read.
- Names read from Chinese only (Anderson of *Combat*, Sipuweilajie, the Burmese ministers, Lenuomeng, the papers 呼声报 and 新印度时报): their Latin forms.
- `cal.1960-02-11.burma` carries a Check that the visit took place; the Feb. 16-17 Burma entries of this patch answer it.
### Witcover, *Resurrection of Richard Nixon*, pp. 361-466 (patches `2026-12-22-b18-witcover-res-4-sonnet` and `-haiku`; merger's copy, Dec. 23, 2026)
- *New York Times* editorial of about Oct. 27, 1968, on Agnew and a Maryland bank, and the story "clarifying" it (432-33): not read; `cal.1968-10-27.elections-1968-nixon-2`.
- Days for the loosely dated entries of September and October 1968 (the citizen panels, the radio talks, the campaign's quarrels): the *New York Times* and *Washington Post* of those weeks.
- Radford at the New York headquarters (362) and Chotiner's New Hampshire trip (362): no dates; `cal.1968.elections-1968-nixon-15`, `-16`.
- Dates of the Gallup (43-31-20-6) and Harris (40-35-18-7) polls of p. 423: the Gallup volumes, the Harris releases; `cal.1968-10.opinion`.
- Senate shelving of the equal-time bill (415): the day, from the Congressional Record; `cal.1968-10.elections-1968-nixon-7`.
- Not read: transcripts of *Face the Nation*, Oct. 27, and *Meet the Press*, Nov. 3; Nixon's radio talk on the Presidency; the Atlanta panel.
- Mrs. Chennault's $250,000 raised (441), by her own claim: campaign finance records.
## Buchanan, The Greatest Comeback, pp. 162-288 (b18-buchanan-2, merged Dec. 23, 2026)
- Undated in the source: Nixon gives Buchanan the Wilson volume (191); "For God's sakes, Buchanan, get some lift into it!" and "Why can't I get speechwriters like Wilson's?" in the Oval Office, "years later" (193): the day, from the White House record.
- Undated: Kahn on when life's beliefs form (189).
- MacArthur's "Duty, Honor, Country" address at West Point (193), not dated by the book; the calendar has no entry: the address's own text.
- Carmichael goes to Guinea (249; within the span if 1969); his "smash everything Western civilization has created" (249), undated.
- Buckley's "Harold Stassen" line and Rowan's Reader's Digest attack on King (240) are entered by year: their days.
- The Derby day Douglas-Home was bound for (169) would date the London talk.
- Not read: the Economist's June 1967 issues (171, 185); Alsop's and Just's Post pieces; Novak on *Firing Line* (195); the newspaper columns and editorials Buchanan quotes; the Pageant and Reader's Digest pieces.
## CQ Weekly Report, Nov. 15, 1963, Part I (cq-1963-11-c, Sonnet and Haiku readers, merged Dec. 23, 2026)
- The day and occasion of Kennedy's February 1962 words on church schools (p. 1933): the Public Papers.
- CQ's 1963 interview with Goldwater (pp. 1933, 1935): its issue and day.
- The days of Rockefeller's 1963 words on nuclear materials for NATO, Romney's answer on the Mormon priesthood, Scranton's parochial-bus position (pp. 1937-39).
- Whether the national committees met Dec. 7 and Dec. 11-14, 1963 (p. 1951).
- The California Poll of mid-October 1963 itself (p. 1966).
- Illinois's 1960 Republican primary figures: the Illinois Official Vote, p. 65.
- `cal.1963-10-31.elections-1964` (about 260 words, several topics): divide it.
## CQ Weekly Report, Nov. 15, 1963, the week's issue (cq-1963-11-d, both readers, merged Dec. 23, 2026)
- Not followed: Knight Newspapers on Kefauver's drug stocks, Nov. 10 (p. 1998); Christian Science Monitor, Eisenhower, Nov. 5 (p. 2003); Washington Star and others, Goldwater, Nov. 3 (p. 2002); the Battin subcommittee report, Cong. Rec., Nov. 7 (p. 1997); Rusk's press conference of Nov. 8 (p. 1974).
- p. 2004: the junior-college figures for Connecticut and Indiana, as scanned, do not add to the printed totals.
- A veterans thread may be wanted: the veterans bills of pp. 2007-2014 are filed under welfare.

## CQ Weekly Report, Nov. 22, 1963 (cq-1963-11-e, merged Dec. 23, 2026)

- `cal.1963-11-13.medicare`: the President's statement of Nov. 14 on the committee's report, 1963 Pub. Papers 853, not read.
- Rhetorical illustrations in Kennedy's addresses of Nov. 15-18 and courtesies to hosts (pp. 2051-2058), not yet told.

## CQ Weekly Report, Nov. 29, 1963 (cq-1963-11-f, merged Dec. 23, 2026)

- Public Papers cites for the Austin speech of Nov. 22, the Nov. 23 mourning proclamation and Kennedy's Sept. 23 letter to Albert Thomas: not read.
- `cal.1963-11-21.trade-2`: the day the Borisov mission arrived (CQ: Oct. 21); read Ball, 202, 310.

## Gellman, Campaign of the Century, preface and pp. 1-118 (b18-gellman-c-1, merged Dec. 23, 2026)

- p. xv, the book does not date it (vice presidency): Baker's own manner toward Nixon.
- p. xv, written later, the book does not date it: Baker on Potter's and reporters' loss of skepticism: the writing itself (the remarks are told).
- p. 32, the book does not date it (Burke, O'Donnell, Salinger, Jacqueline Kennedy): his crutches and brace; the recollections.
- p. 49, the book does not date it (Reedy, Rowe, Hagerty, Case oral histories): their views of Johnson and Nixon.
- p. 49, the book does not date it (Nixon oral histories): Johnson as legislative leader and drinker.

- Recollections on pp. 3-59 that the book gives without a date (Sutton, Arnold, Longworth as recalled by Nixon, Saltonstall, Hébert, Trohan, Reedy, Rowe, Hagerty, Case, Nixon's oral histories): tell each once its interview or publication date is read from the source named in the note.

- Nixon's trip (cal.1960-06-20.elections-1960-nixon, -2): Gellman gives June 20 for both North Dakota and St. Louis; the *New York Times* of June 21 and 22, 1960.
- cal.1960-06-07.elections-1960-rockefeller: Gellman's "Monday, June 7" (June 7 was a Tuesday); the telephone messages, June 7, 1960, Eisenhower Diary, R 26.
- cal.1960-01-17.elections-1960-nixon-2: the Miami Beach remarks on Kennedy; the note cites a news conference of Jan. 16.
- cal.1960-06-29.elections-1960-nixon: Robinson's dinner with Nixon and meeting with Kennedy on one day; the schedule of June 29, 1960.
- cal.1960-06.elections-1960-4: whether Gellman's Sunday-school speech is the Buffalo one; *New York Times*, June 22, 1960.

- Elections of 1960 (cal.1960-05.elections-1960-13): the day of the West Virginia television debate, May 4 by Gellman; the newspapers of May 5, 1960.
- cal.1961-04-20.republican-party: Gellman dates Kennedy's invitation May 1961; Six Crises 406.

### Gellman, *Campaign of the Century*, pp. 119–216 (batch 18, Dec. 24, 2026; notes/book-checks/gellman-campaign-of-the-century.md)

- Hoover's and the Boston and Washington agents' standing with Joseph Kennedy (p. 140): no date on the page. Look in the FBI's Official and Confidential file 96 (Jones to DeLoach, July 13, 1960).
- The speeches of 1960 quoted from *Freedom of Communications*, I (pp. 132-33, 135-36): not read.
- The poll of Nixon 49.9, Kennedy 43.9 percent after the second debate (p. 210): no pollster or day on the page. Look in the memorandum of Oct. 13 and the voting intentions of Oct. 14-15 (p. 210 n.81).
- Kennedy's Cuba statement as Gellman quotes it, "direct aid to the rebel forces in and out of Cuba" (p. 215): compare the text on APP.
- Reporters often asking Nixon about Graham, and Graham's picture of politics as God against communism (p. 179): no date. Look in the press of 1960.
- Graham's three-hour talk with Kennedy at Georgetown as King gave it (p. 180) against the New York meeting of June 23: look in Graham papers, Collection 685.
- Cliff Roberts's view of Eisenhower on Stevenson ("a pretty little fellow, not too much depth", p. 144, oral history OH 226): no date. Look in the oral history.
- To settle the dates of two entries (Gallup "enthusiasm quotients", Rowland Evans on Lodge, p. 144): look at note 5's *New York Herald Tribune*, Aug. 19 and 24, 1960.

- U.S. News, Aug. 1, 1960, 68-72 (p. 171 n.1) may print the Bailey Report: the page does not say; look in the issue.

## Witcover, pp. 83-170

Sources to reach:
- Jaycees' 46th convention, Detroit, June 1966: the dates would fix the days of the swing (Detroit, Flint, Bay City, Tulsa, Birmingham, Roanoke; pp. 133-148), now dated "June, late". Where: *Detroit Free Press*, *New York Times*.
- *Wall Street Journal*, early Nov. 1966, on Nixon at Boise (p. 159): `cal.1966-10.elections-1968-nixon-3`.
- Bassett's column, *Los Angeles Times*, July 14, 1964 (p. 96); Kempton's column, *New York Post*, Sept. 1966 (p. 156).
- Nixon's letter to the *New York Times*, late Oct. 1965 (p. 118), and the page-one interview about a week after the 1964 election (p. 105): days to fix.

Days and names to fix:
- The Nixon-Goldwater-Eisenhower meeting in New York after the governors' resolution, Dec. 1964 (p. 107).
- The aide and date of "he hardly knew the fellow" on Bobby Baker (p. 167): `cal.1964.press-and-broadcasting-2`.
## Documents diplomatiques français, 1962, I, run r02 (ddf-1962-1-r02, a Sonnet reader, merged Dec. 23, 2026)
### Sources not reached
- *La Documentation française*, Articles et documents, nos. 01125, 01199, 01209, 01210, 01211 (the Bonn declaration, the Soviet memorandum, the Khrushchev correspondence, the German reply): unread.
### To settle
- The OAS exclusion of Cuba: DDF 1962, I, 172 n.1 gives a 17–3 vote, no. 57 says no debate or vote at the Council (`cal.1962-02-14.latin-america`).
- DDF 1962, I, no. 62 is dated Feb. 19, 7:33 a.m., but speaks of "this afternoon": the day needs a second witness (`cal.1962-02-19.cuba`).
- Robert Kennedy's Bonn visit of Feb. 24–25, announced as planned (DDF 1962, I, 159 n.3): `cal.1962-02-24.robert-kennedy`.
## Akten zur Auswärtigen Politik 1962, run r03 (aapd-1962-r03, a Sonnet reader, merged Dec. 23, 2026)
### Sources not reached
- Adenauer, *Briefe 1961–1963*, 63 and 381 n.7, on the direct telephone line to Washington: `cal.1962-03-16.west-germany`.
- Osterheld, *Kanzlerjahre*, 104: unread.
- Macmillan, *At the End of the Day*, 143–51, the letters with Khrushchev of Dec. 1961: `cal.1961-12-13.berlin-and-vienna-2`, `cal.1961-12-22.berlin-and-vienna-3`.
- *Dokumente zur Deutschlandpolitik*, IV/7, 1166–68 and 1200–2: unread.
- *Dokumente zur Europäischen Sicherheitspolitik*, ch. 6, no. 20 (part of AAPD 1962, no. 55): unread.
- PA/AA, Handakten Grewe, vols. 80 and 81: unread.
### To settle
- AAPD 1962, nos. 61, 68, 71, 73 and 77 bear on these days and were outside the run.
## AAPD 1962, nos. 73-95 (aapd-1962-r04, merged Dec. 23, 2026)
### Sources not reached
- Osterheld, *Kanzlerjahre*, and Adenauer, *Teegespräche* 1961-1963: not in the catalogue; both are cited by the volume for unprinted talks.
- DzD IV/8 prints the memorandum of Feb. 21, the FDP statement of Feb. 12 and the Soviet rejection of Feb. 17.
- FRUS 1961-63, XIV, 797-852 and XIII, 1059-61: the American records named for Feb. 9 to Mar. 6.
- Robert Kennedy's own note of the Adenauer talk (Mar. 16, RFK Papers) against the German record.
- Part III entries to propose: Knoke, Haeften, Walther (NATO), Finletter.
## Documents diplomatiques français, 1962, I, docs. 91-105 (ddf-1962-1-r04, merged Dec. 23, 2026)
- The unprinted records behind the entries (the "To check:" items): the Evian files of the secrétariat d'État aux Affaires algériennes (cartons 109, 111, 112), Youlou's letters and memoranda, the Brazzaville and Abidjan dispatches, the Tunis and Rome telegrams. Entries citing docs. 91, 98, 99, 101 and 105; the French diplomatic and national archives.
## AAPD 1962, nos. 96-129 (aapd-1962-r05, merged Dec. 23, 2026)
- AAPD 598 n.3 dates Schröder's appointment as Foreign Minister "14. Oktober 1961"; check against the calendar's entry for his appointment (November 1961 is remembered, not checked).
- Units told from footnotes pointing to nos. 116, 118, 123, 126, 150 and 152 (Schröder and Kroll, Mar. 7; Grewe and Kennedy, Mar. 9 and Apr. 3; Coppet, Mar. 12; Grewe and Ball, Mar. 12; the emergency-law draft of Apr. 4) may be told again by those documents' reader: compare before adding.
## Documents diplomatiques français, 1962, I, docs. 106-129 (ddf-1962-1-r05, merged Dec. 23, 2026)
### Sources not reached
- The further D.D.F. numbers the notes send to (1961-II, nos. 217, 306 and others; 1962): not read for this run.
- The unprinted or separately printed records the notes name (26 rows in the witness registry, `part_of: w.ddf-1962`): none read.
## AAPD 1962, nos. 130-152 (aapd-1962-r06, merged Dec. 23, 2026)
- cal.1962-04-03.west-germany: FRUS 1961-63, XIV-XV, microfiche supplement, Western Europe; Berlin, docs. 320-321 (no. 150, 714 n.6), Kennedy and Grewe.
- cal.1962-04-02.west-germany: Sulzberger, *The Last of the Giants*, 866-869, and *New York Times*, Apr. 4 and 7, 1962, p. 4.
- cal.1962-03-19.berlin-and-vienna-3: General von Butler to the Defence Ministry, message 169, Mar. 19, 1962 (no. 132, 634, in the text): no witness edge, as the text gives no note.
- The Schäfer of no. 152 (Ministerialdirektor, Interior) is tagged hans-schafer on the volume's index of persons alone: a second look.
## Documents diplomatiques français, 1962, I, docs. 130-149 (ddf-1962-1-r06, merged Dec. 23, 2026)
### Checks
- no. 130, 427 n.3 gives Thompson's talks with Gromyko on Jan. 2 and 12; the calendar has the second on Jan. 11.
- nos. 130 (427 n.3) and 140 (452 n.1) differ on the days of the Rusk-Gromyko talks at Geneva: the second omits Mar. 13.
- no. 140, 457 prints that the Soviets have a multinational nuclear force in view; the sense may be that the Soviets have the Western plan in view.
- no. 146, 475 prints "Hoang Van Lao" for the colonel in charge of the Thompson plan.
- no. 133, 437 n.2 dates the American aid cut Jan. 16; cal.1962-01-10.laos has the cash payments resumed on Jan. 10. To be reconciled.
### Sources to reach
- *Le Monde*, May 5, 1962, pp. 1 and 6 (Stikker's press conference of May 3).
- *Pravda*, May 3, 1962, on Germany and Berlin.
- La Documentation française, Articles et documents no. 01245, May 24, 1962 (the Franco-Moroccan communiqué of May 11).
- Gromyko's speech to the Supreme Soviet, Apr. 24, 1962.
- no. 146, 475: "Hoang Van Lao" (the line keeps the printed form); identify the colonel.
## AAPD 1962, nos. 153-180 (aapd-1962-r07, merged Dec. 23, 2026)
- Records the notes name (VS-Bde., referat files): registered as witnesses, not held (`cal.1962-04-07.european-community`, `cal.1962-04-13.berlin-and-vienna-5`).
- FRUS 1961-63, XV, 95-119, and the Berlin microfiche supplement, docs. 326-328: cited by the volume, not read.
- DDF 1962, I, 381-98: the French record of the Apr. 4 talks, cited by the volume, not read by this run.

## AAPD 1962, nos. 181-207 (aapd-1962-r08, merged Dec. 23, 2026)

- cal.1961-12-23.berlin-and-vienna and others tag the American commandant in Berlin `name:watson-albert-w`, the congressman's key; the commandant is now albert-watson.
- *Auswärtiger Ausschuss des Deutschen Bundestages 1961-1965*, I, 159-195: the committee of Apr. 19.
- Krone, *Tagebücher*, II, 59-63; Osterheld, *Kanzlerjahre*, 110-11; Lahr, *Zeuge*, 360-61: Cadenabbia, late April.
- Carstens, *Erinnerungen und Erfahrungen*, 239-40, 289-91: who may have leaked.
- Grewe, *Rückblenden*, 553-54: the request to be recalled.
- FRUS 1961-63, XV, 113, 125-31, 132-36; XIII, 690-91; *DDF 1962*, I, 443-47 and 451-61.
- *Development of American Strategic Thought*, 563-87: McNamara's Athens speech in full.
- Spaak, *Memoiren*, 305-7: the chairmanship of the talks with Britain.
- "Barth" of *Die Welt* (cal.1962-04-19.european-community): which Barth; not tagged.

## DDF 1962, I, nos. 150-178 (ddf-1962-1-r07, merged Dec. 23, 2026)


### Sources not reached

- The unprinted telegrams, notes and despatches the volume's notes name (the witness rows): French Foreign Ministry archives.
- The International Control Commission's report of June 2, 1962, and Diệm's message of Mar. 31, 1962: not read.
- L'Année politique 1961 and 1962; Bozo, La France et l'OTAN, 80-81: not held.
- Dixon's telegram of May 22 on de Gaulle: the British file (PREM or FO), for the text the Soutou note relays (cal.1962-05-22.european-community).
- Kennedy's news conference and banquet speech of May 17: the Public Papers, for the English words (cal.1962-05-17.europe-and-the-alliance).

### Facts to settle

- The days of the London talks on the Congo (cal.1962-05-14.congo).
- Von Horn's appointment, July 19, 1960 in the editors' note (cal.1960-07-16.congo-3).
- Doc. 165 dates the New Caledonia elections April 1961 in its text and Apr. 15, 1962 in its note.

## DDF 1962, I, nos. 179-188 (ddf-1962-1-r08, merged Dec. 23, 2026; nos. 180, 181 and 184 not on the run's list)

- Pompidou's investiture debate (April 1962): DDF 1962, I, 641 n.1 sends to L'Année politique 1962, p. 50 (cal.1962-06-20.france-7).
- Gizenga: the announcement of his death (DDF 1962, I, 612 n.1) is dated only June (cal.1962-06.congo).
- The unprinted telegrams and notes the volume's notes name (the witness rows): French Foreign Ministry archives.

## DDF 1962, I, nos. 189-201 (ddf-1962-1-r09, merged Dec. 23, 2026; nos. 191 and 195 not on the run's list)

- France's case at the International Court on the Congo expenses (DDF 1962, I, 654): the day of its filing is not given (cal.1962-06-23.congo-2). Where: the Court's pleadings, *Certain Expenses*.
- The Lao royal ordinance on the armed forces (686, "recent"), told in cal.1962-06-28.laos-2: its own day. Where: the Lao official record.
- The Romanian-Dahomeyan economic agreement of 1961 (688): partner and day lost in decipherment (cal.1962-06-29.dahomey-2).
- The unprinted telegrams, notes and despatches the volume's notes name, and the Documentation française nos. 01256, 01260 and 01265 (the witness rows): not held.

## AAPD 1962, docs. 208-244, part (aapd-1962-r09, merged Dec. 23, 2026)

### Records to fetch

- cal.1962-05.berlin-and-vienna and the Bonn-Washington press: Adenauer's press conferences of May 7-8 in West Berlin, AAPD 1962, Dok. 206 n.16.
- The April 23 and 27 Rusk-Dobrynin talks (AAPD 1962, Dok. 172, 187, 188; FRUS 1961-63, XV).
- The Schröder-Gromyko talk of Mar. 13 (AAPD 1962, Dok. 124).
- The Mar. 19 Soviet proposals (AAPD 1962, Dok. 140).

### Points to verify

- cal.1961-04-28.trade: Smirnov gives Sept. 1, 1961 for the Foreign Trade Act's passage; the note cites the Act of Apr. 28.
- cal.1962-02-05.france-2: Blankenhorn gives Feb. 6 for de Gaulle's address, the volume's note Feb. 5.

## AAPD 1962, nos. 271-282 (aapd-1962-r11, merged Dec. 23, 2026)

- *Documents diplomatiques français* 1962, II, 24–45: the French records of the Paris talks of July 3–5.
- Adenauer, *Erinnerungen 1959–1963*, 167–172, and Kusterer, *Der Kanzler und der General*, 229–235, 240–242: the same talks.
- Couve de Murville, *Une politique étrangère*, 253 f.: the closing talk of July 5.
- *Bulletin* 1962, 1042, 1049, 1050: Adenauer's table speech at the Élysée, the dinner and the city hall.
- *Documents diplomatiques français* 1962, I, 381–398: de Gaulle and Fanfani at Turin, Apr. 4.
- Adenauer, *Teegespräche 1961–1963*, 561 n.20: the meeting with Hallstein of June 26.
- *Süddeutsche Zeitung*, July 13, 1962, p. 2: "Norstad bei Lübke".

## AAPD 1962, docs. 283-314, part (aapd-1962-r12, merged Dec. 23, 2026)

- Docs. 230, 243, 259 and 290 of the volume: Khrushchev on the EEC (May 28 and 30), Rusk's talks with Dobrynin and Alphand, the EEC Council on farm policy of June 20; read them against the entries already in.
- FRUS 1961-63, XIII, 435-438, and XV, 207-252, and DDF 1962, II, 83-91 and 107-111: records of the talks and instructions entered from this run.
- cal.1961-12-12.european-community: AAPD dates the Swedish, Austrian and Swiss applications 1962; the entry carries a Check.
- Norstad's ideas of September 1960 (AAPD 1962, doc. 11, n.83), which Adenauer and Spaak's talk of July 26, 1962 turns on.
- cal.1962-07-13.europe-and-the-alliance-3 and cal.1962-07-13.west-germany-2: whether telegram 2454 (AAPD 1962, no. 286, 1284 n.8) is also the answer to Lilienfeld on the Berlin plans (no. 281, 1259 n.27).

## DDF 1962, II, nos. 1-18, part (ddf-1962-2-r01, merged Dec. 24, 2026)
- French telegrams and despatches the notes of DDF 1962, II, nos. 1, 3, 4, 8, 12, 14 and 18 name: registered as witnesses, none read.
- *L'Année politique* 1962 and *Le Monde*, July 3-12, 1962: de Gaulle and Adenauer's visit.
- cal.1961.comecon: DDF 1962, II, no. 3, 7 nn.2-3 puts the Romanian Central Committee session in December 1961 (Check entered); the Bucharest telegrams of Dec. 8 and 12, 1961.
- cal.1962-06-06.comecon: the close, June 9 by DDF 1962, II, no. 3, 6 n.2 (Check entered); the communiqué in *Articles et documents*, no. 01257.

## DDF 1962, II, nos. 20-47, part (ddf-1962-2-r02, merged Dec. 24, 2026)
- Nos. 44-46 (Aug. 9 credentials, Aug. 11 audience: Mauritania, frontiers; pp. 132-134) were not assigned to this run: unless another run has them, they are untold.
## Dva tsveta vremeni, vol. II, pp. 165-231, 386-439, 514-576 (dva-2a, 2b, 2c, Sonnet readers, merged Dec. 23, 2026)
### The Soviet Union
- cal.1962-04-18.soviet-union-agriculture-2: the draft cites an interview in which Kennedy told an American journalist the US might use nuclear weapons first (II, 183-84), undated. From memory, unchecked: Stewart Alsop, *Saturday Evening Post*, late March 1962. Look in that issue and the press conferences after it.
- cal.1963-03-25.soviet-union-agriculture: comment 33 (II, 761) dates Korolev's attached note Sept. 19, 1963, after Khrushchev's note of Mar. 25. Look in RGANI, f. 52, op. 1, d. 357, ll. 101-11.
- Brodsky's trial and Khrushchev's promotion of *One Day in the Life of Ivan Denisovich*, named by the editors with no year of their own (II, 439).
- cal.1963-06.soviet-union-space: the launch day of Vostok-5 (II, 765).
- Whether *Pravda* printed the Murmansk and Arkhangelsk speeches of July 1962 and the Apr. 12, 1961 resolution.
- cal.1962-11-27.soviet-union-culture: Romm's explanation to the Central Committee, RGANI, f. 5, op. 55, d. 51, ll. 10-21, not held.
- cal.1962-12-01.soviet-union-leadership: the Manège visit in [[w.gerchuk-krovoizliyanie-v-moskh-ili]], not read.
- Ukraine and Belorussia zonal conferences of 1961-62 (II, 775): the Minsk conference of Byelorussian farm workers (cal.1961.soviet-union-agriculture) has no day; RGANI, f. 52, op. 1, dd. 325 ff., or the Minsk press.
## Dva tsveta vremeni, vol. II, pp. 576-757 (dva-2d, 2e, 2f, Sonnet readers, merged Dec. 23, 2026)
### The Soviet Union
- cal.1961-05.soviet-union-culture: comment 97 (II, 774) has Kerbel's Marx monument unveiled in May 1961; from memory, unchecked: October 1961. Look in Pravda or Keesing's.
- cal.1962-12-17.soviet-union-culture-5: whether the Leger exhibition opened at the Pushkin Museum on Dec. 29, 1962 (Sovetskaya kultura or Pravda, Dec. 30).
- cal.1963-02-18.soviet-union-culture: the meeting for which the February 1963 drafts were dictated, its day and what Khrushchev delivered (from memory, unchecked: Mar. 7-8, 1963). Look in Pravda and this volume's notes.
- Apparat TsK KPSS i kul'tura, 1958-1964 (Moscow, 2005), 587, on Yevtushenko abroad (cal.1963-01-08.soviet-union-culture): not held.
- cal.1962-08-23.soviet-union-leadership: Prezidium TsK KPSS, I, 259, cited by the editors and not read.
- cal.1962-07-24.soviet-union-leadership: the printing in Istochnik, 2003, no. 6, 139-47, not read.
- cal.1963-07-18.soviet-union-leadership-2: RGANI, f. 52, op. 1, d. 346, ll. 167-75, the letter on the 1964-65 and 1966-70 plans (II, 777 n.20), not held.
- cal.1964-03-27.soviet-union-agriculture: RGANI, f. 52, op. 1, d. 362, ll. 134-35, the draft on liquid fertilizers (II, 777 n.24), not held.
- The reference comparing the Japanese and Dutch urea plants, attached to the note of Sept. 22, 1964, and not in the file (II, 746).
## De Gaulle, *Lettres, notes et carnets*, t. 12, May 1969 to Nov. 1970 (lnc-12, Sonnet reader, merged Dec. 23, 2026; notes/book-checks/lnc-12-sonnet.md)
- The notebook (1946-1970) copies many sayings and genealogies without a date, "Voir dans Au service de la France de Poincaré" among them; no source gives their years (w.gaulle-lettres-notes-et-carnets-1988, notebook).
- Nixon's handwritten invitation of April 1969 (1969 n.2) and Vallon's letter of June 26, 1969 (1969 n.16): not held; see the witnesses.
- The day of the Yvelines by-election Couve de Murville lost, before Nov. 1, 1969 (`cal.1969-11-01.france-2`).
- The day of Louise de Vilmorin's death, before Dec. 28, 1969 (`cal.1969-12-28.france-2`).
## AAPD 1961, nos. 256-275, Aug. 6-16 (aapd-1961-9, Sonnet reader, merged Dec. 23, 2026; notes/book-checks/aapd-1961-9-sonnet.md)
- *Auswärtiger Ausschuss 1957-1961*, 1280-1337: the joint committee sitting of Aug. 16, told only as held (no. 275, 1172 n.1; `cal.1961-08-16.west-germany-7`).
- FRUS 1961-63, XIV, docs. 100-102, 106, 107, 110, 113; XXI, docs. 165, 166, 171, 172 (Bizerta).
- DBPO III/VI, docs. 252, 257, 263-265, 269, 284.
- DzD IV/6 and IV/7: the texts of the Aug. 11-18 statements, the decrees of Aug. 12, the three-power protest and note.
- DDF 1961, II, 226-286.
- *Ulbricht, Chruschtschow und die Mauer*, 108-116; *Chruschtschow und der Mauerbau*, 171-198 (the Warsaw Pact meeting of Aug. 3-5).
- The NATO papers "Soviet Motives and Intentions" and "Military Build-Up", https://www.nato.int/cps/en/natohq/71065.htm.
- Brandt, Berliner Ausgabe, 3, 334 f.; Adenauer, *Reden*, 417 (Regensburg).
## De Gaulle, Discours et messages, vol. 3, 1960 (discours-3-1960, Sonnet reader, merged Dec. 23, 2026; notes/book-checks/discours-3-1960-sonnet.md)
- The 1961 notes, third sequence, speak of Brazzaville, Dec. 15-19, 1960 (note 57): for the 1961 run.
- Upper Volta has no thread; its entries of 1960 stand in `africa` (Cameroon and Madagascar now have threads).
## Documents diplomatiques français 1960, tome I, nos. 236-255 (ddf-1960-1j, Sonnet reader, merged Dec. 23, 2026; notes/book-checks/ddf-1960-1j-sonnet.md)
### Records not yet read
- Moscow telegrams 571 and 611 (Feb. 1960), on the Chinese Ambassador and the friendship declarations, not printed (no. 250, 763 n.2).
- Saigon telegram 461 (May 17) and dispatch 588/AS (May 24), not reproduced.
- NATO delegation telegrams Repan 323, 324 and 334 (June 11-20), on Spaak and the Gates proposal.
- *Kommunist* (Moscow), May 23, 1960; *Politika*, May 21; *Le Monde*, May 12 and June 3.
- Spaak, *Combats inachevés*, vol. 2 (1969), 193.
## De Gaulle, *Lettres, notes et carnets*, t. 13, May 1960 to Nov. 1970 (lnc-13, Sonnet reader, merged Dec. 23, 2026; notes/book-checks/lnc-13-sonnet.md)
### Records not yet read
- A printed copy of t. 13, for "Mme Marchai", perhaps a misprint of the e-book (cal.1969-05-29.france-4).
- The 1968 Who's Who, for which de Leusse sat in the Prime Minister's cabinet (cal.1968-04-10.canada, cal.1968-09-11.canada).
### Dates and facts to settle
- Le Brun: the editor's note has him leave the Economic and Social Council in January 1966, but the letter of May 29, 1969, heads him a member; a list of the Council's members (cal.1966-01.france).
- The day the *Mémorial des compagnons de la Libération* appeared; the book (cal.1961-06-18.france).

## Witcover, pp. 171–254

(*The Resurrection of Richard Nixon*; patch `2026-12-23-b18-witcover-res-2b-sonnet`, merged Dec. 24, 2026.)

- Nixon to Witcover, day unknown: a favorable remark about the opposition is "a device, of course, to show I'm fair-minded" (211). Would be a unit of 1966-67 if dated; Witcover's articles.
- Nixon's claim, day unknown, that reporters' attitude toward him changed after 1962, "a guilt complex" (190). Place it from an interview that dates it.
- Dates to settle, marked "Check:" in the entries: the month of Keene (229), of Romney's theme song (214), of the Currier readings (230), and of the Rockefeller reckoning after New Hampshire (252).
- cal.1968-01.civil-rights-organizations: Witcover prints "Stokely Primary" (231); the Washington and Lee session's date and words in the local or national press of Jan. 1968.

## Buchanan, The Greatest Comeback, pp. 289-380 (b18-buchanan-3, merged Dec. 24, 2026)
- LeMay's remark that more were "scorched and boiled and baked to death" at Tokyo on Mar. 9-10, 1945, than at Hiroshima and Nagasaki (p. 350): the page does not say when he said it. Look in LeMay's own writings. Concerns cal.1968-10-03.elections-1968.
- Agnew's attack on the networks and press (p. 367) is entered as 1969 with a Check for the day.
- Johnson's "great beast" remark to George Ball (p. 332) is entered as 1968; look for the record of the remark (Ball's memoir).
- Humphrey with Maddox, the "big house" words (p. 298): day and place to find in the press of 1968.
- Wallace's April 1968 Gallup share is 9 percent in the book (pp. 291, 304) and 10 in cal.1968-04-21.opinion.
- The Dec. 4, 1967 press memorandum (p. 377): whose hand the marginal note is, and who "D.C." is (cal.1967-12-04.elections-1968-nixon).

## Gellman, Campaign of the Century, pp. 217-269 (b18-gellman-c-3, merged Dec. 24, 2026)
- Chapters 18-20 (pp. 270-323: the recount, fraud charges, Key Biscayne and after): not read; go on from p. 270.
- cal.1960-10-01.elections-1960-kennedy-4: Gellman (p. 218) dates the Minneapolis questions four days after Sept. 26; the Public Papers have Oct. 1.
- cal.1960-11-09.elections-1960-9 and -10: other words from Kennedy after Nixon's statement (p. 254), and Nixon's waking at 6:00, not 6:30 (p. 255).
- cal.1960-10-24.opinion: Gellman's two sets of Harris figures for Texas (pp. 226, 259).
- cal.1960-11-08.elections-1960-count-27: the agent called Robert Sherwood (p. 251) against Jack Sherwood in *Six Crises*.

## Witcover, White Knight, pp. 3-115 (b18-white-knight-1, merged Dec. 24, 2026)
- Baltimore *Sun* accounts of the Steinbock ouster and telephone call (1964, September 1965), of the brokers of record (1965) and of the Holofcener affair (Nov.–Dec. 1963).
- Court record of State v. Grogg and the Maryland Court of Appeals decision (voir dire question); the federal habeas decision.
- The Supreme Court reversal of the Gwynn Oak disorderly-conduct convictions.
- The Baltimore County Human Relations Commission minutes, 1963–65.
- Gene Oishi's *Sun* interview with Agnew, April 1968.

## Witcover, White Knight, pp. 116-233 (b18-white-knight-2, merged Dec. 24, 2026)
- The vote for Agnew for Vice President (cal.1968-08-08.elections-1968-miami-15): Witcover 1,120, CQ 1,119.
- The date of the Order of Ahepa dinner, Mar. 1968 (cal.1968-03.elections-1968-republican-nomination-4), and whether Maryland's caucus was Aug. 3 or Aug. 5 (cal.1968-08-03.elections-1968-miami-8, cal.1968-08-05.elections-1968-miami-8): the press.
- The inauguration day of Jan. 1967 (cal.1967-01.maryland-3) and the day H. Rap Brown was freed on bond (cal.1967-07.civil-disorders-2): the Baltimore *Sun*.
- Agnew's news conferences of 1968 (the *Sun*, the Baltimore *News-American*) and the Gallup release of July 29, 1968.
## CQ Weekly Report, Sept. 2, 1960 (cq-1960-09-02, two Sonnet readers, merged Dec. 23, 2026)
### Sources not yet read
- The appropriations table's House figures for Labor-HEW carry no passage day here (p. 1510): see CQ pp. 561, 1079.
- Where the House Rules Committee's refusal of a school-aid conference has its day (p. 1505 gives none; CQ p. 1373).
- Weekly Report 1960, p. 569: the Southern States' laws on independent electors; p. 571: dues owed to Butler's committee.
- S. Rept. 1139, Part II (Kohler), H. Rept. 2163 (Latin American aid), H. Rept. 2186 (coal mine safety).
- David, Goldman and Bain, The Politics of National Party Conventions (Brookings, 1960).
- The State Department memorandum on Halperin, made public by Keating; McCormack's letter to Walter; the Committee on Political Education's voting analysis (Aug. 1960).
- Voteview rolls for Senate votes 198-207 and House votes 92-93, not linked.
## CQ Weekly Report, Sept. 9, 1960 (cq-1960-09-09, two Sonnet readers, merged Dec. 23, 2026)
### Sources not yet read
- The texts of Eisenhower's requests of Mar. 11 (postal rates), June 1 (to Senator Bennett) and June 3 (veto of an unemployment tax bill), told from CQ's Boxscore Key alone (cal.1960-03-11.congress, cal.1960-06-01.farm, cal.1960-06-03.jobs-and-wages): the *Public Papers* 1960; CQ Weekly Report 1960, pp. 445, 1012.
- The President's minor statements of Aug. 8-Sept. 6 (pp. 1561-62), CQ's one-line summaries: texts in the *Public Papers* 1960.
- Where Kennedy said what Khrushchev quotes (p. 1555).
- Whether the American claims bill the House passed about two weeks before Mar. 15 (cal.1960-03-01.congress) is H.R. 6464 (cal.1960-03-01.congress-2): the Congressional Record, Mar. 1, 1960.
- S. Rept. 86-1919, 86-1921, 86-1814, H. Rept. 86-2174, 86-2199; Wilkins's telegram (NAACP papers); the State memorandum on Halperin; the American Bar Association committee's study.
- The Sept. 8 news story on Hays that CQ quotes (p. 1573) names no paper.
## CQ Weekly Report, Sept. 16, 1960 (cq-1960-09-16, a Sonnet reader, merged Dec. 23, 2026)
### Sources not yet read
- The State-by-State estimates under the new medical care program (p. 1590), for State finance (cal.1960-09-14.medicare-2).
- The sending dates of 1960 nominations and recess appointments the calendar tells by their outcome alone: the Congressional Record; CQ's earlier issues.
- Which of CQ's figures for the Sept. 13 Massachusetts and Washington primaries stand (cal.1960-09-13.governors-ma, cal.1960-09-13.governors-wa): the States' canvasses.
- The Senate's passage of S. 1806, which CQ dates Sept. 9, 1960, after a report of Sept. 3, 1959 (cal.1960-09-06.transportation): the Congressional Record.
## CQ Weekly Report, Sept. 23, 1960 (cq-1960-09-23, two Sonnet readers, merged Dec. 23, 2026)
### Sources not yet read
- The Weekly Report pages these pages refer back to (pp. 840, 1048, 1253, 1522, 1523, 1530, 1556, 1557, 1582, 1584-1587; 1959, p. 1063).
- *New York Times*, Sept. 20, 1960, on free television time (cal.1960-09-20.press-and-broadcasting); *Charleston Post*, Sept. 14, 1960 (cal.1960-09-14.elections-1960-6).
- The number and text of the order of Sept. 6, 1960, suspending the flag-officer limit (cal.1960-09-06.defense-2): the Federal Register.
- The signing day of P.L. 86-762, and the Statutes at Large for P.L. 86-740 to 86-800 (74 Stat.).
- The days of the private vetoes CQ lists by number only (H.R. 6023, 7933, 1456, 8417, 5150): the Public Papers, 1960-61.
### Dates and facts not settled
- Marjorie McKenzie Lawson: CQ, Sept. 23, has her as Wofford's assistant; the Aug. 2 statement as director of the section (cal.1960-09-23.elections-1960-kennedy-25, cal.1960-08-02.elections-1960).
- Whether the "What's Ahead" meetings of p. ii took place: a later issue or the press.
## CQ Weekly Report, Sept. 30, 1960 (cq-1960-09-30, two Sonnet readers, merged Dec. 23, 2026)
### Sources not yet read
- cal.1960-09-28.oil: the FPC's Sept. 28 statement and Phillips Petroleum opinion (FPC reports) not read.
- cal.1960-09-24.immigration: the proclamation of Sept. 24 (Public Papers or Federal Register) not read.
- cal.1960-09-24.white-house, cal.1960-09-23.latin-america-2: the White House releases (Public Papers) not read.
- The laws the lobby article names without a day (PL 86-389, 86-446, 86-449, 86-463, 86-566, 86-575, 86-599, 86-607, 86-665, 86-671, 86-700, 86-703, 86-779, 86-799, 86-542): their signing days are cited in no entry read here; the Statutes at Large, 74 Stat.
- cal.1960-09-30 (lobbies): the *ADA World*, ABA newsletter and Conference of Mayors' *Legislative Digest* for their days.
- H. Rept. 2069, 86th Congress, behind "To check:" on cal.1960-07-01 (civil defense); so are the NYT of Sept. 11, the *Arizona Republic* of Sept. 8, the *Post-Dispatch* of Sept. 22 and *Editor and Publisher* of Sept. 15.
### Threads
- Public power (the APPA and NRECA entries) has no thread; filed under conservation. A thread for power and river projects is proposed.
- Veterans (the American Legion entry) has no thread; filed under congress.
## CQ Weekly Report, Oct. 14, 1960 (cq-1960-10-14, three Sonnet readers, merged Dec. 24, 2026)
### Sources to fetch or find
- cal.1960-10-14.elections-1960-60, -61 (Preston, McSween and the Georgia and Louisiana primaries): the days of the primaries and of Earl Long's death are in the returns and in CQ's issues of Aug.-Sept. 1960.
- cal.1960-10-11.europe-and-the-alliance: the King and Queen of Denmark's itinerary (CQ lists Oct. 15-17).
### Dates and facts not settled
- pp. 1687-1689: CQ's chart of four scores for each Senator and Representative is cited for the highs, lows and summary figures and is not set out member by member; p. 1686: of the House members at 100 percent On the Record, only the counts and those also at 100 percent participation are named. The score tables hold the rest.
## CQ Weekly Report, Oct. 21, 1960 (cq-1960-10-21, three Sonnet readers, merged Dec. 24, 2026)
### Sources to fetch or find
- The polls and reports CQ names (cal.1960-07-06.governors, cal.1960-10-09.elections-1960-2, cal.1960-10-10.elections-1960-5, cal.1960-10-11.elections-1960-3, cal.1960-10-13.elections-1960-4, cal.1960-08-24.elections-1960-5): the newspapers of those days.
- CQ's 1960 Almanac, for cal.1960-10-21.congress-2: p. 1723's text gives 36 House Republican losses on Party Unity roll calls, its scoreboard 35 Democratic wins.
### Names and facts not settled
- The Tampa Klan head Kennedy calls "Mr. Griffin, I believe" (third debate); which Wilmington Nixon visited Oct. 19; whether the SEC appointee Daniel J. McCauley is the roster's Daniel J. McCauley Jr. (keyed mccauley-daniel-j-jr).
- p. 1741 gives wool payments $94 million, p. 1742 $92 million (cal.1960.farm-3, Check).
- CQ dates Nixon's letter to Cooper Sept. 7; the calendar's entry is Sept. 8, the day headquarters issued it (Check on the entry).
- Illinois 20th District: CQ's outlook gives no rating and its Nov. 4 summary does not list the race.
- Ohio 6th: elections/1960.yaml has also a contest of Gladys E. Davis (D) and Ward Miller (R), apparently for the unexpired term, which CQ's pages read do not list.
- Missouri 8th: the outlook names Karl Schupp as the Republican, the list and returns Curtis Tindel (Check on the entry).
## CQ Weekly Report, Oct. 28, 1960 (cq-1960-10-28, four Sonnet readers, merged Dec. 24, 2026)
### Sources to fetch or find
- CQ Weekly Report, Supplement to April 1, 1960, *Elections of 1960* (named p. 1768; biographies pp. 510-555, the House outlook p. 519): incumbents' biographies and votes.
- Newspapers and journals CQ names, to cite first: *Montgomery Advertiser*, Sept. 18 (Elgin); *St. Louis Globe-Democrat*, Apr. 6 (Witwer); *Harvard Law Review*, Oct. 6, as CQ prints the name (O'Connor); *Great Falls Leader*, Sept. 26 (Fjare); *Hutchinson News*, the undated editorial on Theis.
- The network heads' telegram to Kennedy and Nixon, Oct. 25 (cal.1960-10-25.elections-1960-debates): the text.
- The Tax Foundation's study of veterans' benefits (cal.1960-10-25.economy-2); the AFL-CIO's tax study (cal.1960-10-23.economy); the Chamber of Commerce's *Washington Report* (cal.1960-10-14.medicare); the Curtis Publishing newsletter (cal.1960-10-21.trade).
### Seen at the merge, not told
- APP, Eisenhower's Commonwealth Club address, Oct. 20, note 1 (cal.1960-10-20.united-nations-3): the White House the same day made public a statement by Mansfield D. Sprague, chairman of the President's Committee on Information Activities Abroad, denying that the Committee had reached conclusions on U.S. prestige.
### Threads
- Veterans' benefits has no thread; the Tax Foundation study is filed under economy.
## Documents diplomatiques français 1962, tome II, nos. 50-72, run 3 (ddf-1962-2-r03, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/ddf-1962-2-r03-sonnet.md)
### Not reached
- Jean Herly, consul general at Algiers: report on the work of the post in 1962, its own date not given (no. 50, 140 n.1). Archive of the French Foreign Ministry.
### To check
- The Sept. 10 invitation (cal.1962-09-10.france-4) and de Gaulle's answer through Alphand (cal.1962-09.europe-and-the-alliance-france): link once the answer's date is found, DDF 1962 II, later documents.
- Whether Harriman saw Alphand on Sept. 10 (no. 70, 188): cal.1962-09-10.laos.
## Documents diplomatiques français 1962, tome II, docs. 75-92, part (ddf-1962-2-r04, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/ddf-1962-2-r04-sonnet.md)
### Records not yet read
- Tokyo telegrams 1465-1472 of Oct. 1, not printed: the date of Japan's liberalization of imports to 88 percent and what the figure measures (cal.1962-10-01.japan).
- *L'Année politique* 1962, pp. 301, 326-328, 522, 526, 537-539, 543-544, 546-547, to which the volume's notes send.
## Documents diplomatiques français 1962, tome II, docs. 93-116, part (ddf-1962-2-r05, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/ddf-1962-2-r05-sonnet.md)
### Sources to read
- Margerie's other dispatch of Oct. 2 with the chronology of de Gaulle's visit to Germany (II, 268): not printed; for the Sept. 4-9 days.
- L'Année politique 1962 at the pages the notes give (the entries' "To check:" lines).
- Vaïsse, ed., L'Europe et la crise de Cuba (1993), 94 n.31, for Kennedy's letter to de Gaulle of Oct. 22 (II, 315 n.3); FRUS 1961-63, XI, doc. 39, for the like letter to Macmillan.
### Dates and names to settle
- cal.1960-10-24.vietnam-3: Lalouette cites dispatch 1191 of Aug. 24, 1960; the editors read dispatch 119 of Oct. 24 (II, 282 n.2). The embassy's file.
- cal.1962-10-14.africa-algeria-morocco: the editors give Saturday the 14th and Sunday the 15th; Oct. 14, 1962, was a Sunday (II, 305 n.2). The WOR-TV and ABC logs.
- cal.1962-10-18.africa-algeria-morocco: the DDF dates de Gaulle's note Oct. 20, the Lettres, notes et carnets Oct. 18 (II, 307).
- cal.1962-10-16.africa: the "(Check)" on Guantánamo in its line is answered by II, 305 n.3; an edit.
## De Gaulle, Discours et messages, vol. 3, 1961 to July 1962 (discours-3-1961, Sonnet reader, merged Dec. 23, 2026; notes/book-checks/discours-3-1961-sonnet.md)
- Records not yet read: the witnesses the editors' notes name, registered in the witness file (among them Debré's answer to Reynaud of Jan. 20, 1961, the Yaoundé treaty and the Entente accords of Apr. 24, 1961).
- To settle: the day Salan left for Spain, Oct. 11 (p. 328) or Oct. 31, 1960 (p. 282) (cal.1960-10-31.africa-algeria-morocco).
- To settle: the year of Reynaud's letter of Jan. 11, 1960 or 1961 (cal.1960-01-11.france, cal.1961-01-20.france); the letter and the answer.
- To settle: the day Article 16 ended, Sept. 30 or Oct. 1, 1961 (cal.1961-09-30.france).
- To settle: abstentions on the Pompidou program, 149 (headnote) or 119 (chronology) (cal.1962-04-27.france-3).
- To settle: the day of the Senate's rejection of the 1962 finance bill (cal.1961-12-15.france-2).
## FRUS 1961-63, June 1-4, 1961 (`notes/frus-reading/1961-06-1.tsv`; frus-1961-06-1, merged Dec. 23, 2026)
- XXIII, doc. 70 n.3: Phnom Penh despatch 284, March 20, which the editors say concerns an unrelated matter and was not found.
- XII, doc. 307 (the Dominican contingency paper approved May 24), cited at doc. 310 n.2.
- XIII, doc. 230 n.1: Berlin memoranda of the Paris visit, vol. XIV, pp. 80-86; n.2: Laos, vol. XXIV, pp. 214-220.
- V, docs. 88-89 (the June 4 lunch and afternoon), not on this list.
- V, doc. 85 n.0 and doc. 87 n.0: summaries Secto 16 (600.001/6-461) and Secto 25 (751J.00/6-561); doc. 82: the Bureau of European Affairs "Transcript of the Vienna Meeting", 711.11/KE/6-461.
- V, doc. 87 nn.5, 9: the Soviet aide-memoires, Department of State Bulletin, July 3, 1961, 22-24, and Aug. 7, 1961, 231-233.
- V, doc. 82: Khrushchev, The Last Testament, 492-501; Bohlen, Witness to History, 480-482; Salinger, With Kennedy, 175-180; Sorensen, Kennedy, 543-550; Beschloss, The Crisis Years, 192-224.
- XIII, doc. 107 n.1: de Gaulle, Memoires d'Espoir: Le Renouveau, 267-271.
## *Cankao xiaoxi*, Feb. 20 and 21, 1960 (patch `2026-12-23-ckxx-1960-02-20-sonnet`; merger's copy, Dec. 23, 2026)
### Names and figures to check
- Feb. 20, 2: the Chinese names of two Jakarta papers (青年报, 黎明日报).
- Feb. 20, 3: Assistant Secretary of Defense "Bryant" (布莱恩特): which; DoD release of Feb. 15.
- Feb. 20, 3: Canada's January unemployment and employment, garbled on the page: the Dominion Bureau of Statistics release of Feb. 17.
- Feb. 20, 4: the Paris weekly 国际论坛 and its correspondent 吉耶特; the British weekly 世界新闻.
- Feb. 21, 1: the Delhi weekly 思潮 and its claim of a Caroe map.
- Feb. 21, 3: Watkinson's "lightning" missile (闪电), likely Skybolt: Hansard or the British press.
### Days
- Feb. 21, 4: the day the Montevideo Treaty was signed: the treaty's text.
- Feb. 20, 2: the day of the U.S. steel mission's arrival at Delhi: the Indian Express, Feb. 3.
## FRUS, June 4-7, 1961 (patch `2026-12-22-frus-1961-06-2-sonnet`; merger's copy, Dec. 23, 2026)
- Records: Declassified Documents, 1986, 2256, to see what it printed of the June 6 memorandum (cal.1961-06-06.congress).
- Deptel 1304, the message Wailes gave the Shah (XVII, doc. 61): its own day and terms (cal.1961-06-06.iran).
- XVII, doc. 58, NEA's memorandum on Nasser that Rostow answers (cal.1961-06-06.egypt-2).
- XXII, doc. 230, for what the NSC took of Johnson's Korea suggestions (cal.1961-06-06.korea).
- cal.1961-06-05.korea: McConaughy's forecast that Park Chung-hee would replace Chang Do-young; the calendar's July entries have the act.
- I, doc. 66: the text's "[not?]" leaves McGarr's sentence on British and American experience unsure (cal.1961-06-07.vietnam). Check the Lemnitzer Papers.
- V, doc. 91 has Dirksen ask whether "the Germans" are all out of Austria, perhaps for "the Russians" (cal.1961-06-06.berlin-and-vienna-10).
## FRUS, June 7-12, 1961 (patch `2026-12-22-frus-1961-06-3-sonnet`; merger's copy, Dec. 24, 2026)
- The telegrams, letters and memoranda that the documents' footnotes name are witness rows, unread (`sources/witnesses/`, from `notes/frus-reading/1961-06-3.tsv`).
- X, doc. 227: Appendix B of the Lemnitzer estimate, the list of second- and third-line Cuban leaders, is not printed (cal.1961-06-08.cuba-2).

## *Cankao xiaoxi*, Feb. 23-24, 1960 (patch `2026-12-23-ckxx-1960-02-23-sonnet`; merger's copy, Dec. 24, 2026)

- cal.1960-02-19.china-2 to china-5 (Parsons at Milwaukee): the address in full, to be read in the Department of State Bulletin; Cankao prints a digest.
- cal.1960-02-22.india (Nehru in the Lok Sabha): the Lok Sabha Debates of Feb. 22, 1960.
- cal.1960-02-19.taiwan (the joint warning): the United Commentary 联合评论 of Kowloon, Feb. 19, 1960, for the full text and all the signers.
- cal.1960-02-08.defense-13 (Pearson on Allen Dulles's testimony): which committee and day; the witness rows x.1960-01-29 and x.1960-02-24 are of the Preparedness subcommittees, the column names Armed Services.
- cal.1960-01-16.congress-3 and -4: the Harvard study "Ideology and Foreign Affairs" in the Senate Foreign Relations Committee's print.

## FRUS, June 12-15, 1961 (patch `2026-12-22-frus-1961-06-4-sonnet`; merger's copy, Dec. 24, 2026)

### Foreign

- cal.1961-06-17.testing: the U.S. aide-mémoire delivered at Moscow June 17, text in *Documents on Disarmament, 1961*, 189-195 (not read).
- cal.1961-05-27.vietnam: Kennedy's May 29 letter to ambassadors and covering memorandum, *American Foreign Policy: Current Documents, 1961*, 1345-1347 (not read).

## *Cankao xiaoxi*, Feb. 25-26, 1960 (patch `2026-12-23-ckxx-1960-02-25-sonnet`; merger's copy, Dec. 24, 2026)

- Koirala's visit (Feb. 25, p. 1): what came of it.
- The names of the Somaliland premier and capital in the Yang Hsi-kun matter.
- The Bolivia item (Feb. 25, p. 3) ends garbled in the copy; a page image would give the sentence.
- Time and Tide's "Africa" is dated "Feb. 30" by the page.
- Readings of several of the Taiwan motion's sponsors, of Kagawa, Anami and Hayashi, and of the Latin American visitors and the Libyan minister named in the Taipei dispatches.
- The originals behind the paper's digests (*Canadian Tribune*, *Avenir*, *Dagong bao*, *Yomiuri*, *Nihon Keizai*, *Knjizevne novine*, *Borba*, *Politika*) were not read.

## *Cankao xiaoxi*, Feb. 27-28, 1960 (patch `2026-12-23-ckxx-1960-02-27-sonnet`; merger's copy, Dec. 24, 2026)

- Latin forms not confirmed, each with a Check or written as the page suggests: Akatsu, Ogihara Hisao, Goray, Teng Chuan-kai, Tang Tsung, Pelikán, Errázuriz, Galamno, Torres (given name), Beal and Butler (given names). Look in the national name authorities.
- Feb. 27, 2: the Thai papers' names; the Sudanese premier 阿希德, tagged as Abboud with a Check.
- Feb. 28, 4, item 1: the headline says the United States once allotted money for an armed conquest of Cuba; the body does not say so, and the entry leaves it out. UPI's English dispatch of Feb. 23 would settle it.
- Feb. 28, 4, item 10: the headline says the Puerto Rico Communist Party; the dispatch is about the court at San Juan, Argentina, and the entry follows the dispatch.

## FRUS, June 20-22, 1961 (patch `2026-12-22-frus-1961-06-6-sonnet`; merger's copy, Dec. 24, 2026)

### The calendar

- `cal.1961-06-20.transition-and-staff` cites FRUS 1961–63, XXII, doc. 330 (the June 20 White House meeting with Ikeda, with its note on China), but does not tell its substance; doc. 330 was not on the run's list. Read it and join it to the sitting.
- `cal.1961-06-20.japan-4`: Kennedy's remarks to the Japanese Economic Mission, as recalled by Rusk (XXII, doc. 332); their date is wanted from the Public Papers or the Appointment Book.
- `cal.1961-06-21.laos`: the date of Couve de Murville's "recent visit" to Geneva, as Harriman recalls it (XXIV, doc. 115).
- `cal.1961-06-23.trade`: who "Jacques" is in the Feldman talk of June 23-24 (IX, doc. 219 n.2); the memorandum is in the IX supplement, not read.
- VIII, doc. 31's planning schedule and Annex A are "not found attached": Kennedy Library, NSF, Meetings and Memoranda, NSC Organization and Administration.

### Names

- `sources/people.yaml` `liao-wenyi` (Thomas Liao) carries polity prc, though FRUS 1961–63, XXII, doc. 32 n.1 shows him an exile in Japan: check the row.

## FRUS, June 22-26, 1961 (patch `2026-12-22-frus-1961-06-7-sonnet`; merger's copy, Dec. 24, 2026)

### The calendar

- `cal.1961-06-23.trade`: answers the June 20-22 lead: "Jacques" is S. B. Jacques (E/OR), by FRUS VII-IX microfiche supp., doc. 447. "Vincent" read as Carl Vinson and "Dorn" as W. J. Bryan Dorn: confirm.
- The documents named in FRUS's notes and not held stand behind "To check:" on their entries and as witness rows (Confe 210 and 279 and 751J.00 telegrams; Stevenson's memorandum of June 27 and letter of July 3; Battle's June 30 and Rusk's July 9 memoranda; JCSM-431-61; telegram 557 from Conakry; Lleras's June 21 memorandum, Mudd Library).
- `cal.1961-06-24.thailand-4`: the days of the evacuation of the Chinese Nationalist irregulars from Burma, Laos and Thailand (XXIII, doc. 5) are wanted from another source.
- `cal.1961-06-24.testing`: the date of Galbraith's memorandum to the President on resuming tests (XXV, doc. 125 quotes it).
- `cal.1961-06-30.cuba-2`: who "Joe" is, writer of the July 5 note to Hilsman (X-XII microfiche supp., doc. 266).
- State circular 2042 (June 17), USUN 1275 (June 19) and 1304 (June 30) on the disarmament talks are in the VII-IX microfiche supplement: for that volume's reading.

## FRUS, June 26-28, 1961 (patch `2026-12-22-frus-1961-06-8-sonnet`; merger's copy, Dec. 24, 2026)

### Sources not reached

- FRUS 1961–63, XII, doc. 14: Parts II (political appreciation), III (Castro influence) and V (collective action) of Stevenson's report are not printed (Department of State, Central Files, 033.1100-ST): `cal.1961-06-27.latin-america-2`.
- XVII, doc. 68: the eight-page discussion of NIE 36-61 (FRUS supplement): `cal.1961-06-27.egypt`.
- XXII, doc. 36: the appended analysis of a Chinese nuclear capability (FRUS supplement): `cal.1961-06-26.china`.
- XVII, doc. 69: the appendix to the Joint Chiefs' memorandum on Iran: `cal.1961-06-28.iran`.
- XXIII, doc. 414: the telegram to Bangkok as sent (another reading list's document): `cal.1961-06-26.thailand`.
- IX, doc. 301: the Commerce press release of June 22 (not found by FRUS); Polto 1758 of June 26, content not given: `cal.1961-06-22.trade-3`, `cal.1961-06-28.trade`.
- *Newsweek*, July 3, 1961: `cal.1961-06.press-and-broadcasting`, `cal.1961-06-27.berlin-and-vienna-13`.

### To check

- That Thomas Liao is Liao Wenyi 廖文毅 (tagged `name:liao-wenyi` on that understanding; Wikipedia and Wikidata refused the lookup, rate limit): `cal.1961-06-26.taiwan-3`.
- XXIV, doc. 121: which Johnson (besides McConaughy) Cottrell's paper went to: `cal.1961-06-26.laos-4`.

## FRUS, June 28-30, 1961 (patch `2026-12-22-frus-1961-06-9-sonnet`; merger's copy, Dec. 24, 2026)

- Documents on Disarmament, 1961, 199-213: the text of the Soviet statement of June 27 (`cal.1961-06-27.testing`).
- Department of State Bulletin, July 24, 1961, 139-44: Stevenson at the National Press Club, June 26 (`cal.1961-06-26.united-nations-2`).
- Department of State Bulletin, Dec. 11, 1961, 993: the text of Kennedy's May 29 letter to chiefs of mission.
- E/CN.7/SR.466: whether the American estimates of illicit opium were given on May 1 (`cal.1961-05-01.narcotics`).
- XXV, doc. 172: the tabs, not printed there; Stevenson's June 26 notes are in XXII, doc. 34, which another run reads.
- XXI, doc. 117: JCSM-409-61, June 15, and the text Nitze recommended on July 27.

## *Cankao xiaoxi*, Mar. 1 and 2, 1960 (patch `2026-12-23-ckxx-1960-03-01-sonnet`; merger's copy, Dec. 24, 2026)

### Sources not reached
- The originals of the pieces the paper translates, for the primary cite: *Daily Mail* (Iddon), *Daily Telegraph*, *Daily Worker*, *Financial Times*, Feb. 24 to 26; *Wall Street Journal*, Feb. 15 and 16; Lippmann, *Washington Post*, Feb. 23; *Salzburger Volksblatt* (Schremke).
- Nehru's statement of Feb. 29: Lok Sabha and Rajya Sabha Debates (`cal.1960-02-29.india-2`).
- Khrushchev's Jakarta press conference of Feb. 29: the text, *Pravda* (`cal.1960-02-29.soviet-union`, `cal.1960-02-29.soviet-union-2`).

### Names to settle
- 沙佐诺 (Indonesian navy information chief), 小史密斯 (Inland Steel), 范海宁 (American Social Health Association), 宾逊 (*World-Telegram and Sun*), 韦佛 and 霍华德 (cancer research body), 泰罗 (London doctor), 根金斯, 董大成's own spelling: each entry carries a Check.

## *Cankao xiaoxi*, Mar. 3-4, 1960 (patch `2026-12-23-ckxx-1960-03-03-sonnet`; merger's copy, Dec. 24, 2026)

### Foreign
- Santiago, Feb. 29-Mar. 1 (`cal.1960-02-29.latin-america-trip-8`, `cal.1960-02-29.latin-america-trip-7`, `cal.1960-03-01.latin-america-trip-7`): the reception, banquet and cultural institute remarks are known only from dispatches; look in the Public Papers, 1960-61.
- Mar. 3, 1 (`cal.1960-02-29.india-12` and following): the originals of *Le Monde*, *L'Aurore*, the *Gazette de Lausanne*, the *Birmingham Post* and the Indian papers are not held.
- Names the pages give only in Chinese, each with a Check on its entry: 团结报, 亨利·彭纳泽, 阿布吉达里, 布兰肯海麦尔, 汉弗莱斯, 科琴斯, 萨雷, 佐林, 戴维·威尔斯, 奥迪斯, 衣越艾卡.
- Mar. 4, 4 (`cal.1960-03-04.taiwan`): the *Mainichi* correspondent's article is called only recent on the page; the Japanese original would give its day.
## Cankao xiaoxi, Mar. 5 and 6, 1960 (cankao-xiaoxi-1960-03-05, Sonnet reader, merged Dec. 24, 2026)
### Foreign
- Mar. 6, 1: the Nepalese delegation's names are read from Chinese (`cal.1960-02-28.nepal`; Kathmandu, *Indian Express*, Feb. 28): look in the Gorkhapatra or the joint communiqué in March.
- Mar. 5, 3: the Paris weekly 听众: its title and the article of Feb. 19.
- Mar. 6, 2: the Indonesian papers 印度尼西亚火炬报, 独立报, 永恒日报 and 印度尼西亚群岛报, to be identified.
- Mar. 5, 2: the Iraqi writer 艾明·阿瓦尔 in *al-Nida'* (`cal.1960-02-15.iraq-2`).
### National
- Mar. 5, 4: whether the Berkeley announcement of Jan. 2 (Reynolds, the Richardton meteorite) is of 1960 (`cal.1960-01-02.space`).

## *Cankao xiaoxi*, Mar. 8, 1960 (patch `2026-12-23-ckxx-1960-03-07-sonnet`; merger's copy, Dec. 24, 2026)

### Sources to read

- The originals the paper digests, each a primary witness of its entry, none read: the Sunday Times, Mar. 6 (Fergusson's interview with Nehru); the Canadian Tribune, Mar. 7 (Gordon); the Daily Telegraph, Feb. 25; the New York Herald Tribune and the Scotsman, about Mar. 3 to 5 (Qassim); Newsweek, Feb. 15 (Montgomery); Al-Ahram, Jan. 30; Komunist, Feb. 25 and Mar. 3; Borba, Jan. 19; Politika, Feb. 5; Volksstimme, Jan. 26; Zhen Bao, Feb. 23; the Sunday Times, Feb. 21 (Hughes).
- The People's Daily of about Mar. 4 (the article on United States China policy) and of Mar. 6 (the editorial on Khrushchev's tour).

### Matters to check

- The English titles of Boyd-Orr and Townsend's book, Montgomery's book and the Tibet Society booklets; the Spanish title of Magnien's book.

## *Cankao xiaoxi*, Mar. 9-10, 1960 (patch `2026-12-23-ckxx-1960-03-09-sonnet`; merger's copy, Dec. 24, 2026)

### Sources to read

- The originals the paper digests, none held: the *Le Monde* series of Feb. 10-11 on Angola; the *New York Post*, "Behind the Shutters" (Feb. 5); Alphaeus Hunton in *New Age* (Jan. 28, Feb. 4) (Mar. 10, 4).

### Matters to check

- Mar. 9, 4: 晓波, head of the environmental cancer section of the U.S. National Cancer Institute, may be Wilhelm C. Hueper (from memory, not checked); the *Newsweek* interview of early January would settle it (`cal.1960-01-12.health-3`).
- Mar. 10, 4: 威廉·薛曼 of the American Committee on Africa may be William Scheinman (from memory, not checked) (`cal.1960-03-07.angola`).

## *Cankao xiaoxi*, Mar. 11-12, 1960 (patch `2026-12-23-ckxx-1960-03-11-sonnet`; merger's copy, Dec. 24, 2026)

### Sources to read

- India's third White Paper on the boundary, the primary record of Nehru's letter of Mar. 4; not held (`cal.1960-03-04.india-6`, `cal.1960-03-10.india-4`).
- FRUS 1958-60 for the record and place of the chiefs of mission's conference of Mar. 14-17, which the page puts at Manila (`cal.1960-03-03.china-foreign`).

### Matters to check

- The UAR's "Foreign Minister Sabry": the page gives no given name; which Sabri led the Latin American mission is to be settled from a record (`cal.1960-03-07.egypt-4`).
- Khrushchev's visit announced for Mar. 15-29: whether it was put off, from the public record of the visit (`cal.1960-03-10.france-4`).
- Readings of the Japanese names (Iwanaga, Katayama, Yanase, Ikeda) want an authority (L5) (`cal.1960-03-08.china-bomb`, `cal.1960-01-06.japan-10`, `cal.1960-03-08.japan-2`).

## *Cankao xiaoxi*, Mar. 13 and 15, 1960 (patch `2026-12-23-ckxx-1960-03-13-sonnet`; merger's copy, Dec. 24, 2026)

### Matters to check
- Names the pages give only in Chinese, written in characters with a Check: 阿里松 (Uruguay), 比洛里亚 (Venezuela), 胡·哈第曼 and 布鲁格曼 (on Strong's book), 巴斯卡劳 (All India Radio), 乌马尔·甘尼 (Indonesian air force), 乌维略斯 (Uruguay), 克菲, 布哈韦亚, and the Argentine paper 修养报. Look in the originals or other reports of the days.
- He Jufan and Zheng Riying (Taiwan): the Latin forms are pinyin from the characters; the spellings they used are not found.
- Mar. 13, 4: living costs in Uruguay "1950", probably 1959; the issue of *El País*.
- Mar. 13, 3: Reuters' New Hampshire totals (42,969; 65,077): the certified canvass.

## *Cankao xiaoxi*, Mar. 16 and 17, 1960 (patch `2026-12-23-ckxx-1960-03-16-sonnet`; merger's copy, Dec. 24, 2026)

- Mar. 17, 4: the Algerian Provisional Government's statement of Mar. 14 at Tunis is known here only through reactions; its text is the primary witness.
- Mar. 17, 1: Raghu Vira's Rajya Sabha speech on a coming Chinese bomb test in Xinjiang ("last week"): the Rajya Sabha debates.
- Mar. 17, 2: *Yomiuri* and *Nihon Keizai* of Mar. 14 on the Yoshida-Sato-Ikeda meeting; FRUS 1958-60, XVIII, doc. 151.
- Mar. 17, 4: Ibrahim's resignation was unconfirmed at Rabat; the date of its announcement is to be found.
- Mar. 17, 1: Chen Cheng's report to the National Assembly: the Central Daily News text.

## *Cankao xiaoxi*, Mar. 18 and 19, 1960 (patch `2026-12-23-ckxx-1960-03-18-sonnet`; merger's copy, Dec. 24, 2026)

### Records
- cal.1960-03-16.testing-8 (Eisenhower's news conference): read the Public Papers, 1960-61, 293 ff., for the wording on disarmament, China, Berlin and Nixon.
- cal.1960-03-15.china (Chen Yi to Subandrio): the letter's text as published at Peking on Mar. 17 (*Renmin ribao*, Mar. 18).

### Names not fully given
- The Labour member Smith (Mar. 15), Lieutenant Eddy (Djakarta), Ponce and Videra (Cuban officers), the Burmese cabinet's names read from characters: Hansard, and the Cuban and Burmese press.
## Brezhnev, Rabochie i dnevnikovye zapisi, I, pp. 38-131 (brezh1a, a Sonnet reader, merged Dec. 23, 2026)
- The calendar has no section for November 1971: the officers' service statute of Nov. 18, 1971 (w.brezhnev-rabochie-i-dnevnikovye, I, 122 n.65) is told in `cal.1967-10-12.defense-soviet-forces`; give it its own entry if a section is made.
- No 1974 section: the Vilyui station's second stage, 1974-76 (I, n.121), told in `cal.1968-12.soviet-union-2`; give it its own entry if one is made.
- Works the editors' notes cite and the series has not (witness rows, unread): *Никита Хрущев. 1964* (Moscow, 2007); *Молотов, Маленков, Каганович. 1957* (1998); *Декреты советской власти*, XI. The legends' archival files (RGANI, f. 80, op. 1) are not held.
## Brezhnev, Rabochie i dnevnikovye zapisi, I, pp. 132-181 (brezh1b, a Sonnet reader, merged Dec. 23, 2026)
- Protocols of the Politburo, 1966 (RGANI), the sittings of May 4, May 16, June 16, July 15, Sept. 3 and 8-9, cited through the editors only.
- Ulbricht's written statement left with Brezhnev, Sept. 10, 1966 (I, 155): not held.
- The MID materials for de Gaulle, May 30, 1966 (I, 173 n.35): not held.
## Brezhnev, Rabochie i dnevnikovye zapisi, I, pp. 293-347 (brezh1c, a Sonnet reader, merged Dec. 23, 2026)
- cal.1968-11-26.soviet-union-leadership-2: the Czech deputy premier "F. Gomouz" (p. 332), perhaps František Hamouz; a Czechoslovak government list.
- The "Operation Tumor" of No. 72 (p. 307) is not identified by the editors; the Politburo protocol of May 16, 1968 (RGANI, not held).
- Who talked with Goldberg (p. 301): the editors say probably Gromyko; the Gromyko-Goldberg record (FRUS 1964-68, XI).
- I, 336 n.2 dates the Politburo decision on the Hungarian delegation Aug. 30, 1968, after the visit (June 27-July 4): a misprint, the decision's day not told; the protocol.
- cal.1968-04-11.soviet-union-leadership-2: which Borodin, of the secretaries received (I, 303); not the ZIL director of the register's row.
## Brezhnev, Rabochie i dnevnikovye zapisi, I, pp. 182-292 (brezh1e, a Sonnet reader, merged Dec. 23, 2026)
- The Soviet note to Bonn printed Feb. 8, 1967 (I, 272 n.56) and the Pravda article of May 27 (I, 278 n.134): the prints.
- Brezhnev's letter to Castro, June 23, 1967 (I, 292 n.328), and Polyansky's note of Nov. 2 (I, 289 n.282): not read.
- cal.1967-05-22.soviet-union-leadership-4: which Seebohm (I, 219); the page gives no first name.
## Brezhnev, Rabochie i dnevnikovye zapisi, I, pp. 348-452 (brezh1d, a Sonnet reader, merged Dec. 23, 2026)
- The Central Committee's cipher telegram to Gottwald on Svoboda (I, 439 n.57), drafted by Molotov, corrected by Stalin: no date given.
- Kosmos-305 and Kosmos-306 (I, 449 n.227): the Soviet announcements in the press (`cal.1969-10-22.soviet-union-space-2`, `cal.1969-10-24.soviet-union-space`).
- The Politburo of Sept. 9, 1969 (I, 448 n.220) and the joint statement of Oct. 27: Pravda's print.
## FBI file 44-28601 (Liuzzo), parts 2, 3, 5, 6 (liuzzoa, c, d, Sonnet readers, merged Dec. 24, 2026)
- Part 1 of the Vault release (the first papers of Mar. 25-26) is not on the owner's Drive; the FBI Vault.
- Not released: part 3, report pp. 25 and 43-44; the b7A blocks of the arrested men's statements and the cadets' accounts (part 2, PDF pp. 19, 22-37; part 3, pp. 64-67).
- Liuzzo's unmailed letters (part 3, PDF p. 45) and her letter to the Detroit Free Press on the Hoffa charges (p. 11): find and date them.
- The Klan's Mar. 20 parade request: the city's answer (part 3, PDF p. 82, Mayor Earl James).
- The Fulton County charter of the United Klans, Feb. 21, 1961: the court record.
- The Detroit, Baltimore and Atlanta papers on the car and the SCLC registration cards (part 3, PDF pp. 36-37).
- The day Wilkins pleaded under the National Firearms Act, and which probation term is right (`cal.1964-03-11.alabama`); the outcome of the Nov. 7, 1964 charge (`cal.1964-11-07.alabama`): court records.
- The Laboratory's Apr. 28 firearms findings (`cal.1965-04-28.civil-rights-the-executive-2`): later parts of the file.
- The Congressional Record pages of the Mar. 29 floor speeches, and Paul Hope in the *Washington Star*, Mar. 28 (`cal.1965-03-29.alabama-3`, `cal.1965-03-29.baker`, `cal.1965-03-29.congress`).
- The *Washington Post*, Apr. 21, 1965, in print (`cal.1965-04-21.alabama`); the *Tuscaloosa News* photograph of the rally (`cal.1965-04-24.alabama`); the *Birmingham Post-Herald*, May 1 (`cal.1965-05-01.alabama`).
- The day of Scoggins's order, struck out (`cal.1965-04-25.alabama`): a less redacted release.
## FBI file 44-28601 (Liuzzo), parts 4, 7, 8 (liuzzob, e, f, Sonnet readers, merged Dec. 24, 2026)
- Part 1 of the file: not in the owner's Drive.
- Detroit News, Mar. 26, and Detroit Free Press, Mar. 27, 1965: quoted in the Detroit report, not read.
- Cited by the file, not held: Shroder to Rosen (Mar. 27), Rosen to Belmont (Mar. 30 and Apr. 2), Baumgardner to Sullivan (Mar. 31), Hoover's enclosure to Watson (Apr. 1; Johnson Library).
- The day of Liuzzo's letter to the Detroit Free Press on the Hoffa prosecution (part 4, p. 103; part 7a, p. 55).
- Part 7a, section IV, on the shooting itself: its pages withheld. The American Oil charge tickets of Mar. 25 (part 7b, p. 46): no result in part 7.
- The results of the Laboratory's cartridge-case comparison of Apr. 9 are not in part 8.
- The Detroit News clipping of May 17 (part 8, l8b, p. 40), too faint to read.
- The papers and days of the clippings at part 8, l8b, pp. 55-58 and 60 (Thigpen, the sign, Cherry, Mayes, the segregationist page).
## FBI file 44-28601 (Liuzzo), parts 9-12 (liuzzog, h, i, Sonnet readers, merged Dec. 24, 2026)
- Part 1 of the file is not on the owner's Drive.
- Rosen to Belmont, Aug. 23, 1965 (part 9, PDF p. 101); Huie airtel of May 5, the Bureau airtel of May 12 and the Birmingham airtel of July 8: in later or missing parts.
- The July 12 Birmingham memorandum (part 9, p. 72) and the Aug. 10 memorandum (p. 88): enclosures not in the part. The second page of the Director's airtel of May 13 (p. 43) and the rest of Rosen's memorandum of May 7 (p. 47) are missing.
- The transcripts of the May 3 trial (parts 9 and 10) and the blacked-out pages of part 10 (PDF pp. 14, 27, 57, 67, 79) and part 11 (p. 11): a fuller release.
- The Department memoranda of Nov. 13, 19 and 20, 1965 (part 11, PDF pp. 20-21, 33, 34).
- The *Tampa Tribune*, *Tampa Times* and *St. Petersburg Times* of Aug. 18-19, 1965; the day the *Washington Evening Star* printed the letters stamped Oct. 20.
- The day of the National States Rights Party's move to Birmingham (cal.1960-06.right-and-the-military): The Thunderbolt, 1960. The day of Gamble's statement on the retrial (cal.1965-08.alabama): Oakland Tribune, Aug. 1965.
- The result of Murphy's revived suit against Rowe (part 12, PDF p. 86) and of the settlement proposed by Rowe's lawyer (p. 82); the Fifth Circuit appeal (pp. 52-54; part 13).
- The Un-American Activities Committee's interview of Rowe set for Jan. 10, 1966 (part 12, PDF pp. 88-89); Reader's Digest, Jan. 1966, on the FBI's civil rights work, and the Cumberland editorial it answered (p. 60); the Birmingham News of Jan. 15, 1966, car advertisement (p. 98).
## FRUS of Nov. 18-21, 1961 (frus-1961-11-8, merged Dec. 23, 2026)
- The unprinted records behind the new entries (`sources/witnesses/1961.yaml`): the unedited draft of the Kennedy-Adenauer memorandum, the Adenauer briefing and the 5 p.m. memorandum (Lot 65 D 366, CF 1994); Telegram 1517 from Moscow (`cal.1961-11-20.berlin-and-vienna-4`); the Silver memorandum (`cal.1961-11-17.vietnam-9`).
- The talks with Balaguer (FRUS 1961-63, XII, doc. 330, citing Martin, *Overtaken by Events*, 82-83): `cal.1961-11-20.latin-america-dominican-republic`.
- Whether Rusk's "November 18 press statement" on Finland (FRUS 1961-63, XVI, doc. 201, n.1) is his press conference of Nov. 17 (*Department of State Bulletin*, Dec. 4, 1961, 924): `cal.1961-11-18.finland`, `cal.1961-11-17.latin-america-dominican-republic-5`.
## FRUS Feb. 28 and 29, 1964 (frus-1964-02-9, Sonnet reader, merged Dec. 23, 2026)
- The unread records the footnotes cite (witness rows of this patch), above all Moscow telegrams 2690 and 2693 (cal.1964-02-28.soviet-union).
- FRUS 1964-68, XVI, docs. 15-20, on the Inonu-Papandreou plan (cal.1964-02-29.cyprus-2).
- The day of McCloy's vague word from Nasser that the UAR planned no extensive missile force (XVIII, doc. 22): McCloy's missions to Cairo (cal.1964-02-29.egypt-3).
- When CINCSTRIKE/USCINCMEAFSA was designated and CINCARIB redesignated USCINCSO; X, doc. 16 gives neither day (cal.1964.defense-2).
- The day of Johnson's approval of Bundy's memorandum, XIV, doc. 13 (cal.1964-02-29.space).
- cal.1963-10-17.space dates the General Assembly's resolution on weapons in orbit Oct. 17; XI, doc. 15 n.3 has Resolution 1884 adopted Oct. 18 (the identification "apparently"). Where to look: a third record.
## FRUS Mar. 1-3, 1964 (frus-1964-03-1, Sonnet reader, merged Dec. 23, 2026)
- The day of Wilson's talk with Rusk before Mar. 2 (XII, 227, n.5; `cal.1964-03-02.britain-3`): RG 59, Central Files 1964–66, POL 12 UK.
- The day of the Ball–Bundy telephone conversation on the trade conference (XXXIII, 290, n.2; `cal.1964-03-03.trade`): Ball Papers, Johnson Library.
- The day Stevenson made the statement on airlift for the Cyprus force (XXXIII, 475, n.3; `cal.1964-03-23.cyprus`): Department of State Bulletin, Mar. 23, 1964, 465–66.
- The day of Johnson's talk with Makarios "last year" (XII, 227, n.4; `cal.1964-03-02.britain`): FRUS 1961–63, XVI, doc. 263, against `cal.1962-08-30.middle-east-johnson-trip`.
- Who Chamberlain is at the Mar. 3 meeting (XI, 17; `cal.1964-03-03.testing`): Seaborg, Journal, vol. 8.
- Whether "General Phouma" in Rusk's message is Phoumi Nosavan (I, 64; `cal.1964-03-01.laos`).
- Telegram 870 from Phnom Penh is dated Mar. 3 in XXVII, 110, n.3, and Mar. 4 in XXVII, 111 (`cal.1964-03-03.cambodia-2`): Central Files, POL 27–13 CAMB.
## FRUS of Nov. 22, 1961 (frus-1961-11-9, Sonnet reader, merged Dec. 23, 2026)
- NSAM 56, on paramilitary requirements (named by FRUS 1961-63, VIII, doc. 59, as "Document 33"): `cal.1961-11-22.defense-4`.
- The marginal notes on the NEA copy of the Talbot memorandum (XVII, doc. 144, n.0: Lot 64 D 40), content and date not given: `cal.1961-11-22.israel`.
- The date of the draft Bethe Report (VII, doc. 96, cited by doc. 100): `cal.1961-11-22.testing-3`.
- The Nov. 21 talks and military briefing, only recalled in XIV, doc. 221: `cal.1961-11-22.berlin-and-vienna-10`.
- The 1965 median (340) of the Nov. 9 missile estimate lies above its range (250-325) in VIII, doc. 57, Annex I: `cal.1961-11-09.defense-soviet-forces`.
## FRUS of Nov. 23-27, 1961 (frus-1961-11-10, Sonnet reader, merged Dec. 23, 2026)
- The day and place of the Kekkonen-Khrushchev talks and luncheon, and the communiqué's text (New York Times, Nov. 26, 1961): `cal.1961-11-25.finland`.
- The content of the Hong Kong Observer article of Nov. 8, 1961 that Diệm read from (FRUS 1961-63, I, doc. 278): `cal.1961-11-25.vietnam-7`.
- Gilpatric's defoliant memorandum: Declassified Documents, 1978, p. 50B (FRUS 1961-63, I, doc. 275, n.2): `cal.1961-11-21.vietnam-2`.
## FRUS of Nov. 28-29, 1961 (frus-1961-11-11, Sonnet reader, merged Dec. 23, 2026)
- SNIE 13-3-61, Nov. 30, the Johnson Library's estimate, not read (FRUS 1961-63, XXIV, doc. 238): `cal.1961-11-30.china-2`.
- Macmillan, *Pointing the Way*, 415-425: the Nov. 24-26 talks and the Nov. 27 letter (XIV, doc. 225, n.2): `cal.1961-11-24.france`, `cal.1961-11-27.britain`.
- Lansdale's handwritten letter to Gen. Samuel T. Williams, Hoover Institution, Williams Papers (I, doc. 293): `cal.1961-11-28.vietnam-8`.
- Telegram 927 and airgram A-391 from Warsaw, the 107th Beam-Wang talk (XXII, doc. 78, n.1): `cal.1961-11-28.china-3`.
- The Collins of Lansdale's memorandum (XXIII, doc. 81), the drafter Wortzel (XVI, doc. 49) and the drafter Gatch (XIX, doc. 64): FRUS's lists of persons for these documents name none of them: `cal.1961-11-29.cambodia`, `cal.1961-11-29.poland`, `cal.1961-11-29.afghanistan`.
## FRUS of Nov. 30, 1961 (frus-1961-11-12, Sonnet reader, merged Dec. 24, 2026)
- The records behind each "To check:" of the run's entries (Central Files, Kennedy Library, DCI files, Bowles Papers, Seaborg's journal, Taylor Papers).
- O'Brien, *To Katanga and Back*, 320-26, and Urquhart, *A Life in Peace and War*, 179-84, on the Nov. 29 incident at Elisabethville, no cards in the series: `cal.1961-11-29.congo-2`.
- Whether FRUS's "Jerry Johnson" is Gerald W. Johnson (VII, doc. 104): `cal.1961-11-30.testing-4`.
- The "Spender" whose plea swayed Rusk (XXIII, doc. 206): `cal.1961-11-30.west-new-guinea-3`. The Argentine Foreign Minister of XII, doc. 121, not named: `cal.1961-11-30.cuba-3`.
- The year of McCone's talk with Kennedy on Tibet, "January 7" (XXII, doc. 79, n.5): `cal.1962-01-07.china-tibet`.
- Duncan, Assistant Secretary of Agriculture, and the Secretariat's Mr. Chai, named by surname only: `cal.1961-11-30.trade`, `cal.1961-11-30.middle-east-johnson-plan-7`.
## FRUS June 1-6, 1966 (frus-1966-06-1, Sonnet and Haiku readers, merged Dec. 23, 2026)
- FRUS 1964-68, XXV, doc. 343 n.2 and n.4: Rusk's memorandum of May 30 and CIA's memorandum on the border disturbances (not found), not printed; which of "Yes" and "No" Johnson checked on an Ayub letter: `cal.1966-06-02.pakistan`.
- FRUS 1964-68, XXV, doc. 344 n.3: Rawalpindi telegram 737: `cal.1966-06-07.pakistan`.
- FRUS 1964-68, XXV, doc. 535: King Zahir Shah's last visit to the United States, with Indiana, undated; no entry for it found: `cal.1966-06-01.afghanistan`; n.5, Steeves's memorandum to Maiwandwal on the Helmand, not found: `cal.1966-06-01.afghanistan-2`.
- FRUS 1964-68, XII, doc. 123 n.3: the telegram with the text of Fanfani's Eximbank aide-mémoire, not found: `cal.1966-06-05.europe-and-the-alliance-5`.
- FRUS 1964-68, XII, doc. 333: the memorandum of conversation of June 21 and William Bundy's of June 22 with Ronning, not printed: `cal.1966-06-21.vietnam-diplomacy`.
- FRUS 1964-68, XIII, doc. 173 n.2: the Acheson group's Tab A, not printed: `cal.1966-06-03.europe-and-the-alliance-3`.
- FRUS 1964-68, XXIV, doc. 619: only the conclusions of SNIE 70-66 printed: `cal.1966-06-02.south-africa`.
- FRUS 1964-68, XXXIII, doc. 383 n.2: Saunders's "Forward Planning: United Nations" (Apr. 25), not printed: `cal.1966-04-25.united-nations`.
- FRUS 1964-68, XXXIV, doc. 47 n.3: Deptel 1285 to Brussels on ELDO, not found: `cal.1966-05-16.space`; doc. 84, the INTELSAT resolution of May 27, not printed: `cal.1966-05-27.space`.
## FRUS June 7-9, 1966 (frus-1966-06-2, Sonnet and Haiku readers, merged Dec. 23, 2026)
- The records behind each "To check:" of the run's entries (June 7-9, 1966 and the days their notes cite).
- FRUS 1964-68, XXXI, doc. 127 (Martin's telegram 1836), cited by doc. 128: `cal.1966-06-07.latin-america-argentina`.
- FRUS 1964-68, IX, doc. 290 (TAGG 3506), cited by doc. 319: `cal.1966-06-07.trade`.
- FRUS 1964-68, VIII, doc. 96 (the approaches the embassies were told of), cited by doc. 98 n.4: `cal.1966-06-07.economy-4`.
- FRUS 1964-68, XIII, doc. 156 (McCloy's visit to Bonn), cited by doc. 176 n.3: `cal.1966-06-09.europe-and-the-alliance-2`.
- Mosher and Harr, Programming Systems and Foreign Affairs Leadership, 146-171 (the Hitch committee's meetings and report): `cal.1966-06.transition-and-staff`.
- FRUS 1961-63, XVIII, doc. 203 ("Bunker's instructions, Mar. 30"), perhaps Kennedy's instruction of March 1963: `cal.1963-03-01.middle-east`.
- *Atlántida* (Buenos Aires), June 1966, the article on three coup plans: `cal.1966-06.latin-america-argentina`.
### Names and identifications
- "Zhukov, Secretary General of Foreign Office, and former Ambassador to China" (XXVIII, doc. 236): who, and whose Foreign Office; not in the volume's persons list: `cal.1966-05-16.laos`.
- Given names of General Shaw, General Rafi, Pugliese and Swarup: not in the documents or the persons lists.
## FRUS June 17-22, 1966 (frus-1966-06-4, Sonnet and Haiku readers, merged Dec. 23, 2026)
- IDA Study S-235, "Special Nike-X Warhead Study": no source read dates it (FRUS 1964-68, XI, doc. 138 n.7): `cal.1966-06-16.testing`.
- Embtel 1747 from Warsaw (both military staffs): not found, undated (XVII, doc. 122 n.7): `cal.1966-06-20.poland`.
- *Ramparts*' later revelation about the Asia Foundation (XXVI, doc. 176 n.2, not on the list): `cal.1966-06-22.intelligence`.
- FRUS 1964-68, XIII, docs. 171 and 173, the Acheson group's two reports, not on the list: `cal.1966-06-22.europe-and-the-alliance`.
## FRUS June 10-16, 1966 (frus-1966-06-3, Sonnet and Haiku readers, merged Dec. 23, 2026)
### Sources not reached or records not found
- The records behind each "To check:" of the run's entries (June 10-16, 1966 and the days their notes cite).
- ELDO, without a date in FRUS 1964-68, XXXIV, doc. 48: the American permission for Britain to share Blue Streak technology; the license of UDMH fuel; North American Aviation licensed for hydrogen-oxygen help; separation devices and ground facilities: `cal.1966-06-10.space-3`. Look in the XXXIV space documents and NASA's histories.
- FRUS 1964-68, XVIII, doc. 298: the sites of the Mar. 31-Apr. 1 Dimona visit: `cal.1966-03-31.middle-east-dimona`.
- FRUS 1964-68, XV, doc. 153: the day of McNamara's meeting with von Hassel (McNamara's May 1966 talks not searched): `cal.1966-06-14.west-germany`; the article in *Die Welt*, June 14, and the *New York Times* article of June 11, not read.
- FRUS 1964-68, XXX, doc. 159: Sharp's temporary deployments of F-100s and F-4s to Taiwan; the loss of an APD under tow; the destroyer loan's authorization.
- FRUS 1964-68, XXV, doc. 350: the $100 million commodity loan "announced by VP in Febr."; check against Humphrey's announcement, `cal.1966-02-10.south-asia-2` and after.
- "Gardener" (FRUS 1964-68, IV, doc. 155, perhaps John W. Gardner, or a Gardiner); "Chadhury" (XXV, doc. 351, perhaps Chaudhuri); "Paliser" (XII, doc. 260, in no entry); Major General Johnson and Ambassador Chow (XXX, doc. 159); which General Harris (XXIX, pt. 2, doc. 70).
## FRUS June 23-27, 1966 (frus-1966-06-5, Sonnet and Haiku readers, merged Dec. 23, 2026)
- Secto 35 from Canberra, June 29, the fuller account of Rusk's talk with Holt (cal.1966-06-27.australia-new-zealand). Central Files, POL AUSTL-US; cited by FRUS XXVII, doc. 14 n.1.
- Telegram 8993 from Paris, June 22, De Gaulle on war strategy (cal.1966-06-23.france). RG 59, DEF 4 NATO; cited by FRUS XII, doc. 61 n.2.
- The other parts of the Rusk-Thanat conversation at Canberra: Conference Files, Lot 67 D 305, CF 47 and 57 (cal.1966-06-28.thailand).
- Deptel 6653 to Cairo, the Department's view given to Kamel (FRUS XVIII, doc. 303; cal.1966-06-24.egypt-5).
- FRUS XXXIV, doc. 87, the earth station report as submitted July 28 (cal.1966-07-28.space).
- Whether Sainteny met the Cambodian Foreign Office on June 27 (cal.1966-06-25.cambodia-3); the day of Walston's visit to Cambodia.
- The day of Johnson's approval of the $10 million loan to Ecuador (cal.1966-06-23.latin-america-ecuador).
- The day of Gandhi's Moscow visit as the telegram of June 24 expects it (cal.1966-06-23.pakistan-3).
## FRUS June 28-30, 1966 (frus-1966-06-6, a Sonnet reader, merged Dec. 23, 2026)
- FRUS 1964-68, XXVII, doc. 76: Rusk's combined report to Johnson and Ball on the SEATO and ANZUS meetings and the quadripartite talks (`cal.1966-06-30.australia-new-zealand`).
- FRUS 1964-68, XXX, doc. 92: the Study Group's Short Range Report of Apr. 30, 1965 (`cal.1965-04-30.china`).
- W. Herring, ed., Secret Diplomacy, 242-43, 245-47: Goldberg's telegrams of July 6 and 9 (`cal.1966-07-06.vietnam-marigold-3`, `cal.1966-07-09.vietnam-marigold-2`).
### Units no source read dates
- The U.S. warning to Somalia when it decided to accept Soviet military aid (XXIV, doc. 313, para. 4e; no year given).
## FRUS documents of July 1-7, 1966 (frus-1966-07-1, Dec. 23, 2026)
- The unprinted records its footnotes name are in the witness registry and the entries' "To check".
- Not read: FRUS 1964-68, IV, doc. 181 (Helms's answer to Komer; IV, doc. 174 n.4): `cal.1966-07-07.vietnam-pacification`.
- Not read: CA 11684 of Apr. 18, 1963, on arms for Iraq (FRUS XVIII, 216): `cal.1966-07-01.iraq`.
- Not read: the bilaterals memorandum enclosed with XIII, doc. 181 (XIII, doc. 185 n.2): `cal.1966-06-28.france`.
- When Macapagal showed Kennedy the "discourtesy" Rusk recalls (XXVII, doc. 76) is to be found: `cal.1966-07-01.philippines`.
## FRUS documents of July 13-15, 1966 (frus-1966-07-3, Dec. 23, 2026)
- The unprinted records its footnotes name are in the witness registry and the entries' "To check".
- Khrushchev once remarked that if Communism did not demonstrate its superiority and sweep the world his life would have had no meaning (FRUS 1964-68, XIV, doc. 167; no year given): a dated source for the remark (`cal.1966-07-15.soviet-union`).
- The Brady article on Iran and Soviet arms (XXII, doc. 156): paper, title and day; the New York Times only by memory (`cal.1966-07-14.middle-east-iran-arms-3`).
- The Guyana election of 1964 (XXXII, doc. 419): the day and the official count (`cal.1964.latin-america-british-guiana`).
- The final count of the Bolivian election of July 3, 1966 (XXXI, doc. 161): `cal.1966-07-03.latin-america-bolivia`.
- XXXIII, doc. 386, gives Waldheim as "Australian rep": the printed text to be checked against the volume (`cal.1964.united-nations`).
## FRUS documents of July 8-12, 1966 (frus-1966-07-2, Dec. 23, 2026)
- The unprinted records its footnotes name are in the witness registry and the entries' "To check".
- The day of Rusk's talk with Khosrovani and the memorandum of conversation (XXII, doc. 154; RG 59, POL 17 IRAN-US): `cal.1966-07-12.middle-east-iran-arms`.
- The day of Johnson's note on Rostow's memorandum, from the file (XXIV, doc. 263): `cal.1966-07-11.ghana`.
- Freeman's days in Pakistan, Afghanistan and India; XXV, doc. 356 n.2 has "April 11", apparently for July: `cal.1966-07.pakistan`.
- Whether the note recognizing Argentina was delivered July 15 (XXXI, doc. 141 n.3): `cal.1966-07-14.latin-america-argentina`.
- Whether the review committee met Aug. 29 (XXXIV, doc. 278 n.5): `cal.1966-08-26.program`.
- The days and titles of Alfred Friendly's articles on Iran, and Brady's (XXII, doc. 153): `cal.1966-07-11.middle-east-iran-arms-4`.
## FRUS documents of July 16-22, 1966 (frus-1966-07-4, Dec. 23, 2026)
- Taiwan: the day of the Foreign Ministry's aide-memoire on Rusk's testimony before the Zablocki committee, not in the calendar (FRUS XXX, doc. 169; look in FRUS XXX, spring 1966): `cal.1966-07-19.taiwan`.
- The contact with Khanh and Le Van Truong after Aug. 11 (FRUS IV, doc. 195 and later): `cal.1966-08-11.vietnam-diplomacy`.
- Not read: the CIA memoranda of July 7 and 20 to William Bundy (Chipwood Memos-FE): `cal.1966-07-07.vietnam-diplomacy-3`.
- The outcome of Operation Prasane at Nam Bac after July 19: `cal.1966-07-19.laos-2`.
- Not read: Ankara telegram 433 of July 27, known from a footnote (XVI, doc. 235 n.2): `cal.1966-07-27.cyprus`.
## FRUS documents of July 23-26, 1966 (frus-1966-07-5, Dec. 23, 2026)
- The unprinted records its footnotes name are in the witness registry and the entries' "To check".
- Not read: Embassy telegram 274 from Kabul, July 18 (XXV, doc. 536 para 5 and n.5): `cal.1966-07-13.afghanistan-3`.
- The days of NSAM 162 and NSAM 283 (XXXIII, doc. 82 cites them without; FRUS 1961-63, VIII, doc. 91 for NSAM 162): `cal.1966-07-26.transition-and-staff-2`.
- *United States-Vietnam Relations*, book 12, VI-A, 22-25, the press on peace talks, June-July: `cal.1966-07-24.vietnam-marigold-3`.
- Whether Johnson saw Locke on July 26 (XXV, doc. 361 n.1): `cal.1966-07-26.pakistan`.
- Whether Rostow saw Khosrovani on July 26 or 27 (XXII, doc. 162): `cal.1966-07-26.middle-east-iran-arms-2`.
- The day of Topaloglu's talk with Cleveland (XIII, doc. 189 says July 24 and gives telegram 1153, which n.2 dates June 23): `cal.1966-07-26.europe-and-the-alliance-2`.
- The record of Lewandowski's meeting of July 9 and its questions (IV, doc. 189 para 4; doc. 173 n.4): `cal.1966-07-09.vietnam-marigold`.
- The diacritics of Le Van Truong, Quynh and Mai Tho Truyen.
## FRUS documents of July 27-30, 1966 (frus-1966-07-6, Dec. 23, 2026)
- The unprinted records its footnotes name are in the witness registry and the entries' "To check".
- Not read: the report on the Nuclear Planning Working Group's ministers' meeting beyond FRUS XIII, doc. 189: `cal.1966-07-25.europe-and-the-alliance`.
- The day of Ho Chi Minh's statement that volunteers were unnecessary (XIV, doc. 169): `cal.1966-07-28.soviet-union-3`.
- The day of the Zambia-Angola border incident (XXIV, doc. 439): `cal.1966-07-23.zambia`.
- The diacritics of Dang Van Sung, La Thanh Nghe, Pham Dang Lan and Le Van Truong.
- The given names of Breakfield, El Sayah, Puati, Nzeza, Malve, Bihin and Salimei.
## FRUS documents of Aug. 1-4, 1966 (frus-1966-08-1, Dec. 23, 2026)
- Harriman's letter to Sihanouk, carried by Shaplen, not found (XXVII, doc. 189 n.3): `cal.1966-07-18.cambodia`.
- No record found of the Trade Expansion Act Advisory Committee meeting (VIII, doc. 316 n.5): `cal.1966-07-29.trade`.
- No record of the 6 p.m. meeting (VIII, doc. 317 n.7): `cal.1966-08-04.trade`.
- No record of the Aug. 2 lunch discussion (IV, doc. 200 n.4): `cal.1966-08-02.vietnam-3`.
- No other record of the Johnson-Burnham talk (XXXII, doc. 420 n.3): `cal.1966-07-22.latin-america-british-guiana`.
- Whether and what the Community tabled at Geneva on Aug. 6 (FRUS VIII, the press): `cal.1966-08-02.trade`.
- Whether al-Aini saw Macomber on Aug. 4: `cal.1966-08-02.middle-east-yemen-2`.
## FRUS documents of Aug. 5-11, 1966 (frus-1966-08-2, Dec. 23, 2026)
- The unprinted records its footnotes name are in the witness registry and the entries' "To check".
- Which Sibley was the Joint Chiefs' member of the interregional group for the Near East (XXI, doc. 76 n.1): `cal.1966-08-09.middle-east-south-arabia`.
- The first names of Moroncew (ACDA), Sohier (NASA) and Captain Cole (DOD), of the space treaty delegation (XI, doc. 143): `cal.1966-08-05.space`.
- The day of the UAR raid on Nuqub ("last week" in a memorandum of Aug. 8; XXI, doc. 75): `cal.1966-08-04.middle-east-south-arabia`.
- The Aug. 18, 1965, exchange of notes with Iran, not found by the FRUS editors (XXII, doc. 171 n.3): `cal.1965-08-18.middle-east-iran-arms`.
- Kuwait's telegram 79 of Aug. 2, 1966, its contents not given (XXI, doc. 406 n.2): `cal.1966-08-05.middle-east-yemen`.
- No record found of the deputy chief's two talks with Andreas Papandreou (XVI, doc. 236 n.3): `cal.1966-08-11.greece`.
## FRUS documents of Aug. 18-25, 1966 (frus-1966-08-4, Dec. 23, 2026)
- The unprinted records its footnotes name are in the witness registry and the entries' "To check".
- SNIE 93-65 on Brazil (XXXI, doc. 218), not read: `cal.1965.latin-america-brazil` has the number and year only.
- FRUS XII, doc. 334 (July 22, 1966), Martin and Rusk on the law of the sea, on no reading list seen: `cal.1966-08-21.canada-3`.
- The Aug. 24 Wriggins memorandum on the Bunker-Dean assessment, and the assessment (not found by the editors): `cal.1966-08-23.south-asia`.
- The discussion memorandum attached to Roth's, neither date nor text in the source (VIII, doc. 319): `cal.1966-08-19.trade-3`.
- The Clowes mission's results, which Bourguiba awaits (XXIV, doc. 165): `cal.1966-08-25.tunisia`.
- When de Gaulle gave up publicly the lands beyond the Oder-Neisse line, and Washington's private word (XV, doc. 163): `cal.1966-08-25.west-germany-2`.
- Which news conference Rusk refused to exclude land action at (Bulletin, Aug. 22, 1966, 259-60; IV, doc. 218): `cal.1966-08-25.vietnam-air-war`.
- The day of the President's request to William Bundy on B-52s (XXVI, doc. 337): `cal.1966-08-22.vietnam-air-war-2`.
- The July 14 raid and the Aug. 15 incident in which Israel used napalm (XVIII, doc. 316): `cal.1966-07-14.syria`, `cal.1966-08-15.syria`.
## FRUS documents of Aug. 12-17, 1966 (frus-1966-08-3, Dec. 23, 2026)
- The records behind each "To check:" of the run, Colby's attached cable of July 28 among them: `cal.1966-07-28.laos`.
- FRUS 1964-68, VIII, doc. 330, cited by doc. 318 n.3 as evidence that the trade memorandum went to the President: `cal.1966-08-15.trade`.
- FRUS 1964-68, XVIII, docs. 307-308 (Kamel with Rusk, July 13), XV, doc. 156 (July 7) and XXIV, doc. 163 (July 23 memorandum), in other lists: `cal.1966-08-12.egypt`, `cal.1966-08-12.west-germany-4`, `cal.1966-08-12.tunisia`.
- Whether the July 1963 "action plan" for Laos is NSAM 249's or NSAM 256's: `cal.1963-07.laos`.
- Which city Colby means (Paksé by the context): `cal.1965-10.laos`, `cal.1966-01.laos`.
- The Philippine troops: Rostow (Aug. 11) has them arriving from September; the arrival begins Aug. 16: `cal.1966-08-11.philippines-5`, `cal.1966-08-16.vietnam-force-levels`.
## FRUS documents of Aug. 26-31, 1966 (frus-1966-08-5, Dec. 23, 2026)
- FRUS 1964-68, XIII, 471-478, Johnson's talk with Erhard of Sept. 26 on offset and defense (cited by VIII, doc. 104): `cal.1966-09-24.economy`.
- FRUS 1964-68, XXV, docs. 368-369 (Gandhi's letter given by Ambassador Nehru; Ayub's letter of Aug. 20), for their reader: `cal.1966-08-31.india`, `cal.1966-08-30.pakistan`.
- The full CIA study "The Vietnamese Communists' Will to Persist", not found in the Johnson Library (IV, doc. 219 n.1): `cal.1966-08-26.vietnam-2`.
- The records behind each "To check:" of the run.
- The records of the 118th (Nov. 13, 1963) and 127th (Sept. 20, 1965) Warsaw meetings: `cal.1963-11-13.china-foreign`, `cal.1965-09-20.china-foreign`.
## FRUS documents of Sept. 1-7, 1966 (frus-1966-09-1, Dec. 23, 2026)
- FRUS 1964-68, IV, doc. 204, paras. 4-9 and n.3, the beginning of the Thrush operation (cited by doc. 225 n.2): `cal.1966-08-31.vietnam-4`.
- The records behind "To check:" of the run, chiefly the Thrush telegrams (NSF, Vietnam, Box 143), the Rolling Thunder memoranda (Lot 72 D 219), Rostow's memorandum of Aug. 12, Zwick's of Sept. 1 and Rostow's note to Johnson of Sept. 8: `cal.1966-09-05.vietnam`, `cal.1966-09-06.vietnam-air-war`, `cal.1966-08-12.testing-npt`, `cal.1966-09-01.india-and-china-food`, `cal.1966-09-08.burma-3`.
- Airgram A-205 from Warsaw, Sept. 8, the full report of the 131st meeting: `cal.1966-09-07.china-2`.
- *American Foreign Policy: Current Documents, 1966*, 643-644, and the joint statement with Ne Win of Sept. 9 (American Presidency Project): `cal.1966-09-09.burma`.
- C. L. Sulzberger, *Age of Mediocrity*, 278-282, Adenauer's interview of Aug. 2; no card in the works catalogue: `cal.1966-08-02.west-germany`.
## FRUS documents of Sept. 8-14, 1966 (frus-1966-09-2, Dec. 23, 2026)
- Herring, *Secret Diplomacy of the Vietnam War*, 249–253, the Marigold telegrams (cal.1966-09-04.vietnam-marigold, -09-08, -09-12, -09-14).
- FRUS XVIII, doc. 312, Rusk and Rafael (cal.1966-09-13.middle-east-dimona-2); doc. 310, the refugee talk (cal.1966-09-07.israel).
- INR's note, IV, doc. 231 nn.2–3: the CIA study and the Canadian ICC reports, not identified (cal.1966-09-14.vietnam-hanoi).
### Days, places and names to find
- The day of China's letter on disarmament (cal.1966-09-08.china-2).
- What Haile Selassie said of Nyerere's speech, and the speech's day (cal.1966-09-11.africa).
- The Secretary of Agriculture and Upper Volta's President are named by office in the minutes (cal.1966-09-13.foreign-aid-4); the two soldiers of the Medals of Honor (cal.1966-09-13.foreign-aid-5).
- The bishop Gaud called (cal.1966-12-05.health).
09-2's cite and Check on `cal.1966-09-09.somalia` went into frus-1966-09-4, which adds that entry.
Merger (frus-1966-09-5): the two XIV, doc. 174 cites on `cal.1966-09-22.space` and `cal.1966-09-24.vietnam-diplomacy` moved into the frus-1966-09-5 patch, which adds those entries; their ops taken out of this patch.
## FRUS documents of Sept. 17-20, 1966 (frus-1966-09-4, Dec. 23, 2026)
### Records cited by FRUS and not read
Registered in sources/witnesses/ (from frus-1966-09-4).
### Entries to look to
- XXXIII, doc. 253 n.3: Johnson's letter to Raborn is FRUS 1964-68, XXXIII, doc. 233; its date and substance belong to the run that reads that document.
- XV, doc. 168 n.2: McGhee, At the Creation of a New Germany, 188-89, on the background of Erhard's visit; not read.
- IV, doc. 237 n.1: Herring, Secret Diplomacy of the Vietnam War, 253-54, prints part of the telegram; not compared.
- IV, doc. 236: State 27973 and 23182 are cited as references; 27973 is not read.
- XVI, doc. 239: the memorandum of the Sept. 17 talk was not found.
- XXVII, doc. 322: the Sept. 17 meeting on Thai aid, 4:35-6:45 p.m., has no record beyond the appointment book.
- NIE 86.2-66 (Apr. 28, 1966) is in the tree (cal.1966-04-28.latin-america-dominican-republic-2); linked from the SNIE's entry.
## FRUS documents of Sept. 15-16, 1966 (frus-1966-09-3, Dec. 23, 2026)
### Records to read
- Department of State Bulletin, Oct. 3, 1966, 480: Rusk's answer of Sept. 16 on Marcos's forum (cal.1966-09-16.philippines-2); Oct. 10, 1966, 531-534, the communiqué (cal.1966-09-15.philippines-7).
- Fall, "Master of the Red Jab", *Saturday Evening Post*, Nov. 24, 1962, 18-21: the article's text and the date of the interviews (cal.1962-11-24.vietnam-hanoi).
- FRUS 1961-63, XXIII, docs. 364-366: the Jan. 16, 1962 talk of Rusk and Sison and what follows are units not told (cal.1962-01-21.philippines was dated from them).
- FRUS 1964-68, XXXIII, doc. 343 (Mar. 11, 1965): the Charter amendments to go to the Senate (cal.1965.united-nations-2).
- The reporting Rostow answers on Sept. 16, of the Philippine aid as a "pay off" (cal.1966-09-16.philippines-3), and the reports of the Marcos talks Johnson disliked: the papers of Sept. 16.
## FRUS documents of Sept. 20-25, 1966 (frus-1966-09-5, Dec. 23, 2026)
### Records cited by FRUS and not read
Registered in sources/witnesses/ (from frus-1966-09-5); each is named in the entry's "To check:".
- FRUS XV, doc. 174 n.4: McGhee's notes of the Americans' remarks to Erhard, not found.
- FRUS XXXII, doc. 356: the Haitian memorandum, note and attachments, not found.
### Days, places and names to find
- The day of the Soviet speech in the Assembly of September 1966 (XV, doc. 174 n.3); the day of Adenauer's 1961 briefing; the Soviet item of 1962 on Korea (XXIX, doc. 91).
## FRUS documents of Sept. 26-30, 1966 (frus-1966-09-6, Dec. 23, 2026)
### Records to read
- FRUS XXXI, doc. 358 n.3, is garbled ("Ambassador Harry Bulletin, January 9, 1967, pp. 70–71)"): Turkel's border study, in the Department of State Bulletin of Jan. 9, 1967 (cal.1966-09-29.latin-america-mexico).
- FRUS XXVI, doc. 223: Parts II and III of the Malik–Rusk memorandum of Sept. 27, not printed there (cal.1966-09-27.indonesia-4).
- FRUS XXVIII, doc. 253: the five pages of the CIA report past its summary, not printed (cal.1966-09-27.laos-2).
- FRUS IV, doc. 248: the draft reply for Helms and the organization chart, not printed (cal.1966-09-28.vietnam-pacification-3).
### Days, places and names to find
- Switchback, the transfer of the tribal programme from CIA to the Army (FRUS IV, doc. 248 n.3): no source read dates it; FRUS 1961–63 and the CIA histories (cal.1966-09-28.vietnam-pacification-2).
## FRUS documents of Oct. 1-5, 1966 (frus-1966-10-1, Dec. 23, 2026)
### Records to read
- The records behind each "To check:" of the patch.
### Days, places and names to find
- National: the year of the canceled Firestone deal with Romania (FRUS XVII, doc. 153; `cal.1966-10-05.romania-2`); the day Rusk went to Germany to speak to the Chancellor about American chickens (the same; `cal.1966-10-05.romania-3`).
- National: full names of the Saigon ministers Truong, Kha and Vien (FRUS IV, doc. 260; `cal.1966-10-03.vietnam-saigon`). FRUS vol. V's list of persons has Nguyen Luu Vien as Deputy Premier in 1967.
## FRUS documents of Oct. 6-10, 1966 (frus-1966-10-2, Dec. 23, 2026)
### Records to read
- FRUS XVIII, doc. 323 (Rusk and Pachachi on the Arab-Israeli problem, Oct. 5); CIA, DDO/IMS Files, Job 78-5505 (memorandum of Nov. 14, 1966); U.N. docs. A/PV.1430 and S/7539 (`cal.1966-10-05.austria-4`, `cal.1966-10-14.congo-2`).
- The Rusk-David talk of Oct. 6, its parts on Vietnam and Germany (Conference Files, Lot 67 D 586, CF 85; `cal.1966-10-06.czechoslovakia`); the Péter talk's trade part (Lot 66 D 347, CF 85; `cal.1966-10-06.hungary`).
### Days, places and names to find
- Fred Green of INR/RFE, so printed (FRUS XXVII, doc. 195 n.1): perhaps Fred Greene (`cal.1966-10-05.cambodia`).
- FRUS XXVII, doc. 326 n.6 dates the Department of State Bulletin Oct. 7; the statement is in the issue of Oct. 31, 1966, 669 (`cal.1966-10-07.thailand`).
## FRUS documents of Oct. 11-13, 1966 (frus-1966-10-3, Dec. 23, 2026)
- The UNTSO complaints on the Oct. 7 and 8 incidents (the two Mixed Armistice Commissions) and U.N. doc. S/7536 (`cal.1966-10-11.israel`, `cal.1966-10-10.israel`).
- Johnson's and Souvanna's statements to the press, New York, Oct. 13: *American Foreign Policy: Current Documents, 1966*, 718-720; the Public Papers (`cal.1966-10-13.laos-5`).
### Days, places and names to find
- National: whether the four powers' ambassadors saw Eshkol on Oct. 11 (`cal.1966-10-11.israel-3`).
## FRUS documents of Oct. 18-22, 1966 (frus-1966-10-5, Dec. 23, 2026)
- The Central Files telegrams and airgrams, SNIE 40/50-66, the Kissinger-Davidson paper and Kent's covering memorandum behind "To check:" in this run's entries (`notes/book-checks/frus-1966-10-5-sonnet.md`).
- Willy Brandt, *My Life in Politics*, 159-161: the Abrasimov meetings (`cal.1966-10-12.west-germany`).
- Sullivan's answer to State 6070 on the barrier; whether `cal.1966-10.vietnam-barrier` is it (`cal.1966-10-21.vietnam-barrier`).
- McCloy's report, telegram 4832 from Bonn (`cal.1966-10-20.europe-and-the-alliance`).
### Days, places and names to find
- "General Tri", Minister of Information and Chieu Hoi, taken as Nguyễn Bảo Trị (`cal.1966-10-19.vietnam-saigon`).
- Given names of General Bond at Udorn, Kristianson and Reuter; the Lao General La, who has no register row (`cal.1966-10-21.laos`).
- "Bounphone" (FRUS XXVIII, docs. 262, 266) and "Bounpone" (doc. 264): whether Boupone Makthepharak (`cal.1966-10-21.laos`).
- The Romanian ambassador in Rome and the Italian official of Oct. 20 (`cal.1966-10-20.vietnam-diplomacy`).
## FRUS documents of Oct. 14-17, 1966 (frus-1966-10-4, Dec. 23, 2026)
- NIE 30-1-66 (FRUS XXI, doc. 77), IRG/NEA 66-34 and its State paper on South Arabia (`cal.1966-10-05.middle-east-south-arabia`).
- Memorandum of the Negotiations Committee meeting, Oct. 14, Central Files, POL 7 PHIL (`cal.1966-10-14.vietnam-diplomacy`).
- Rusk's proposed memorandum to the President on the nonproliferation treaty, and Rostow's of Oct. 18, NSF Rostow Files (`cal.1966-10-18.testing-npt-2`).
- Recordings of Johnson with McNamara and Rusk, Oct. 16, Tape F66.29, Johnson Library (`cal.1966-10-16.testing-npt`).
- McNaughton's views on Thai military policy, not attached and not found (`cal.1966-10-17.thailand`).
## FRUS documents of Oct. 23-31, 1966 (frus-1966-10-6, Dec. 23, 2026)
### Records to read
- McNaughton's memorandum of Oct. 26 (FRUS 1964-68, IV, doc. 284): the volume prints it without its paragraph on Thailand. Warnke Papers, McNaughton Files, VNS 2. cal.1966-10-23.vietnam-air-war.
- cal.1966-10-26.thailand-3: the day and substance of Pote Sarasin's National Press Club remarks in Washington. The press.
- cal.1966-10-27.middle-east-iran-oil-3: the Shah's speech of Oct. 26. Tehran press.
### Days, places and names to find
- cal.1966-10-25.europe-and-the-alliance: the day of Rusk's meeting with Couve de Murville. RG 59, Central Files 1964-66, NATO 17-1.
- cal.1966-10-24.intelligence-2: which Reynolds and Roosevelt chaired committees of the Intelligence Board.
- cal.1966-10-31.israel-2: the day of Israel's complaint to the Security Council (17 days before Oct. 31). U.N. documents.
## FRUS documents of Nov. 1-5, 1966 (frus-1966-11-1, Dec. 24, 2026)
- cal.1966-11-04.vietnam-saigon: the days of Roche's three-day visit to Saigon after Manila are not in FRUS IV, doc. 291. Look in Roche's papers and the Daily Diary.
- cal.1966-11-04.congo: the day Mobutu asked for Godley's departure is not given in FRUS XXIII, doc. 485. Look in XXIII, docs. 480-484.
### Days, places and names to find
- cal.1966-10-26.bulgaria: FRUS XVII, doc. 33 n.2 dates McSweeney's airgram A-498 on the meeting with Traikov "April 22", though he presented credentials Oct. 26, 1966; perhaps April 1967 and a later meeting. Look in Central Files, POL 17-1 US-BUL.
## FRUS documents of Nov. 5-10, 1966 (frus-1966-11-2, Dec. 24, 2026)
- The records cited by FRUS and not read are rows of the witness registry; the chief: Bowles's cables of Nov. 4 and 9 (cal.1966-11-04.india-and-china-food, cal.1966-11-09.india-and-china-food-2), Ottawa's telegrams 784 and 801 (cal.1966-11-09.united-nations).
- The recordings of Johnson with Rusk, Nov. 6, and with McNamara, Nov. 9 and 11 (LBJ Library, tapes F66.30 and F66.31): cal.1966-11-06.united-nations, cal.1966-11-09.vietnam-air-war-4, cal.1966-11-11.vietnam-air-war-3.
- cal.1966-11-10.thailand: the draft SOFA tabled at Bangkok (FRUS 1964-68, XXVII, doc. 336 n.2).
### Days, places and names to find
- cal.1966-11-22.vietnam-air-war: whether the Nov. 11 deferral of the Rolling Thunder 52 strikes was lifted after Nov. 25 (FRUS 1964-68, IV, doc. 299 n.4).
- cal.1966-11-07.india-and-china-food-2: whether the member of the Foodgrains Corporation team went to India (FRUS 1964-68, XXV, doc. 385).
## FRUS documents of Nov. 10-16, 1966 (frus-1966-11-3, Dec. 24, 2026)
- The records cited by FRUS and not read are behind "To check:" and are rows of the witness registry (entries of Nov. 10-16, 1966).
### Days, places and names to find
- cal.1965.soviet-union-5: the month and place of Kosygin's remark to Harriman on the 17th parallel (FRUS 1964-68, XIV, doc. 185, para. 7).
- cal.1966-11-10.soviet-union, cal.1966-11-11.soviet-union: the days of Kohler's talks with Podgorny and Polyansky (Moscow 2189 and 2202, PER Kohler).
- cal.1966-11-16.africa-rhodesia-3: the day of Kaunda's speech at the U.N.
- cal.1966-11-11.vietnam-diplomacy: whether circular telegrams 8350 and 83500 are one (FRUS 1964-68, IV, doc. 302 n.2, doc. 309 n.3).
## FRUS documents of Nov. 17-22, 1966 (frus-1966-11-4, Dec. 24, 2026)
- The records cited by FRUS and not read are rows of the witness registry and the "To check:" notes: the chief, Greene to Unger, Nov. 12 (cal.1966-11-12.vietnam-diplomacy); Jidda 1871 (cal.1966-11-16.middle-east-yemen); Deptel 85204 (cal.1966-11-15.middle-east-south-arabia); Taipei 1484, the fuller report of Shen's notice (FRUS XXX, doc. 210 n.2); London 4272 (cal.1966-11-21.europe-and-the-alliance-3).
### Days, places and names to find
- cal.1966-11-22.japan-and-korea-korean-troops-3: the day of Jorden's memorandum to Rostow (FRUS XXIX pt. 1, doc. 101 n.1).
## FRUS documents of Nov. 23-25, 1966 (frus-1966-11-5, Dec. 24, 2026)
- The records behind "To check:" on the entries of Nov. 23-25 are rows of the witness registry, XXXIV, doc. 55 (the space goals study) among them.
### Days, places and names to find
- cal.1966-11-23.middle-east-samu: the day of Johnson's approval of the plane sale to Jordan, which Wriggins recalls (FRUS 1964-68, XVIII, doc. 346).
- cal.1966-11-23.taiwan: the day of Black's recent visit to Taipei (XXX, doc. 213).
- cal.1966-11-25.canada-4: "UK" in the memorandum where the United States seems meant; the day of Martin's talk with Kosygin (XII, doc. 338).
- cal.1966-11-23.cambodia: which Goldschmidt (XXVII, doc. 81).
- cal.1966-11-25.foreign-aid-6, -13: the British delegate printed "Abie"; whether "O'Colla" is George Colley (IX, doc. 131).
## FRUS documents of Nov. 26-30, 1966 (frus-1966-11-6, Dec. 24, 2026)
- The records behind "To check:" on these entries are rows of the witness registry; chief among them the Republic of China's note of Nov. 26 (cal.1966-11-26.taiwan-4; FRUS XXX, doc. 218 n.4, not found) and the *Renmin ribao* "Observer" column of Nov. 25 (cal.1966-11-25.china-2).
- cal.1966-11-28.transition-and-staff: Crockett's memorandum of Nov. 17 (RG 59, Central Files 1964-66, ORG 1; FRUS XXXIII, doc. 103 n.2).
### Days, places and names to find
- cal.1966-11-30.latin-america: "$200,000" as FRUS XXXI, doc. 42 prints it; a figure in millions is likely meant; check the library's copy.
## FRUS documents of Dec. 6-7, 1966 (frus-1966-12-2, Dec. 24, 2026)
- The records behind "To check:" on these entries are rows of the witness registry.
- cal.1966-12-07.narcotics: Bangkok's airgram A-629 of Jan. 21, 1966, on opium in northern Thailand, not printed (Central Files, SOC 11-5 THAI).
### Days, places and names to find
- cal.1967-03-28.soviet-union: the days of Kohler's agreement to try, of Udall's letter to Dobrynin and of the refusal (FRUS XXXIV, doc. 158 n.4; Central Files, E-11 Water Resources).
- cal.1966-12-07.trade-5: the day of the French action against "Frehauf" (likely Fruehauf; FRUS IX, docs. 180-182, and XII).
- cal.1966-12-06.yugoslavia: the days of Elbrick's talks with Nikezic and Tito (Belgrade 1589 and 1623; Central Files, POL US-YUGO).
## FRUS documents of Dec. 1-5, 1966 (frus-1966-12-1, Dec. 24, 2026)
### Records to read
- cal.1966-12-02.vietnam-2: Saigon telegram 11814 (FRUS IV, doc. 316), Tri on reconciliation.
- cal.1966-12-01.china-moscow, cal.1966-12-01.defense-soviet-forces: the estimate NIE 11-3-66 (FRUS X, doc. 146).
- cal.1966-11-29.vietnam: the attachments to FRUS IV, docs. 318 and 319 (Komer's prognosis, Bundy's paper).
- cal.1967-05-26.space: the Johnson Library's Charles E. Johnson Files, box 16, for the post-Apollo papers.
## FRUS documents of Dec. 13-16, 1966 (frus-1966-12-4, Dec. 24, 2026)
### Records to read
- cal.1966-12-13.west-germany: Kiesinger's whole Bundestag statement (*Documents on Germany, 1944-1985*, 935-941).
- cal.1966-12-14.europe-and-the-alliance-9: Brandt, *My Life in Politics*, 156-158, on the Paris talks.
- cal.1966-12-15.egypt: al-Ahram and al-Akhbar of Dec. 15, known only through the embassy's telegram (FRUS XXXIV, doc. 196).
- cal.1966-12-13.vietnam-marigold-2: the Reuters story of Dec. 12 and Rusk's Saigon words of Dec. 9, known only as Rapacki quotes them (FRUS IV, doc. 341; the *Bulletin*).
### Days, places and names to find
- cal.1966-12-14.middle-east-samu: the day Goldberg briefed Comay (FRUS XVIII, doc. 369 n.3; USUN telegram 3188).
- cal.1966-12-28.congo: no copy of Tshombe's letter to Johnson found (FRUS XXIII, doc. 487 n.2).
## FRUS documents of Dec. 8-12, 1966 (frus-1966-12-3, Dec. 24, 2026)
### Records to read
- cal.1966-12-08.iran, cal.1966-12-10.middle-east-samu, cal.1966-12-09.vietnam-marigold: unprinted records the footnotes name, registered as witnesses (Amman 1415 and 1457; Warsaw 1422; Tehran 2435).
- cal.1966-12-08.india-and-china-food, cal.1966-12-12.vietnam-barrier: the Johnson-Katzenbach (Dec. 8) and Johnson-McNamara (Dec. 12) recordings.
- cal.1966-12-23.vietnam-macv: the CIA study "The South Vietnamese Army Today" (Dec. 12).
- cal.1966-12-05.testing: Documents on Disarmament, 1966, 798-802 (Resolution 2162; Nabrit's statement).
- cal.1966-12-08.soviet-union: the Paris declaration, American Foreign Policy: Current Documents, 1966, 422-425.
- cal.1966-12-09.vietnam-marigold: Herring, Secret Diplomacy, 293-295.
- FRUS documents named and not on the list: X, docs. 145, 150, 170; XI, docs. 169-171; XV, doc. 186.
### Days, places and names to find
- cal.1966-12-12.africa-algeria-morocco: the days of Harriman's visit to Algiers.
- cal.1964.malaya: the year of the Cessna loss to Canada (by "two years ago", Dec. 1966).
- cal.1966-12-09.vietnam-marigold-4: the date of State 98924 (printed as Dec. 2, though it answers Dec. 7).
- cal.1966-12-12.vietnam-pacification: whether the Cabinet took up national reconciliation on Dec. 15.
- cal.1966-12-14.india-and-china-food: the day the Congressional delegation reached India.
## FRUS documents of Dec. 17-21, 1966 (frus-1966-12-5, Dec. 24, 2026)
### Records to read
- cal.1965-11-12.cambodia: JCSM-812-65, Nov. 12, 1965 (FRUS 1964-68, XXVII, doc. 159), known here from the recital in doc. 198.
- cal.1966-12-14.vietnam-marigold: Herring, ed., The Secret Diplomacy of the Vietnam War, 300-302 and 305-306 (State's telegrams of Dec. 14), and 311 (Gronouski's of Dec. 21).
- The records the footnotes cite and the volumes do not print are registered as witnesses, unread.
## FRUS documents of Jan. 1-9, 1967 (frus-1967-01-1, Dec. 24, 2026)
### Units to settle
- XXX, doc. 228: paragraphs 2-26 of the guidance for the 132nd Warsaw meeting are not printed; the record in RG 59, POL CHICOM-US.
- XXX, doc. 227: which Chiang put Bundy under fire; the other subjects of the meeting are not printed.
- VIII, doc. 111: the day of the earlier Cabinet Committee meeting at which E. V. Rostow took the same position, and of the announcement of the Commerce program.
- XXIV, doc. 630: the day of the "previous carrier incidents" (USS Independence).
- XXV, doc. 409: Freeman's matching date is printed "calendar 1968", evidently 1967.
- The unread records registered in the witnesses file, among them V, doc. 4's Tab B draft account of Marigold and the Marigold briefing reports, XXV, doc. 405, and Cairo telegrams 3744 and 3752.
## FRUS documents of Jan. 10-13, 1967 (frus-1967-01-2, Dec. 24, 2026)
### Days, places and names to find
- cal.1967-01-12.syria: Sammarai's statement on the Iraq Petroleum Company, attacked by the Syrian press, its day and words not given (FRUS 1964-68, XXXIV, doc. 200); Damascus telegrams, PET 18-1 IRAQ-SYR.
- cal.1967-01-10.vietnam-diplomacy and cal.1967-01-06.india-and-china-food: the full names of Kaul, the Indian head of the ICC (V, doc. 14), and of Minister Kaul, whom Schnittker met (XXV, doc. 410). ICC records.
### Units to settle
- XXV, doc. 413 names cirtel 101529 on the December appeal for India's food (doc. 401, another list): see that it is entered.
- The unprinted records the footnotes name are in the witness file and the entries' "To check".
## FRUS documents of Dec. 23-31, 1966 (frus-1966-12-6, Dec. 24, 2026)
- FRUS 1964-68, XI, doc. 173 (the Jan. 17, 1967 version of the Nike-X memorandum; cal.1966-12-22.defense-abm).
- FRUS 1964-68, XXXIII, docs. 108, 109 (agencies' comments on the Overseas Internal Defense Policy draft) and 113 (Mosher's report).
- Harriman's report of his Algeria talks, attached to Rusk's memorandum of Dec. 20 (XXIV, docs. 31-32; cal.1966-12-20.africa-algeria-morocco).
- The CIA memorandum TCS-8524/66 on Soviet SAM deployment (X, doc. 161; cal.1966-12-22.defense-soviet-forces).
## FRUS documents of Jan. 14-18, 1967 (frus-1967-01-3, Dec. 24, 2026)
- XI, doc. 173; IX, doc. 133; XXXIII, doc. 113: matter the editors omitted from the printed text.
- FRUS 1964-68, XXI, doc. 284 (the Jidda telegram that 285 answers); XVIII, doc. 378 (Rusk with Kamel).
- FRUS 1964-68, V, doc. 8 (the Jan. 10 message); IV, docs. 351 and 355 (cited by V, doc. 17).
- FRUS 1964-68, IX, docs. 181 and 192 (East-West trade); XIV, doc. 194 (Hoover and the Consular Convention).
- FRUS 1964-68, XXXIII, doc. 104 (the report's circulation); XXXIV, doc. 82 (NSAM 342); XI, doc. 173 nn.2, 4 (NIE 11-8-65, JCSM-742-66).
- George McGhee, At the Creation of a New Germany, pp. 204-205 (XV, doc. 195 n.1); no card yet.
- Johnson Library, National Security File, Subject File, East-West Institute (XIV, doc. 191 n.3).
- FRUS 1961-63, XVII, doc. 230 (Mason's report, March 1962).
## FRUS documents of Jan. 19-23, 1967 (frus-1967-01-4, Dec. 24, 2026)
- V, doc. 21, n.6: the editors give telegram 16456 from Saigon of Jan. 25 to Bunker, though Lodge is ambassador then (cal.1967-01-25.vietnam-saigon).
- XXV, doc. 417: sent from Rome on Jan. 20, reporting a talk of "Thursday evening"; entered as New Delhi, Jan. 19. Check the party's movements.
- XXIX pt. 1, doc. 107, n.5: "It is now beyond the realm of possibility" may be a misprint for "not".
## FRUS documents of Feb. 1-6, 1967 (frus-1967-02-1, Dec. 24, 2026)
- Johnson's press conference remarks that he would stop the bombing "for almost any reciprocal action" (quoted by Wilson, FRUS 1964-68, V, doc. 39): the day is not given there; Public Papers, 1967, Book I, pp. 128-134 (V, doc. 39 n.4; cal.1967-02-06.vietnam-sunflower-8).
- Johnson's letter to Wilson, Feb. 7, 1967: Herring, The Secret Diplomacy of the Vietnam War, pp. 29-31, not read (cal.1967-02-07.vietnam-sunflower).
- NSC 1550, No. 65-1, the Presidential determination on the Iran agreement: not found by the volume (XXII, doc. 186 n.4).
## FRUS documents of Jan. 24-26, 1967 (frus-1967-01-5, Dec. 24, 2026)
- Airgram A-465 from Warsaw, Jan. 26, 1967 (Geneva Talks Files, Lot 72 D 415): the full record of the 132nd meeting (`cal.1967-01-25.china-4`).
- Airgram A-400 from Athens, Jan. 26, 1967 (POL 14 GREECE): George Papandreou's political comments (`cal.1967-01-25.greece`).
- The Conference of National Armaments Directors of Feb. 13, 1967: whether it met then, and what it did (NATO's records) (`cal.1967-01-25.europe-and-the-alliance-3`).
## FRUS documents of Jan. 27-31, 1967 (frus-1967-01-6, Dec. 24, 2026)
### Records to read
- FRUS 1964-68, V, doc. 90: the answers to Taylor's questions on a settlement (V, doc. 30 n.9; `cal.1967-02-06.vietnam-diplomacy`, `cal.1967-02-07.vietnam-diplomacy`).
### Days, places and names to find
- The day of Rostow's covering memorandum to Franco's letter (XII, doc. 204 n.1; NSF Country File, Spain, vol. I; `cal.1967-01-30.spain`).
- The day of Johnson's note on the Bonn telegram (XV, doc. 198 n.2; NSF Country File, Germany, vol. 12; `cal.1967-01-31.west-germany-2`).
- The day of the Center Union's attack on the secret session (XVI, doc. 251 n.2; `cal.1967-01-26.greece`).
- The State officer who told Harman and Evron of the F-104 plans (XVIII, doc. 385; `cal.1967-01-26.jordan`).
- The day in February 1967 of the arbitration agreement and the Congo's contract (XXIII, doc. 489 n.3; `cal.1967-02.congo`).
- The day of Johnson's revision of Eugene Rostow's recommendations (XXV, doc. 418 nn.4-5; `cal.1967-01-27.india-and-china-food-2`).
## FRUS documents of Feb. 7-9, 1967 (frus-1967-02-2, Dec. 24, 2026)
- Which Bundy sat with Wheeler on Feb. 9 (FRUS 1964-68, V, doc. 47 n.2; `cal.1967-02-09.vietnam-air-war-3`).
- Who "Jack Fisher" is (XVII, doc. 126; `cal.1967-02-09.poland-4`).
- Whether the advisers' Near East policy review of Feb. 10-11 met (XXI, doc. 18; `cal.1967-02-08.middle-east-2`).
- Goldberg's Howard University speech, Feb. 10, 1967: text to be read, Department of State Bulletin, Feb. 27, 1967, 310-316 (XXXIII, docs. 408 n.2, 409 n.3; `cal.1967-02-10.vietnam`).
## FRUS documents of Feb. 13-14, 1967 (frus-1967-02-4, Dec. 24, 2026)
- Telegrams 103125 and 110241 to Kinshasa (FRUS 1964-68, XXIII, doc. 490 n.2; see doc. 487); their dates are with doc. 487.
- The day Feinberg asked for his appointment (XVIII, doc. 389 n.2): the President's Daily Diary.
- The day of the Greek Crown Council that committed party leaders to the Toumbas-Caglayangil protocol (XVI, doc. 256).
- The day Haile Selassie arrived in Washington (the Rusk and Rostow memoranda of Feb. 11 give Feb. 13).
- The scientists' petition and letter on chemical and biological weapons (X, doc. 170 n.2): not found by the editors; The New York Times, Feb. 15, 1967, pp. 1, 16.
## FRUS documents of Feb. 10-12, 1967 (frus-1967-02-3, Dec. 24, 2026)
- No notes of the meetings with Johnson of Feb. 10 and Feb. 11 (V, docs. 54 n.2, 57 n.5; `cal.1967-02-10.vietnam-sunflower-10`, `cal.1967-02-11.vietnam-sunflower-13`): the Johnson Library, Tom Johnson's and Jim Jones's notes.
- No other record of Wheeler's talk with McNamara (V, doc. 62 n.2; `cal.1967-02-11.vietnam-air-war-6`).
- The action program and the overt suggestions Talbot says follow: not declassified or not found (XVI, doc. 255; `cal.1967-02-11.greece`); Papakhelas, The Rape of Greek Democracy, pp. 276-281, not read.
## AAPD 1963, nos. 1-33 of order 1, Jan. 4-19 (aapd-1963-1, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/aapd-1963-1-sonnet.md)
- Records not yet read, named by the notes: Abteilung II (II 7), VS-Bd. 1344; Abteilung 7 (AB-700), VS-Bd. 5 and 23; Abteilung I, VS-Bd. 136; Referat II A 1, Bd. 185 (the East-West postal letters).
- DzD IV/9 for Amrehn's statement of Jan. 17 (p. 91 n.3); Bulletin 1963, 69 f. (p. 63 n.6).
- Brandt's documentation of Jan. 23 on the planned meeting with Khrushchev ([[w.dzd-iv-9]]).
- Krone's diary of Jan. 1963, on the Chancellor and the meeting.
## Akten zur Auswärtigen Politik der Bundesrepublik Deutschland 1961, nos. 276-306 (order 1; aapd-1961-10, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/aapd-1961-10-sonnet.md)
- FRUS 1961-63, XIV, docs. 120-130 (doc. 129, the Aug. 26 meeting; doc. 130, Rusk and Grewe) and the Microfiche Supplement, doc. 146 (the instruction to Norstad, Aug. 28): not read.
- DBPO III/VI, nos. 223, 296, 309 and 320: not read.
- DDF 1961, II, the French record for Aug. 16-29: not read.
- AAPD 1961, docs. 286, 289, 290 and 299 are outside this list.
## Documents diplomatiques français 1960, tome I, nos. 257-278 (order 1; ddf-1960-1k, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/ddf-1960-1k-sonnet.md)
- Alphand, dispatch 1557/EU, June 16, 1960, on Kennedy (p. 839): `cal.1960-06-16.elections-1960-nomination-2`.
- L'Année politique 1960 for Fort-Lamy (p. 351), the independence talks (pp. 359-360), the Six and the Seven (pp. 500-504), the Soviet and Chinese polemic (pp. 510-511).
- Records not reproduced: Rabat telegrams 2906-2910 and 3087-3089; Moscow telegrams 408-410, 756-763 and 2411-2414; Quai d'Orsay telegrams 3430-3431 and 3444-3449; the Europe direction's note of Nov. 23, 1959.
- Bangkok dispatch 143/AS-O, June 28 (printed as no. 306, not this run's).
- Papua New Guinea, self-government in 1973 and independence on Sept. 16, 1975 (p. 798 n.1): outside the span.
- Junot, the French deputy of the letter in The Times of May 24, 1960: the forename (`cal.1960-05-24.european-community`; the Assemblée nationale's notices).
## Documents diplomatiques français 1960, tome I, nos. 279-309 (order 1; ddf-1960-1l, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/ddf-1960-1l-sonnet.md)
- Chambon's despatch 166 of Feb. 1, 1960, summarised only in p. 873 n.1: its text is in the French archives (cal.1960-02-01.vietnam-diplomacy).
- The year of *Nhan Dan*'s second article on American support to France in Algeria (no. 290, p. 879) (cal.1960-06-23.vietnam-diplomacy-4).
- To settle: whether the Izvestia words of June 2 (p. 904 n.4) are in the June 4 editorial Dejean names (cal.1960-06-02.soviet-union-2).
- Klein, the Argentine finance minister, Ceballos, Solar Dorrego and Lourie: the forenames (the volume's index gives none).
- Records not reproduced: the unprinted telegrams and despatches the notes name, registered in the witness file.
## Documents diplomatiques français 1962, tome II, the r06 set, nos. 118-148 (ddf-1962-2-r06, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/ddf-1962-2-r06-sonnet.md)
### Dates and names to settle
- cal.1962-10-17.missile-crisis: Rusk's memoir dates the dinner for Gromyko Oct. 17; DDF, II, no. 141, 374 puts the working dinner on Oct. 18.
- cal.1962-09.soviet-union-leadership: Brezhnev's Yugoslav visit is Sept. 24-Oct. 4 (Qian); DDF, II, no. 118, 328 n.3 gives Sept. 29-Oct. 4.
- DDF, II, no. 147, 404-05 dates the choice between Khrushchev's two letters Oct. 28.
- DDF, II, no. 142, 378-79 has "the Spanish government" where the Moroccan seems meant.
## FRUS documents of July 1-5, 1961 (`notes/frus-reading/1961-07-1.tsv`; frus-1961-07-1, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1961-07-1-sonnet.md)
- cal.1960-04-13.vietnam-pacification: Thompson's report was not found by FRUS; Wood's summary (dated April 4, no year) is in the Viet-Nam Working Group files, Lot 66 D 193.
- The talk of Rostow and Wood (I, 80) has no determined day.
- Kissinger's talk with Adenauer of May 18: airgram G–1278, May 19, Central Files, 375/5–1961.
- De Gaulle's reply of July 6 to Kennedy (XIII, 232 n.2): Mémoires d'espoir, Le Renouveau, p. 272.
- Krulak's visit (III, 207): the days of the places visited are not given; the Military Assistance Command's answers were not found.

## FRUS documents of July 5-10, 1961 (`notes/frus-reading/1961-07-2.tsv`; frus-1961-07-2, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1961-07-2-sonnet.md)

- Foreign: FRUS 1961-63, XXII, doc. 39, and XXIII, doc. 414: telegrams 715 (to Taipei) and 5 (from Taipei) and Sarit's message of June 4 (not found) are unprinted there; the Supplement and NSF files (`cal.1961-06-30.taiwan`, `cal.1961-07-01.taiwan`, `cal.1961-06-04.thailand`).
- Foreign: FRUS 1961-63, IX, doc. 46 n.3: no record found of Strauss's visit due July 14 (`cal.1961-07-09.west-germany`).
- To settle: `cal.1961-07-05.west-germany-2`: Rusk writes of "our meeting yesterday" (July 8); doc. 46 n.0 dates the President's request July 5.
- To settle: `cal.1961-05-19.latin-america-3`: Berle's July 7 report says the Defense draft went to the NSC; `cal.1961-06-28.latin-america` has memoranda indicating it did not.

## FRUS documents of July 10-13, 1961 (`notes/frus-reading/1961-07-3.tsv`; frus-1961-07-3, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1961-07-3-sonnet.md)

- `cal.1961-07-12.pakistan`, `cal.1961-07-13.pakistan`: the memoranda of the July 12 and 13 Kennedy-Ayub talks, and of Johnson's July 15 talk with Ayub (Kennedy Library, NSF, Countries Series, Pakistan).
- `cal.1961-06-12.jordan`, `cal.1961-06-24.lebanon`: the replies, telegram 1154 from Amman and telegram 4 from Beirut (Central Files 611.80).
- `cal.1961-07-20.testing-2`: McCloy's telegram 205 (Central Files 600.0012/7-2061).
- `cal.1961-07-11.vietnam-3`: FRUS 1961-63, I, doc. 90.
- `cal.1961-07-10.law-of-the-sea`: the closing day of the Canberra Meeting.
- `cal.1960-03-29.defense-soviet-forces`: NIE 11-3-60 itself not read.

## FRUS documents of July 13-17, 1961 (`notes/frus-reading/1961-07-4.tsv`; frus-1961-07-4, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1961-07-4-sonnet.md)

### Sources not reached or unread
- cal.1961-07-14.philippines-2: Dungan's note to Rostow and Edwards's letter to Dungan are not found (XXIII 355 n.1).
- cal.1961-07-17.philippines: no account of the MacArthur lunch of July 20 found (XXIII 354 n.0).
- cal.1961-07-14.latin-america-brazil: Quadros's letter not found (XII 211 n.3).
- cal.1961-07-12.berlin-and-vienna-13 and cal.1961-07-17.berlin-and-vienna-4: Bowles's memorandum (762.0221/7-1261) and Rostow's (Kennedy Library; The Diffusion of Power, 230) unread.
- cal.1961-07-14.congo-2: the Nyerere-Rusk memorandum (planned for FRUS 1961-63, XXI).
- cal.1961-07-14.soviet-union-2: Rusk's statement to the Senate Foreign Relations Committee (FRUS XXV 124 n.4) not read here.

### Figures and facts to check
- cal.1961-07-14.berlin-and-vienna-12: the day of the Coordinating Group meeting (XIV 69 n.2) and which Johnson chaired.
- cal.1961-08-06.soviet-union-2: the day of the Bureau of Economic Affairs memorandum (V 106).

## FRUS documents of July 17-18, 1961 (`notes/frus-reading/1961-07-5.tsv`; frus-1961-07-5, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1961-07-5-sonnet.md)

### Records to read

- The ISA and Joint Chiefs drafts of the Basic National Security Policy, July 1961 (RG 330, FRC 65 A 3464; JCS 2101/436 and 2101/440): `cal.1961-07.defense`, `cal.1961-07-05.defense`.
- JCSM-486-61 of July 18, the harassing actions left with the President: `cal.1961-07-18.berlin-and-vienna-5`.
- FRUS 1961-63, XIV, 216-17, for Poole's account of the July 18 meeting: already a To check on `cal.1961-07-18.berlin-and-vienna-3`.

### Days, places and names to find

- The day of the fight in the Plaine des Joncs: `cal.1961-07-18.vietnam-operations`.
- The day of the review's deferral: Kitchen on July 21 has McNamara's decision already taken, Poole dates it Aug. 7: `cal.1961-07-21.defense`, `cal.1961-08-07.defense`.
- Who Morris is, to whom Phoumi spoke (XXIV 137): `cal.1961-07-18.laos-2`.
- The person given Johnson's terms by telephone, not declassified (XXI 352 n.2): `cal.1961-07-18.angola`.

## FRUS documents of July 19-22, 1961 (`notes/frus-reading/1961-07-6.tsv`; frus-1961-07-6, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1961-07-6-sonnet.md)

### Sources not reached or unread

- cal.1961-07-27.berlin-and-vienna-3: what Rusk said of Korea on July 27 (*American Foreign Policy: Current Documents*, 1961, 483; XXII 237 n.2).
- cal.1961-07-21.laos-2: Rostow's tabs on Laos (XXIV, docs. 137-139); the date of the Staley report (*United States-Vietnam Relations*, book 11, 182-209).
- cal.1961-07-19.berlin-and-vienna-10: Rusk's talking paper on the Berlin political scenario, "not further identified" (XIV 76 n.5).
- The witness x.1961-07-19.bundy-to-kennedy-july-19-1961 (XIV, doc. 76) stands unread in sources/witnesses/1961.yaml, though the document is read.

### Figures and facts to check

- cal.1961-07-20.middle-east: which Morgan (Policy Planning) and which Jones (IO) (XVII, doc. 88).
- cal.1961-07-20.transition-and-staff: which Roger Jones; the editors' list gives Thomas O. Jones (XXV, doc. 31).

## FRUS documents of July 22-25, 1961 (`notes/frus-reading/1961-07-7.tsv`; frus-1961-07-7, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1961-07-7-sonnet.md)

### Sources not reached or unread

- FRUS 1961-63, XXIII, doc. 415 n.2: Steeves's final paper of July 28 (FRUS 1961-63, I, 250-51) is a source still to read; `cal.1961-07-28.laos`, and whether `cal.1961-07.vietnam` (Reeves, 220, month only) is the same paper.
- FRUS 1961-63, XXI, doc. 169: Yost's statement and the Turkish draft of July 29, *American Foreign Policy: Current Documents, 1961*, 741-42; `cal.1961-07-29.tunisia-2`.
- FRUS 1961-63, XXIII, doc. 416: the Bowen Mission's 180-page study, Kennedy Library, NSF, Countries, Thailand; `cal.1961-08-01.thailand`.
- FRUS 1961-63, XXIV, doc. 142: two pages and a two-page attachment not declassified; Central Files, 751J.5/7-2261.
- FRUS 1961-63, XXV, doc. 174: Tabs A-C not printed; Kennedy Library, NSF, Subjects, United Nations (General), Box 310.
- The telegrams, memoranda and letters the footnotes cite and do not print are in each entry's "To check:" or in the witness file.

### Figures and facts to check

- cal.1961-08-01.thailand: FRUS prints "Howard E. Bowen of Grinnell"; whether this is Howard R. Bowen, the college's president (XXIII, doc. 416).

## FRUS documents of July 26-28, 1961 (`notes/frus-reading/1961-07-8.tsv`; frus-1961-07-8, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1961-07-8-sonnet.md)

### Sources not reached or unread

- FRUS 1961-63, XIV, 231-34: McCloy and Khrushchev on Berlin, Germany and Laos (To check on `cal.1961-07-26.berlin-and-vienna`).
- McCloy-Khrushchev memorandum of conversation, July 31, 25 pages, Kennedy Library, ACDA General 7/11/61-7/31/61: not printed.
- *Documents on Disarmament, 1961*, 267-269: the Soviet draft statement of principles.
- *Declassified Documents*, 1984, 2753 (part of XIV, doc. 82) and 1978, 68A (Taylor's airlift memorandum): not read.
- The U/FW memorandum attached to Vallon's (X-XII, microfiche supp., doc. 183) is not printed with it.
- FRUS 1961-63, VII, doc. 46 (Bundy, July 28) and XXV, doc. 35 (Bowles, July 28): on the list 1961-07-9; XXIV, doc. 145 (Rostow, July 25): on the list 1961-07-7.

### Figures and facts to check

- FRUS 1961-63, XXIV, doc. 147 dates the Steeves report June 28; doc. 108 of I has it July 28 (`cal.1961-07.vietnam`, the paper the lead under 1961-07-7 asks about).
- FRUS 1961-63, VII, doc. 45 says Rusk chose the first course; the telegram (microfiche supp., doc. 21) chooses the second.
- FRUS 1961-63, XIV, doc. 82's list of persons gives Allen Dulles for John Foster Dulles.

## FRUS documents of July 28-31, 1961 (`notes/frus-reading/1961-07-9.tsv`; frus-1961-07-9-sonnet; notes/book-checks/frus-1961-07-9-sonnet.md)

- cal.1961-07-31.united-nations-2: a memorandum on U.S.-Chinese cooperation in Southeast Asia from Chen Cheng's visit is not printed in the volume; FRUS 1961-63, XXII, doc. 45 n.0 says to see the microfiche supplement.
- cal.1961-07-28.taiwan: the text of Chiang's letter of July 28; the same supplement.
- cal.1961-03-28.vietnam-3: FRUS 1961-63, I, doc. 109 n.2, for the substance of Rusk's memorandum of Mar. 28.

## FRUS documents of Aug. 1-3, 1961 (`notes/frus-reading/1961-08-1.tsv`; frus-1961-08-1-sonnet, merged Dec. 24, 2026; notes/book-checks/frus-1961-08-1-sonnet.md)

### Sources not reached or unread

- Records behind FRUS 1961-63 notes, registered as witnesses, not read: the memoranda of the Rusk-Chen Cheng breakfast and 4 p.m. talk (Central Files 611.93/8-161, 303/8-161; `cal.1961-08-01.taiwan`, `-2`); CW-1777, the Taiping proposal (`cal.1961-08-25.taiwan`); the Special Group minutes of Aug. 3 and Parrott's memorandum of Aug. 4 (`cal.1961-08-03.cuba`, `cal.1961-08-04.cuba`); the Working Group report (Conference Files, CF 1945); Kohler's telegrams (762.00/7-2861 to 8-461); Chayes's oral history (Kennedy Library); Djakarta telegrams 127, 234, 239 (`cal.1961-08-03.west-new-guinea`, `cal.1961-08-08.west-new-guinea`).
- FRUS 1961-63, X-XII, microfiche supp.: the July 17 CIA paper on Cuba.
- FRUS 1961-63, XIV, 309-316, 333-334, 347-349, 352-389: the records behind the editorial notes V, docs. 111 and 112.

## FRUS documents of Aug. 3-7, 1961 (`notes/frus-reading/1961-08-2.tsv`; frus-1961-08-2-sonnet, merged Dec. 24, 2026; notes/book-checks/frus-1961-08-2-sonnet.md)

### Foreign

- cal.1961-08-06.vietnam: Kennedy's letter to Diệm, FRUS 1961-63, I, doc. 114, is in the same text file but on no list read here.
- cal.1961-04-16.china-leadership-2: Bowles's "U Nu's April visit to Peking" (FRUS 1961-63, XXIII, doc. 48, n.1); the calendar has U Nu in Yunnan that April. Check the visit meant; no cite added.
- cal.1961-07-26.berlin-and-vienna: Dean refers to a McCloy-Khrushchev conversation on testing (FRUS 1961-63, VII-IX, microfiche supp., doc. 24); McCloy's record of the Black Sea talks would show whether it is that one.

### National

- cal.1961-08-05.testing: the McCloy draft of July 28 on disarmament (FRUS 1961-63, XXV, doc. 177, n.4, "presumably"); FRUS 1961-63, VII, for the text.
- cal.1961-08-05.berlin-and-vienna-11: the Acheson report on Berlin strategy, FRUS 1961-63, XIV, doc. 89 (XXV, doc. 177, n.8), and Secto 18 of Aug. 7, 762.00/8-761 (n.7), not read.

## FRUS documents of Aug. 7-9, 1961 (`notes/frus-reading/1961-08-3.tsv`; frus-1961-08-3-sonnet, merged Dec. 24, 2026; notes/book-checks/frus-1961-08-3-sonnet.md)

### Foreign
- Telegram 117 from Montevideo, Aug. 9, 1961, the text of the Tragen-Cox memorandum on Venezuela (FRUS 1961-63, XII, doc. 21 n.2; cal.1961-06-12.latin-america-venezuela).
- The memorandum of Kennedy and Balewa, July 25, 1961, printed in FRUS 1961-63, XXI (XX, doc. 94 n.2; cal.1961-07-25.nigeria).

### National
- Seaborg, *Kennedy, Khrushchev and the Test Ban*, 71-76, on test readiness after the Aug. 8 NSC meeting (VII, doc. 53 nn.0, 3; cal.1961-08-08.testing-10).

## FRUS documents of Aug. 9-12, 1961 (`notes/frus-reading/1961-08-4.tsv`; frus-1961-08-4-sonnet, merged Dec. 24, 2026; notes/book-checks/frus-1961-08-4-sonnet.md)

### Foreign
- Behind "To check:" in the entries: Despatch 10 from Seoul (cal.1961-06-29.korea); the Iran Task Force's summary and NEA study of Aug. 10 (cal.1961-08-10.iran); Bonn telegram 286 (cal.1961-08-07.east-germany); Leopoldville telegram 277 (cal.1961-08-03.congo-7); the Tempelsman memoranda of July 26 and Aug. 9 (cal.1961-07-26.congo-7, cal.1961-08-09.congo).
- The bracketed omissions of FRUS 1961-63, XIV, doc. 102 (trade promotion; national attitudes to Berlin), not printed (cal.1961-08-09.berlin-and-vienna-2).

### National
- Behind "To check:" in the entries: the Saudi status report, NSAM 73 and Battle's memoranda of Sept. 28 and Oct. 9 (cal.1961-08-18.saudi-arabia to cal.1961-10-09.saudi-arabia); McGhee's paper (cal.1961-08-14.transition-and-staff); Bell's draft of Aug. 9 (cal.1961-08-09.transition-and-staff); McNamara to Lemnitzer, Aug. 1 (cal.1961-08-01.laos-3); Rostow's patrol-force memorandum (cal.1961-08-09.laos-2).
- "World Opinion of Southeast Asia", State's undated statement (FRUS 1961-63, XXIV, doc. 159 n.3), not printed (cal.1961-08-11.laos-4).

## FRUS documents of Aug. 12-16, 1961 (`notes/frus-reading/1961-08-5.tsv`; frus-1961-08-5-sonnet, merged Dec. 2026; notes/book-checks/frus-1961-08-5-sonnet.md)

### Foreign
- Murrow's telegram of about Aug. 14 to the White House (cal.1961-08-14.berlin-and-vienna-25, "Check"): no copy found; Cates, *The Ides of August*, 348-49; Dulles, *The Wall*, 68.
- Cates, *The Ides of August*, 366-69 and 376-77, gives other accounts of the Bonn meeting of Aug. 14 and the Washington meeting of Aug. 15 (XIV 106 n.2, 113 n.2); not read.
- Beam's full report of the 106th Warsaw meeting, airgram A-116 of Aug. 18 (cal.1961-08-15.china): Department of State, Central Files, 611.93/8-1861.
- The body of Bonsal's paper on Morocco (cal.1961-08-14.morocco) is not printed: Central Files, 611.71/8-1461.
- NIE 14.3/53-61, Aug. 15 (cal.1961-08-16.vietnam): conclusions in *United States-Vietnam Relations*, Book 11, 245-46; not read.
## FRUS 1961-63, the documents of Dec. 5 and 6, 1961 (frus-1961-12-2, Sonnet reader, merged Dec. 2026; notes/book-checks/frus-1961-12-2-sonnet.md)
- *New York Times*, Dec. 8, 1961, front page, the analysis of the Soviet tests (FRUS VII, doc. 108; cal.1961-12-08.testing).
- Balafrej's United Press interview, early December 1961 (FRUS XXI, doc. 126; cal.1961-12-05.morocco).
## FRUS Mar. 4-5, 1964 (frus-1964-03-2, Sonnet reader, merged Dec. 24, 2026)
- McCone's talk with Baker on the reconnaissance office (XXXIII, doc. 194 n.1; cal.1964-03-04.intelligence-2, cal.1964-03-12.intelligence): the day. CIA, DCI (McCone) Files, Job 80-B01285A, Transcripts, 18 Feb.-15 Apr. 64, box 7, or the Baker Panel's papers.
- The NSC 523rd meeting's hour (cal.1964-03-05.vietnam-4): FRUS I, doc. 71 gives 4:30, XXXI, doc. 9, 4:55-5:30 from the President's Daily Diary (used). The Diary itself not reached (discoverlbj.org refused the request).
- cal.1964-03-09.vietnam-4 (Forrestal to Bundy on Lodge's requests) and cal.1964-03-09.vietnam-2 ([[w.preston-war-council]], 139: Forrestal to Bundy, the same day, on French diplomacy) are perhaps one memorandum: Preston p. 139 and n.25; NSF, Vietnam Country File, vol. V; Declassified Documents, 1978, 128C.
- Badeau's delivery of Kennedy's draft letter, Oct. 5, 1963 (cal.1963-10-05.egypt): FRUS 1961-63, XVIII, doc. 325's note has more of Nasser's answer (something along its lines "might be possible"; fear of propaganda from other Arab states; whether Israel would accept IAEA safeguards), from telegram 799 from Cairo, Oct. 8. Not told yet.
- cal.1964-03.egypt (Talbot's visit, "Check: the days"): Talbot saw Nasser on Mar. 3 (FRUS 1964-68, XVIII, docs. 24-25).
- XVII, doc. 140: the days of Petrescu's and Zhegalin's words: telegrams after 592 from Bucharest.
- XV, doc. 15 n.2: the day of McGhee's talk with Erhard after de Gaulle's: telegram 2993 from Bonn.
- XXXIII, docs. 479 and 480: whether they report one Yost-Bunche talk (cal.1964-03-05.cyprus-2).
- XXXI, doc. 9: FitzGerald's account of Mar. 6 (CIA, DCI Files) may give more of the debate.
- XVIII, doc. 25: the writing of Johnson's letter to Nasser (doc. 20); Mrs. Kennedy's letter not found.
- XXVI, doc. 35: the fourth minister at Bangkok on Mar. 3 (Razak, Thanat, Lopez and Subandrio are named).
## FRUS of Mar. 6-9, 1964 (frus-1964-03-3, Sonnet reader, merged Dec. 24, 2026)
- Unprinted records named by the volumes stand under "To check:" in the entries and in the witness registry.
- XXIV, 287 dates Khrushchev's circular on frontier disputes Dec. 21; the calendar has it at Dec. 31, 1963: the circular's own text would settle it (`cal.1964-03-06.ethiopia`).
- XV, doc. 17 n.3 dates Bonn telegram 2513 Jan. 19, XV, doc. 5 gives Jan. 17: the telegram, Central Files, POL 32-4 GER (`cal.1964-01-19.west-germany`).
- The Leyland bus contract and European sales to Cuba (XXXII, doc. 249), undated there: `cal.1964-03-06.cuba-5`.
- The talk on Cuba and Vietnam in the Johnson-Russell call of Mar. 9, not printed (XXXI, doc. 396): Johnson Library, Tape F64.16, Side B, PNO 3 (`cal.1964-03-09.latin-america`).
- Whether Komer's "UAR/Israeli Missile Problem" paper of Mar. 6 (XVIII, doc. 27 n.4) is the paper of that title at `cal.1964-02-15.israel`.
## FRUS of Mar. 10-12, 1964 (frus-1964-03-4, Sonnet reader, merged Dec. 24, 2026)
- Johnson's remarks to the Inter-American Committee on the Alliance for Progress, Mar. 16 (Public Papers, 1963-64, I, 383-84): read the text; the lines rest on the passages FRUS quotes.
- [[w.jorden-panama-odyssey]], 79-80: the Oval Office meeting of Mar. 12.
- XXVII, 114: which Bundy spoke with Thanat; the entry carries a Check.
- XVI, 24: who Barnes is (FRUS's text gives the surname alone); he has a register row of his own.
- XXIV, 42: Komer's memorandum to Harriman is withheld whole; it stands among the Libya documents.
- XXXII, 250: FRUS omits an item on Morocco from the memorandum; read the original. Its attachments point to documents 248 and 251, on another run's list.
- XI, 19: the Joint Chiefs' JCSM of Mar. 5 is not found.
- I, 76: no record of Johnson's meeting with Bohlen on Mar. 12.
- XXXIII, 195: the statute H.R. 950 became, signed Mar. 26.
- XXV, 26: FRUS's persons list gives Morarji Desai; the Desai of the talks is M. J. Desai, tagged so.
## FRUS of Mar. 13-16, 1964 (frus-1964-03-5, Sonnet reader, merged Dec. 24, 2026)
- cal.1964-03-16.laos: the CIA station chief in Saigon who reported Khiêm's call is not named in FRUS XXVIII, doc. 15.
- cal.1964-04-06.space: which Karpov of the Soviet Embassy (Viktor P. Karpov has a register row; the document gives the surname alone; tagged mr-karpov).
- cal.1964-03-12.angola-2: "Mr. Waller" of the Special Group minutes (tagged mr-waller; perhaps John Waller).
- cal.1964-03-13.cambodia-2: "Spivack" signs the Phnom Penh telegram; tagged herb-spivack, whose row has no other use: whether it is the chargé.
- cal.1964-03-17.vietnam-2, cal.1964-03-14.vietnam-5: Greene's and LeMay's papers are quoted only through the Joint Secretariat's history (FRUS I, doc. 82 n.3).
- cal.1964-03-14.defense: the day in 1961 on which Kennedy continued Eisenhower's nuclear instructions is not given.
- `cal.1961-01-18.intelligence-15` (NSCID 1 revised, XXXIII, doc. 196 n.3) and `cal.1961-01-18.intelligence-14` (NSCID 1 issued; unmerged patch frus-1966-09-4) may tell one unit: the merger of that patch to compare.
- FRUS 1961-63, XI, docs. 352-353 (June 25-26, 1963): the Cuban note on overflights, the MiG 21 approaches, the Swiss message, the procedures agreed and State and INR's reading are untold beyond `cal.1963-06.cuba-3`.
## FRUS 1961-63, the documents of Dec. 7-9, 1961 (frus-1961-12-3, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1961-12-3-sonnet.md)
- Defense: the Special Group's memorandum on the Bissell task force report (printed, FRUS 1961–63, VII–IX supp., doc. 249), not found. cal.1961-12-08.defense.
- Defense: the Bissell task force report, "Elements of U.S. Strategy To Deal with 'Wars of National Liberation'" (FRUS 1961–63, VIII, supplement), and the Special Group's memorandum on it, not found. cal.1961-12-08.defense.
- Defense: McNamara to Kennedy, Dec. 7, and Kaysen's second memorandum of Dec. 9 on the fiscal 1963 budget (Kennedy Library, NSF). cal.1961-12.defense.
- Intelligence: the marked attachment to Rusk's memorandum on covert funding of private organizations, not printed (XXV, doc. 94); what U. Alexis Johnson did with it.
- Law of the sea: FRUS 1961–63, XXV, docs. 490, 494 and 496.
- West New Guinea: the meetings at State of Dec. 8, of which no other record was found (XXIII, doc. 207 n.3).
- Katanga: the enclosure with the Defense Department's views on U.N. operations (XX, doc. 153 n.4).
- Berlin: Adenauer, *Erinnerungen, 1959–1963*, 118–133, on the Dec. 9, 1961 talk with de Gaulle and the communiqué (FRUS 1961–63, XIV, doc. 235 n.2). cal.1961-12-09.west-germany.
- Berlin: *The New York Times*, Dec. 12, 1961, on Menshikov's speech (XIV, doc. 236 n.3). cal.1961-12-11.berlin-and-vienna.
- Congo: *Public Papers of the Secretaries-General*, VI, 57–59, U Thant's statement of Dec. 10, 1961 (XX, doc. 154 n.3). cal.1961-12-10.congo.
- Congo: *Department of State Bulletin*, Jan. 1, 1962, 12–13, Ball's briefing statement of Dec. 13 (XX, doc. 156 n.5). cal.1961-12-13.congo.
- State: records of the Tuesday planning lunches, Bundy Files, Lot 85 D 240 (XXIII, doc. 212 n.1). cal.1961.transition-and-staff-5.
- Ball Papers, Kennedy Library, telephone conversations of Oct. 2, Nov. 22 and Dec. 11, 1961. cal.1961-10-02.trade, cal.1961-11-22.trade, cal.1961-12-11.laos-3.
### Names
- Santos, Aytona, Cruz, Nable and Press reports' Rodriguez and Romualdez are named by surname only (FRUS 1961-63, XXIII, doc. 362; cal.1961-12-09.philippines, -3, -4): their given names from a source of the span.
- The U.S. Ambassador at the Malacanang farewell dinner of Dec. 7 is not named (cal.1961-12-07.philippines-4).
- "Professor Schilling", Berlin's Senator for Economics after Hertz (XIV, doc. 237), probably Karl Schiller; not verified. cal.1961-12-12.berlin-and-vienna-13.
## FRUS 1961-63, the documents of Dec. 13, 1961, fifth share (frus-1961-12-5, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1961-12-5-sonnet.md)
- Telegram 514 to The Hague, repeated to Paris as 3332, on Indonesia (FRUS 1961-63, XXIII, doc. 213 n.4; see doc. 212 n.3). cal.1961-12-13.west-new-guinea-2.
- FRUS 1961-63, XXIII, doc. 211, and Harriman's memorandum of his talk with the Indonesian chargé, Dec. 13. cal.1961-12-13.west-new-guinea-4.
- FRUS 1961-63, XXI, on the Volta Dam decision (XX, doc. 158 n.3). cal.1961-12-13.congo-5.
- The British-Belgian draft for Adoula and Tshombe (XX, doc. 156 n.3). cal.1961-12-13.congo-12.
- Telegram 3066 from Paris, the communiqué of the ten finance ministers (IX, doc. 54 n.3). cal.1961-12-13.economy-gold.
- Ayub's letter on military aid to India (XIX, doc. 57); Galbraith's letter on Goa (XIX, doc. 70 n.3). cal.1961-12-12.pakistan, cal.1961-12-12.india-2.
- 1962 Pub. Papers 91; the stockpile hearings and draft report; S. Rept. 1025 (IX, doc. 346). cal.1962-01-31.defense.
- *American Foreign Policy: Current Documents, 1962*, 251-253 (IX, doc. 55). cal.1962-01-08.economy-gold.
## frus-1961-12-7 (merged Dec. 23, 2026)
- U Thant's letters of Dec. 14 to Nehru and Salazar: *Public Papers of the Secretaries-General*, VI, 74, not reached. cal.1961-12-14.united-nations.
- *United States–Vietnam Relations*, book 11, 426: that it prints McNamara's memorandum of Dec. 18. cal.1961-12-18.vietnam-macv.
- FRUS 1961–63, XII, doc. 333 (the Santo Domingo cable), not read. cal.1961-12-17.latin-america-dominican-republic.
- The date of Sukarno's speech: XXIII, doc. 214 gives Dec. 9 and Dec. 19. cal.1961-12-17.west-new-guinea-5.
- The persons meant by Alemán, Rodríguez, Ortiz Mena and Díaz Ordaz, given by surname alone (X–XII supp., doc. 186). cal.1961-12-17.latin-america-mexico-3.
## FRUS 1961-63, the documents of Dec. 19-21, 1961 (frus-1961-12-8, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1961-12-8-sonnet.md)
- Record of Kennedy's telephone call to de Gaulle, Dec. 12 (Kennedy Library, National Security Files, France), and Polto Circular 76, Dec. 16, on the fight over the communique's Berlin paragraph (FRUS 1961-63, XIII, doc. 119 n.2).
- Telegram 1622 from Leopoldville, Dec. 21, the hour-by-hour account of Kitona (XX, doc. 175 n.2; cal.1961-12-21.congo-2).
- U. Alexis Johnson's debriefing notes on the Special Group of Dec. 21 (X, doc. 284 n.1; cal.1961-12-21.cuba).
- Circular airgram CA-715, Dec. 22, the draft resolution on Cuba (XII, doc. 126 n.3; cal.1961-12-22.cuba).
- MC-96 and MC-95 (not found by FRUS; NATO Archives may hold them).
- I, doc. 323 (Trueheart, Dec. 15) is in the reading list for another run and bears on the Saigon entries.
## FRUS of Mar. 17-18, 1964 (frus-1964-03-6, Sonnet reader, merged Dec. 24, 2026)
- cal.1964-03-21.latin-america-panama: the statement and news conference of Mar. 21 in the Public Papers, 1963-64, I, 404-405 (cited by FRUS 1964-68, XXXI, doc. 401), not at hand.
- XIII, doc. 12 n.2: whether Stikker announced his resignation on Apr. 3 (for the reader of April; cal.1964-03-18.europe-and-the-alliance).
- The unprinted records named in the footnotes are registered as witnesses and stand "To check" on their entries.
### FRUS of Mar. 19–20, 1964 (frus-1964-03-7-sonnet)
- The days of the Chiefs of Mission Conference Chase attended (XXXI, 185 and 249; `cal.1964-03-19.latin-america-brazil-4`, `cal.1964-03-19.latin-america-chile`): Johnson Library, NSF, Country File, Latin America.
- The day Laos and South Vietnam resumed relations (XXVIII, 17; `cal.1964-03-19.laos`): the press of Mar. 1964.
- The day of Haikal's statement that the UAR knows war is impossible (XVIII, 31; `cal.1964-03-19.middle-east-dimona-2`): *al-Ahram*.
- Who General Adams and McCafferty are as printed (XXII, 8; XXVI, 40): FRUS persons lists; McCafferty's memorandum, Johnson Library.
## From the reading of FRUS, Mar. 21-24, 1964 (1964-03-8, Dec. 23, 2026)
- cal.1964-03-21.iraq: the days of Talbot's visit (the airgram's "Friday and Saturday" against Mar. 21-22); the enclosed memoranda of conversation (NARA, RG 59, Central Files 1964-66, ORG 7 NEA).
- cal.1964-03-23.ghana-3: which Wilson Harriman meant; telegrams 793 and 794 from Accra.
- cal.1964-03-24.latin-america-panama-2: the recording of Johnson and Bundy, Mar. 25, 7:32 p.m. (LBJ Library, tape F64.20).
- cal.1964-03.cambodia, cal.1963-12.cambodia, cal.1964-01-28.cambodia: the days, and the records, of the early-March suggestion of an emissary, of the Paris session and of Butler's Jan. 28 position.
## FRUS of Mar. 25-26, 1964 (frus-1964-03-9, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1964-03-9-sonnet.md)
- The CIA study of the succession in the USSR (FRUS 1964-68, XIV, doc. 17), cited as to check on cal.1964-03-26.soviet-union-leadership: its date and judgments.
- Seaborg, Journal, vol. 8, 126-71: Home's letter of Mar. 17 and Johnson's reply (cal.1964-03-17.testing).
- State's circular telegram 1443 of Feb. 6, 1964 (ECIN 6 EFTA-US): what it says of the groupings (cal.1964-02-06.european-community).
- The day of Alphand's call on Johnson before the Defferre meeting (cal.1964-03-24.vietnam-diplomacy): President's Daily Diary.
- The day of the luncheon at which McNamara spoke of the Joint Staff studies (cal.1964-03-31.defense-2): Daily Diary.
- Whether Khrushchev's words the Moscow embassy quotes are in the Kalinin speech of Feb. 27, 1963 (cal.1963-02-27.soviet-union): Pravda, Feb. 28, 1963.
## FRUS of Mar. 27-31, 1964 (frus-1964-03-10, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1964-03-10-sonnet.md)
#### Documents and files
- FitzGerald's memoranda for the record of Mar. 28 and 31, 1964 (the Brazil meetings): NSC 303 Committee Files and CIA, Job 78-03041R.
- The teletype conversation with Gordon, Mar. 31, 2:30 p.m., and Gordon's telegrams to Belo Horizonte, Brasília and São Paulo of the same day.
- The report of the war game Sigma I-64 and its scenario (Johnson Library, JCS War Games).
- U. Alexis Johnson's notes on the Special Group meeting of Apr. 2, 1964, and the memorandum of Jan. 24, 1964, on covert action against Cuba.
- JCSM-117-63 and the Defense memorandum of Mar. 4, 1964, on very high-yield weapons (both not found by the volume).
#### Books
- Vernon Walters, *Silent Missions*, 386 on: his account of the days before the coup.
- *Journal of Glenn T. Seaborg*, vol. 5, on the very high-yield proposal of 1963.
- William H. Sullivan, *Obbligato*, 178–82: the war game, misdated 1963 by the volume's account.
#### Records
- Whether Khrushchev's secret journey to Rumania (XVII, 2: cal.1963.soviet-union-leadership-2) is the Bucharest meeting of cal.1963.soviet-union (the Presidium set it for June 24, 1963), against the report's note putting it in August: the Romanian and Presidium records.

## FRUS 1964-68, April 1-2, 1964 (frus-1964-04-1, merged Dec. 23, 2026)

- cal.1964-04-01.latin-america-2: the text of Ball's 3 a.m. telegram, which FRUS 1964-68, XXXI, doc. 204 says has not been found.
- cal.1964-03-19.soviet-union (the RB-66): whether Khrushchev's account of Rusk's assurances is of that talk; FRUS 1964-68, XIV, docs. 9 and 16.
- cal.1964-04-02.soviet-union-5: the day and place of Khrushchev's goulash speech in Hungary (Pravda, early April 1964).
- cal.1964-03-31.ethiopia: the end of the Khartoum talks between Ethiopia and Somalia and the day of the Hargeisa raid (FRUS 1964-68, XXIV, doc. 291 gives neither).
- cal.1964-03-23.foreign-aid-4: McNamara's day before the House Foreign Affairs Committee (the hearings on H.R. 10502).

## FRUS 1964-68, early April 1964 (frus-1964-04-2, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1964-04-2-sonnet.md)

- Records not yet read: each entry's "To check:" (a witness row each), chief among them cable 1484 of Mar. 20 (FRUS 1964–68, I, doc. 92) and the telegrams behind FRUS 1964–68, XVIII, docs. 36–37, and XXXI, doc. 209.
- The CENTO communiqué of Apr. 29, 1964: *American Foreign Policy: Current Documents, 1964*, 683–685 (`cal.1964-04-28.middle-east`).
- The day the House rejected the coffee agreement bill in 1964 (`cal.1964.trade-2`, "Check: the day"): the *Congressional Record*.

## FRUS 1964-68, April 8-9, 1964 (frus-1964-04-3, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1964-04-3-sonnet.md)

- When Italy sold the Soviets pipe for the Friendship pipeline over NATO objections: none of the sources read says (FRUS 1964–68, XV, doc. 24 n.8; `cal.1963.soviet-union-11`).
- Lodge's plan to pressure North Vietnam: FRUS 1961–63, IV, 656–59, not read (`cal.1964-04-09.vietnam-2`).
- The subject of McCone's call with McCloy, Apr. 9, 1964: four pages not declassified (FRUS 1964–68, XXXI, doc. 210; `cal.1964-04-09.latin-america-brazil`).
## FRUS 1961-63, the documents of Dec. 22-27, 1961 (frus-1961-12-9, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1961-12-9-sonnet.md)
- cal.1961-12-27.berlin-and-vienna: the Soviet memorandum's text (Europa Archiv 3/1962, D59-70; Moskau Bonn, 876-877) and Kroll, Lebenserinnerungen eines Botschafters, 537 ff., cited by XIV 247; not read.
- cal.1961-12-21.europe-and-the-alliance: the Bermuda communiqué (American Foreign Policy: Current Documents, 1961, 547-548) and Macmillan, At the End of the Day, 145-148, cited by XIII 387 n.1; not read.
- cal.1961-12-27.vietnam: Lansdale's memorandum also printed in United States-Vietnam Relations, 1945-1967, Book 11, 427; not read.
## FRUS 1961-63, the documents of Dec. 28-31, 1961 (frus-1961-12-10, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1961-12-10-sonnet.md)
- cal.1962-01-18.berlin-and-vienna-10: the day and channel of Robert Kennedy's word to Khrushchev that the President was discouraged are not given in VI, doc. 30 (n.1 does not identify it). Look in the Bolshakov accounts and Robert Kennedy's papers.
- cal.1961-12-29.south-asia: the Rountree-Galbraith conversations with Ayub that the telegram recalls are given no day in XIX, doc. 80; for a reader of XIX, docs. 40-77.
- cal.1961-12-30.laos-6: Vientiane's telegram 901 of Dec. 29 on the secretaries of state (XXIV, doc. 250 n.2) is not read; its composition of the center is told only in that line. Central Files, 751J.00/12-2961, no copy.
## FRUS 1964-68, reading list 1965-01-1 (frus-1965-01-1-sonnet, merged Dec. 24, 2026; notes/book-checks/frus-1965-01-1-sonnet.md)
### FRUS documents the footnotes point to, not on this list
- II, doc. 6 (record of the Jan. 5 meeting); IV, doc. 6 (Lodge's telegram 2399); I, docs. 448, 451, 477, 479; XIII, docs. 65-66; XV, docs. 73-77; XVIII, doc. 113 (Deptel 492, the Dimona instructions); XXI, doc. 236 (Johnson's message to Faisal, Deptel 304); XXIV, doc. 190 (Lee White's memorandum); XXXIII, doc. 328; IX, docs. 165, 167, 169-176 (Miller's early talks, NSAM 324, Kohler's comments, the Trezise-Mann recommendations, Meany, Miller on early release, the follow-up): acts of the Miller Committee without dates here.
### Records not printed
- The telegrams, memoranda and files behind "To check:" on the new entries, each with a witness row; Burnham's aid letter of Dec. 29, 1964 and the DIA memorandum of Dec. 31 on Barrel Roll are marked not found by FRUS.
- XVII, doc. 147: the Romanian consular talks to open Jan. 12, 1965.
## FRUS 1964-68, reading list 1965-01-2 (frus-1965-01-2-sonnet, merged Dec. 24, 2026; notes/book-checks/frus-1965-01-2-sonnet.md)
- cal.1964-12-30.west-germany: the text of Rusk's background briefing of Dec. 30, 1964, has not been read (XV, docs. 80-82 speak of it).
- cal.1964-09.portugal: Gilpatric's report on Lisbon, Angola and Mozambique has not been read; the entry rests on Tyler's summary (XXIV, doc. 430).
- cal.1965-01-14.foreign-aid-2: whether the DAC briefing of Jan. 15 met; FRUS's editors found no record (IX, doc. 29).
- cal.1965-01-06.soviet-union: Cline's notes of the CIA dinner, not found (XIV, doc. 83, n.3).
- cal.1965-01-11.west-germany-3: Bonn telegram 2530 with President Luebke's statement, not found (XV, doc. 83, n.6).
## FRUS documents of Feb. 15-17, 1967 (frus-1967-02-5, Dec. 24, 2026)
- Who Meg is and which Congressmen's letter Johnson means (FRUS 1964-68, V, doc. 83; `cal.1967-02-15.intelligence`).
- Who "Dick" is, who wrote to Johnson of the Frenchman (V, doc. 83; `cal.1967-02-15.robert-kennedy`).
- The Washington Star editorial on Robert Kennedy (V, doc. 83; `cal.1967-02-15.robert-kennedy-4`): the Star, by Feb. 15.
- The number and day of the special estimate State cites (XI, doc. 181 n.6; `cal.1967-02-14.testing-missile-talks`).
- Whether Lê Trang is the transcript's "Le Chang" (V, doc. 83; `cal.1967-02-15.vietnam-sunflower-4`).
- Who Ambassador Bell and Admiral Blackburn are (XXII, doc. 187; `cal.1967-02-15.middle-east-iran-arms`).
- The Nationalist irregulars on the Thai-Lao-Burmese border (XXX, doc. 239; `cal.1967-02-17.taiwan`) may want a thread of their own.
## FRUS documents of Mar. 1967 (frus-1967-03-2, Dec. 24, 2026)
- The day of Representative Resnick's meeting with Ojukwu (FRUS 1964-68, XXIV, doc. 376, para. 2; `cal.1967-03-10.nigeria`).
- Telegram of Mar. 4 and Enugu 434 of Mar. 7 (XXIV, doc. 376, nn.3-4): contents not given.
- Telegrams 7113 and 7117 from London, McCloy's talks with Thomson and Duckwitz, Mar. 3 and 4 (XIII, doc. 239, n.3; `cal.1967-03-03.europe-and-the-alliance`).
- McCloy's meetings with the President and the talk with Brandt, for which the editors found no record (XIII, doc. 239, nn.4-5).
- Dinsmore's telegrams 1231 and 1236 from Taiz (XXI, doc. 87, nn.2-3; `cal.1967-03-09.middle-east-south-arabia-3`, `cal.1967-03-11.middle-east-south-arabia`).
## FRUS documents of Feb. 24-28, 1967 (frus-1967-02-7, Dec. 24, 2026)
- The body of Komer's paper of Feb. 28 is not printed and its list of action recommendations was not found (FRUS 1964-68, V, doc. 91 n.3; `cal.1967-02-28.vietnam`): Washington National Records Center, RG 330, FRC 77-0075.
- Whether and when the MSQ-77 at Site 85 was approved (XXVIII, doc. 278; `cal.1967-02-24.laos-4`): the later documents of XXVIII.
- Rusk's answer to McGhee's proposals of Feb. 25 (XV, doc. 201; `cal.1967-02-25.west-germany`): XV, after doc. 201.
- The day of the Czech note on the gold (Prague telegram 1393, not reached; `cal.1967-02-24.czechoslovakia`).
## FRUS documents of Feb. 18-23, 1967 (frus-1967-02-6, Dec. 24, 2026)
- Bulletin, Mar. 20, 1967, 473-76: the resolution of the Eleventh Meeting of Consultation and the final act of the Third Special Inter-American Conference; their dates (`cal.1967-02-27.latin-america`).
- Current Digest of the Soviet Press, Mar. 1, 1967, 3-5, and Keesing's 1967-68, 21881: Kosygin's London press conference and Guildhall speech, with their day (`cal.1967-02.soviet-union`).
- FRUS XI, docs. 178 and 181, and XV, doc. 200 n.7 (Public Papers 1967, 210-12).
- NSAM 338 (Revised), FRUS XXXIV, doc. 96; O'Connell's memorandum to the President, doc. 93 (not on this list).
- Whether Saqqaf went to Kuwait on Feb. 21 (`cal.1967-02-18.middle-east-yemen-2`), and whether the Amsterdam meeting of Feb. 23-24 took place (`cal.1967-02-23.indonesia-2`).
## FRUS documents of Mar. 1-5, 1967 (frus-1967-03-1, Dec. 24, 2026)
- The day of Johnson's request to Rostow for a statement on no first use of chemical and biological weapons (X, docs. 154, 173; `cal.1967-03-10.testing`), and McNamara's response (X, doc. 178, not read; `cal.1967-03-17.testing`).
- SNIE 11-10-67 itself (X, doc. 169; `cal.1967-02-14.testing-missile-talks-5`), its para. 27 here from doc. 172.
- McGhee's analysis of relations with the Germans, which Rusk answers (XV, doc. 201, not read; `cal.1967-03-01.west-germany`).
- The country of the Mar. 5 INR summary (XXIV, doc. 332; `cal.1967-03-05.africa`).
- The unprinted telegrams and memoranda behind "To check:" in the entries of the run, each in the witness registry; none read.
## FRUS documents of Mar. 11-17, 1967 (frus-1967-03-3, Dec. 24, 2026)
- The Chung-Rusk and Kim-McNamara memoranda of Mar. 15 (XXIX, pt. 1, doc. 111, an editorial note; `cal.1967-03-15.korea`, `cal.1967-03-15.japan-and-korea-korean-troops-2`), not read.
- The unprinted telegrams and memoranda behind "To check:" in the entries of the run, each in the witness registry; none read.
## FRUS documents of Mar. 25-31, 1967 (frus-1967-03-5, Dec. 24, 2026)
- The barrier's code names (Prairie Fire, Muscle Shoals, Dye Marker) and the first site in northeastern Quang Tri, as the volume quotes the Joint Chiefs' history (V, doc. 121): a later account to weigh as a gloss on `cal.1967-03-13.vietnam-barrier`.
- Jidda telegrams 3391 (Feb. 20) and 3473 (Feb. 25), RG 59, POL 27 YEMEN (XXI, doc. 429 nn.3-4): their content is not given (`cal.1967-03-28.middle-east-yemen-2`).
- Ten lines not declassified in McConaughy's account of the talk with Wei (XXX, doc. 346 para. 6; `cal.1967-03-29.mongolia-2`).
- The unprinted records behind "To check:" in the entries of the run, each in the witness registry; none read.
## FRUS documents of Mar. 18-24, 1967 (frus-1967-03-4, Dec. 24, 2026)
- Helms's enclosed article by "Sherman", "written some time back" (X, doc. 175; not found by the editors; `cal.1967-03-18.testing-missile-talks`): no date even to the year. CIA, Studies in Intelligence.
- The DOD paper "for use on the Hill" and the AID/W memorandum Martin answers (XXVII, doc. 343): not identified (`cal.1967-03-23.thailand`).
- EKN 1398 (XVI, doc. 263): not found (`cal.1967-03-21.cyprus-3`).
- Polansky of the Berlin mission (XV, doc. 204; `cal.1967-03-17.west-germany`): first name not given; perhaps Sol Polansky.
- The unprinted telegrams and memoranda behind "To check:" in the entries of the run, each in the witness registry; none read.
## FRUS documents of Apr. 1-6, 1967 (frus-1967-04-1, Dec. 24, 2026)
- XXXIV, doc. 286: the day Title X was enacted is not given; whether the six points come from the July 13, 1968 circular ("Ibid."): Check on `cal.1968-07-13.foreign-aid`.
- V, doc. 130: the discussion of China, NATO, Cyprus and Iran is not printed; Goodpaster's memorandum is in the Johnson Library, NSF, Name File, Eisenhower.
- XXXIII, doc. 175: Bator's notes on the White House staff are in XXXIII, doc. 118, part III.
- XXXIII, doc. 174: a minor administrative matter is not printed.
- The run's other documents: the unprinted records behind "To check:" in the entries (Saigon 22404 and 25837, Prague, Warsaw, Baghdad, Rawalpindi, Jidda and Cairo telegrams, Talbot's letter of Mar. 31, not found, among them), each in the witness registry; none read.
## FRUS documents of Apr. 17-20, 1967 (frus-1967-04-4, Dec. 24, 2026)
- XXXIII, doc. 266: revisions of NSC 5412 were seriously considered at least twice before; the occasions are not given (`cal.1967-04-17.intelligence-5`). Its Tabs B and C are not printed.
- XXVIII, doc. 280, the Soviet memorandum on Laos that Dobrynin handed Kohler: not on this list, not read (`cal.1967-04-17.laos`).
- XXVI, doc. 348 nn.1-2: the cover of the Huk study and the CIA weekly review of Feb. 24, 1967, not read (`cal.1967-04-19.philippines`).
- XXV, doc. 439 nn.2, 4: Pakistan's aide-mémoire of Apr. 15 and Locke's letter of May 1, not read (`cal.1967-04-15.pakistan`).
- XVIII, doc. 409 nn.3, 5: Beirut telegrams 9452 and 10510, not read (`cal.1967-04-17.lebanon`).
- XXV, doc. 440 n.2: the Soviet draft declaration of assurances to non-nuclear states, April 1967, not read (`cal.1967-04-19.testing-npt`).
- The run's other documents: the unprinted records behind "To check:" in the entries, each in the witness registry; none read.
## FRUS documents of Apr. 13-15, 1967 (frus-1967-04-3, Dec. 24, 2026)
- *American Foreign Policy: Current Documents, 1967*, 911-14, 924-25: Canada's peace proposal of Apr. 11 and the truce statements, not read (`cal.1967-04-11.vietnam-diplomacy`, `cal.1967-04-28.vietnam-diplomacy`). The 1966 volume, 583-87: Goldberg's and Nabrit's statements on South West Africa, not read (`cal.1966-10-12.south-africa`, `cal.1966-10-27.south-africa`).
- V, doc. 133 n.8, Harriman's memorandum of Apr. 13 to Rusk and Johnson (Harriman Papers), and XXV, doc. 438 n.3, Rostow's memorandum of the talk with Jha (Johnson Library), not read (`cal.1967-04-13.vietnam-diplomacy-3`, `cal.1967-04-15.testing-npt`).
- XXXIII, docs. 127 and 175 (the Heineman task force's report; Bator's testimony), not on this list (`cal.1967-10.transition-and-staff`, `cal.1967-04-15.transition-and-staff-nsc`).
## FRUS documents of Apr. 21, 1967 (frus-1967-04-5, Dec. 24, 2026)
- The coup entry (`cal.1967-04-21.europe-and-the-alliance`) is filed under europe-and-the-alliance though the greece thread exists: for whoever refiles older entries.
- XVI, doc. 275 n.2: telegram 4794 from Athens, Apr. 22 (the King's account of the coup), not read (`cal.1967-04-21.greece`).
- The run's other documents: the unprinted records behind "To check:" in the entries, each in the witness registry; none read.
## FRUS documents of Apr. 7-12, 1967 (frus-1967-04-2, Dec. 24, 2026)
- XXXII, doc. 191 n.4: the 303 Committee's reversal of its objection to the student-election proposal, in doc. 200, not read (`cal.1967-04-07.latin-america-dominican-republic`).
- XVIII, doc. 401: Johnson's final decisions on aid to Israel, in docs. 406 and 416 n.6, not read (`cal.1967-04-07.israel-5`).
- XXX, doc. 251 n.2: the Freeman-Gaud memorandum on Taiwan, attached and not printed (`cal.1967-04-08.taiwan`).
- XIII, doc. 246: the record read gives no place for the Nuclear Planning Group's meeting of Apr. 6-7 (`cal.1967-04-06.europe-and-the-alliance-6`).
- The run's other documents: the unprinted records behind "To check:" in the entries, each in the witness registry; none read.
## FRUS documents of Apr. 22-26, 1967 (frus-1967-04-6, Dec. 24, 2026)
- VIII, doc. 120 n.12: no record of Johnson's private talk with Kiesinger on Apr. 26 (`cal.1967-04-24.europe-and-the-alliance`).
- XXVII, doc. 344 n.2: no record of the East Asia group's meeting with Ambassador Martin set for Apr. 27 (`cal.1967-04-26.thailand`).
- V, doc. 148 n.3: FVS 14,196 and 14,920, on the run-off, not found (`cal.1967-04-26.vietnam-elections`).
- VIII, doc. 120 n.7, XXVI, doc. 234 n.2 and XXVII, doc. 344 n.6: Fowler's letter to Colombo, Berger's letter of Mar. 31 and the Thai Working Group's report of Sept. 2, 1966, not found (`cal.1967-04-22.economy-3`, `cal.1967-03-31.indonesia`, `cal.1967-04-26.thailand-3`).
- XXXII, doc. 313: the date of Rusk's talk with Carrillo Flores on Cuba, "many months ago", not given (`cal.1967-04-22.cuba`).
- The run's other documents: the unprinted records behind "To check:" in the entries, each in the witness registry; none read.
## FRUS reading list 1967-05-2 (frus-1967-05-2, merged Dec. 24, 2026)
- FRUS 1964-68, V, doc. 177: the May 19 draft Presidential memorandum, which the drafts in V 161 lead to (cal.1967-05-06.vietnam-program-5).
- FRUS 1964-68, XXXII, doc. 196: the Dominican CASP paper taken up May 8 (cal.1967-05-05.latin-america-dominican-republic-2).
- FRUS 1964-68, XXIII, doc. 496: parts II-IV of the Rusk-Adoula talk, not in this list (cal.1967-05-05.congo-2).
- Embassy Athens telegrams 5000 (Apr. 27), 5047 (May 1) and 5066 (May 3), POL GREECE files (cal.1967-05-05.greece).
- Embassy Saigon telegrams 24733, 25083, 25233 and airgram A-638 (cal.1967-05-09.vietnam-elections).
- Johnson's May 23 lunch: President's Daily Diary (cal.1967-05-23.israel).
## FRUS documents of Apr. 27-30, 1967 (frus-1967-04-7, Dec. 24, 2026)
- XXIV, doc. 637 n.2: Department telegram 153195, Mar. 10, 1967, on the South West Africa dialogue; only its number and date are given (`cal.1967-04-20.south-africa`).
- XXIV, doc. 334: the body of NIE 75/76-67 is not printed (CIA, Job 79-R01012A).
- XXI, doc. 438: State telegrams 181932 and 182453 (doc. 436), Washington's comments on the Yemen mediation.
- XXXI, doc. 145 n.3: doc. 51, the Ecuadorean President's statements.
## FRUS documents of May 1-3, 1967 (frus-1967-05-1, Dec. 24, 2026)
- XIV, 212 n.6 dates Rusk's talk with Dobrynin Jan. 5, 1967; cal.1967-01-04.vietnam has a Rusk–Dobrynin talk of Jan. 4. See V, doc. 7 n.2.
- XXX, 256: McConaughy dates his talk with Chiang Ching-kuo Apr. 20, the note (n.3) Apr. 28; see Taipei telegram 3390 (cal.1967-05-02.taiwan).
- XXIX, pt. 1, 116: date the Samsong (Samsung) saccharin scandal.
- XXIX, pt. 1, 116: identify "George Paek" and "Madam Pak" (their rows in `sources/people.yaml` carry the letter's forms only); "KCP" may be Kim Jong-pil's initials (from memory, unchecked).
- V, 158 and XXVII, 205: the parts FRUS does not print are in Pike, The Bunker Papers, 1–7 ([[w.bunker-papers]]), and in Central Files, POL 27 VIET S.
## FRUS documents of May 9-11, 1967 (frus-1967-05-3, Dec. 24, 2026)
- VIII, 352, n.4: Roth's personal note to Sir Richard Powell has not been found (cal.1967-05-11.trade-4).
- VIII, 122, n.3: the communique of the EEC Finance Ministers at Munich has not been found (cal.1967-04-24.economy-2).
- XXX, 259, n.2: the records of Yen Chia-kan's talks with Rusk and Humphrey on May 10 are unprinted (Visit Files, Lot 67 D 587, V-31; Johnson Library, NSF, Country File, China, Visit of C.K. Yen) (cal.1967-05-10.taiwan, cal.1967-05-10.taiwan-6).
- Other unprinted records named by the volumes stand under "To check:" in the entries and in the witness registry.
## FRUS documents of May 12-15, 1967 (frus-1967-05-4, Dec. 24, 2026)
- XIX, 4, n.9: two Americans of the AID mission jailed at Taiz in April; cal.1967-04-26.middle-east-yemen-2 gives one Bureau of Public Roads official arrested. Settle from XXI and XVIII, doc. 417 (cal.1967-05-17.middle-east-yemen).
- XXII, 195: the day of Fulbright's hearing remark on Iran (before May 12; Senate Foreign Relations), and of Rusk's visit to Tehran at which he warned the Shah (cal.1967-05-12.iran, cal.1967-05-12.iran-4).
- XXXI, 331: the dead and wounded of the Duran strike, and its day (cal.1967-05-12.latin-america-ecuador-2).
- XIV, 214, n.1: the day the Walker was scraped (early May); Navy records (cal.1967-05.soviet-union-2).
- VIII, 354, n.5: the file of George Brown's May 13 message, given as "ibid." (cal.1967-05-13.trade-3).
- Other unprinted records named by the volumes stand under "To check:" in the entries and in the witness registry.
## FRUS documents of May 19-20, 1967 (frus-1967-05-6, Dec. 24, 2026)
- V, 175: Tab C, Bundy's revision of the Rostow draft of the Kosygin letter, not found (n.6) (cal.1967-05-19.vietnam-diplomacy).
- XIV, 215, n.5: Thompson's telegram 5125 of May 25 and Rusk's May 28 message to Gromyko are only named; the mergers of frus-1967-05-8 to 05-11, which read XIX for those days, compare the thin entries (cal.1967-05-25.soviet-union, cal.1967-05-28.soviet-union).
- V, 175, n.5: the lunch "the next day" after May 19, against telegram 5016 of May 19 (XIX, 15, n.2) (cal.1967-05-19.soviet-union-3).
- XIX, 25: Eshkol's remarks on the Sixth Fleet, day not given (Israeli press, May 1967) (cal.1967-05-20.middle-east-six-day-war-6).
- XIX, 26: the Al Ahram article of May 20, not read (cal.1967-05-20.middle-east-six-day-war-11).
## FRUS documents of May 16-18, 1967 (frus-1967-05-5, Dec. 24, 2026)
- XI, 197: U.S. Defense Nuclear Agency, *Operations Crosstie and Bowline* (DNA 6322F, 1985), and Seaborg's journal, vols. 14 and 15, for the Crosstie approvals (cal.1967-06-02.testing).
- XIX, 10, n.6: U Thant's report of May 18, 1967, quoting the aide-memoire to the UAR, *Public Papers of the Secretaries-General*, VII, 424-33 (cal.1967-05-17.middle-east-six-day-war-3).
- VIII, 124, nn.7-8: Margaret de Vries, *The International Monetary Fund, 1966-1971*, I, 132-33, and II, 15-29, the two outlines of Feb. 1967 (cal.1967-02-28.economy-gold).
- XXX, 262, n.3: "Hong Kong: Guidelines for Policy and Operations," Nov. 1962, Policy Guidelines, Lot 67 D 396 (cal.1962-11.hong-kong).
- XII, 131, n.3: 18 UST 1268, the U.S.-Italian science agreement of June 19, 1967 (cal.1967-06-19.italy).
## FRUS documents of May 21-23, 1967 (frus-1967-05-7, Dec. 24, 2026)
- XIX, 39: the President's Daily Brief of May 23, one page not declassified (cal.1967-05-23.middle-east-six-day-war-8).
- XXXIV, 228: the full names of Lattu, Harway and Rogers (the Biographic Register).
- XIX, 50: "Ambassador Dal," and telegram 199747, not found.
- The DRV's statement of May 21 on the demilitarized zone: its words, *Current Documents*, 1967, 936-938, or *Nhân Dân* (cal.1967-05-21.vietnam-hanoi).
- Nasser's speech at Bir Gafgafa: FBIS Daily Report, May 23, for his words on Eilat.
## FRUS documents of May 24-25, 1967 (frus-1967-05-8, Dec. 24, 2026)
- XXI, 448: the list of Yemen gas attacks rests on press and royalist reports and unnamed Red Cross and intelligence information; the Red Cross record of the May 1967 attacks would settle the casualties (cal.1967-05-11.middle-east-yemen ff.).
- XIX, 61: the Israeli intelligence estimate of May 25 is not printed: the Johnson Library copy and Israeli records (cal.1967-05-25.middle-east-six-day-war-8).
- XIX, 62: Wilson, *The Chariot of Israel* (1971), 329-361, for the Cabinet of May 25 and the talk with Eban, and the day the first-strike remark was made (cal.1967-05-24.middle-east-six-day-war-11).
- XIX, 63: Eban, *An Autobiography*, 348-350, and *Personal Witness*, 382-383, for the talk with Rusk at 5 p.m. May 25.
- XIX, 64: the memoranda of the working dinner and of Eban's private talk with Eugene Rostow are not printed (RG 59, POL ISR-US; NSF, Middle East Crisis, Vol. II).
- XXXIV, 289: the list of the further 25 countries asked to sign the Declaration (Tab C, not printed).
## FRUS documents of May 27-30, 1967 (frus-1967-05-10, Dec. 24, 2026)
- XIX, 100, n.3: the Department's circular 202592 to area posts, its date not given (XIX, 60, n.6) (cal.1967-05-30.middle-east-six-day-war-2).
- XII, 272: Wilson, *The Chariot of Israel*, 346-347, on his talks with Johnson, not held (cal.1967-06-02.middle-east).
- XIX, 90, n.3: Eshkol's May 28 broadcast, *Israel's Foreign Relations: Selected Documents, 1947-1974*, 773-774, not held; FRUS only says "apparently" (cal.1967-05-28.middle-east-six-day-war-4).
## FRUS of May 31, 1967 (frus-1967-05-11, merged Dec. 24, 2026)
- `cal.1967.greece`: the days of Talbot's meetings with Kollias, Pattakos, Makarezos, Spandidakis and Papadopoulos, and of his return: Greek Desk Files, Lot 69 D 553.
- `cal.1967-05-31.middle-east-six-day-war`: the day and hour of the *Intrepid*'s passage of Suez: the ship's log or the Sixth Fleet record.
- `cal.1967-05-31.middle-east-six-day-war-17`: XIX doc. 113 prints S/7919 for both the U.S. and the UAR resolutions; the UAR resolution's number is in the U.N. documents.
- `cal.1967-05-31.australia-new-zealand`: Rostow's memoranda to Johnson of May 31 (the equalization tax) and May 26 (Whitlam), LBJ Library (XXVII doc. 23 nn.4, 6).
## FRUS of June 6, 1967 (frus-1967-06-3, merged Dec. 24, 2026)
- cal.1967-06-06.middle-east-six-day-war-31: Thompson's later recollection; FRUS 1964-68, XIX, doc. 245.
- cal.1967-06-06.middle-east: USUN's summary of the June 5-6 negotiations, telegram 5740, June 15 (XIX, doc. 183 n.2).
- cal.1966-11-28.hungary: which legation was raised; the Department of State Bulletin or the Hungary chapter of XVII.
## FRUS of June 3-5, 1967 (frus-1967-06-2, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1967-06-2-sonnet.md)
- *Department of State Bulletin*, June 26, 1967, 949-950: Rusk's statement and answer of June 5 (cal.1967-06-05.middle-east-six-day-war-32; FRUS XIX doc. 164).
- Harriman, "Further Notes on Conversation with the Shah," June 5, Harriman Papers, Library of Congress (cal.1967-06-05.iran; FRUS XXII doc. 207 n.2).
- Gideon Rafael, *Destination Peace* (1981): the Security Council, June 1967 (FRUS XIX doc. 167 n.3).
- Hoopes's memorandum of the Control Group meeting of June 5, Washington National Records Center (cal.1967-06-05.middle-east-six-day-war-33; FRUS XIX doc. 165 n.1).
- XIX doc. 155 and Bundy's recollection of Nov. 7, 1968: the June 5 White House meeting (cal.1967-06-05.middle-east-six-day-war-27).
- FRUS XXXII doc. 433 is of June 5, 1968; notes/frus-reading/1967-06-2.tsv files it under 1967.
## FRUS of June 1-2, 1967 (frus-1967-06-1, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1967-06-1-sonnet.md)
- The President's Daily Briefs of June 1 and 2 (FRUS 1964-68, XIX, docs. 116 and 127) and Helms's memorandum to the President of June 2 (doc. 135): text not declassified; Johnson Library.
- Johnson's letter to Nasser answered on June 2 (cal.1967-06-02.egypt): not read; its day is not given. Look in FRUS 1964-68, XIX, before doc. 134.
- The Control Group minutes of June 3 (XIX, doc. 108 n.4) and Hoopes's paper of June 1 to the Group (doc. 137 n.2): National Archives, RG 59, Middle East Crisis Files.
- The CIA report of May 31 on an escorted passage (XIX, doc. 137 n.4): not found.
- Colombo's message to Fowler of May 23 (FRUS 1964-68, VIII, doc. 126 n.2): not found.
- The record of Pachachi's meeting with the President, June 1 (XIX, doc. 132 n.2): none found.
- cal.1967-06-01.jordan: the day Jordan asked the training detachment out (Hoopes, June 1; XIX, doc. 137 n.5, May 31).
- cal.1967-06-01.middle-east-six-day-war-13: 25 A-4Es in Walt Rostow's note against 24 in XIX, doc. 108.
## FRUS of June 7, 1967 (frus-1967-06-4, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1967-06-4-sonnet.md)
- cal.1967.korea: the day of Yu Chin-o's demands; whether the Embassy's finding on the irregularities is Airgram A-33 of July 20 (FRUS XXIX, pt. 1, doc. 118).
- cal.1967-05.latin-america-dominican-republic: the day of BRUC's boycott decision, after May 5 (FRUS XXXII, doc. 203).
- cal.1967-06-08.afghanistan: the day and terms of the loans' approval, by June 22, telegram 214155 to Kabul (FRUS XXV, doc. 544, n.3).
- cal.1967-06-06.lebanon, cal.1967-06-07.tunisia: the Lebanese, Arab-state and Tunisian accounts of the June 6-7 meetings and breaks (FRUS XIX, docs. 177 and 200; XXIV, doc. 172).
## FRUS of June 9, 1967 (frus-1967-06-6, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1967-06-6-sonnet.md)
- cal.1967-06-09.united-nations-2: the text of Resolution 235 in *American Foreign Policy: Current Documents, 1967*, 517-518.
- cal.1967-06-08.middle-east: the Liberty's position at 2:50 a.m. June 8 in Moore's memorandum of June 10 (NSA, Center for Cryptologic History).
- cal.1967-06-08.united-nations: USUN telegrams 5655, 5660, 5664 and 5672, the Canadian and U.S. drafts.
- cal.1967-06-09.latin-america-panama-4: whether Johnson spoke to Robert Anderson (President's Daily Diary, June 9).
- cal.1967-06-09.trade-2: the memoranda of Rey's talks with Bator, Leddy and Owen.
## FRUS of June 8, 1967 (frus-1967-06-5, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1967-06-5-sonnet.md)
- Records named in the notes, not printed, registered as witnesses, unread: telegrams from Amman, Tel Aviv, Jerusalem, Rabat, Cairo, Jidda and Paris; the Castle chronology of June 15; Solomon's paper of June 9 (entries of June 7-9, 1967).
- cal.1967-06-08.middle-east-six-day-war-38: the "Report of the JCS Fact Finding Team" on the Liberty (FRUS XIX, doc. 337, n.2).
## FRUS of June 10-11, 1967 (frus-1967-06-7, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1967-06-7-sonnet.md)
- cal.1967-06-10.middle-east-six-day-war-33: the separate telegram of comments on the Hawker-Hunters and Canberras (FRUS XIX, doc. 261), not printed or cited.
- cal.1967-06-11.middle-east-six-day-war: McPherson, *A Political Education*, 413-417, on his days in Israel (FRUS XIX, doc. 263, n.1), not read for these entries.
- cal.1967-06-10.middle-east-kuwait-6: telegram 210122 to Kuwait, "Not found" (FRUS XXXIV, doc. 238, n.2).
- cal.1967-06-12.middle-east-six-day-war-aftermath-3: Barbour's telegram 4078 of June 12, not printed (FRUS XIX, doc. 265, n.2); Israeli records of the West Bank departures.
## FRUS of June 12-13, 1967 (frus-1967-06-8, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1967-06-8-sonnet.md)
- Telegram 4229 from Amman, June 11 (XIX doc. 268 n.2), summarized here.
- Telegrams 20111 and 20112 from Paris, June 12, and telegram 210147 to Paris, June 10 (XIX doc. 271 nn.2–3).
- Telegram 3988 and telegram 4065 from Tel Aviv (XIX doc. 272).
- Telegram 0854 from the Defense Attaché, Tel Aviv, June 10, and the reference DIAAP–5 7657, not found (XIX doc. 276 n.2).
- U.N. documents S/7951 and Revs. 1 and 2; Department of State *Bulletin*, July 3, 1967, p. 12 (XIX doc. 277 n.3).
- 1967 *Public Papers*, Book I, p. 612, Johnson's June 13 news conference (XIX doc. 282 n.3).
- Telegram 5272 from Jidda, June 12, Faisal's reply (XXI doc. 294 n.2); telegram 5260, June 12 (XXI doc. 295 n.2).
- The unnumbered telegram from Tripoli, June 9, and telegram 114 of June 15 (XXIV doc. 85 nn.3–4).
- Telegrams 27182 and 27982 from Saigon (V doc. 195 n.4).
- *Europa-Archiv*, 1967, vol. 2, pp. 327–330 and 473–477, the Stoph–Kiesinger letters (XV doc. 216 n.2).
- The Sisco paper, the Control Group memoranda and the draft telegram to Eban (XIX doc. 269 nn.2–7).
- Checks left open: when the revised Israeli note (XIX doc. 383) was delivered; who identified the ship as Egyptian (XIX docs. 284, 285); the days of McCloy's meetings in Germany (VIII doc. 128).
## CQ Weekly Report, Nov. 4, 1960 (cq-1960-11-04, four Sonnet readers, merged Dec. 24, 2026)
### Sources to fetch or find
- CQ's Nov. 2 Fact Sheet on the Eastern States' outlook (cited p. 1816): for the elections-1960 entries.
- CQ Weekly Report p. 1685 (Members absent for illness, 1960) and p. 1549 (Eisenhower boxscore): for CQ's study of 1960 support (cal.1960-11-04.congress).
- The Executive order of Oct. 5 on the Alaska and Hawaii omnibus acts (p. 1837): number and text in the Federal Register (cal.1960-10-05.states-and-cities).
- The reports the Public Papers items of Oct. 6 and Oct. 14 name (Mitchell's of Oct. 1; the Rural Development Fifth Annual Report).
- The Wilmington *News* statewide poll (p. 1820, undated): the newspaper.
- The Springfield taxpayers' march on city hall (p. 1822, "recently"): the Springfield press (told without a day).
### Names and facts not settled
- Rep. Russell V. Mack's death (p. 1832, "late"): the day not in these pages; CQ issues of spring 1960.
- Rep. Bowles's withdrawal from the Connecticut 2nd District race (p. 1820, undated): the Connecticut convention or CQ issues of summer 1960.
- The apostolic delegate (p. 1834, unnamed): cal.1960-10-27.elections-1960-religion.
- Whether the Sept. 19 meeting Booras addressed is the Nationalities for Nixon-Lodge conference (cal.1960-09-19.elections-1960-9).
- Whether Kennedy's Nov. 1 statement on Indians is the release of his Oct. 28 letter to La Farge (cal.1960-11-01.american-indians).
## CQ Weekly Report, Sept. 23, 1960, pt. II (cq-1960-09-23-2, one Sonnet reader, merged Dec. 24, 2026)
### Seen at the merge, not told
- Units of pt. II that only patches not yet merged in this tree tell, so no cite or words went in: the House's passage of H.R. 10959, retired officers (p. 20); Lusk sworn (p. 22); Mueller's transport study (p. 15); Rayburn's putting off the bond-interest bill (p. 9); the cabaret tax cut (p. 10); the Nixon committee's report on price stability (p. 11). Russell V. Mack's death (p. iv): cal.1960.congress-5 has the cite and CQ's day, Mar. 28; combine it with cal.1960-03-28.congress when that lands.
- The cite of p. 18 (the House's passage of the equal-time suspension) on cal.1960-08-24.press-and-broadcasting: its claim map is stale; map it again, then cite.
- The cite of p. 18 on cal.1960-06-14.states-and-cities: a claim-map row names "w.cq-weekly-report Sept. 23, 1960, pt. II, 18: 3", which the note does not print; add the item to the note or mend the row.
### Names and facts not settled
- p. 27, footnote: CQ gives Edith Nourse Rogers as "R Pa."; she sat for Massachusetts (cal.1960-09-10.congress has it right).
## CQ Weekly Report, Nov. 11, 1960 (cq-1960-11-11, two Sonnet readers, merged Dec. 24, 2026)
- AFL-CIO COPE's voting study of the 86th Congress (p. 1856; the votes chosen, *Weekly Report* p. 1665) and the labor groups' spending reports filed with the Clerk (p. 1857): cal.1960-11-08.labor, cal.1960-11-11.labor; not read. CQ's studies at pp. 1625, 1665, 1761 of the *Weekly Report*.
- Deaths of Hennings, Richard Neuberger and Earl Long: CQ's issue gives no day; the calendar's entries have them (Sept. 13, Mar. 9, Sept. 5).
- Mansfield's 1960 votes (cal.1960.congress-7): the roll calls' days, in the Congressional Record.
- Mrs. Neuberger's Aug. 8 remark (cal.1960-08-08.elections-1960): the year, not given (New York Times index or Oregon papers).
- cal.1960-08-02.governors-mo tells Long's renomination twice in its line (parts 3 and 4): an earlier merge's repeat, for an audit.
## CQ Weekly Report, Nov. 18, 1960 (cq-1960-11-18, two Sonnet readers, merged Dec. 24, 2026)
### Sources to fetch or find
- CQ's "additions" to the House returns (p. 1923) and correction on Maine (p. 1951), pencilled on the copy (pp. 1887, 1899): the later issues.
- *New York Times*, Nov. 13, 1960, on Kennedy and Hodges (cal.1960-11-13.transition-and-staff-cabinet).
- The Justice Department's statement of Nov. 11 and Green's letter of Nov. 12 (cal.1960-11-11.elections-1960-count-2, cal.1960-11-12.elections-1960-count); the Commerce report of Nov. 15 and the Agriculture report of Nov. 14 (cal.1960-11-15.economy-gold, cal.1960-11-14.farm); the U.S. Reports' order list for Borrow v. FCC (cal.1960-11-14.court-4); Executive Order 10894 at 25 F.R. 10913 (cal.1960-11-15.jobs-and-wages-farm-workers).
- The *Time* item on Kennedy's turn to personalities late in the campaign (CQ, 1912): find the issue.
### Dates and facts not settled
- cal.1960-08.legislatures: the August preliminary report's 179,000,000 against CQ's June 16 preliminary total, about 1.5 million under 179,323,175 (CQ Weekly Report, p. 1437).
### Names and facts not settled
- The issue's masthead prints "Stephen Chatrnuck"; the row `stephen-chotrnuck` added to sources/people.yaml by this run is a misreading that no entry tags.
## CQ Weekly Report, Nov. 25, 1960 (cq-1960-11-25, one Sonnet reader, merged Dec. 24, 2026)
- Baker v. Carr and Pauling's appeal: CQ gives Nov. 22; the United States Reports would fix the day of the orders (cal.1960-11-22.court, cal.1960-11-22.court-2).
- Oklahoma supreme court, Nov. 28 hearing on Wheeler: the outcome (cal.1960-11-18.elections-1960-3).
- The events listed ahead on p. ii: whether each was held.
- The Jackson subcommittee's staff report and the U.S. News interview of Rayburn (issue of Nov. 28): unread (cal.1960-11-22.transition-and-staff-nsc, cal.1960-11-25.congress-5).
## CQ Weekly Report, Dec. 2, 1960 (cq-1960-12-02, one Sonnet reader, merged Dec. 24, 2026)
- p. 1939 prints Circuit Judge "Reeves"; 188 F. Supp. 916 names Rives (Check added on cal.1960-11-30.desegregation-schools).
- p. 1936 puts Henderson's primary in "Georgia's 3rd District", apparently North Carolina's; and puts Preston 501 votes ahead of Hagan, where p. 1934's figures give 421.
- p. 1938 prints "June 31, 1960".
- CQ lists the NATO Ministers' meeting for Dec. 15; cal.1960-12-16.europe-and-the-alliance (Check added).
- CQ dates Morton's announcement Dec. 1; cal.1960-12.elections-1960 has it in early December in Chicago (Check added).
## CQ Weekly Report, Dec. 9, 1960 (cq-1960-12-09, one Sonnet reader, merged Dec. 24, 2026)
- Stafford's returns: CQ's 31,448 to 21,910 falls far short of Vermont's vote; the Vermont canvass (cal.1960.elections-1960-29).
- The day of Addabbo's primary; the New York returns (cal.1960-06-07.elections-1960-2-2).
- The boxing hearing's "Wallman" (p. 1955): the first name; the subcommittee's hearings (cal.1960-12-07.crime-and-hijacking).
- *Wall Street Journal*, Aug. 24, 1960, on the Golden Ring Clubs' buses: unread (cal.1960-08-24.medicare).
- elections/1960.yaml gives Maine's Senate vote as 256,890 to 159,809; CQ's corrected figures are 255,521 to 159,736 (p. 1951; cal.1960-11-08.elections-1960-24).
## CQ Weekly Report, Dec. 16, 1960 (cq-1960-12-16, two Sonnet readers, merged Dec. 24, 2026)
- The Goals report: the day it went to Eisenhower and the day of release (cal.1960-11-16.program); Public Papers 1960-61 and [[w.goals-goals-for-americans]]. p. 1960's total government expenses of 1970, $33 billion: check the report.
- The final decree in United States v. Louisiana, Dec. 12, 1960: U.S. Reports, not read (cal.1960-12-12.court-2).
- Indiana 5th: the House committee's inquiry and the seating, January 1961; CQ gives the margin as 10, 5 and 13 votes (cal.1960-11-08.elections-1960-32). "George A. Chambers" (cal.1960-11-29.elections-1960-count) and George O. Chambers have two rows in sources/people.yaml.
- Whether the meetings listed ahead on p. ii were held.
- The meeting chart (p. 1958) and the desegregation chart by State (p. 1963) might make tables.
- p. 1976's corrections with no entry to carry them to: p. 822, Vote 30, Republican yeas 41, not 44 (the vote not identified); p. 965, a "retired" Marine Corps nominee of a minor party (the party and man not named).
- S. 743 (coal mine safety, small mines): CQ's correction has it not passed by the House; check the Congressional Record, Aug. 31, 1960 (cal.1960-08-31.labor, cal.1960-09-30.labor-4).
## CQ Weekly Report, Dec. 23, 1960 (cq-1960-12-23, one Sonnet reader, merged Dec. 24, 2026)
- Eisenhower's statement on signing the San Luis bill: Public Papers, June 3, 1960 (cal.1960-06-03.conservation).
- CQ prints ABC's president as "Leonard H. Goldstein" (p. 1987); perhaps Leonard H. Goldenson (from memory, not checked). Check the hearing record (cal.1960-12-15.press-and-broadcasting-2).
- The day of Seaton's dedication of the Freeport plant (cal.1960.conservation-4).
- CQ, Dec. 23, 1960, 1989, calls the disputed Indiana seat the 6th District; its earlier issues and the calendar have the 5th (cal.1960-11-16.elections-1960-count, cal.1960-12-23.congress).
- Whether the meetings listed ahead on p. ii were held.
## CQ Weekly Report, Jan. 6, 1961 (cq-1961-01-06, two Sonnet readers)
- The Congressional Record, Jan. 3-4, 1961 (GPO-CRECB-1961-pt1), unread for the organizing entries (cal.1961-01-03.congress-11, -12, -5 to -8, cal.1961-01-03.rules-2 to -5, cal.1961-01-04.rules-3); on cal.1961-01-03.rules-3, check Russell's remark and the order of Nixon's rulings.
- The Landis report itself (cal.1960-12-26.transition-and-staff).
- H. Rept. 2236 (86th Cong.) and the Special Committee's Dec. 15 hearings: unread (cal.1960-12-30.congress, cal.1960-12-15.press-and-broadcasting).
- The Dec. 23 Palm Beach conference on Heller: CQ prints part of the transcript and gives no place (cal.1960-12-23.economy).
## CQ Weekly Report, Jan. 13, 1961 (cq-1961-01-13, two Sonnet readers, merged Dec. 24, 2026)
- *Vision*, Oct. 7, 1960, quoted by CQ and not read (cal.1960-10-07.latin-america-6).
- *New York Times*, Oct. 24, 1960, Kennedy on the national origins system, quoted by CQ and not read (cal.1960-10-23.immigration).
- The Senate roll call of Jan. 11 on Mansfield's motion, Member by Member (CQ, 59): voteview's page is the link; no score table (cal.1961-01-11.rules).
- The Mississippi Valley opinion (the reader gives 364 U.S. 520 from memory, not checked) and the NLRB v. Radio Engineers opinion: not read (cal.1961-01-09.court, cal.1961-01-09.court-2).
- The Public Papers for the President's other statements of p. 58: not read; the entries cite CQ alone.
- Fort Gordon, Ga., is not in the gazetteer: cal.1961-01-07.defense has no place.
## CQ Weekly Report, Jan. 20, 1961 (cq-1961-01-20, merged Dec. 24, 2026)
- Senate Post Office and Civil Service Committee, "United States Government Policy and Supporting Positions" (the 1960 list, 141 pages): CQ's chief source for the patronage article (p. 80); not read.
- cal.1960-12-21.transition-and-staff-6 (Landis report): check the added words on the Oversight Office against the report itself or the 1960 Weekly Report, p. 2020.
- cal.1961-01-17.farm and cal.1961-01-17.italy: texts in the Public Papers not checked.
- Documents named but not read: H. Rept. 2238; *Pattern for Progress*; the task force reports; the Civil Rights Commission's higher education report.
## Gellman, Campaign of the Century, pp. 270-324 (b18-gellman-c-4, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/gellman-campaign-of-the-century.md)
- Books not yet read that the pages rest on: Kallina, *Courthouse over White House*; the Jaworski oral memoir; White, *In Search of History*, 454-525; Klein, *Making It Perfectly Clear*, 85-86, 372-75.
## CQ Weekly Report, Dec. 6, 1963, printed 2109-2147 (cq-1963-12-a, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/cq-weekly-report-from-1963-11.md)
- The CIA fact sheet (pp. 2136-2138) dates Carter's and members' statements only to the hearings of July 23-25 and Sept. 11: the printed hearings give the days (cal.1963-07-23.intelligence).
- H.R. 5244: CQ (p. 2143) dates the Senate committee report Sept. 25, before the House acted.
- S. 912: CQ gives Moss as D Calif.
- Gerald Johnson of the Military Liaison Committee has a register row apart from johnson-gerald-w: whether they are one man is not settled.
- The errata of p. 2124 correct pages of the September-November issues (pp. 1630, 1781, 1883, 1927, 1928 among them).
## CQ Weekly Report, Dec. 13, 1963, printed ii, 2147-2194 (cq-1963-12-b, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/cq-weekly-report-from-1963-11.md)
- Saturday Evening Post, Dec. 7, 1963, Eisenhower's article on presidential succession (p. 2165).
- Washington Post, Dec. 8, 1963, Lucius Wilmerding Jr.'s article; New York Times, Dec. 9, McCormack interview (pp. 2165-2167).
- S. Rept. 758 (S. 1534, lead and zinc); H. Rept. 1002 (S. 1153, airport aid); S. Rept. 523 and 568 (S. 927, S. 2100).
- CQ's errata (p. 2168): p. 2111 col. 1 reads "raw-cotton cost-disadvantage", col. 2 "the full cost of the cotton used as the payment in kind"; p. 2114 "its own recommendations for changes and any recommendations submitted by other federal agencies". They touch entries from the Nov. 29 and Dec. 6 issues.
## CQ Weekly Report, Dec. 20, 1963, printed ii, 2195-2239 (cq-1963-12-c, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/cq-weekly-report-from-1963-11.md)
- Thornberry's swearing as Federal judge, El Paso, Dec. 21, 1963 (p. 2216), entered as planned (cal.1963-12-21.congress): a later issue or the El Paso press for whether it took place.
## *HSCA Final Report*, pp. 130-147 and 263-285 (hscab-sonnet and hscac-sonnet, Sonnet readers, merged Dec. 24, 2026; notes/book-checks/hscab-sonnet.md, hscac-sonnet.md)
- Taylor Branch and George Crile III, "The Kennedy Vendetta," *Harper's* (p. 132, note 26): its issue date is not in the pages read; no copy read. Concerns the 1961-62 anti-Castro entry.
- *Miami Herald*, Dec. 30, 1962, on the Orange Bowl (note 22): no copy read. Concerns cal.1962-12-29.cuba.
- "The Persecution of Clay Shaw," *Look*, Aug. 29, 1969: no copy read.
- Mario Lazo, *Dagger in the Heart* (p. 131): the book's date of issue is not in the pages read; no copy read. Concerns cal.1961-04-21.cuba.
### Sources not reached
- The references' items marked "not held" or "closed archive" in the witness file (CRS studies, committee executive sessions and interviews, the *Los Angeles Times* and *Commercial Appeal* items, Billings and Greenya) were not reached; for `cal.1968-03-16.king`, `cal.1968-03-29.king-memphis-2`, `cal.1968-04-04.king`.
### Unread pages
- HSCA printed pp. 148-262 (the rest of section C4 on, hscab's span) and 286-374, with their notes (pp. 595 on for the latter). Later pages are with other runs.
## Church Committee interim report, pp. 225-254 and 281-349 (church-sonnet, a Sonnet reader, merged Dec. 24, 2026; notes/book-checks/church-sonnet.md)
### Unread pages
- The witness pass over the notes of pp. 225-254 and 281-349, beyond the rows the run's new words rest on (C30): not done; `./bib notes-coverage`. The reader's two other leads are already entered (`cal.1967.crime-and-hijacking-maheu`, `cal.1962-08-11.cuba`).
## Churchill and Vander Wall, *The COINTELPRO Papers*, front matter to p. 90 (cointela-sonnet, a Sonnet reader, merged Dec. 24, 2026; notes/book-checks/cointela-sonnet.md)
### Surveillance at home
Items the book gives no year for, with the entry concerned in brackets.
- The Philadelphia business agent called a "weak character", 47 facsimile, PH 100-49252 [cal.1968-03-22.intelligence]; find the memo's date in the FBI file.
- Lori Paton's inquiry and the FBI visit, 51 [cal.1967.intelligence]; Scoutmaster Walter Elliott, East Orange, 51; see Ungar, *FBI*.
- Will Reissner's supervisor, minister and landlord, and the petitions of 3,000 students and 250 professors for Starsky, 343 n.14; see Jayko and Perkus.
- The FBI-made coloring book attributed to the Panthers, xvi; the black elected officials targeted and the Lawyers Guild coordinator's subpoena, xii-xv.
- Mari Bras's deposit slips copied "for more than 20 years" and FUPI students arrested for marijuana, 81-82; see the FBI files on Mari Bras.
### A thread to propose
- `puerto-rico`: none exists, and some 40 entries of this patch bear on the independence movement; they are in `intelligence` and `students`.
- Hearings on Intelligence Activities, vol. 6; Jayko, *FBI on Trial*; Perkus: the printed bases of most SWP entries.
## *HSCA Final Report*, pp. 375-406 (hscad-sonnet, a Sonnet reader, merged Dec. 24, 2026; notes/book-checks/hscad-sonnet.md)
- Morris as an informant "for a brief period in the 1960's" (p. 383, in the gloss of the 1961 Morris entry): the years, from FBI headquarters file 157-166.
- What Samuel Bowers was said to have said at John's Restaurant on Apr. 5, 1968 (p. 378): FBI files on the White Knights (the report's refs. 23).
- What the Secret Service memorandum of Mar. 9, 1968 (CO-2-43,860) reports from Somersett (p. 402, n. 371).
- The staff report on Ray's trip to New Orleans, HSCA-MLK hearings, appendix vol. XIII (p. 387 n.), not read.
- The HSCA-MLK hearings appendixes IX and XI (interviews of Ray), not read.
### Unread pages
- Printed pp. 407-512 and their references (from p. 669, Section D, on).
## *HSCA Final Report*, pp. 148-196 (hscae-sonnet, a Sonnet reader, merged Dec. 24, 2026; notes/book-checks/hscae-sonnet.md)
- The alleged strong-arm attempt by Ruby and Dolan on the "Bottoms Up" revue at the Adolphus Hotel, and the FBI's tie of Dolan to Pecora (p. 156): the appendix staff report may date them.
- Ruby's ties to R. D. Matthews and Jack Todd (p. 173), and to Paul Dorfman and Yaras as Hoffa's associates (p. 178): the same.
- The gain to organized crime from changes in Government policy after the assassination (p. 161), the committee's judgment naming no act: the Salerno report, ¶154-76.
- Oswald's friendship with George de Mohrenschildt (p. 180): the committee's appendix on him.
### Sources not reached
- The book that first published the account of Marcello's threat, 1969 (p. 171).
- The *Washington Post*, 1976, on Aleman (p. 174).
## *HSCA Final Report*, pp. 286-330 (hscag-sonnet, a Sonnet reader, merged Dec. 24, 2026; notes/book-checks/hscag-sonnet.md)
### Events no read source dates
- cal.1969-03-10.king: Ray's appeal of the 1959 robbery conviction failed (p. 323, ref. 261, Missouri court records, cause 1427-H); the appeal's dates are not given.
- cal.1968.king-10: Jerry Ray's allegation that the FBI destroyed the Southern Motel records (p. 297 n.14) is dated only by his testimony.
### Sources to reach
- Ray's habeas record, Ray v. Rose (MLK documents 010005, 010039, 010042), and the Ray v. Foreman depositions (030197, 010050, 080055), for Foreman's investigation and the contracts.
- Huie, *He Slew the Dreamer*, 3d ed. (1970), for the pages the committee cites (45, 83-84, 91).
## *HSCA Final Report*, pp. 331-374 (hscah-sonnet, a Sonnet reader, merged Dec. 24, 2026; notes/book-checks/hscah-sonnet.md)
### Events no read source dates
- Jerry Ray gives McMillan bank records he had falsified (p. 357, ref. 196); no date.
- Jerry Ray's letter on "J. B. Stoner for United States Senator" stationery (p. 359, ref. 210): Stoner's race and the letter's year.
- Sutherland inquires into membership of the National States Rights Party (p. 365 n. 61); St. Louis civil rights groups protest the Order of the Veiled Prophet (p. 366 n. 62); no dates.
- Edward Fields on Jerry Ray as a strong Wallace supporter (p. 369, ref. 279); the statement's date.
### Sources to reach
- The references for notes 37-290 of Section II.B, missing from this copy.
- The Supplemental Studies on motive and the New Orleans trip, XIII HSCA-MLK hearings, 241, 265.
## *HSCA Final Report*, pp. 407-450 (hscai-sonnet, a Sonnet reader, merged Dec. 24, 2026; notes/book-checks/hscai-sonnet.md)
### Events no read source dates
- cal.1968-04-18.king-2 and the COINTELPRO entries: p. 440-41 quotes the Senate committee (Book III, pp. 9, 48) that techniques likely to harm a target were weighed at headquarters and that the FBI knew false labeling of a target as an informant risked his murder; neither is dated. Where to look: Book III.
- cal.1963-12.king: p. 408 n.2 says advisers to the President and congressional leaders knew in a general way of COINTELPRO against the Communist Party and white hate groups; no date.
### Sources to reach
- John L. Ray to George McMillan, May 28 (or June 13), 1972 (MLK Document 290033), for cal.1972-06-13.king's date.
- MLK exhibits F-421 to F-522 (HSCA-MLK hearings VI-VII), for the Globe-Democrat editorial and the FBI memoranda behind it.
## *HSCA Final Report*, pp. 451-512 (hscaj-sonnet, a Sonnet reader, merged Dec. 24, 2026; notes/book-checks/hscaj-sonnet.md)
- Nosenko's six-figure settlement and stipend of about $35,000 a year: the year is on no page read (p. 510); waits for a Sonnet reader of the Agency's record.
- The King file's being left open: no year on the pages read (pp. 481-482); waits for a Sonnet reader of the Justice record.
- King v. United States, 292 F. Supp. 767 (D. Colo. 1968), and 250 F. Supp. 410: not read.
- 114 Cong. Rec., June 6, 1968, remarks of Pollak on title III (p. 453 n.145): not read.
## *The Politics of Rage*, pp. 7-132 (cartera-sonnet, a Sonnet reader, merged Dec. 24, 2026; notes/book-checks/cartera-sonnet.md)
- Undated, so not units under C1: the Joseph Epps case, a Morehouse pre-med applicant turned away by way of his mother's psychiatric record (131, n.74, Clark, The Schoolhouse Door, 124-25); LeMaistre's private talks with businessmen before he spoke out (129); Anita Smith's later confrontation of Lurleen Wallace over the threatened divorce (483 n.144).
- Books cited with no card in the series: Sikora, The Judge; Taylor, and Harper, Me 'n' George; Greenhaw, Watch Out for George Wallace; Sherrill, Gothic Politics in the Deep South; Garrow ed., Birmingham, Alabama, 1956-1963; Powledge, Free at Last; Grafton, Big Mules and Branchheads.
- Archive items to seek: Burke Marshall Papers, Box 17 (memoranda of Nov. 30, 1962, Mar. 19 and May 21, 1963); Salinger's memorandum of May 18, 1963; the tape of Apr. 25, 1963; Muse's memorandum of July 13, 1961 and report of Feb. 6, 1964.
## *HSCA Final Report*, pp. 1-64 (hsca2a-sonnet, a Sonnet reader, merged Dec. 24, 2026; notes/book-checks/hsca2a-sonnet.md)
- p. 18 n. 4 carries a reference "(5)" that the Introduction's list (p. 595, four items) lacks; no edge made. No mark for intro reference (6) was found on pp. 24-36; no edge made.
- p. 25 has Gromyko in Cuba in February 1961 (a Check on [[cal.1960-02-04.cuba]]); p. 32 puts the June 11 words in the June 19 message and the Birmingham bombing on Sept. 17; p. 38 has the motorcade leave Love Field at 11:50 p.m.; p. 53 and p. 59 differ on the time of the arrest.
- The date and place of King's statement (p. 32, n. 7, [[x.1977.growth-of-american-republic-vol-2]], 762) and the writer to whom Kennedy quoted Hamlet (p. 27) are not given.
### Sources not reached
- The witness file's items are "not held" or "closed archive": the Warren and HSCA hearings and appendices, the JFK Documents, Lane, Meagher, Shaw and Harris, Scott and others.
## *HSCA Final Report*, pp. 65-129 (hsca2b-sonnet, a Sonnet reader, merged Dec. 24, 2026; notes/book-checks/hsca2b-sonnet.md)
- The day of the reliable source's report of Oswald's vow at the Cuban consulate (pp. 122-123).
- McNamara's statement to the Warren Commission that there was no evidence of Soviet complicity (p. 99): the Warren Report, p. 255, gives the date.
- Slawson's memorandum of 1964 on Nosenko (note 31): its day.
## *HSCA Final Report*, pp. 197-262 (hscaf-sonnet, a Sonnet reader, merged Dec. 24, 2026; notes/book-checks/hscaf-sonnet.md)
- cal.1963-11.assassination-13: a Miami journalist's later report that Kennedy was flown from the airport to Miami Beach to avoid a motorcade; the report gives no date and the committee found no document (p. 230 n.1). Look: Dan Christensen's article (note 44 of section D1).
- cal.1963.assassination-36 (CIA thread): two CIA officers' thought of faked files for ZR/RIFLE, no date given (p. 204). Look: S. Rept. 94-465, the alleged assassination plots report.
- cal.1962.assassination-3: de Mohrenschildt's part in a meeting of a Haitian bank officer with a CIA or Defense official, undated (p. 218 n.26). Look: HSCA appendix vol. XII.
- cal.1963.assassination-23: the 1963 Protective Research files later summarized and computerized and the originals destroyed, no date (p. 230).
## *The Politics of Rage*, pp. 133-194 (carterb-sonnet, a Sonnet reader, merged Dec. 24, 2026; notes/book-checks/carterb-sonnet.md)
- Books cited with no card in the series: Sikora, The Judge; Dorman, The George Wallace Myth. Witness edges use study rows for both.
- Archive items the notes point to: the Hamilton Papers "Notes" of Jan. 28, 1964; the unsigned police surveillance report in the Birmingham Public Library; the Kennedy and Marshall interviews by Lewis, John F. Kennedy Library; Wallace Papers, drawer 399 (Ford letter).
## *The Politics of Rage*, pp. 195-263 (carterc-sonnet, a Sonnet reader, merged Dec. 24, 2026; notes/book-checks/carterc-sonnet.md)
- For the gloss at 236, find the issue and year of the Wicker article cited in note 8.32.
- Books cited with no card in the series: Greenhaw, Watch Out for George Wallace; Chestnut and Cass, Black in Selma; Mikell, Selma; Carlson, George C. Wallace and the Politics of Powerlessness; Harwood and Johnson, Lyndon.
- Archive items to seek: the Wallace Papers files on Marion (drawer 412) and on the march film (drawer 413); Humphrey's memorandum of Mar. 12, 1965; Strickland's memorandum of Mar. 8, 1965; Quayle Study 219.
## *The Politics of Rage*, pp. 264-323 (carter2a-sonnet, a Sonnet reader, merged Dec. 24, 2026; notes/book-checks/carter2a-sonnet.md)
- A source that dates Wallace's September 1965 "No goddamn bill" meeting (p. 265) and Johnson's account of the Fergusons at a governors' briefing (pp. 272-73).
- Gazetteer rows wanted: Florence (Ala.), Clayton, Jasper, Wadley, Forest (Miss.), Gulf Shores, Bell Gardens.
- Records to reach first: the Alabama Department of Archives and History speech texts of Sept. 30, 1965, July 26 and Aug. 9, 1966; the Durr letters.
## *The Politics of Rage*, pp. 324-370 (carter2b-sonnet, a Sonnet reader, merged Dec. 24, 2026; notes/book-checks/carter2b-check-sonnet.md)
- cal.1967-01.vietnam-5: "50,000 ground troops in 1964" (p. 325) is doubtful from memory; check the troop figures.
- p. 328 calls Carmichael "of the Black Panthers"; check against the meeting's own record.
- p. 344 dates Hofstadter's "Paranoid Style" 1957; 1964 from memory, unchecked.
- Reagan's "welfare queens" talk (p. 349), dated by no source read; look in coverage of the 1976 campaign.
- An unnamed Defense official on LeMay's "screws loose" (p. 357), dated by no source read; look at the sources of notes 116-117.
- The remarks on H. L. Hunt's wealth and private life (p. 336) and Kubrick's LeMay model (p. 357), dated by no source read.
## Churchill and Vander Wall, *The COINTELPRO Papers*, pp. 91-164 (cointelb-sonnet, a Sonnet reader, merged Dec. 24, 2026; notes/book-checks/cointelb-sonnet.md)
Each awaits a source that gives its time; the book gives none.
- Brown's five-year sentence and Sellers's indictment (112, 126): a history of SNCC or the court records.
- The Harlem Mau Mau on the target list (117): the source the book quotes there.
- "If Obadele can be kept off the streets" (117): the memorandum quoted.
- The coloring book the Sacramento infiltrator had printed (159): Book III, 210.
- James A. Harrison's recruitment as informant (chapter notes): the suit's records.
- The spurious letter to Cleaver, the US eviction, the Cleveland, Miss., chapter and the Florida program (149): told in one entry as of the year to May 1970; the Oct. 21, 1969 Moore memorandum should fix their days.
- George Jackson's ten years served by 1970 (363 n.139): his sentencing, about 1960.
## *The Politics of Rage*, pp. 371-468 (carter2c-sonnet, a Sonnet reader, merged Dec. 24, 2026; notes/book-checks/carter2c-sonnet.md)
- The bomb at the home of Judge Johnson's mother (p. 463): a date, and an entry of its own; so far only in a gloss.
- Wallace's testimony for a school-prayer amendment (p. 461; cal.1964-04-22.amendments): find the transcript.
- Haldeman's diary of Apr. 28, 1969 (p. 372 n.3): the day record to read for Nixon's remarks.
- Bremer's trial (p. 444, June 1972; cal.1972-06.assassination-2): chapter 13 n.19 cites the *New York Times* of Aug. 6, 1972; compare the trial's date.
- The held January and February 1972 units (inbox/held/2026-12-23-carter2c-sonnet-janfeb.yaml): the calendar has no section before March 1972.
## Akten zur Auswärtigen Politik 1962, the r10 set, nos. 246-270 (aapd-1962-r10, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/aapd-1962-r10-sonnet.md)
- cal.1962-06-14.europe-and-the-alliance-2 (Kennedy's explanations to Finletter, AAPD, no. 248, 1115 n.2): may be the instruction of June 13 (cal.1962-06-13.europe-and-the-alliance, from Poole); see FRUS 1961-63, XIII, 407-411.
- The records the notes of nos. 246-270 name and the volume does not print (VS-Bd. files, FRUS, DDF 1962, I, 605-646, the press) are witness rows, unread.
### Dates and names to settle
- x.1962-06-18.carstens-smirnov-record (VS-Bd. 318 A) may be the record x.1962-06-18.carstens-smirnow-record (B 2, Bd. 85): one talk, two signatures.
- cal.1962-05-23.berlin-and-vienna: the boy shot is 15 by AAPD, no. 267, 1182 n.4, and 13 by the French note (DDF 1962, I, no. 189, 651).
## Akten zur Auswärtigen Politik 1962, the r20 set, nos. 4-18 (aapd-1962-r20, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/aapd-1962-r20-sonnet.md)
- The FRUS 1961-63, XIV pages the notes cite on the Thompson-Gromyko talks, and XIX, 38-39, on Indian aid: check that the calendar holds them.
- *Bulletin der EWG* 1962 and *Department of State Bulletin*, 46 (1962), 561-65, on the Dillon round (cal.1962-01-12.trade).
- *Ost-Probleme* 1961-62 and *Albania and the Sino-Soviet Rift*, 280-83 and 303-18, printing the Albanian and Soviet notes and the *Zëri i Popullit* article (cal.1962-01-09.albania, cal.1961-12-09.albania).
- *Aussenpolitik der DDR*, IX, 314, on East Germany's recall of its ambassador from Tirana (cal.1961-12-18.east-germany).
## Documents diplomatiques français 1962, tome I, the r10 set, nos. 1-36 of order 1 (ddf-1962-1-r10, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/ddf-1962-1-r10-sonnet.md)
- Moscow dispatch 1239/EU, on Soviet support of African nationalisms (DDF, I, no. 20, 47 n.3): not printed, no day; a witness row only.
- DDF, I, no. 30, 72 n.3 points to Moscow telegram 1576 of Apr. 2 (printed as no. 114): for the reader of that document.
- *Journal officiel*, no. 64-101, July 1964: which of the French-Malian accords are of Feb. 2 and which of Mar. 9 (cal.1962-02-02.mali, cal.1962-03-09.mali; DDF, I, no. 34, 82 n.4).
### Dates and names to settle
- cal.1962-01-22.european-community: whether the ambassador Guyon (DDF, I, no. 22) is Édouard-Félix Guyon.
- cal.1962-01-26.berlin-and-vienna-8, cal.1962-01-26.berlin-and-vienna-9: the days of the Barth and Shuckburgh talks (DDF, I, no. 36, 87 nn.3-4 give only the telegrams' day, Jan. 26).
## Akten zur Auswärtigen Politik 1962, the r21 set, nos. 19-39 (aapd-1962-r21, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/aapd-1962-r21-sonnet.md)
- Goldmann's Bonn visit of May 17-18, 1962 (cal.1962-05-17.jewish-diaspora): its content is at AAPD 1962, no. 224.
- DDF 1961, II, 768-770, and DDF 1962, I, 36-39 and 60-63, for the Dec. 15 conference and the study commission's sittings of Jan. 18 and 25-26.
- *Ben Gurion und Adenauer*, 330-344, for the New York meeting of Mar. 14, 1960 (cal.1960-03-14.israel-3).
- Kabinettsprotokolle 1962, 99-101 (Jan. 17, Pakistan) and 187 (Mar. 16, the foundation).
- The annexed country list and reasons to Allardt's arms paper (AAPD, no. 30) are not printed (VS-Bd. 5040).
### Dates and names to settle
- cal.1962-01-10.west-germany: the towns and days of Lübke's visit to Liberia, Guinea and Senegal (no place set).
## Akten zur Auswärtigen Politik 1962, the r22 set, nos. 40, 42, 43, 48, 52, 53, 58, 60 (aapd-1962-r22, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/aapd-1962-r22-sonnet.md)
- PA/AA, VS-Bd. 5079, 5108, 5167, 3522 and 5068, and B 12, B 20-200, B 66 and B 94: the records behind the notes, registered as witnesses, none held.
- B 20-200, Bd. 608: the Turkish memorandum of Feb. 1, 1962, on association (cal.1962-02-01.turkey).
- DDF 1962, I, 123-27: the French record of the EEC Council of Feb. 6, 1962, on the African association (cited at AAPD 284 n.3; cal.1962-02-05.european-community-6).
## Documents diplomatiques français 1962, I, the r11 set, nos. 37, 41, 43, 44, 46-48, 51, 52, 58 (ddf-1962-1-r11, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/ddf-1962-1-r11-sonnet.md)
- Alphand's separate telegram on Rusk's views of Cuba (DDF 1962, I, 179 n.3, not printed; cal.1962-02-17.cuba).
### Dates and names to settle
- The Abidjan, Brazzaville and Yaoundé conferences before Tananarive are named without dates (DDF 1962, I, 94 n.1).
## Akten zur Auswärtigen Politik 1962, the r23 set, nos. 61, 67, 68, 71, 74, 75 (aapd-1962-r23, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/aapd-1962-r23-sonnet.md)
### Dates and names to settle
- cal.1961-11-28.testing (patch frus-1961-11-7, not yet merged): AAPD 1962, no. 61, 295 n.32, has the talks running from Nov. 28 to Dec. 21 without progress; add the cite there once merged.
- cal.1961-12-05.congo: AAPD 1962, no. 61, 294 n.29, dates the U.N. military action against Katanga from Dec. 14 (Check written).
- Keith Kyle's polity: the volume's index calls him an American journalist; the text calls him a former correspondent of the *Economist* (sources/people.yaml, left without polity).
## Akten zur Auswärtigen Politik 1962, the r24 set, documents 76–104 (aapd-1962-r24, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/aapd-1962-r24-sonnet.md)
- p. 507, the last note of document 100: de Gaulle to Gavin, Feb. 20, 1962, on a NATO nuclear force (DDF 1962, I, 199), for the reader of document 100.
- AAPD 1962, no. 98, 496 n.39: Grewe's telegram 3413, VS-Bd. 4036, has the American draft paper on non-proliferation in full.
## Akten zur Auswärtigen Politik 1962, the r25 set, documents 106–133 (aapd-1962-r25, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/aapd-1962-r25-sonnet.md)
- Records the notes name, not opened: *Kabinettsprotokolle 1962* for Apr. 25 and Sept. 21 (back pay in Togo and Cameroon; cal.1962-04-25.togo, cal.1962-09-21.togo); FRUS 1961-63, Microfiche Supplement, doc. 296 (the Lausanne talk); DDF 1962, I, 245-47 (Jansen and Soutou), 330-35 (Luxembourg), 381-98 (Turin); Kroll, *Lebenserinnerungen*, 524-25, 556-57; Couve de Murville, *Politique étrangère*, 371-73; Spaak, *Memoiren*, 538-39.
- cal.1961-07-11.austria: the *Süddeutsche Zeitung*'s article of Sept. 13, 1961, on the Kulturwerk, for the day of Ertl's press conference.
- Ministerialrat Stelle (Transport Ministry) has no register row: the index of persons has another Stelle and gives no first name.
## Akten zur Auswärtigen Politik 1962, the r26 set, nos. 134-162 in part (aapd-1962-r26, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/aapd-1962-r26-sonnet.md)
- `cal.1961-02-27.china-leadership-12` calls Morocco's acting foreign minister "Ahmed Boucetta"; AAPD 1962's index of persons has Omar Boucetta as acting foreign minister Mar.-May 1961. Check added to the entry at the merge; check the record it rests on.
- The participant list of the Vienna talk (AAPD 1962, no. 138, 651) has Louis Marquet; the index of persons has Alois Marquet.
- Lübke's state visit to Austria ends Mar. 29 (no. 136, n.2) or Mar. 31 (no. 138, n.2).
- Adenauer's statement on British entry is Apr. 9 in the text of no. 162 and Apr. 10 in its n.13 (Bundestag).
- Erhard's letter to Wahlen is printed as Dec. 21, 1962 at no. 136, n.9; read as 1961.
- To read: FRUS 1961-63, XIII, 370 (Taylor to Kennedy, Apr. 3, 1962); DDF 1962, I, 376 (de Leusse, Mar. 31).
## Documents diplomatiques français 1962, tome I, nos. 102-127 in part (ddf-1962-1-r13, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/ddf-1962-1-r13-sonnet.md)
- The day of Mohammed V's funeral (356, 359); cal.1961-02.morocco and -2 carry Checks. Where: *L'Année politique 1961*.
- The day of La Pradelle's talk with Salah Nasr (345; cal.1962-03-26.egypt). Where: the records of the Levant service.
- Ethiopia's note of Dec. 14, 1961, and Addis dispatch 559/DAM dated Dec. 4 (329 n.5): the order of the two (cal.1961-12-14.ethiopia, cal.1961-12-04.ethiopia). Where: the French diplomatic archives.
- Records the notes name, not held: the witness rows of this run.
## AAPD 1962, docs. 169-204 as assigned (aapd-1962-r27, merged Dec. 24, 2026; notes/book-checks/aapd-1962-r27-sonnet.md)
### Records to fetch
- *Die Bundesrepublik Deutschland und Frankreich. Dokumente 1949 bis 1963*, Bd. 1, ed. Horst Möller and Klaus Hildebrand (1997), 879-881: prints Jansen's circular of Apr. 17, 1962 (AAPD, no. 174); not held. The patch dates "Made public" 1997 on the entries from the circular.
- Krone, *Tagebücher*, II, 57 and 62-63; Osterheld, *Kanzlerjahre*, 110-11; Lahr, *Zeuge*, 360-61: the Cadenabbia talks around AAPD, nos. 176 and 188.
### Points to verify
- AAPD, no. 185, 838 n.5 dates the British application for the Coal and Steel Community Feb. 28, 1962, against cal.1962-03-02.britain.
## Documents diplomatiques français 1962, tome I, nos. 138-162 in part (ddf-1962-1-r14, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/ddf-1962-1-r14-sonnet.md)
- Wu Yu Chong's Peking speech of November 1961 on Stalin (521 n.1; perhaps Wu Yuzhang 吴玉章): the name and the day.
- The day of the *Izvestia* issue printing the Apr. 16 Xinhua communiqué and the article on peaceful coexistence (529).
- Records the notes name, not held: the witness rows of this run.
## Akten zur Auswärtigen Politik 1962, the r28 set, documents 206-225 as assigned (aapd-1962-r28, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/aapd-1962-r28-sonnet.md)
- The archive files and newspapers the notes cite are in the witness registry, none read. FRUS 1961-63, XV, 142-50, to be compared with the entries of May 12-15, 1962.
### Dates and names to settle
- `cal.1962-05-30.european-community-2` tells Adenauer "très fatigué" from AAPD no. 271; no. 222 has him "allmählich auch etwas müde". The reader of no. 271 to compare.
- `cal.1962-05-26.european-community` (no. 222 n.5) has Cattani's wording handed to de Gaulle on May 26; n.4 has them meet on May 25 (`cal.1962-05-25.european-community`). DDF 1962, I, 551 f. should settle the day.
- The 561 Walther pistols delivered to Portugal against end-use assurances (no. 219 n.17, pointing to no. 4 n.27, which has the date).
## AAPD 1962, May 31 to June 16 (aapd-1962-r29, merged Dec. 24, 2026)
- FRUS 1961-63, Western Europe; Berlin, microfiche supplement, doc. 347 (the amended draft principles of May 29, 1962; cal.1962-05-29.berlin-and-vienna).
- FRUS 1961-63, XV, pp. 161-172 (Rusk and Dobrynin, May 30); XIII, pp. 708-718, and DDF 1962, I, pp. 542-544 and 581-584 (Rusk and Alphand).
- *Bulletin of the EEC* 8/1962, pp. 15-17 (the ministerial meetings on Denmark and Norway; cal.1962-06-19.european-community-3, cal.1962-07-04.european-community-3).
- *Kabinettsprotokolle* 1962, pp. 277-278 (the Cabinet of May 30 on East Germany's credit wishes; cal.1962-05-30.east-germany-3).
## DDF 1962, I, nos. 166-195 in part (ddf-1962-1-r15, merged Dec. 24, 2026)
- DDF 1962, I, no. 170, 551 (drafted June 1) calls Cattani's Paris visit recent and gives no day; DDF 1962, II, no. 4, 10 n.5 gives none either (`cal.1962-05-25.european-community`, May 25 by AAPD). The June 1 entry is combined into it.
- The people register has two keys each for Cattani (`attilio-cattani`, `cattani-attilio`) and Raab (`raab-julius`, `julius-raab`).
- DDF 1962, I, no. 200, 688 bears on the date of Dahomey's accords with Moscow (`cal.1962-06-23.senegal`, `cal.1962-06-28.dahomey`).
## AAPD 1962, nos. 254-294 (aapd-1962-r30, merged Dec. 24, 2026; notes/book-checks/aapd-1962-r30-sonnet.md)
- Osterheld, *Kanzlerjahre*, pp. 138-139, on the cabinet committee on British entry that was not formed (no. 291, 1299 n.14; cal.1962-07-17.european-community-11).
- *Ben Gurion und Adenauer*, pp. 330-344 (no. 268, 1185 n.9; cal.1960-03-14.israel-3).
- Stiftung Bundeskanzler-Adenauer-Haus, III/61: Adenauer's talk with Modibo Keita, June 7, 1962 (no. 268, 1186 n.11; cal.1962-06-07.mali).
## Documents diplomatiques français 1960, tome I, nos. 38-96, those of order 2 (ddf-1960-1o2b, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/ddf-1960-1o2b-sonnet.md)
- Poland's approaches to the West named without dates: Jarosewicz's American journey, Roman Fidelski's mission to Italy, the British Energy Minister Wood's stay in Poland (w.ddf-1960, I, 157 n.4). With [[cal.1960-02-10.poland]]; look in the Warsaw telegrams or the Polish press.
- Nowa Huta: the day and course of the dispute (w.ddf-1960, I, 101 n.1; Warsaw telegrams of Apr. 30 and May 3, not printed). With [[cal.1960-04-30.poland]].
## Documents diplomatiques français 1960, tome I, nos. 2-35, those of order 2 (ddf-1960-1o2a, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/ddf-1960-1o2a-sonnet.md)
- The Jan. 12-14 Paris economic meeting and its Sages: the calendar has it; these documents are the French preparations and the appraisal after.
- Selwyn Lloyd's Strasbourg speech: the Council of Europe record would fix the day (Jan. 20 or 21) (cal.1960-02-03.european-community-3).
- The Six's next quarterly consultation, Luxembourg, in principle May 9, 1960 (p. 95).
- Schaus's account of Israel's request for association, and the Netherlands Antilles request of Feb. 2 (pp. 88, 90): follow in the EEC records.
## Documents diplomatiques français 1960, tome I, nos. 97-127, those of order 2 (ddf-1960-1o2c, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/ddf-1960-1o2c-sonnet.md)
### Records not yet read
- EMGDN note 5681 of May 1960 on foreign volunteers for Algeria (no. 107, 259 n.1), not printed (`cal.1960-05-06.africa-algeria-morocco`).
## Akten zur Auswärtigen Politik der Bundesrepublik Deutschland 1961, nos. 1-31, those of order 2 (aapd-1961-o2a, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/aapd-1961-o2a-sonnet.md)
- Kabinettsprotokolle 1960 and 1961, not reached (cited for the Jan. 25 and 30, 1961, cabinet talks and the war weapons bill, pp. 72-87). With [[cal.1961-01-25.west-germany-4]] and [[cal.1961-01-30.west-germany]].
- Bundesgesetzblatt 1961, I, 444-450, the War Weapons Control Act, not read. With [[cal.1961-04-20.west-germany-6]].
## Documents diplomatiques français 1960, tome I, nos. 218-270, those of order 2 (ddf-1960-1o2f, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/ddf-1960-1o2f-sonnet.md)
### Unsourced or undated (no source read dates them)
- cal.1960-05-19.britain-6 to britain-9: the days of Gaitskell's stand, the Trades Union Council's invitation (and whether the May 26 meeting was held), Barber's answer to the Liberal leader, and the pamphlet Wind of Change (no. 223, 692-693). Look in Hansard and The Times.
- cal.1960-05-21.testing-2: whether the fuller French disarmament paper went to the four partners on May 30 (no. 228, 709). Look in FRUS 1958-60, III.
- cal.1960-06-14.egypt-2: the day Egypt and Britain resumed relations, which Weber mentions (no. 267, 811).
## Documents diplomatiques français 1960, tome I, nos. 273-310, those of order 2 (ddf-1960-1o2g, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/ddf-1960-1o2g-sonnet.md)
### Records not yet read
- The Melun proceedings (June 25-29, 1960), printed in DDF 1960, tome II. With [[cal.1960-06-30.france]].
- *New York Times*, June 29 (Sulzberger) and June 30 (editorial), *Washington Post*, June 27, and *Chicago Sun-Times*, June 26 (Sevareid), cited through no. 310 and not read. With [[cal.1960-06-29.africa]], [[cal.1960-06-30.africa-14]], [[cal.1960-06-27.africa-3]] and [[cal.1960-06-26.africa-6]].
- The unprinted telegrams the notes name (rows in inbox/witnesses/2026-12-23-ddf-1960-1o2g-sonnet.yaml, none read).
## Documents diplomatiques français 1960, tome I, nos. 168-215, those of order 2 (ddf-1960-1o2e, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/ddf-1960-1o2e-sonnet.md)
### Records not yet read
- Chambon's Hanoi dispatches 216 of Mar. 1 and 437 of Apr. 18, not found by the editors (no. 215, 616-617); dispatch 521 of May 5 is analysed under no. 290. With [[cal.1960-03-01.vietnam-2]] and [[cal.1960-04-18.vietnam-4]].
## Documents diplomatiques français 1960, tome I, nos. 129-164, those of order 2 (ddf-1960-1o2d, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/ddf-1960-1o2d-sonnet.md)
### Dates to check
- The conference on the property of the former AOF: "Thursday, 19 March" 1960 was a Saturday. With [[cal.1960-03-19.africa-9]].
- The Bobo-Dioulasso meeting of the Entente: Mar. 8-9 or 8-11. With [[cal.1960-03-08.ivory-coast]].
- Yugoslavia's oral claims on the *Slovenija*: Apr. 2 or 3. With [[cal.1960-04-03.yugoslavia]].
- The Hungarian amnesty: declared Mar. 31, the decree published Apr. 1. With [[cal.1960-03-31.comecon]].
- The National Assembly's vote on Title XII: May 11 or 12. With [[cal.1960-05-12.africa-2]].
### Persons
- Whether Lamrani of the Office chérifien des phosphates (no. 162) is Mohamed Karim-Lamrani, and is the Lamrani of Ibrahim's cabinet (no. 29), as the volume's index has it.
### Records not yet read
- The unprinted Brussels, Léopoldville, Belgrade, Tunis, Addis Ababa, Conakry and Geneva telegrams and despatches, and the *Le Monde* issues of 1960 (rows in inbox/witnesses/2026-12-23-ddf-1960-1o2d-sonnet.yaml, none read).
## Akten zur Auswärtigen Politik der Bundesrepublik Deutschland 1961, nos. 34-63, those of order 2 (aapd-1961-o2b, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/aapd-1961-o2b-sonnet.md)
### Records not yet read
- AAPD 1962, vols. I and III: the documents on Samorè and Splett (cited by no. 42 n.8, p. 173); the entry of Aug. 21, 1962, rests on the 1961 volume's note. With [[cal.1962-08-21.west-germany]].
- The U.S. draft memorandum of Jan. 11, 1961, on the balance of payments (p. 229 n.8, from no. 5): not in the series. With [[cal.1961-01-11.west-germany-2]].
### Dates to check
- Strauss against developing Blue Streak further (p. 156 n.10) is told "By Feb. 7"; the day he said it is open. With [[cal.1961-02-07.space-3]].
## Documents diplomatiques français 1960, tome II, nos. 1-15 (ddf-1960-2a, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/ddf-1960-2a-sonnet.md)
### Unsourced or undated (no source read dates them)
- Novotný's and Fierlinger's visits to China, where Czech leaders showed sympathy for Peking's theses (nos. 2-3). With [[cal.1960-07-02.china-moscow-1960]].
- Contacts with Pompidou and others at the time of the early 1960 approaches (no. 7, p. 23 n.1, citing Lacouture, III, 107). With [[cal.1960-02.france-2]].
- A note of the Syndicat national des éditeurs of Nov. 21 on French books in Yugoslavia, the year not given (no. 13, p. 47 n.3). With [[cal.1960-06.yugoslavia-2]].
### Dates to check
- Khrushchev's speech at Bucharest: June 23 (no. 10, p. 41 n.2) or June 21 (tome I). With [[cal.1960-06-20.soviet-union]].
- The speech of May 28 that no. 11, p. 43, calls one to the Supreme Soviet: whether it is that of [[cal.1960-05-28.soviet-union-2]].
- The days of Aoueini's talk with Boisséson and of Lon Nol's talk with General Chase. With [[cal.1960-04-01.lebanon]] and [[cal.1960-07-06.cambodia-2]].
### Records not yet read
- The other version of the instructions to Moris (no. 7, p. 20 n.1). With [[cal.1960-06-20.france-8]].
- Debré, *Gouverner 1958-1962*, 253-258, and Tricot, *Les sentiers de la paix*, 187-190, on Melun (no. 7, p. 13 n.1). With [[cal.1960-06-25.europe-and-the-alliance-france]].
## Documents diplomatiques français 1960, tome II, nos. 16-32 (ddf-1960-2b, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/ddf-1960-2b-sonnet.md)
### Records not yet read
- II, no. 33 (a tripartite meeting on the Congo, Paris, July 18), from p. 117, outside the run; its notes give Yawa's resignation of July 17. With [[cal.1960-07-18.congo-8]].
- The unpublished telegrams behind the notes' statements, at the French diplomatic archives (the run's entries flagged "To check").
### Dates to check
- Khrushchev's press conference in Austria on West Germany and Berlin: July 7 (II, no. 32, p. 107 n.1) or the farewell conference of July 8 (FRUS 1958–60, IX, doc. 327). With [[cal.1960-07-07.soviet-union]] and [[cal.1960-07-08.berlin-and-vienna]].
## Akten zur Auswärtigen Politik der Bundesrepublik Deutschland 1961, nos. 307-329 (order 1; aapd-1961-11, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/aapd-1961-11-sonnet.md)
### Records not yet read
- FRUS 1961-63, XIV, doc. 133 (Grewe with Kennedy, Aug. 30). With [[cal.1961-08-30.berlin-and-vienna-18]].
- FRUS 1961-63, Western Europe and Berlin microfiche supplement, doc. 161 (Rusk's call to Grewe, Sept. 6). With [[cal.1961-09-06.berlin-and-vienna-7]].
- DzD IV/7 (the statements of Aug.-Sept. 1961 the notes cite).
- The NATO archive's files at nato.int/cps/en/natohq/71081.htm and 71082.htm (Sept. 2 and 4, 1961). With [[cal.1961-09-04.europe-and-the-alliance]].
- Stikker, *Bausteine*, 419 (July 11-12, 1961).
## FBI file 44-28601 (Liuzzo), parts 13 and 14 (liuzzoj, k, Sonnet readers, merged Dec. 24, 2026)
- Part 1 of the file is not on the owner's Drive.
- The trial record the appellants' brief cites as R. 1-942.
- The first page of the memorandum on Rowe's "ultimate settlement" (part 13, PDF p. 10); the Attorney General's two enclosures of Dec. 27, 1965 (p. 6).
- Human Events, Hoover's account of the director's duties (part 13, PDF p. 60).
- The day the Supreme Court denied certiorari (part 14, p. 106 gives none).
- The matter the California source speaks of (part 14, PDF p. 29) and the passages withheld on pp. 80 and 120.
- Part III entry proposed for Gary Thomas Rowe Jr. (FBI informant, 1962-66); Gary May, The Informant (2005) treats him.
## Presidium of the CPSU, vol. I, pp. 415-534 (prez-2a, Sonnet reader, merged Dec. 24, 2026)
- The archival files the editors cite (f. 2 and f. 3): registered as witnesses, unread.
- The article Khrushchev names on May 26, 1961 (I, 500): not identified by the page or the editors (1090 n.2).
- "Rubakin" for "Rubakhin" (I, 527; 1092 n.15) is the editors' supposition.
- I, 418: whom Mikoyan found not energetic, Puzikov or Yenyutin, the page does not say.
- The editors' dates left as Checks: the Romanian congress June 18-25 (cal.1960-06-20.soviet-union); the UN closing the Congo airports Sept. 6 (cal.1960-09-05.congo: UN doc. S/4531); the Vlora withdrawal printed as May 1963 (cal.1961-05.soviet-union).
## Presidium TsK KPSS, vols. I and III (prez-2b and 2e, Sonnet readers, merged Dec. 24, 2026)
- cal.1962-10-25.south-asia: the *Pravda* article of Oct. 25, 1962, is known here through the editors (I, 1107 n.3). To check: the paper.
- cal.1963-03-30.soviet-union-culture: "Куда ведет хлестаковщина", *Komsomol'skaya pravda*, Mar. 30, 1963; Yevtushenko's answer. To check: the article; Eggeling, *Politika i kul'tura*, 141-142 (cited at I, 1121 n.8).
- cal.1963-02.soviet-union-culture: B. Runin, *Voprosy literatury*, 1963, no. 2. To check: the article.
- cal.1961-12-02.soviet-union-2: the year of the Stroibank decree (*Vedomosti*, no. 49, st. 495).
- cal.1962.soviet-union-7: the unit of the coal figures (I, 1101 n.2 prints thousands of tons).
- *Apparat TsK KPSS i kul'tura, 1958-1964* (2005), 415, 426-27: the days of Grossman's talks with Kozhevnikov, Markov, Sartakov and Shchipachev (III, 995 n.10); entry cal.1962-02-23.soviet-union-culture-2.
- *Pravda*, May 3 and 23, June 9, July 23 and 25, 1962: the texts named in III, 995-1004.
- III, 994 cites *Pravda* of Mar. 18 for the joint statement it dates Mar. 27; cal.1962-03-27.berlin-and-vienna-5.
## Presidium TsK KPSS, vol. III, pp. 71-232, 318-421 and nos. 222.0.1, 228.0.1-3 (prez-2d, 2j and 2h, Sonnet readers, merged Dec. 24, 2026)
- cal.1961-03-23.albania: Kozlov commission's draft and economic proposals, RGANI f. 3, op. 12, d. 883, ll. 9-19.
- cal.1961-05-13.berlin-and-vienna: the two Foreign Ministry memoranda, RGANI f. 3, op. 12, d. 911, ll. 17-89.
- cal.1961-04-26.albania and cal.1961-05-15.china-foreign: texts not found by the editors.
- The Bucharest, Albania and China papers cited at Salonika (KPSS i formirovanie sovetskoi politiki na Balkanakh, 2003): no copy in hand.
- cal.1960-04-07.soviet-union-leadership: draft press statement on the tax law, RGANI f. 3, op. 12, d. 662, ll. 70-76.
- cal.1961-02-16.soviet-union-agriculture-8: annexes 1-4 to the draft decree (apparatus, model structures, district model farms), RGANI f. 3, op. 12, d. 851, ll. 35-43, not printed.
- *Pravda*, Apr. 28, 1962 (III, 1011 n.16: a bare reference, at the Soviet proposal for general disarmament).
- S. A. Mikoyan, *Anatomiya Karibskogo krizisa* (2006): letters and instructions the notes name.
- Preparatory material: III, 1007 n.4 (P58/III), 1008 n.6 (P58/IV), 1010 n.14 (P60/IV), 1012 n.26 (P61/VI), 1013 nn.9, 11 (P63/I, II), 1016 n.3 (P70/I), 1017 nn.3, 8 (P75/I, III). Where to look: RGANI, f. 3.
## Presidium TsK KPSS, vol. I, pp. 700-880 (prez-2c, 2i and 2k, Sonnet readers, merged Dec. 24, 2026)
- cal.1963-05-25.cuba: the text of the May 23 Soviet-Cuban statement, *Pravda*, May 25, 1963, not read.
- P 125/XVII (Cambodia), P 140/V and P 145/I: printed by the editors' reference only, not read.
- Kunaev made First Secretary of Kazakhstan after Khrushchev's removal, day not given (I, 1180 n.10); Sel'khoztekhnika reorganized after it (I, 1169 n.37).
- Sakharov's memoirs on Khrushchev and the test ban (I, 1183 n.55): not read.
- Gomułka's complaint on Czechoslovak deliveries, its time not given (I, 1176 n.13).
- The texts in *Pravda* of Aug. 17, 21, 25 and 31 and Sept. 2, 6 and 10, 1964, cited by the editors, not read.
- The works the editors cite (Bernov, Adzhubei, Khrushchev's memoirs, *Pravda* texts, the Kennedy letters): witnesses registered, not read.
## Presidium TsK KPSS, vol. III, pp. 422-775 (prez-2f and 2g, Sonnet readers, merged Dec. 24, 2026)
- The days of John XXIII's audience for Adzhubei and of Slipyj's release in 1963 (III, 1027 nn.8-9), each entered with a Check.
- The month of the 1969 meeting of parties (III, 1022 n.9) and the day of *Renmin ribao*'s comment on the CPC's ninth plenum (III, 1022 n.6, quoting Kulik, 306).
- Closed or missing and not seen: Ustinov's draft of Feb. 9 and Serbin's note of Mar. 19, 1963 (III, 1024 n.3); Lesechko's note of May 29 (III, 1031 n.3); Semichastny's note of May 27 on Zhukov (III, 1031 n.5; printed in Karpov, *Marshal Zhukov*, 1999, 608-10, not read).
- Presidium resolutions and annexes the editors say are closed (III, 1048 n.5, 1049, 1050 nn.15, 17, 1052 n.4, 1054 n.10).
- Gomułka's reaction to Khrushchev's fall: A. S. Stykalin's publication of the Brezhnev-Andropov note (III, 1057 n.4).
## Brezhnev, Rabochie i dnevnikovye zapisi, vol. II, pp. 11-100 (brezh2a and brezh2b, Sonnet readers, merged Dec. 24, 2026)
- cal.1965-07-17.cuba: the text of Brezhnev's letter to Fidel Castro sent from Bucharest on July 17 (II, 53); the log does not give it.
- Records of the talks the log only times: Gollan's delegation, June 8 (II, 37); the North Vietnamese, June 9 (II, 37); the conference on the Algerian question, June 23 (II, 43); the Belgian party, July 7 (II, 49); the business of the Presidium sittings of April-July.
- RGANI, f. 80, op. 1, d. 335, ll. 1-132 (II, 100): the diary itself, for the leaves and the struck names.
- *Pravda* for the public receptions and visits of Aug.-Dec. 1965: the ambassadors, the DRV (Aug. 27), the Greek and East German delegations.
- cal.1965-12-29.korea: the North Korean ambassador the record writes "Kim Ben Dik".
- What "Vodopad" after General Sokolov's name (Nov. 1) and the record's "13/IV" (Sept. 12) mean.
## Brezhnev, Rabochie i dnevnikovye zapisi, vol. II, pp. 101-166 (brezh2c and brezh2d, Sonnet readers, merged Dec. 24, 2026)
- cal.1966-06-21 and 22: the Soviet records of the talks with de Gaulle; cal.1966-04-23 to 30: of the talks with the Indian and Syrian delegations; cal.1966-06-20: with Ri's DPRK economic delegation. The log gives the hours, not the business.
- The Politburo protocols for the sittings the log times; the irrigation conference of June 15; the meeting of June 23 on the Warsaw Pact conference.
- The explosion at the Rumyantsevo mine, Donbass, reported Apr. 28, 1966.
- The two notes on the diary's last cover (II, 166), Mar. 2 and 9, entered under 1966, the diary's year; the pages give none.
- Calendar entries taken from vols. I and II are worth checking for hours at 300 dpi: raised minutes are misread (30 as 20, 45 as 15, 57 as 52).
- The volume's index of names: full names for the log's bare surnames still untagged; whether Silin and M. A. Silin, Afanasenko and Ye. I. Afanasenko are one person each.
- sources/people.yaml holds two rows for some men: e-i-afanasenko and ye-i-afanasenko; alekseevsky and e-ye-alekseyevsky; gomulka-wladyslaw and gomu-ka-w-adys-aw.
## Brezhnev, Rabochie i dnevnikovye zapisi, vol. II, pp. 167-231 (brezh2e and brezh2f, Sonnet readers, merged Dec. 24, 2026)
- The log's May 9 entry and cal.1967-05-09.soviet-union-leadership: the landing at Sofia, 11:07, by which clock is not said.
- The records of talks the log only times: Pompidou (July 8), Arismendi (July 18), Hoveyda (July 19), Gollan (Sept. 13-14), Dang Quang Minh (Sept. 16), Lê Duẩn (Oct. 14, Nov. 27, Dec. 2), the Spanish and Syrian parties (Nov. 15).
- The business of the Politburo and Secretariat sittings, which the log does not give.
- The meeting of the Central Committee secretaries with the report drafters (Sept. 23) and the drafts Brezhnev worked on at Zavidovo.
- The register's bare rows sokolov and mikhailov hold different men; s-l-sokolov and n-a-mikhailov are new beside them, and cal.1968-12-13 and 1969-01 tag S. L. Sokolov as sokolov.
## Brezhnev, Rabochie i dnevnikovye zapisi, vol. II, pp. 232-308 (brezh2g and brezh2h, Sonnet readers, merged Dec. 24, 2026)
- Records of talks the log only times: Dang Quang Minh (Feb. 9), U Thant (Feb. 12), Ptasiński (Feb. 19), Kim Chang Bong (Feb. 26), the department heads (Mar. 20), the ambassadors (Apr. 11, Sept. 5), the Komsomol bureau (June 18), Chňoupek (June 8), Kekkonen (June 24), the agriculture meetings of June 15-17 and 26, Tsedenbal (Sept. 3), the Shah (Sept. 25), Indra (Sept. 26), the Czechoslovak delegations (Oct. 3-4).
- The text of the letter to the Czechoslovak comrades sent to Gromyko on June 30 (II, 268).
- The cipher telegrams and documents sent to the dacha and apartment are not identified.
- sources/people.yaml: bare rows that may be the same man as a row with initials, left for the volume's index: pankin and b-d-pankin; lesnichy and p-s-lesnichy; yeliseyev and g-p-yeliseyev; grigoryev and m-g-grigoryev; golikov and v-a-golikov; vorobyev and g-i-vorobyov.
- The name tags gomulka-wladyslaw and gomu-ka-w-adys-aw both stand in the calendar.
## Brezhnev, Rabochie i dnevnikovye zapisi, vol. II, pp. 309-381 (brezh2i and brezh2j, Sonnet readers, merged Dec. 24, 2026)
- The Politburo's and Secretariat's business on the 1969 log's days: the log gives hours and members, seldom matters; the protocols (RGANI) are not read.
- The register's row `ussedi` (name "Ussedi"): the log has Усседик (p. 321), Ussedik.
- The Finnish talks of Mar. 27: the log prints "2:30" after an 8:15 p.m. reception (p. 325).
- The Korean ambassador, Тен Ду Хван (p. 333): the Korean form of the name not established.
- Kulikov (p. 335) is taken as I. I. Kulikov from the volume's index; in that company V. G. Kulikov might be expected.
- The original of the log, a working journal: RGANI f. 80, op. 1, d. 339, ll. 1-185 (II, 381).
- Records of talks the log only times: Bashev (July 25), Hoffmann (Nov. 27), the East German delegation (Dec. 2), Pak Song-chol (Dec. 9), Sadat (Dec. 10), Lê Duẩn (Dec. 30), Sunay (Nov. 20).
## FRUS documents of Aug. 16-22, 1961 (`notes/frus-reading/1961-08-6.tsv`; frus-1961-08-6-sonnet, merged Dec. 2026; notes/book-checks/frus-1961-08-6-sonnet.md)
- Dean's memorandum of Aug. 4 (FRUS 1961-63, VII, doc. 56 n.2) and Seaborg's of Aug. 23 (n.8), in the Supplement: cal.1961-08-17.testing-14, cal.1961-08-18.testing.
- *Declassified Documents*, 1979, 44 A (Robert Kennedy's memorandum of Aug. 17), 1981, 407 A (the Eisenhower briefing), 1986, 1867 (the tripartite statement): cal.1961-08-17.berlin-and-vienna-39, cal.1961-08-20.berlin-and-vienna-2.
- Taylor's oral history, Kennedy Library (XIV, doc. 118 n.2): cal.1961-08-17.berlin-and-vienna-2.
- XXIV, doc. 159 n.6 and Rostow's earlier memorandum on Thai border control (XXIV, doc. 163 n.1).
- *Documents on Disarmament, 1961*, 292-302 (Dean at Geneva, Aug. 28): cal.1961-08-28.testing-2.
- XX, doc. 97: telegram 253 is printed as to "Laos"; Lagos is read, to be checked against the file (cal.1961-08-17.congo-7).
## FRUS documents of Aug. 22-25, 1961 (`notes/frus-reading/1961-08-7.tsv`; frus-1961-08-7-sonnet, merged Dec. 2026; notes/book-checks/frus-1961-08-7-sonnet.md)
### Foreign
- XXV, doc. 180: the Security Council meeting on membership expected about Aug. 28 is to be looked for (cal.1961-08-24.taiwan-5).
- XXIII, doc. 183 has B. G. Dexter of the Australian Embassy; the FRUS name lists offer another Dexter.
### National
- XII, doc. 320 names Barnes of the CIA with part of the line not declassified; left untagged (cal.1961-08-28.latin-america).
- XXIV, doc. 167 puts the Southeast Asia Task Force of Aug. 23 in the evening, doc. 165 at 5:30 (cal.1961-08-23.laos-7, "Check").
## FRUS documents of Aug. 25-29, 1961 (`notes/frus-reading/1961-08-8.tsv`; frus-1961-08-8-sonnet, merged Dec. 24, 2026; notes/book-checks/frus-1961-08-8-sonnet.md)
### Foreign
- Wilhelm Grewe, *Rückblenden*, 494-495, on the Aug. 26 talk with Rusk (not held): cal.1961-08-26.berlin-and-vienna-29.
- Conor Cruise O'Brien, *To Katanga and Back*, 214-215 (not held): cal.1961-08-26.congo.
- *Declassified Documents*, 1986, 912, prints part of Kennedy's memorandum of Aug. 28: cal.1961-08-28.berlin-and-vienna-14.
### National
- Who "Harry" is in the Ball-McConaughy telephone talk on Indonesian oil and the road (FRUS 1961-63, XXIII, doc. 184; cal.1961-08-25.indonesia-2).
- The State meeting of Thursday, Aug. 24, and the Steeves Plan draft behind the Southeast Asia talk (FRUS 1961-63, XXIV, doc. 168; cal.1961-08-25.laos-2): see docs. 165 and 167.
## FRUS of Aug. 29-31, 1961 (frus-1961-08-9, merged Dec. 24, 2026)
- `cal.1961-08-30.testing-6`: the day Washington recalled Arthur Dean from Geneva; Popović's remark gives only "by Aug. 31". Look in the Geneva delegation's telegrams, Central Files 397.5611-GE.
- `cal.1961.vietnam-force-levels-3`: what Nolting means by the "CF agreement last spring"; look in FRUS I for April-June 1961.
- `cal.1961-07-28.testing-13`: India's memorandum of July 28 itself; only the sentences quoted by the FRUS volume were read.
- `cal.1961-08-30.berlin-and-vienna-20`: Grewe's own account, *Rückblenden*, 496, not reached.
## CQ Weekly Report, Apr. 1, 1960 (Sonnet reader, merged Dec. 23, 2026)
- cal.1960-09-20.elections-1960-primaries (CQ p. 565: Massachusetts Congressional primary Sept. 20) against cal.1960-09-13.governors-ma (State primary Sept. 13): check the Massachusetts date.
- cal.1960-03-30.voting-rights-2: the day of the 68-20 vote, in the Congressional Record.
- cal.1960-03-24.cuba-5: the amendment's text and vote, in the Congressional Record.
- cal.1960-04-02.republican-party and the other convention and primary dates of CQ pp. 564-565: that each took place as listed.
## CQ Weekly Report, Apr. 1, 1960, supplement (Sonnet reader, merged Dec. 23, 2026)
- cal.1960-02-12.specials-2: the day of Dollinger's resignation (CQ supplement p. 521 gives Jan. 1, 1960); Biographical Directory, Congressional Record.
- cal.1960-03-26.medicare-2: the day Cooper became a sponsor (supplement p. 533 has Mar. 27); Congressional Record.
## CQ Weekly Report, Apr. 8, 1960 (Sonnet reader, merged Dec. 23, 2026)
- Not read: S. Rept. 1139, the McClellan committee's Part IV (cal.1960-03-31.labor-2).
- Not read: H. Rept. 1415 (cal.1960-04-04.trade-2), 1416 (cal.1960-04-04.economy-3), 1429 (cal.1960-04-04.narcotics) and 1433 (cal.1960-04-04.immigration).
- Not read: the Tariff Commission's lead and zinc report of Mar. 31 (cal.1960-03-31.trade).
- Not read: Gates's letter to Mahon on the Polaris submarines (cal.1960-04-06.defense-9; CQ p. 609).
- Not read: Kennedy's letter to Eisenhower of Mar. 30 on a test moratorium (cal.1960-03-30.testing-9; CQ p. 608).
- Not read: *Oil Daily*, Apr. 4, 1960 (cal.1960-04-04.oil; CQ p. 613).
## CQ Weekly Report, Apr. 15, 1960 (Sonnet reader, merged Dec. 23, 2026)
- Not read: the background study on duplication in defense supply for the Joint Economic Committee's Defense Procurement Subcommittee, released Feb. 16 (cal.1960-02-16.defense-3; CQ p. 641).
- Not read: H. Rept. 1464, the Mutual Security report, with its supplemental and minority views (cal.1960-04-07.foreign-aid-2).
- The day Betts introduced H.R. 11587 (cal.1960-04-08.economy; the page has only "by April 8").
- The court that sentenced Licavoli (cal.1960-03-30.labor-4; CQ p. 632 does not say).
- The day the four New York Republicans sent their letter on Nixon (cal.1960-04-11.elections-1960-nomination-3; CQ p. 635, "the press reported April 11").
## CQ Weekly Report, Apr. 22, 1960 (Sonnet reader, merged Dec. 23, 2026)
- cal.1960-04-21.foreign-aid: the House vote on H.R. 11510, 243–130 (CQ pp. 657, 700) or 243–131 (the line): Congressional Record.
- cal.1960-02-29.economy-3: the day Thomas introduced H.R. 10743, Feb. 29 or Feb. 26 (CQ p. 690): Congressional Record.
## CQ Weekly Report, Apr. 29, 1960 (Sonnet reader, merged Dec. 23, 2026)
- State finance (CQ pp. 707-710): the fiscal 1959 tables by State, for the State finance blocks if the span is extended.
- cal.1960-04-26.specials and cal.1960-04-26.specials-2: CQ's almost complete shares (p. 717) differ from the entries'.
## CQ Weekly Report, May 13, 1960 (Sonnet reader, merged Dec. 24, 2026)
- Reports the pages name, not read: H. Rept. 1549, 1558, 1571, 1589, 1592 and 1593; S. Rept. 1270, 1275, 1279, 1287, 1289 and 1302; the Joint Atomic Energy Committee's May 8 summary analysis of its test-detection hearings; the Feb. 9 Defense report on the Military Air Transport Service; the Berkner Panel report.
- The May 10 Nebraska primary (CQ p. 840): its partial figures and its May 3 dates, against the canvass.
## CQ Weekly Report, May 20, 1960 (Sonnet reader, merged Dec. 24, 2026)
- The National Academy of Sciences report on radiation (CQ p. 879; cal.1960-05-05.atomic-power-2 and the entries of its parts): the report itself, not read.
- The Public Papers texts of the President's May statements that CQ reports (among them cal.1960-05-11.trade-2 and cal.1960-05-14.japan): not read.
## CQ Weekly Report, May 27, 1960 (Sonnet reader, merged Dec. 24, 2026)
- CQ dates Senate passage of S. 8 Feb. 5 (p. 920); the calendar has Feb. 4.
- CQ's Oregon and Florida returns are unofficial and differ from the official figures in the calendar, which are kept.
- CQ dates Kennedy's California statement Mar. 2 (p. 928), the calendar Mar. 1: a check added to the entry.
- CQ spells the county "McCormack" where the line has McCormick, and Judge McGarraghy "McGarragy" (p. 938).
- CQ calls Robert E. Lee a Federal Trade Commission nominee (p. 948); he sat on the FCC.
- Dilworth's "$4 million" more FHA authority (p. 947) may be billion: check against the hearing.
- CQ dates Nixon's letters on mutual security May 22 (p. 943); the calendar has May 19, from FRUS 1958-60, IV, doc. 258, which says released May 23.
- The day of General White's supersonic-transport testimony is not given (p. 945).
## CQ Weekly Report, June 3, 1960 (Sonnet reader, merged Dec. 24, 2026)
- The Alabama runoff's elector places (CQ p. 964; cal.1960-05-31.alabama-al): the State's returns.
- The day of Bonsal's return (CQ p. 968 gives Mar. 21; cal.1960-03-20.cuba): the record.
- CQ spells one Kansas City grain man both "Thies" and "Theis" (p. 980; cal.1960-05-26.farm-2): the hearing for the spelling.
## CQ Weekly Report, June 10, 1960 (Sonnet reader, merged Dec. 24, 2026)
- cal.1960-06-03.congress-6: CQ heads the pay discharge list D 173, R 46, its marks give 47 Republicans: the *Congressional Record*'s list.
- cal.1960-06-03.congress-3: CQ prints H.J. Res. 756 "similar to H J Res 625" (p. 1014); 725 is likely meant: the *Congressional Record*.
- cal.1960-05-30.alabama: the date of the *Times* advertisement, Mar. 24 (CQ, p. 1007) or Mar. 29: the advertisement itself.
## CQ Weekly Report, June 17, 1960 (Sonnet reader, merged Dec. 24, 2026)
- cal.1960-06-17.congress-5: the box score's days for committee reports of May and June 1960 (CQ p. ii): the Congressional Record or the reports themselves.
## CQ Weekly Report, June 24, 1960 (Sonnet reader, merged Dec. 24, 2026)
- cal.1960-06-24.elections-1960-nomination-9: the pamphlet "A Leader to Lead the Nation", Johnson for President, Austin, 1960 (CQ p. 1092), not read.
- cal.1960-06-28.soviet-union-u2: Senate Foreign Relations, "Events Relating to the Summit Conference", S. Rept. 1761 (CQ p. 1109), not read.
- cal.1960-06-18.intelligence: the FBI's 63-page book on Soviet espionage released by the Senate Internal Security subcommittee, not read.
- cal.1960-06-20.economy-debt-limit: Clark's amendment, 45-32 (CQ p. 1072) or 45-39 (vote chart, p. 1112): the *Congressional Record*'s roll call.
- cal.1960-06-17.cities-and-housing: which committee reported S. 1342 on June 17 (CQ June 24, 1107, has Senate Banking): the Senate and House reports.
## CQ Weekly Report, July 7, 1961 (Sonnet reader, merged Dec. 24, 2026)
- CQ House roll calls 42-47 of 1961: a correction (CQ p. 1207) gives Ray (R, N.Y.), missing from the chart, as Y Y Y Y Y N (chart, p. 1055): the issue with that chart.
## CQ Weekly Report, July 14, 1961 (Sonnet reader, merged Dec. 24, 2026)
- cal.1961-07-09.school-aid: the date of Kennedy's letter to Waterman, and the NSF report "Investing in Scientific Progress" itself (CQ p. 1251), not read.
- cal.1961-07-10.program, cal.1961-07-11.program: CQ's story (pp. 1228–29) dates the Dirksen and Mundt votes June 10 and 12, its charts July: the *Congressional Record*.
- cal.1961-07-09.labor: Hoffa on "Meet the Press", July 9, and the *Newsday* article of July 8 in the original (CQ p. 1237).
- cal.1961-07-06.school-aid-3: H. Rept. 674, Part 2, the five members' views (CQ p. 1239), not read.
- CQ House roll calls 42-47 of 1961: p. 1246 corrects the correction of p. 1207: Ray's (R, N.Y.) votes read YN YYYN (chart, p. 1055): the issue with that chart.
## CQ Weekly Report, July 21, 1961 (Sonnet reader, merged Dec. 24, 2026)
- cal.1961-07-19.* (news conference) and the letters printed on CQ pp. 1292-1294: the Public Papers texts, to read and cite first.
- cal.1961-06-08.medicare: the Senate Aging Committee's staff report of June 8, 1961, on Kerr-Mills, not read (CQ p. 1275).
- Senate Interior subcommittee hearings on lead and zinc from July 25 (CQ p. 1272); House Ways and Means hearings on H.R. 4222 from July 24 (p. 1275): the hearings.
## CQ Weekly Report, July 28, 1961 (Sonnet reader, merged Dec. 24, 2026)
- cal.1961-07-25.berlin-and-vienna-5 and -6, cal.1961-07-20.defense, cal.1961-07-21.space-6: the Berlin report and the signing remarks of July 20 and 21 as CQ prints them (pp. 1319–1323): the Public Papers texts, to read and cite first.
- cal.1961-07-24.foreign-aid (S. Rept. 612), cal.1961-07-20.transition-and-staff-9 (H. Rept. 748), cal.1961-07-10.american-indians-2 (the task force report to Udall): the reports, not read (CQ pp. 1315, 1311, 1328).
## CQ Weekly Report, Aug. 4, 1961 (Sonnet reader, merged Dec. 24, 2026)
- inbox/witnesses/2026-12-24-cq-1961-08-04-sonnet.yaml: the reports, letters and studies CQ quotes or tells (pp. 1333–1367), none opened; the committee reports first, for primary cites.
- cal.1961-08-04.defense: the Senate's Defense total, $46,848,292,000 (CQ p. 1335; Aug. 11, p. 1408) against the $48.848 billion the entry read, now corrected from CQ: the *Congressional Record*.
- CQ House roll call 43 as corrected (p. 1352), 292–63 (D 191–19, R 101–44): no entry found with that tally; the vote's entry, if the calendar has it under another.
## CQ Weekly Report, Aug. 11, 1961 (Sonnet reader, merged Dec. 24, 2026)
- inbox/witnesses/2026-12-24-cq-1961-08-11-sonnet.yaml: the letters CQ prints, quotes or names, none opened.
- cal.1961-07-14.electoral-college, cal.1961-07-18.electoral-college-2: R. Lea Harris's and A. K. Mitchell's letters (CQ p. 1406): Kefauver's subcommittee hearings, not read.
## CQ Weekly Report, Aug. 18, 1961 (Sonnet reader, merged Dec. 24, 2026)
- inbox/witnesses/2026-12-24-cq-1961-08-18-sonnet.yaml: the documents CQ quotes or tells and this reading did not open (the 1958 NSC directive, Eisenhower's and the ADA letters, the Food for Peace report, committee reports, the lobby registrations); the Papers for the Aug. 11 and Aug. 16 letters; the *Congressional Record* for the floor matter.
- cal.1961-07-13.goldwater-2: CQ dates Goldwater's Senate speech July 14, the calendar July 13; the *Congressional Record*.
- cal.1961-08-14.defense: the civil defense list says 194 areas and prints fewer; the Department of Agriculture's release.
- The Kluckholn line of June 1961 (CQ, July 7, 1211; Aug. 18, 1443): the man CQ prints Kluckholn, at the Republican National Committee, very probably Frank L. Kluckhohn, the former *New York Times* correspondent then at the State Department (unchecked).
- cal.1961-07-21.republican-party: Robert S. Johnson, formerly chancellor of Temple, as CQ prints him; the initial is in doubt, perhaps Robert L. Johnson (unchecked): Temple University's records.
- CQ, Aug. 18, p. iv, corrects Aug. 11, p. 1413: Hampton is 38 and a Republican, not 40 and a Democrat; no calendar entry for the confirmation was found.
- cal.1961-06-08.medicare: the Senate Aging Committee's staff report of June 8, 1961, on Kerr-Mills (CQ p. 1275). The hearings CQ notes: Senate Interior subcommittee on lead and zinc from July 25 (p. 1272), House Ways and Means on H.R. 4222 from July 24 (p. 1275).
## Churchill and Vander Wall, *The COINTELPRO Papers*, pp. 165-327 (cointelc-sonnet and its second reader, Sonnet readers, merged Dec. 24, 2026; notes/book-checks/cointelc-check-sonnet.md)
### Surveillance at home
- Lee Otis Johnson's thirty-year sentence in Texas for one joint (376 n.102 gives it no year) waits for a Sonnet reader.
- Jack Weinberg's "Never trust anyone over thirty" (370 n.42 gives it no year) waits for a Sonnet reader.
- The Godfrey and Tackwood disclosures and the Secret Army Organization's list of activists to be "liquidated" (224-225), with no year, wait for a Sonnet reader.
- Writings the notes cite with dates and no act told beside them (Hayden in *Dissent*, Calvert, the Rowntrees, 370 n.52; the dated items of the bibliography) wait for a Sonnet reader.
- Details of notes 60, 63 and 64 and 370 n.52 (police testimony in the Oakland Seven trial, campus demonstrations, exposed contracts) wait for a Sonnet reader.
- Chapters 7 and 8, pp. 231-327, and their notes: a full reading is still owed; waits for a Sonnet reader.
## S. Rep. 94-755, Book III, the King case study, pp. 79-184 (churchka-sonnet and churchkb-sonnet, Sonnet readers, merged Dec. 24, 2026; notes/book-checks/churchka-sonnet.md, churchkb-sonnet.md)
- The FBI memoranda and airtels of the footnotes (files HQ 100-106670, 100-438794): none read.
- The Church Committee's staff reports on COINTELPRO and on electronic surveillance (the Atlantic City coverage): not read.
- Church Committee *Hearings*, vol. 6 (Adams, Katzenbach), and the unpublished testimony of Sullivan, Marshall, Evans, Guthman, Young, Moyers and Wachtel: not read.
- Southern Regional Council, Special Report (Jan. 8, 1962) and "Albany" (Nov. 1962).
- P. 139 n. 239: in another city, where hotel-room coverage of King was wanted, the FBI gave newsmen "lead" information; no city, year or act.
- P. 144 (cal.1964-11-10.king-2): the foreign leader King might meet is unnamed; perhaps cal.1964-11.king-2 (the British).
- P. 145: whether the information on King's book was ever used; the files do not show.
## S. Rep. 94-755, Book III, the COINTELPRO chapter, pp. 1-77 (churchca-sonnet and churchcb-sonnet, Sonnet readers, merged Dec. 24, 2026; notes/book-checks/churchca-sonnet.md, churchcb-sonnet.md)
- The day and memorandum for the information given a newsman on the SANE march (p. 17), the clippings sent to Jewish members and supporters (p. 34) and the Crime Records Division's lists (p. 35): entered with loose dates.
- Which Attorneys General, Presidential advisers and Appropriations members were told of the Communist Party and White Hate programs, and when (p. 11).
- The words on the "liberal press": p. 7 n. 22 gives DeLoach to Mohr, Aug. 29, 1964; p. 25 n. 107 headquarters to Chicago, Aug. 28, 1968.
- The twelve-actions letter is dated July 6 (p. 26); *The COINTELPRO Papers* have July 5 (cal.1968-07-05.intelligence).
- Undated, wait for the documents: the American Legion's and VFW's printing of Bureau pamphlets on SDS and the DuBois Clubs (p. 49); letters to parents on communes and roommates, an actress's pregnancy sent to a gossip columnist, a law partner's affair (p. 51 n. 213); anonymous letters on an activist professor to a state investigating committee's chairman (p. 60).
- Dates not known: Hoover's oral briefings of Attorneys General and Presidents (p. 69); the three-man White Hate "COINTELPRO unit" (p. 62 n. 252).
## CQ Weekly Report, Aug. 25, 1961 (Sonnet reader, merged Dec. 24, 2026)
- inbox/witnesses/2026-12-24-cq-1961-08-25-sonnet.yaml: the documents CQ quotes or tells and this reading did not open.
- cal.1961-08-21.crime-and-hijacking-2: the House vote on H.R. 8384, 373–5 (CQ p. 1473) or 374–5 (p. 1498); the *Congressional Record*.
- cal.1961-08-21.crime-and-hijacking-2: the Convention on the High Seas as CQ has Representative Harris date it (1960); the *Congressional Record*, Aug. 21, 1961.
## CQ Weekly Report, Sept. 1, 1961 (Sonnet reader, merged Dec. 24, 2026)
- inbox/witnesses/2026-12-24-cq-1961-09-01-sonnet.yaml: the documents CQ quotes or tells and this reading did not open.
- cal.1961-08-08.transportation-3: CQ names the Senate Finance Committee for the airline bill S. 1969 (p. 1511); S. Rept. 688.
- cal.1961-08-10.economy: H. Rept. 882 reported Aug. 10 (CQ, Aug. 18, 1455) or Aug. 2 (Sept. 1, 1514); the report.
## CQ Weekly Report, Sept. 8, 1961 (Sonnet reader, merged Dec. 24, 2026)
- inbox/witnesses/2026-12-24-cq-1961-09-08-sonnet.yaml: the documents CQ quotes or tells and this reading did not open.
- cal.1961-08-24.alabama: Governor Patterson's Aug. 24 message returning the redistricting bill, not held; the Alabama legislative journals.
- cal.1961-09-01.economy-3: the veto message on H.R. 4640, not found in the 1961 Public Papers by title; CQ prints it (p. 1558); the *Congressional Record*.
- cal.1961-08-31.medicare: Senator McNamara's Aug. 30 letter, released with the reply; the Public Papers print only the reply.
- cal.1961-07-31.labor-2: CQ (p. 1541) gives H.R. 7234–35 and 7324–35; the *Congressional Record*.
- cal.1961-07-17.conservation: the day the Senate Interior Committee reported S. 174, July 17 or July 27 (CQ p. 1543); S. Rept. 635.
- cal.1961-09-08.congress: the House Judiciary vote, dated "Sept. 9" in the issue dated Sept. 8 (CQ p. 1549); the *Congressional Record*.
## CQ Weekly Report, Sept. 15, 1961 (Sonnet reader, merged Dec. 24, 2026)
- cal.1961-09-09.voting-rights-2: United States Commission on Civil Rights, *Voting* (1961 report, book 1), released Sept. 9; not read (CQ p. 1582).
- cal.1961-09-09.transportation: *Project Horizon*, report of the Task Force on National Aviation Goals, 1961; not read (CQ p. 1593).
- cal.1961-09.desegregation-schools-2: *Southern School News* on the 1961–62 school opening (CQ p. 1586).
## CQ Weekly Report, Sept. 22, 1961 (Sonnet reader, merged Dec. 24, 2026)
- inbox/witnesses/2026-12-24-cq-1961-09-22-sonnet.yaml: the documents CQ quotes or tells and this reading did not open.
- cal.1961-08-18.civil-rights-the-executive: whether the box score's Aug. 18 House report under H.R. 7371 means H.R. 6496; the *Congressional Record* or the House report.
- congress/appropriations.yaml: CQ's appropriations status table (p. 1644) is not entered there; the session's table is read off the *Congressional Record*.
- cal.1961-07-14.program: CQ (p. 1630) says H.R. 8666 passed the Senate July 14; which bill passed; the *Congressional Record*.
- cal.1961-09-18.farm: the barley bill report's number, H. Rept. 1149 or 1194 (CQ p. 1618); the report.
- cal.1961-09-15.testing: its map should be checked, and CQ's account of the announcement (p. 1643, in cal.1961-09-15.testing-7) joined to it if one event.
## CQ Weekly Report, Sept. 29, 1961 (Sonnet reader, merged Dec. 24, 2026)
- cal.1961-09-01.transportation-2: CQ gives both Sept. 1 (box score, p. ii) and Aug. 22 (p. 1679) for the Senate's passage of the airport bill, H.R. 8102; the Congressional Record would settle it.
## CQ Weekly Report, Jan. 27, 1961 (cq-1961-01-27, three Sonnet readers, merged Dec. 24, 2026)
- Congressional Record, Jan. 21 and 23, 1961: the confirmation debates (Allott, Cotton, Goldwater, Morse, Proxmire) (cal.1961-01-21.transition-and-staff-6, cal.1961-01-23.transition-and-staff-3).
- H. Rept. 1 (H. Res. 127); H. Rept. 1746 (86th Cong.) on the Sugar Act: not read.
- The Livernash, Sprague, Lincoln and Voorhees reports and the Executive Order of Jan. 10 on classification (EO 10901, CQ's day): the texts not read (cal.1961-01-18.steel, cal.1960-12-23.press-and-broadcasting, cal.1961-01-19.foreign-aid-4, cal.1961-01-18.cuba-3, cal.1961-01-09.defense-2).
- The memorandum of Nov. 18, 1960, on domestic sugar to Koffsky (cal.1960-11-18.farm).
- The Nov. 16, 1960 directive on military dependents abroad (CQ, 137, to the 1960 Weekly Report p. 1907).
- The Talbot letter and the three lists of resignations: the Public Papers, 1960-61, not searched (cal.1961-01-20.trade-2).
- The reporters "Mr. Lawrence" and "Mr. Morgan" at the Jan. 25 news conference (CQ, 133): surname only, not tagged.
- cal.1961-01-23.defense (CQ, 107) is perhaps the White House meeting on Laos (cal.1961-01-23.laos).
## CQ Weekly Report, Feb. 3, 1961 (cq-1961-02-03, two Sonnet readers, merged Dec. 24, 2026)
- Editorial Research Reports, Dec. 23, 1960, "Aid to Depressed Areas" (CQ, 187): not reached (the entries on S. 1 and the depressed areas).
- The four farm task force reports of Jan. 31, 1961, and the Treasury's depreciation survey of Jan. 5, 1961: CQ summarizes them; the texts not held.
- The House Republican Policy Committee statement of Jan. 31 (CQ, ii): the full text not read (cal.1961-01-31.republican-party-congress).
- The Public Papers texts of Jan. 30, Feb. 1 and Feb. 2 not read by this run; the parts cite CQ (cal.1961-01-30.program, cal.1961-02-01.economy-2, cal.1961-02-02.program).
- The Senate subcommittee's printed hearings on Section 315 (Jan.-Feb. 1961): the days and Pastore's words (cal.1961-01-31.press-and-broadcasting).
## CQ Weekly Report, Feb. 10, 1961 (cq-1961-02-10, two Sonnet readers, merged Dec. 24, 2026)
- Rusk's "I depend on careful briefings. I don't play hunches" and "not a raft tossed by the winds": CQ, 233, dates neither even to the year (cal.1960-12-12.transition-and-staff-cabinet); look in Rusk's writing.
- Rusk as chairman of the Scarsdale Democratic campaign committee: no year (CQ, 233).
- "What's Ahead" (ii) gives S 204 for the Mar. 1-2 educational television hearing; S 204 is Magnuson's equal-time bill (219): Senate Commerce's calendar.
- CQ prints "Manatose" for Manatos (250), "Quinauelt" for Quinault (256), Louisville twice in the 25 areas (259); S 477 and H.R. 2894 are each printed for two bills (255-258).
- Page iv counts 49 executives sentenced in the price-fixing, p. 259 counts 45 (cal.1961-02-06.court).
- *New York Times*, not read: Rusk's statement of Feb. 6 on tyranny in Latin America (cal.1961-02-06.latin-america); the New Orleans family of late January (cal.1961-01-30.desegregation-schools); Goldberg's tour of Feb. 10-12 (cal.1961-02-10.jobs-and-wages-5).
## CQ Weekly Report, Feb. 17, 1961 (cq-1961-02-17, two Sonnet readers, merged Dec. 24, 2026)
- The judgeship letters and Justice's draft bill (CQ, 263): set Public Papers 1961 beside CQ (cal.1961-02-10.court; CQ, 263, dates the letters Feb. 10, its text, 296, Feb. 9).
- The Senate Foreign Relations hearings on the OECD convention, Feb. 14-15: the printed record, for the days Hight and McCoy testified (cal.1961-02-15.trade, cal.1961-02-15.trade-3).
- The House Elections Subcommittee's testimony of Feb. 21 on Indiana's 5th District (CQ, 278).
- Arizona's 2d District: filing to Feb. 24, primary Mar. 7, election May 2 (CQ, 278).
- Public Papers, Kennedy, 1961, not read: the Conference Board speech, the news conference of Feb. 15 and the "Other Statements" (CQ, 291-296).
- Whether the "Dr. Fry" of CQ, 295, is Franklin Clark Fry: CQ does not say (cal.1961-02-01.foreign-aid-2).
- The sources of the Louisiana house suggestion (CQ, 280) and of Roy Wilkins's Jan. 1 statement (CQ, 283): CQ does not name them.
## CQ Weekly Report, Feb. 24, 1961 (cq-1961-02-24, two Sonnet readers, merged Dec. 24, 2026)
- S. Rept. 48 (Senate Commerce, Feb. 16, 1961; cal.1961-02-16.economy-gold-6) and H. Rept. 1799 (Ways and Means, June 13, 1960; cal.1960-06-13.medicare), quoted by CQ: not read.
- The Social Security trustees' 21st annual report, Jan. 18, 1961 (cal.1961-01-18.social-security): not read.
- The Federal Register, not read: the textile committee, the order for the labor-management committee and the Executive orders of Feb. 10 and 17 (cal.1961-02-16.trade, cal.1961-02-16.jobs-and-wages, cal.1961-02-10.transition-and-staff, cal.1961-02-17.jobs-and-wages-airlines).
- CQ's printing in the bill lists: HR 4220 out of number order (328), HR 4462 dated 2/16/60 (331), HR 4277 dated Feb. 12, a Sunday (336), HR 4435 and HR 4430 with days their numbers do not fit (337, 343), HR 4473 listed twice (340).
## CQ Weekly Report, Mar. 3, 1961 (cq-1961-03-03, two Sonnet readers, merged Dec. 24, 2026)
- Records named and not read: S. Rept. 55, H. Repts. 27, 28 and 29, the opinions in *Wilkinson* and *Braden* (Feb. 27, 1961), the Public Papers texts of the Feb. 28 and Mar. 1 messages and news conference.
- H. Doc. 49 (the Interstate estimate of Jan. 12, cal.1961-01-12.transportation) and H. Doc. 54 (cal.1961-01-13.transportation: whether it puts 8 percent of the program's benefits with non-users, CQ, 366): not read.
- CQ Almanac 1960, 680, for the dates in 1960 of the lobby registrations (cal.1960.lobbying-5): not read.
- CQ counts 21 lobby registrations made public Feb. 17-27; its pages name 20 (353-354).
- The box score marks House judgeship hearings completed; page 345 has them begun Mar. 1 (congress/boxscores/1961-03-03.yaml).
- The number of the administration school bill against Morse's S. 1021 of Feb. 20 (cal.1961-02-27.school-aid): the Congressional Record, Feb. 20 and 28.
## CQ Weekly Report, Mar. 10, 1961 (cq-1961-03-10, two Sonnet readers, merged Dec. 24, 2026)
### Sources to fetch or find
- cal.1961-03-03.trade-2: the Senate Internal Security Subcommittee's print of Mar. 3 on the machine tool license.
- cal.1961-03-06.economy: the Council of Economic Advisers' 56-page report, in the Joint Economic Committee hearings.
- The entries from p. 401 on (Feb. 23 to Mar. 6): 1961 Pub. Papers for those days and the Feb. 24 letters; the Federal Register for Exec. Orders 10922 and 10923 and the proclamations of Feb. 26 and Mar. 6.
- cal.1960-07-21.labor: the court of appeals ruling of July 21, 1960, on the Teamster monitors.
### Dates and facts not settled
- cal.1961-02-21.defense-9: the Permanent Investigations hearings on MSTS; officials still to be called.
- cal.1961-03-02.confirmations: the date of Patterson's endorsement of Kennedy.
## FRUS of June 14-15, 1967 (frus-1967-06-9, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1967-06-9-sonnet.md)
- Records named in the notes, not printed, registered as witnesses, unread: State, Oslo, Tel Aviv, Tunis, Tripoli, Kuwait, Warsaw, Bucharest and USUN telegrams; the Kitchen-Killick memorandum; the Bundy and Rostow memorandums of June 14 (entries of June 6 to July 15, 1967).
- FRUS 1964-68, XVII, 430-435: the Johnson-Maurer memorandum of conversation, June 26.
- cal.1967-06-14.vietnam: Pike, *The Bunker Papers*, 45-51, Bunker's seventh weekly telegram in full (FRUS V, doc. 200).
- cal.1967-06-17.intelligence: *Corona: America's First Satellite Program* (CIA, 1995), 289-297, the June 17-22 photography report.
- cal.1967-06-17.foreign-aid: *American Foreign Policy: Current Documents, 1967*, 134-135; Department of State *Bulletin*, Dec. 25, 1967, 874.
- cal.1967-06-13.middle-east-six-day-war-aftermath-30: Department of State *Bulletin*, July 3, 1967, 5-9, Goldberg's June 13 statement.
## FRUS of June 16, 1967 (frus-1967-06-10, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1967-06-10-sonnet.md)
- cal.1967-06-15.vietnam-2: Carver's briefing record for the President's Foreign Intelligence Advisory Board (CIA, Executive Registry, Job 80-R01580R, PFIAB 14; FRUS V doc. 204 n.1) unread; the day rests on "The previous day".
- Washington to Saigon 212155, June 16, read only in FRUS's summary (V doc. 205 n.7).
- XIX doc. 301 is part 2 of 3 of the Rusk-Dobrynin talk of June 16; parts 1 and 3 are not in this list.
- XIX doc. 304 n.2: SecDef telegram 7852, June 15, not found.
- XXXI doc. 438: whether Anderson met the Panamanians on June 19, and when Rostow telephoned him after June 17.
## FRUS of June 21-22, 1967 (frus-1967-06-12, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1967-06-12-sonnet.md)
- Records named in the notes and not read are registered as witnesses (DIA memorandum of June 13, Paris 20454, USUN 5844 and 5848, State 213238 and 212867, Jidda 5319, 5467 and 5496, Tripoli 175, JCSM-780-66, Lang's memorandum, the Jan. 7, 1964 guidelines).
- Rostow's covering memoranda to the President (FRUS V doc. 215 n.1; XIV doc. 226 n.2) and Denney's memorandum (XIX doc. 311 n.2): Johnson Library, unread.
- cal.1967-06-21.vietnam-pacification: Pike, *The Bunker Papers*, 52-59, prints Bunker's eighth weekly telegram in full.
- cal.1967-06-07.middle-east-six-day-war-4: June 6 or June 7 for the Special Committee's establishment (XIV doc. 222 n.1).
## FRUS of June 17-20, 1967 (frus-1967-06-11, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1967-06-11-sonnet.md)
- cal.1967-06-16.middle-east-six-day-war-aftermath-4 and cal.1967-06-16.soviet-union-5: the memoranda of the June 16 Rusk-Dobrynin and Thompson-Dobrynin talks, RG 59, POL 27 VIET S and POL 7 USSR (FRUS V doc. 206 n.2).
- cal.1967-06-17.middle-east-dimona: the Control Group's second paper, "The Arms Supply Question and the UN", not printed (XIX doc. 305 n.1).
- cal.1967-06-17.middle-east-dimona-6: XIX doc. 305, para. 6, "with substantial progress" as printed; check the original for "without".
- cal.1967-06-17.middle-east-six-day-war-aftermath-4: who "Shamaz" is, and which foreign ministers Anderson's consensus means (XIX doc. 306).
- cal.1967-06-17.middle-east-six-day-war: the Israeli court of inquiry's full translated record, and the spelling of Shimgar (XIX doc. 307).
- cal.1967-05-25.trade and cal.1967-06-13.trade: telegrams 202165 (May 25) and 212564 (June 13) to Tokyo, read only as FRUS summarizes them (VIII docs. 365 n.5, 366 n.2).
## FRUS of June 23-28, 1967 (frus-1967-06-13, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1967-06-13-sonnet.md)
- Unread records named in the footnotes, registered as witnesses: Cooper's memoranda of June 16 and 22; USUN telegram 5848; Jidda 5467 and 5495; Manila 12912; Bonn 15093; State 213850 and 214217; the CIA memorandum of June 14 on Bolivia; the Navy court's Proceedings on the *Liberty*; the recording of Johnson to Eisenhower, June 25.
- Not found: Strauss's memorandum of July 31; Rusk's letter to Brandt.
- Helms to Rostow (FRUS X doc. 182) is not declassified.
## FRUS of June 27-28, 1967 (frus-1967-06-14, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1967-06-14-sonnet.md)
- cal.1967-06-27.defense: the 14 annexes of IX doc. 344, XIX docs. 320-321, IX doc. 307 n.2 and the draft NSAM not read.
- cal.1967-06-28.middle-east-yemen: Jidda telegrams 5520 and 5538 and State 214082 (XXI doc. 451 nn.3-5) cited, not summarized; unread.
- cal.1967-06-27.jordan-6 and jordan-7: the Rostow and Bundy memoranda of June 27 on the Hussein visit, quoted in XIX doc. 329 n.2, unread in the originals.
- cal.1967-06-28.vietnam-diplomacy-2: the memorandum of the Johnson-Bhumibol talk, June 27 (V doc. 221 n.2), unread.
- cal.1967-06-27.indonesia-3: the memorandum of the Widjojo conversation, June 27 (XXVI doc. 235 n.4), unread.
- cal.1967-06-27.oil-6: which Brunet spoke to the Embassy (XXXIV doc. 250).
## FRUS of June 29-30, 1967 (frus-1967-06-15, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1967-06-15-sonnet.md)
- V, 227, n.7: Bundy's two memoranda of June 29 on the Pell conversation are not printed; cal.1967-06-29.vietnam-congress.
- V, 227, n.4: the INR briefing note of June 29 on Pham Binh, and the Indonesian talks opened May 25 (POL 27-14 VIET), not read.
- XXVII, 350: the Clifford-Taylor report of Aug. 5 is printed in part in FRUS 1964-68, V, doc. 270 (cal.1967-08-05.vietnam); the Thai troops passage not compared.
- XIX, 333: the day of Dayan's long press conference is to be found.
- XXII, 214: the day of the Shah's recent visit to Ankara is to be found.
- XXXIV, 252: the New York Times article on resumed aid to Israel (about June 25-26) and Wilson's explanation in Parliament not read.
- XXIX pt. 2, 86, n.2: the transcript of the Aug. 22-23 Bonins discussion (POL 23 JAPAN-US) not read.
- XXXIV, 253: whether Maziq put the oil-destinations policy to King Idris on June 27.
## FRUS of July 1-6, 1967 (frus-1967-07-1, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1967-07-1-sonnet.md)
- XXVIII, 282 (JCSM-215-67): the Joint Chiefs' study behind the Prairie Fire guerrilla proposal not read.
- Department of State *Bulletin*, July 24, 1967, p. 112: Goldberg's statement on Jerusalem, released July 4, not read.
- XIX, 339: who "Guest" is, to whom a copy of the June 18 note was given.
- XIX, 338, n.4: which Israeli Minister of Justice and officials Barbour saw, and the day; telegram 3 from Tel Aviv not read.
- XXIII, 503: the names not declassified; the source's two reports on Tshombe's kidnapping not found.
- XXXI, 61, n.2: Bowdler's memorandum of the July 5 meeting on Cuban subversion not read.
## FRUS of July 7-10, 1967 (frus-1967-07-2, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1967-07-2-sonnet.md)
- XXVI, 236, para. 11 and n.5: Deptel 216750 (Document 235, not on the list read) on Scheveningen, which this page does not date; check a run reads it.
- XXXIV, 256, n.4: the Harris poll on the war of June 1967, not found by FRUS (cal.1967-07-10.middle-east-six-day-war-aftermath-4).
- XXVIII, 297, n.2: no other record of the July 8 briefing on Laos and Cambodia has been found (cal.1967-07-10.laos).
- XXIII, 517, n.4: American Foreign Policy: Current Documents, 1967, 250, for the text of Resolution 239 (cal.1967-07-10.united-nations).
## FRUS of July 22-25, 1967 (frus-1967-07-7, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1967-07-7-sonnet.md)
- The telegrams and memoranda the footnotes cite and do not print are registered as witnesses not read and stand behind "To check:" on their entries.
- *The New York Times*, July 22 (Eisenhower's circular) and about July 24 (the story on the Senators' testimony on Iran, which Meyer expects).
- The record of a Johnson-Barbour talk of July 24 (XIX doc. 388 n.2: none found) and of the President's visit with Ginsburg and Feinberg of July 25 (XIX doc. 391: none found).
- The peak of "80 per month last fall" for Aden incidents (XXI doc. 99) sits oddly beside 376 in April.
- The CINCPAC telegram's time group (200137Z) is July 19 in Honolulu; the volume says July 20.
- "Rashad" (XXI doc. 454) is taken as Rashad Pharaon.
## FRUS of July 11-12, 1967 (frus-1967-07-3, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1967-07-3-sonnet.md)
- Unprinted records named in the footnotes are registered as witnesses not read.
- The Bunker Papers, pp. 78-85, print telegram 893 (V, 237) in full, with the passage FRUS omits.
- Printed FRUS documents named and not on this list: V, 224 and 232; XVI, 294; XIX, 344.
- UN documents A/L.528 and revisions; the Weekly Digest of the Soviet Press, July 26, 1967, p. 20.
- XVI, 295 dates the TASS statement on Cyprus July 4; its footnote 2 says July 5.
- XIX, 349 is dated July 12, 1200Z, but was received July 11; the volume says the date is wrong.
- V, 237: the day of the luncheon for Katzenbach and of Minh's supporters' request.
- Who "Safran" is (XIX, 349); the Congolese Interior Minister's name (XXIII, 521).
- The places of several acts the documents leave unplaced (marked "Check: the place").
## FRUS of July 13-15, 1967 (frus-1967-07-4, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1967-07-4-sonnet.md)
- Unprinted records named in the footnotes are registered as witnesses: among them Johnson's message of July 6 to Wilson (XII doc. 273 n.2; cal.1967-07-06.middle-east-six-day-war-aftermath-4), Watson's letter of June 14 to Kohler (XIII doc. 260 n.2, not found; cal.1967-06-14.europe-and-the-alliance-4), State 4217 (XIX doc. 359 n.3, not found; cal.1967-07-10.middle-east-six-day-war-aftermath-8).
- XIX doc. 361, sections II-VII of the CIA memorandum, and the appendices to JCSM-397-67 (XXIV doc. 338): not printed.
- Department of State Bulletin, July 31, 1967, 148-151: the statement on Jerusalem, Resolution 2254 and Goldberg's statement of July 14 (cal.1967-07-14.middle-east).
- Which Prime Minister negotiates through U.N. agencies (XIX doc. 367; cal.1967-07-15.middle-east-six-day-war-aftermath-4).
- Tom Johnson's notes of the July 13 NSC meeting, not read (XXIV doc. 225 n.1; cal.1967-07-13.africa).
## FRUS of July 16-18, 1967 (frus-1967-07-5, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1967-07-5-sonnet.md)
- The notes the documents cite and do not print are registered as witnesses not read: Tripoli telegram 185, USUN circular 242, Embtel 523 from Bonn, London telegram 496, Bundy to the President of July 17, Katzenbach to Humphrey of July 26, the transmittals of Hoopes and Holmes, the Rostow-Rusk call record and Rostow to the President of July 20; with Ankara telegrams 216 and 290 and Wriggins to Rostow and Bundy of July 16.
- XIX doc. 370 n.2, the Jordan Scenario paper, not found.
- XXVIII doc. 299 n.2, State 208755 (Kirnassovsky's remark), not found.
- Checks left open are on the entries: the White Paper's release, the day of the House committee vote on Adair's amendment, the garbled name in XIX doc. 375, the Ambassadors not named in XIX docs. 370 and 371.
## FRUS of July 26-28, 1967 (frus-1967-07-8, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1967-07-8-sonnet.md)
- The records under "To check" in the entries are not held; they are witnesses not read.
- XXIII, doc. 530 says nothing of Bukavu: when the mercenaries took it (cal.1967-07-29.congo).
- XXX, doc. 274: the day of the Rusk-Dobrynin lunch on China, headed July 27, taken as July 24.
- XXXIII, doc. 123 against XXXII, doc. 364: whether the senior interdepartmental group met July 27 or 28.
- XIX, doc. 393: whether Hussein went to Tehran that weekend.
## FRUS of July 19-21, 1967 (frus-1967-07-6, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1967-07-6-sonnet.md)
- Mosher and Harr, *Programming Systems and Foreign Affairs Leadership*, 181-184 (no card): Schelling and Katzenbach (XXXIII doc. 122 n.2).
- FRUS 1964-68, XVIII, doc. 246 n.2: the Israeli talks of Oct. 12-13, 1965; FRUS 1961-63, XVIII, docs. 359-360: the 1963 talks (XIX doc. 381 nn.2-3).
- Records cited and not seen are in "To check:" on the entries.
## FRUS of July 29-31, 1967 (frus-1967-07-9, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1967-07-9-sonnet.md)
- Gaud's memorandum on the Senate Foreign Relations Committee's cuts, "not further identified" (IX, doc. 66 n.3; cal.1967-07-29.foreign-aid-8): Johnson Library, NSF, Subject File, Foreign Aid.
- Sullivan's telegram 433 (XXVIII, doc. 301) and the third message Bundy's complaint covers, not identified (XXVIII, doc. 302 n.3; cal.1967-07-27.laos).
- State telegram 135828, which the country team in Taipei answers, not dated by XXX, doc. 276 (see XXX, doc. 242 n.2 and doc. 266; cal.1967-07-31.taiwan).
- The nine pages of the CIA report on Vang Pao's forces not printed (XXVIII, doc. 303; cal.1967-07-29.laos-6).
- No record of the Aug. 1 luncheon found by FRUS: Tom Johnson's and Christian's notes (cal.1967-08-01.middle-east-six-day-war-aftermath-2).
- Eshkol's letter of June 5 to Johnson itself (quoted in XIX, doc. 396; cal.1967-06-05.middle-east-six-day-war-51).
## Witcover, White Knight, pp. 234-285 (b18-white-knight-3, merged Dec. 24, 2026)
- Agnew's pride and loyalty, as his friends give them (p. 236): no source dates it.
- The first "dump Agnew" stories (p. 243) and the Spiro Agnew watch, sweat shirts, dolls and toys (p. 285): dated only to "later, as Vice-President" and "in time", no year. The reader of pp. 286 on, or the press.
- Days not given: the Ware resignation and the Maryland Democrats' suit (p. 238, and the suit's court and outcome); Agnew's San Francisco war-plan claim and Cleaver remarks (pp. 254, 262); the Fort Worth speech (p. 250); Matsunaga's floor speech (p. 258); the Staunton statement and the third *Times* editorial (pp. 274-275). The Congressional Record, the *Times* and the Baltimore *Sun* would give them.
- The *Times* items of Oct. 22 to Nov. 4 and Homan's Post story of Sept. 22 are registered as witnesses, not read.
## Rarick, California Rising, pp. 1-6, 113-254 (b18-rarick-1, merged Dec. 24, 2026; notes/book-checks/rarick-california-rising.md)
- Undated in the book, the oral histories to date them: Brown's "Damned attractive fellow" of Kennedy to Bart Lytton (p. 190); Ribicoff's question at a San Francisco dinner (p. 203); the stair-stepped water price with a surcharge on big landowners (p. 226); Abbott Goldberg on water and birth control (p. 227).
- Sacramento, Bakersfield and San Francisco newspapers, Brown's diary, news conference transcripts and the UC and Brown papers named in the notes: not read (witness rows, `open`).
- The day of the Master Plan special session's opening (1960): 1960 First Extraordinary Session journals.
- The Journal of the Senate for the Mar. 9-10 vote on the abolition bill (cal.1960-03-10.crime-and-hijacking-chessman).
- cal.1960-05-15.states-and-cities: whether the Western Governors' Conference met at Olympia or Bainbridge Island.
## HoSang, *Racial Propositions* (b18-hosang, merged Dec. 24, 2026)
- cal.1960.open-housing-5, cal.1968.desegregation-schools-3: the years, and the Richmond and Pasadena opposition; look in the school boards' records.
- cal.1966.elections-1966-21: the year and occasion of Reagan's South Carolina remark; Boyarsky, *Rise of Ronald Reagan*, 205.
- [[w.hosang-racial-propositions]], 24-37 and parts of 105-129: searched, not read.
## Ambrose, Nixon, vol. 2, pp. 11-132 (b18-ambrose-2, merged Dec. 24, 2026; notes/book-checks/ambrose-nixon.md)
- The Nixon Vice-Presidential Papers, Eisenhower Library, Seaton Papers and Mundt Papers items the notes name (registered as witnesses).
- Third reader: Cannon, *Reagan*, Ewald, *Eisenhower the President*, and Ambrose, *Nixon: The Education of a Politician*, have no card; registered as witnesses, not held (pp. 119-127 notes, p. 116 n.31).
- The letters and press items of the notes to chapters four to six are registered as witnesses, none read.
- cal.1966-02.elections-1966-2: Ambrose (vol. 2, 61) gives "They don't like me, but they tolerate me" without a date (cited on the entry).
- cal.1965.vietnam-2: the date and source of Johnson's San Francisco warning and Fulbright's "piss-ant country" (vol. 2, 78).
- cal.1965.vietnam-3: the date of Rusk's Munich likeness (vol. 2, 78).
- cal.1962-11-09.republican-party: Smathers on Nixon and Rebozo (p. 14); Hess's words (p. 14); Klein on the receiving lines (p. 15).
- cal.1963-10-31.antisubversion: the date of Otepka's refusal to clear Walt Rostow (p. 29); Gill, *The Ordeal of Otto Otepka*.
- cal.1967-12-20.elections-1968-nixon: the day and paper of Nixon's words on open housing (p. 124).
- cal.1968-01.elections-1968-nixon-4: the date of David Eisenhower's letter (p. 131).
- cal.1963-11.assassination-15: Marina Oswald's testimony, for the date; the calendar has nothing of it under April 1963.
## Ambrose, Nixon, vol. 2, pp. 133-245 (b18-ambrose-3, merged Dec. 24, 2026; notes/book-checks/ambrose-nixon.md)
- The New York Times issues, the Nixon-Davis and Eisenhower-Nixon letters, the Haldeman, Rostow and Finch interviews and the Hammond study cited in the notes of chapters 7 and 8: witness rows registered, none read. Entries cited at those notes.
- cal.1968-02-13 and cal.1968-03-11: Ambrose's 206,000 against the series' 205,000 (p. 144).
- cal.1961.robert-kennedy: vol. 2, 172, on the purpose of the Hughes-loan inquiry against vol. 1, 599; the dates of the IRS audit.
- cal.1968-03-04.vietnam: the day of Clifford's "more men, more bombs, and more killing" (p. 147); where to look: Clifford, Counsel to the President.
- Johnson's and Nixon's "I'm not going to be the first President to lose a war" (p. 231, also p. 195): the book gives no date, so it waits for a source that does; not yet read, the Public Papers and Nixon's speeches.
- Ambrose's vote figures (p. 220) differ from the official count; a Check is set.
- Ambrose puts the B'nai B'rith speech in Chicago (p. 188); a Check is set.
- p. 203: "four days after" Oct. 25 for the Texas speech against note 10's New York Times of Nov. 2; a Check is set.
- p. 209: the "fastest, loosest tongue" attack dated Oct. 23 against the series' Oct. 24; a Check is set.
- The newspaper issues, Johnson Library memoranda, Eisenhower Library letters and interviews of notes 672-675: registered, none read.
## Rarick, California Rising, pp. 255-384 (b18-rarick-2, merged Dec. 24, 2026; notes/book-checks/rarick-california-rising.md)
- cal.1964-02-05.california-4: the petitions' filing about Feb. 4 against HoSang's signature gathering from February and filing in March; where: Sacramento Bee, Feb. 5, 1964; the Secretary of State's certification.
- cal.1962-10.california: the note cited for the mid-October declaration is dated Jan. 7, 1962; where: San Francisco Chronicle, Jan. 7, 1962 and 1963.
- cal.1964-04-06.elections-1964-primaries: p. 280 n. 30 prints the tape's year as 1994, n. 32 gives Apr. 6, 1964; where: LBJ tape WH6404.03.
- cal.1963.consumers: the publication date of Mitford, The American Way of Death.
- Weinberg's "no one over thirty" (p. 299): no day or year; where: San Francisco Chronicle, late 1964.
- Undated: Brown's "married to a beautiful shrew" (p. 341); the Santa Barbara News-Press editor's Pulitzer (p. 342); Unruh's "President" and Yorty's "rather give a speech than eat" (p. 347); Ida Brown's Social Security filing (p. 353).
## Gellman, *The President and the Apprentice*, pp. 402-570 (b18-gellman-a, merged Dec. 24, 2026)
### A unit whose year is not given
- p. 492 (Roy Rubottom, oral history, JFD OH: Dulles and Herter compared) and p. 518 (Robert Cushman, oral history: the classified briefcases): the book gives no interview date. Find the dates of the interviews; p. 411's A. Philip Randolph oral history (LBJ Library) the same.
- p. 432: Squire Behrens's oral history (CCOH) on Knowland in 1958: no interview date.
- p. 533: Earl Mazo, returning to the Warsaw ghetto "several years later" than 1959, sees the monument built; the year of the return is for Mazo's own account (note 83).
## FRUS 1964-68, reading list 1965-01-3 (frus-1965-01-3-sonnet, merged Dec. 24, 2026; notes/book-checks/frus-1965-01-3-sonnet.md)
- cal.1965-01-14.jordan-2: the summary of Jan. 15 on Jordan's arms request is not attached in FRUS (XVIII, doc. 121, n.2); Jernegan to Rusk, Mar. 27, 1964, NSAM Files, Lot 72 D 316.
## FRUS documents of Jan. 15-19, 1965 (frus-1965-01-4, Sonnet reader, merged Dec. 23, 2026)
### West Germany
- Telegram 1989 to Bonn (Rusk's reply to McGhee) is noted "not found" (FRUS XV, 89, n.3).
### China
- JCSM-1013-64 (Dec. 3, 1964) and memorandum I-30032/64 (Dec. 11, 1964) are noted "not found" (FRUS XXX, 76, nn.2, 4).
### South Africa
- XXIV 600's Sections II and III and Part II are not printed.
### United Nations
- What U Thant said on Jan. 18: the line has only the morning newspaper's forecast; Public Papers of the Secretaries-General, U Thant, 1965-1967, 27-29.
### Indonesia
- FRUS XXXIII, 330 has the Moroccan Foreign Minister see Sisco "yesterday" in a memorandum of Jan. 18; XXIV 111 has it on Jan. 18.
### Soviet Union
- FRUS XXXIII, 328, n.2 dates Khrushchev's letter Dec. 31, 1964, evidently 1963 (entry cal.1964-01-18.testing-4).
### The merger's
- cal.1965-01-15.testing: that the Chagan shot is the test FRUS 1964-68, XI, doc. 62 reports as venting; the document names no site. AEC press release of Jan. 19; Seaborg, Journal, vol. 10, 73-75.
### Foreign (frus-1965-01-5, Dec. 23, 2026)
- cal.1965-01-14.congo: Leopoldville telegram 2695 of Jan. 14 is not read; FRUS 1964-68, XXIII, doc. 387 n.2.
### frus-1965-01-6 (Dec. 23, 2026)
#### Records not reached
- cal.1965-01-23.vietnam-air-war: Deptel 1508 (not found by the FRUS editors).
- cal.1965-01-26.berlin-and-vienna: CINCUSAREUR JCS 003943 J 3, not found.
- cal.1964-09-24.berlin-and-vienna: McGhee's letter to Thompson, not found.
- cal.1965-01-26.indonesia: the 12-page body of Special Memorandum 4-65, not printed.
- cal.1964-12-18.civil-rights-the-executive-2: Powell's letter (Office Files of John Macy, Box 693), not found.
- cal.1965-01-25.soviet-union-un: the draft of Stevenson's speech, not found.
- XXXIII, doc. 21: the parts on the Peace Corps, HHFA and HEW, which the editors do not print (no copy read).
#### Entries to watch
- cal.1964-06.indonesia: the Tokyo meeting's days and parties.
- cal.1964.laos-4: the day and form of Khrushchev's indication on the co-chairmanship.
- FRUS 1964–68, XV, doc. 68 (McGhee's telegram 870 against the helicopter flights, cited by doc. 92 n.3): its day; not in the calendar.
- cal.1965-01-22.congo: whether it is the talk McCone recorded Jan. 23 (XXIII, doc. 390).
- cal.1965-01-26.vietnam-saigon: whether the Huế evacuation took place.
## FRUS 1964-68, reading list 1965-01-7 (frus-1965-01-7-sonnet, merged Dec. 24, 2026; notes/book-checks/frus-1965-01-7-sonnet.md)
- cal.1965-01-30.indonesia: Johnson's letter to Wilson on a Sukarno visit (FRUS 1964-68, XXVI, doc. 102), not read.
- cal.1965-01-27.greece: FRUS 1964-68, XVI, doc. 173 n.2 has Tsirimokos at Interior from February 1964, at odds with the telegram of Jan. 21, 1965; a Greek record for the day.
- cal.1965-01-28.morocco: which Benhima (the telegram has him leaving New York); the persons list of FRUS XXIV.
- cal.1965-01-29.congo: the Burundi king and premiers Tshombe means are not named (FRUS 1964-68, XXIII, doc. 393).
## FRUS 1964-68, reading list 1965-02-1 (frus-1965-02-1-sonnet, merged Dec. 24, 2026; notes/book-checks/frus-1965-02-1-sonnet.md)
- `cal.1965-02-01.cyprus`: the form of the name "Satouchin" and the days of the Bernardes and Makarios talks (XVI, 174).
- `cal.1965-02-01.soviet-union`: XI, 68 and XIV, 90 differ on "concepts which have been/have not been in the field of view earlier"; the Russian text has not been read.
- `cal.1965-02-02.soviet-union`: McGeorge Bundy's covering memorandum of Feb. 2 (XIV, 89 n.4; 90 n.1) has not been read.
- `cal.1965-02-04.vietnam-saigon`: II, 68 (the contacts' results) is cited and not read here.
- `cal.1965-02-03.testing`: XI, 70 (the aide-mémoire's final text) is cited and not read here.
- `cal.1965-02-01.jordan`: whether Talbot saw Hussein as planned; what Vance's "A-3 planes" are (XVIII, 130).
- `cal.1965-02-02.latin-america-dominican-republic-3`: whether Mann's meeting of Feb. 10 on Bosch was held (XXXII, 18).
- `cal.1965-02-01.congo`: the parties to the station's meeting are not declassified (XXIII, 394).
## FRUS 1964-68, reading list 1965-02-2 (frus-1965-02-2-sonnet, merged Dec. 24, 2026; notes/book-checks/frus-1965-02-2-sonnet.md)
- `cal.1965-01-26.vietnam-7`: U.S. Intelligence Board memorandum D-24.7/1 of Jan. 26 (XXVIII, 165 n.2; not found).
- `cal.1964-12-18.middle-east-dimona`: the Acting Secretary's request of Dec. 18, 1964, on IAEA safeguards (XVIII, 136 n.3; not found).
- XVIII, 139 n.3: Talbot's talking points (not found).
- `cal.1965-01-20.european-community`: the New York Times international edition of Jan. 20, 1965 (XIII, 73), not read.
- `cal.1965-02-01.middle-east-yemen`: telegram 304 from Taiz, Feb. 1 (XXI, 359 n.2), not read.
## FRUS 1964-68, reading list 1965-02-3 (frus-1965-02-3-sonnet, merged Dec. 24, 2026; notes/book-checks/frus-1965-02-3-sonnet.md)
- Eshkol's letter to Johnson on the Jordan arms offer (XVIII, doc. 140, "see footnote 3, Document 137"): day not given in the documents read; perhaps the message of `cal.1965-02-05.jordan-10`. Look in XVIII, doc. 137 n.3. Entry `cal.1965-02-07.jordan-11`.
- The handwritten "omit" and "not good point" marks on the memorandum of Humphrey's talk with Mansholt (VIII, doc. 276 nn.4-5): neither the hand nor the day is given. Herter Papers, box 14. Entry `cal.1965-02-09.trade-3`.
- Erhard's letter to Johnson (XV, doc. 93; cited by doc. 94 n.2): day not given in this list. Entry `cal.1965-02-09.west-germany`.
- The day of Burnham's meeting with Greenwood in London (XXXII, doc. 404 n.2): told in `cal.1965-02-03.latin-america-british-guiana` with a "Check:".
## FRUS 1964-68, reading list 1965-02-4 (frus-1965-02-4-sonnet, merged Dec. 24, 2026; notes/book-checks/frus-1965-02-4-sonnet.md)
- FRUS 1964-68 documents these cite, not read here: II, 32, 55, 61, 91, 93, 100, 171; VIII, 45; XI, 69, 76; XXVI, 96; XXXIII, 33; FRUS 1961-63, XXI, 309.
- `cal.1965-02-10.europe-and-the-alliance`: Wilson, *The Labour Government*, 79-80, and the London transcript of the call (II, 103 n.1).
- `cal.1965-02-12.transition-and-staff-3`: Mosher and Harr, *Programming Systems and Foreign Affairs Leadership*, 54-55, 68-75 (XXXIII, 22 n.6).
- `cal.1965-11-19.testing`: Seaborg, *Stemming the Tide*, 225 (XI, 70 n.5).
- Identifications to check: "Sakarauchi" (IX, 251); "Vien" and "Pham Quan Dan" (II, 105); "Cordmeyer, Jr.", tagged Cord Meyer (XXIII, 397); "Lauche", tagged Lausche (XXXIII, 337); "Adams", "Sayre", "Read" tagged as Robert W. Adams, Robert M. Sayre, Benjamin H. Read (XXXI, 26); "Galbraith" as Francis J. Galbraith (XXVI, 105).
## FRUS 1964-68, reading list 1965-02-5 (frus-1965-02-5-sonnet, merged Dec. 24, 2026; notes/book-checks/frus-1965-02-5-sonnet.md)
- Bruce Diaries, Feb. 13: passages FRUS omits as unrelated to Vietnam (II, doc. 114). Entries `cal.1965-02-13.vietnam-4`, `-5`.
- LBJ Library: McGeorge Bundy's handwritten notes of Feb. 15 (II, doc. 122 n.2); the Johnson-Bundy call of Feb. 14, Tape F65.06 (XVIII, doc. 150 n.2).
- State, Bundy Files, Lot 85 D 240: Cleveland to Rusk, Feb. 15 (II, doc. 118 n.4); the Defense paper on DRV compliance (II, doc. 125 n.2).
- William Bundy's 13-page memorandum of Feb. 16, attached but not printed (II, doc. 129 n.3).
- RG 59, PS 7-1 US-USSR/Landerman (XIV, doc. 94 n.4). Entry `cal.1965-02-04.soviet-union-consular`.
- Telegram 437 from Amman, Feb. 8, the longer report of the Feb. 7 talk (XVIII, doc. 141 n.4). Entry `cal.1965-02-07.jordan-6`.
## FRUS of Apr. 10-13, 1964 (frus-1964-04-4, merged Dec. 24, 2026)
- SEATO: no observers attended the Council's last meeting, at Paris (FRUS 1964–68, XXVII, doc. 46); the day of the Paris meeting wants a record of it.
- The record of the Rusk–Couve discussion of October 1963 (FRUS 1964–68, I, doc. 113 n.2), Department of State, Secretary's Memoranda of Conversation, Lot 65 D 330: the day (cal.1963-10.vietnam-diplomacy).
- *American Foreign Policy: Current Documents, 1964*, 835–839 (FRUS 1964–68, XII, doc. 29 n.2): Rusk's SEATO statement and the communiqué (cal.1964-04-13.vietnam-diplomacy).
- Turkey's abrogation of the 1930 treaty and Makarios's denunciation of the alliance treaties: the days (cal.1964-04-10.cyprus-7, -8).
## FRUS of Apr. 14-16, 1964 (frus-1964-04-5, merged Dec. 24, 2026)
- cal.1964-04-16.cyprus: the attaché's airgram C-84, not found (FRUS XVI, doc. 34 n.2).
- cal.1964-04-16.trade: the list of items attached to the NSC record, not found (FRUS IX, doc. 154 n.3).
- cal.1964-04-08.portugal: the texts of Johnson's and Garin's remarks, not found (FRUS XII, doc. 150 n.4).
- cal.1964-04-16.vietnam-6: no record found of the Apr. 18 meeting with McNamara (FRUS I, doc. 117 n.4).
- cal.1963-03-20.intelligence: the year of Bundy's memorandum (FRUS X, doc. 27 prints 1963 beside a March 12 memorandum of 1964).
## FRUS of Apr. 17-20, 1964 (frus-1964-04-6, merged Dec. 24, 2026)
- cal.1963-11-04.berlin-and-vienna: East German stops of American truck convoys on Nov. 1 and 5, 1963 (FRUS 1964–68, XV, doc. 27 n.3) against the calendar's Nov. 4–5; *American Foreign Policy: Current Documents, 1963*, 548–555.
- cal.1964-04-19.laos-4: the separate instruction on the word to Hanoi and Peking, not found (FRUS XXVIII, doc. 24 n.3).
- cal.1964-04-17.indonesia: no record found of the meeting Forrestal proposed (FRUS XXVI, doc. 44 n.3).
## FRUS of Apr. 20-22, 1964 (frus-1964-04-7, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1964-04-7-sonnet.md)
#### National
- The records cited by FRUS and not read are rows of the witness file; the chief: Harriman to the President on Congo aid, Apr. 20 (cal.1964-04-20.congo); Rostow's memoranda of Apr. 17 and 30 on a Chinese nuclear capability (cal.1964-04-17.china-bomb, cal.1964-04-30.china-bomb); Cooper to Cline, Apr. 17.
- Who "Mr. Davis" of the German-initiative meeting (XV, doc. 28) and "Mr. Marshall" preparing a memorandum on Laos (XXVIII, doc. 32) are; who "RHD" is (XV, doc. 28 n.6).
#### Foreign
- Who "Salim" is, whose hostility to the Criddle proposals State names (XVIII, doc. 46): cal.1964-04-22.jordan.
- The Soviet note on Laos that Dobrynin dates Mar. 31, probably that of Mar. 25 (XXVIII, doc. 34).
- The days of the TASS statement on the German initiative and of Bonn's reply (XV, doc. 28 n.4; told in cal.1964-04-21.berlin-and-vienna-3): Current Digest of the Soviet Press, 1964, XVI, no. 10; Europa Archiv, 1964, II, 251-258.
## FRUS of Apr. 23-24, 1964 (frus-1964-04-8, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1964-04-8-sonnet.md)
#### National
- The unprinted records cited by these documents stand under "To check:" and in the witness rows.
- cal.1964-04-23.latin-america-haiti-2: the malaria program's "approximately $1.5 per year" (FRUS XXXII, doc. 329), presumably $1.5 million.
- cal.1964-04-24.india-2: who "General Adams" is (FRUS XXV, doc. 38).
- cal.1964-04-24.france-4: which "Mr. Adams" of ARA (FRUS XII, doc. 31), taken as Robert W. Adams.
#### Foreign
- cal.1964-04-24.vietnam-saigon-5: the full name of Huan, of the Council of Notables (FRUS I, doc. 125).
## FRUS of Apr. 25-28, 1964 (frus-1964-04-9, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1964-04-9-sonnet.md)
#### National
- cal.1964-04-28.burma-3: who "Ambassador Keyes" is, and the day of the resignation (FRUS XXVII, doc. 97).
- Telegrams 1163 and 1169 from Vientiane and 889 to Vientiane (implementation measures): the days (FRUS 1964–68, XXVIII, doc. 36 and n.2).
- cal.1962-10-18.middle-east-yemen: to read, FRUS 1961–63, XVIII, doc. 82.
- cal.1964-05-07.middle-east-yemen: to read, FRUS 1964–68, XXI, doc. 336; cal.1964-04-29.canada: XII, doc. 319; cal.1964-04-28.vietnam-4: I, doc. 122.
- cal.1964-04-22.vietnam-12: Public Papers 1963–64, pp. 519–20, Johnson's account on Apr. 23 of the breakfast (the reductions in nuclear materials).
## FRUS of Apr. 29-30, 1964 (frus-1964-04-10, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1964-04-10-sonnet.md)
#### Foreign
- cal.1964-04-30.vietnam-5: Johnson's telegram 1791 to Lodge, Apr. 28 (FRUS 1964–68, I, doc. 129), which doc. 132 answers: no entry cites it.
- cal.1964-06-18.transition-and-staff-nsc: Bromley K. Smith, *Organizational History of the National Security Council during the Kennedy and Johnson Administrations* (1988), cited by FRUS 1964–68, XXXIII, doc. 147.
## FRUS of May 1-4, 1964 (frus-1964-05-1, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1964-05-1-sonnet.md)
#### National
- Records the footnotes cite and do not print, in the witnesses with `read: false`: telegram 2110 from Saigon; A-47 from Baida; A-285, Embtels 1366 and 1462 from Bangkok; A-333, A-387 and 894 from Lisbon; Topol 1696; telegrams 2508 and 5140 (Nasser); the Stikker-McNamara memorandum of Mar. 18.
- McNamara's letter on NATO infrastructure and EUR's draft reply: not found (FRUS 1964–68, XIII, doc. 21 n.2).
- "Nazir" (cal.1964-05-01.oil) and "Blitgen" (cal.1964-05-02.europe-and-the-alliance, -3): untagged, the documents give the surname alone; the series holds nazir-hisham and blitgen-glenn-e, to be confirmed. "Mr. Johnson" at the May 2 NATO meeting: likely U. Alexis Johnson.
- Whether the Cabinet Committee met with the President on May 4, 1964 (cal.1964-05-01.economy-10; FRUS 1964–68, VIII, doc. 4).
- cal.1964-05-19.portugal: when the last F-86s left Guinea (the reader saw December).
## FRUS of May 5-6, 1964 (frus-1964-05-2, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1964-05-2-sonnet.md)
#### National
- Records the footnotes cite and do not print stand under "To check:" and, in the witnesses, unread; USUN telegram 3689 (Apr. 24), Cairo telegrams 2572 and 2586 and State telegram 744 to Tehran: FRUS gives little or none of their content.
- *American Foreign Policy: Current Documents, 1964*, 715-19 (cal.1964-04-09.middle-east-south-arabia, cal.1964-05-11.middle-east-south-arabia): not read.
- cal.1964-05-04.latin-america-chile-4: who FitzGerald and Gomez are (FRUS 1964-68, XXXI, doc. 254).
#### Foreign
- Castro's letter to the U.N. Secretary-General and Khrushchev's April letter (FRUS XI): texts and dates.
- cal.1964-05-06.latin-america-panama: the Panamanian Ambassador is not named.
- cal.1964-05-04.cyprus-5: Khrushchev in *Izvestiia*, May 4, 1964, on Cyprus: read the Russian text.
## FRUS of May 7-9, 1964 (frus-1964-05-3, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1964-05-3-sonnet.md)
#### Foreign
- cal.1964-05-07.egypt-4: the Ottawa speech of Douglas-Home that Nasser recalls (FRUS 1964–68, XXI, doc. 336): its day and words; look in the Prime Minister's February 1964 visit to Ottawa.
- cal.1964-05-07.egypt-2: Adzhubei's statement in Paris on surface-to-surface missiles (FRUS 1964–68, XVIII, doc. 52): its day; the Paris press of spring 1964.
- cal.1964-05-09.indonesia-2: the day of Adenauer's call to editors not to vilify Sukarno (FRUS 1964–68, XXVI, doc. 47).
- cal.1964-05-07.testing-3: the day of a Soviet visit to the McMurdo reactor (FRUS 1964–68, XI, doc. 27).
- cal.1964-05-07.united-nations-3: Barton's paper on a consolidated account (FRUS 1964–68, XXXIII, doc. 296 n.6, "not found").
## AAPD 1962, nos. 295-324 in part (aapd-1962-r31, merged Dec. 24, 2026; notes/book-checks/aapd-1962-r31-sonnet.md)
### Records to fetch
- The instruction itself on the Egyptian rockets, VS-Bd. 577: whether the line of doc. 316, 1395, is the telegram of July 27 (doc. 306) or an earlier circular (cal.1962-07.egypt).
- FRUS 1961-63, XIII, 435-438 (Rusk, July 19) and XV, 262-266 (Rusk and Dobrynin, Aug. 8), cited by the footnotes: read them against the entries.
### Points to verify
- No. 304, 1359 n.19, dates the Swedish, Austrian and Swiss applications Dec. 12 and 15, 1962, a misprint for 1961; check against the Bulletin of the EEC (cal.1961-12-15.european-community-5, cal.1961-12-15.european-community-2).
- The intelligence reports on Goercke, Pilz and Krug are undated (cal.1961-07-22.egypt); doc. 4, nn.74 and 76, may date them.
- Norstad on the submarine limit, Sept. 10, 1962 (doc. 402; cal.1962-09-10.europe-and-the-alliance-2).
## AAPD 1962, nos. 320-346 in part (aapd-1962-r13, merged Dec. 24, 2026; notes/book-checks/aapd-1962-r13-sonnet.md)
- `cal.1962-08.berlin-and-vienna` (armored carriers, August) may tell the same as `cal.1962-08-23.berlin-and-vienna-8` (marked "perhaps").
- `cal.1963-04-28.italy`: the AAPD (no. 346, 1497 n.20) gives Apr. 30; the days to be checked against the returns.
- The records the entries cite (B 12, B 150, VS-Bd. and the printed collections) are in the witness registry, none read.
## AAPD 1962, docs. 347-376 in part (aapd-1962-r14, merged Dec. 24, 2026; notes/book-checks/aapd-1962-r14-sonnet.md)
- AAPD (no. 358, 1541 n.7) dates the House's approval of the trade bill Sept. 13, a slip: the House passed it June 28, the Senate Sept. 19 (cal.1962-06-28.trade).
- Footnotes of this run tell units of other documents of the volume, which those documents' readers may tell again.
- DDF 1962, II, no. 67 and AAPD no. 347 record the talk of Sept. 6 and differ on the eleven Yellow River works: dams or power plants (cal.1962-09-06.france-7).
- Gavin's farewell call on de Gaulle: Sept. 19 (DDF) or 20 (AAPD's editors) (cal.1962-09-19.france-3).
## AAPD 1962, nos. 377-409 in part (aapd-1962-r15, merged Dec. 24, 2026; notes/book-checks/aapd-1962-r15-sonnet.md)
- `cal.1962-10-17.missile-crisis`: the Rusk-Gromyko dinner moved to Oct. 18 (AAPD no. 408, 1761 n.7; DDF II no. 141); Rusk's memoir has Oct. 17.
- Scheyven's report of Khrushchev's remarks (AAPD nos. 385 n.4, 398 n.4): its day is in Dok. 370 or 373, which this run did not read.
## AAPD 1962, nos. 410-431 in part (aapd-1962-r16, merged Dec. 24, 2026; notes/book-checks/aapd-1962-r16-sonnet.md)
- cal.1962-10-24.missile-crisis-3, cal.1962-10-25.missile-crisis-5 and the new entries of Oct. 26-28: FRUS 1961-63, XI, 180-81, 213, 233, 267, 276, as the editors cite it.
- cal.1962-10-22.missile-crisis-7: DoDiS, vol. 22, 232-33, the Swiss record of Rusk's talk with the neutral ambassadors.
- cal.1962-11-09.japan-2: DDF 1962, II, 382-97, Ikeda with de Gaulle, Pompidou and Couve de Murville.
- cal.1962-10-26.missile-crisis-diplomacy-9: DDF 1962, II, 335-36.
- The Dowling talk of Oct. 28: Osterheld, *Kanzlerjahre*, 151-53.
- The entries of May 24 and 28 on Matsumura and Yoshida: no. 347 of this volume (another run).
- Adenauer's letters of Oct. 31 and Nov. 1: *Briefe 1961-1963*, 177-79.
## AAPD 1962, nos. 434-440, 445-447, 450 (aapd-1962-r17, merged Dec. 24, 2026; notes/book-checks/aapd-1962-r17-sonnet.md)
- The new entries of this run, as the editors cite for their units, not read: *Frankfurter Allgemeine Zeitung*, Sept. 17 and 19, Oct. 30, Nov. 9, 1962.
- cal.1962-11-09.berlin-and-vienna-2 and its parts: Brandt, *Berliner Ausgabe*, III, 391-96.
- cal.1962-11-14.europe-and-the-alliance-7: Stikker, *Bausteine*, 448-50.
- cal.1962-11-12.west-germany-2: Adenauer, *Teegespräche 1961-1963*, 290.
- cal.1962-11-14.france: Adenauer, *Erinnerungen 1959-1963*, 23-28; FRUS 1958-60, IX (the Paris meeting of Dec. 1959).
## DDF 1962, II, nos. 149-153, 155-156, 161-174 (ddf-1962-2-r07, merged Dec. 23, 2026; notes/book-checks/ddf-1962-2-r07-sonnet.md)
- The French records the notes of these numbers name are witness rows, none read; the Dejean, Courcel, Alphand and Falaize telegrams are the chief ones.
- The consuls' note (II, 451 n.1, 455 n.2) and the Tirana minister's report on 1960-62 (459 n.1) are not printed here; their entries stand on "To check".
- DDF 1962, II, 411 n.2: the Évian texts are printed in *L'Année politique 1962*, 631-646.
- `cal.1962-11-28.china-leadership-2`: the DDF editors date Zhou's letter to Nehru Nov. 27 (II, 453 n.1); the Chinese records Nov. 28.
- II, 458 n.1: extracts of the Vlora speeches are in Tirana dispatch 366/EU of Dec. 3, not printed (`cal.1962-11-26.albania-2`).
- II, 460 n.3: whether Hoxha attacked Themistocles or Sophocles Venizelos (`cal.1962-11-26.albania-3`).
- `cal.1962-06-18.berlin-and-vienna-2` and its part: the DDF editors date the Rusk-Dobrynin talk June 19 (II, 418 n.4).
## AAPD 1962, nos. 451-475 in part (aapd-1962-r18, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/aapd-1962-r18-sonnet.md)
- No. 469, 2019 n.20: Khrushchev's remarks to Kroll, Udall and Pittermann are given only by reference (docs. 353, 370 n.69, 373 n.5), which belong to their readers.
- No. 469, 2023: Alsop's account of a false Soviet assurance to Kennedy before the crisis, which Grewe cites and Tyler confirms; the column is not given (`cal.1962-11-30.europe-and-the-alliance-6`).
- Notes of nos. 451-475: printed texts the editors give for wording (FRUS 1961-63, VI and XI; Kabinettsprotokolle 1962; AAPD 1963, I, doc. 11; Spaak, *Memoiren*) stand behind "To check:" on the entries concerned.
## FRUS of May 10-13, 1964 (frus-1964-05-4, Sonnet reader, merged Dec. 24, 2026; notes/book-checks/frus-1964-05-4-sonnet.md)
#### National
- cal.1964-05-13.foreign-aid-4: the NBC "Brinkley Journal" program on Salem, N.J., and its air date; NBC listings for 1964.
#### Foreign
- cal.1963-09.indonesia: the day of the Secretary-General's report on Sabah and Sarawak and its text; look in the United Nations record of Sept. 1963.
- cal.1963-12.west-germany: the day of the Paris meeting on Germany and who met; FRUS 1961-63, XV, doc. 245.
- cal.1963-04.space: Starbird's testimony, April 1963; the hearings of the House Military Operations Subcommittee on satellite communications.
## FRUS May 14-16, 1964 (frus-1964-05-5, merged Dec. 24, 2026)
- cal.1964-05-13.vietnam-saigon-6: the full name and diacritics of Maj. Dang Sy.
- cal.1964-05-14.vietnam: Sullivan's presence; the Daily Diary's May 14 list does not name Sullivan (doc. 154 n.1).
- FRUS I, docs. 153 and 154 footnotes date units (a May 13 Minh statement, a May 15 update), outside this list; check they are entered.
- cal.1964-05-18.west-germany: FRUS XV, doc. 41, on the Brandt meeting.
- Erhard's appeal to Johnson (Embtel 4100; FRUS XV, doc. 35): the day.
- cal.1964-05.west-germany: the day at The Hague of the four Foreign Ministers' agreement.
- cal.1964-05-11.west-germany-9: the communique, American Foreign Policy: Current Documents, 1964, 531-532.
- cal.1964-04-03.west-germany: Public Papers, 1964, I, 433-436, not read.
- cal.1964-05-16.vietnam-supplemental: the May 18 message, Current Documents, 1964, 970-972.
## Aitken, *Nixon: A Life*, chs. 13-16 (b18-aitken, merged Dec. 24, 2026; notes/book-checks/aitken-nixon.md)
- FO 371/148578, /148583, /148588 (British Embassy telegrams); Selwyn Lloyd papers Box 308; Nixon's Woodcliff Lake boxes 8, 14, 17, 18, 33, 38; Aitken's interviews. Not held.
- To date from another source: the Hills' win in New York's Court of Appeals (PDF 283); Johnson's quip on Humphrey taking a deep breath (PDF 316); Nixon's 1978 account of choosing Agnew and Maryland kickbacks (PDF 321, a later account).
- Nixon's first meeting with Agnew at 20 Broad Street (PDF 320) against the Gore reception (cal.1968-01.elections-1968-nixon-3): a Check written.

## Farrell, *Richard Nixon* (2017), pp. 260–350 (Dec. 24, 2026)

- Undated, apparently before 1960 (outside the span unless dated): p. 263, Nixon's drunken tirade on an airplane against Eisenhower (Lichenstein interview); Richardson on Nixon "literally shaking with tension" after Cabinet meetings (Richardson oral history, Nixon Library).
- The days of items dated only to 1960 from the notes' lists (Robinson's memorandum of Sept. 1 or 22; Nixon's memoranda to Finch of Apr. 14 and May 27; Finch to Nixon, Oct. 12; Robinson, Sept. 28; Hoffa's offer). Look: RNL.
- p. 280 and p. 626 n.: Gallup's 22 percent and its Nov. 4 and Nov. 7 figures, to check against Gallup's releases.
- p. 625 n., 630 n.: the WHSF-R and RNL files (Keyes to Haldeman; the *Six Crises* file) are unread. p. 631 n.: notes of the Sept. 28, 1961 campaign meeting (WHSF-R, Box 57), for "tailed and tapped". p. 632 n.: Jacqueline Kennedy's 1964 oral history; the Miller Center transcript of the Kennedy and Brown call of Nov. 7, 1962.
- The WHSF-R and WHSE-R files cited for Chennault, the Johnson tapes and FRUS 1964–1968, vol. 7, as cited, are unread.
- p. 320: Bay Tuyen and Ut Nho and five guards killed, against the entry's two military police (cal.1968-01-31.vietnam-tet-11, a Check).
- p. 349: the day of Wilson's remark; the ambassador (John Freeman) and the day of his appointment.
## DDF 1962, II, nos. 175-197 in part (ddf-1962-2-r08, merged Dec. 24, 2026; notes/book-checks/ddf-1962-2-r08-sonnet.md)
- The French records the notes name and do not print are witness rows, none read (closed archive).
- *L'Année politique 1962* is cited by these notes for the Franco-Algerian talks, Algerian immigration, the Congo, Berlin, the NATO session and the French elections; not held.
- II, 515 n.1: the Live Oak plan, D.D.F. 1960, I, no. 102 (for that volume's reader).
- `cal.1962-12-14.cuba-6`: whether the New York speech the DDF editors quote on Cuba is the Economic Club address (`cal.1962-12-14.economy`); 1962 Pub. Papers 875.
- `cal.1962-08-15.africa-algeria-morocco-9`: whether Jeanneney's Aug. 15 intervention (II, 487) is the dinner talk of II, no. 50 (`cal.1962-08-15.africa-algeria-morocco-5`).
## AAPD 1962, nos. 478-501 (aapd-1962-r19, merged Dec. 24, 2026)
- DzD IV/8, 1505-09: Khrushchev's letter of Dec. 24 to Adenauer in full ([[cal.1962-12-24.west-germany]]); DzD IV/8, 1498: the German text of the NATO communique.
- DDF 1962, II, 535-49 and 549-53: the French record of Rambouillet and the Home-Couve talk ([[cal.1962-12-16.britain]]).
- Adenauer, Briefe 1961-1963, 208-16: the letters to Kennedy (Dec. 24) and to Schroeder (Dec. 31) in full ([[cal.1962-12-24.west-germany-2]], [[cal.1962-12-31.west-germany]]).
- AAPD 1963, I, no. 12: Schroeder's Chequers talk of Jan. 8, 1963 ([[cal.1963-01-08.britain]]).

## DDF 1962, II, nos. 198-208 in part (ddf-1962-2-r09, merged Dec. 24, 2026; notes/book-checks/ddf-1962-2-r09-sonnet.md)

- No. 204 (II, 576-77, Delfra, Dec. 20) gives the hour of the association convention's initialling (12:30 p.m.) and Couve's initials: for [[cal.1962-12-20.european-community-3]].
- II, 581 n.4 gives Selwyn Lloyd as Chancellor in December 1962; Maudling held the office.
- II, 549: Macmillan is minuted as saying Eisenhower had the McMahon Act passed (the Act is of 1946).
- New Delhi telegram 1870 (cited for British and American moves on Kashmir) is a wrong reference by the editors: look in the French New Delhi series of early December 1962.

## DDF 1962, II, nos. 212-214, 217-218 (ddf-1962-2-r10, merged Dec. 24, 2026; notes/book-checks/ddf-1962-2-r10-sonnet.md)

- `cal.1962-12-29.europe-and-the-alliance-4`: General Taylor's book, which Kennedy cites (II, 606), is given no date or title by the source.
- `cal.1962-12-28.france`: Gallois's article in *Candide* and *Le Monde*, Dec. 28, 1962, p. 3 (the day of the article; which points are whose).
- `cal.1962-12-26.congo`: Mathu's step of Dec. 26, reported in Elisabethville telegrams the volume does not print (II, 592-93).
- `cal.1961-12-26.france`: the *Journal officiel* for law no. 61-1439 (the calendar has Dec. 26, the editors Dec. 25).
- `cal.1962-12-27.congo-2`: which Rhodesia the road of Vanderstraet's assassination was in.
- `cal.1962-12-22.congo-3`, `cal.1962-12-26.congo`: whether the American Sherry is George L. Sherry of the UN Secretariat (the page gives the surname and citizenship only).
## Black, *Richard M. Nixon: A Life in Full*, pp. 376-488 (b18-black-1, merged Dec. 24, 2026; notes/book-checks/black-richard-m-nixon.md)
- cal.1962.transition-and-staff-3: the book does not say which Schlesinger ran the Presidents' poll (the name tag follows "Kennedy confidant"); look for the 1962 poll's own publication (New York Times Magazine).
- Macmillan's comparison of the Kennedys to a medieval Italian clan taking over a town (421): the book gives no date; look for it in Macmillan's diaries or Horne.
- Black, 405, 424: the glosses written rest on the book's judgments; 443 on Kennedy and Warren joking cites note 70, not followed.
- cal.1966-10-12.republican-party: Eisenhower's letter to Robinson itself (Eisenhower Library).

## Wicker, *One of Us*, pp. 207-264 (b18-wicker-1, merged Dec. 24, 2026; notes/book-checks/wicker-one-of-us.md)

- cal.1960-09-27.elections-1960-debates-3: Wicker (229) puts himself with Lodge in New York at the first debate; Gellman and Ambrose put Lodge in Texas. Look: *New York Times*, Sept. 27, 1960.
- cal.1960.elections-1960-nixon-61: Stewart Alsop, *Nixon and Rockefeller* (1960), 148-49, 192-97, not held; no card.
- cal.1969-02-03.soviet-union: the President's Handwriting File, box 1, Feb. 3, 1969 (Nixon Records Center).
- Sources: William Ewald, *Eisenhower the President* (1981), cited by Wicker's chapter at notes 9, 21, 22, 25, 36; no card.

## FRUS reading list 1965-02, part 6 (frus-1965-02-6, merged Dec. 30, 2026; notes/book-checks/frus-1965-02-6-sonnet.md)

- XVIII, doc. 155, Rusk's memorandum to Johnson of Feb. 19 (doc. 153 n.2), not on the list: for [[cal.1965-02-18.middle-east]].
- *Public Papers* 1965, book II, p. 715 n.: the SST appropriation of Oct. 31, 1965 (P.L. 89-309); the calendar has no entry on supersonic transport for October-November 1965.
- IX, doc. 165 n.6 prints the writer of the Feb. 2 letter to Miller as "Buddy"; the original would settle whether it is Bundy ([[cal.1965-02-02.trade]]).
- XXXIV, doc. 324 n.2: London's telegram 3370 of Jan. 20 sets out the Foreign Office position, not given there.
- XXII, doc. 69: the Iranian Ambassador the Shah decides to discharge is not named ([[cal.1965-02-13.iran]]).
