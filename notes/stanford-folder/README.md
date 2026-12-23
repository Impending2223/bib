# The Stanford folder of press extracts

`https://web.stanford.edu/group/tomzgroup/pmwiki/uploads/`: the files behind a Stanford project's coding of disputes between states, open to anyone, 13,838 of them. Inventoried Dec. 21, 2026, at the owner's request, by `tools/survey/stanford_folder.py` (its STYLE notes give the file names' form and the source codes).

- `files.tsv`: every file, from the folder's own list: the dispute's number, the date and source its name gives, type, size. 3,910 are dated 1960 to 1970: ProQuest's newspapers 2,526; *Facts on File* 467; the London *Times* 288; *Keesing's* 212; FBIS 35; the rest books' pages and small sources. The dispute's number is that of the project's own list, which is not in the folder.
- `keesings-fbis-1960-70.tsv`: the 212 and the 35, each opened: its pages, whether it has a text layer, numbers that may be its printed pages, its first words.
- `keesings-articles.tsv`: the *Keesing's* files that name their article (a later digital print, with the volume, month, subject and first page).

The newspapers and *Facts on File* were downloaded and zipped (below), not read. The books' pages were not opened. A ProQuest file's name does not say which paper it is from. Of 30 drawn at random, all scans, 15 were the *New York Times*, 7 the *Washington Post*, 4 the *Los Angeles Times*, 3 the *Chicago Tribune* and 1 the *Guardian* or *Observer*. Of the other *Keesing's* files, 51 (87 pages) are scans with no text layer and about 65 are scans of the printed page; their subjects are not listed yet. The 35 of FBIS (51 pages) are scans with no text layer.

Fetch politely: one file at a time, a pause between two, no crawling (the folder lists itself). Pages read from a file here are cited as usual; the build links them once the file has its row in `sources/page-copies.yaml`.

## The copies in the owner's Drive

3,527 files, zipped, in the owner's shared folder: the 247 of *Keesing's* and FBIS since Dec. 21, 2026, the 3,280 newspapers and *Facts on File* since Dec. 22 (fetch by id: `notes/guide/reading-a-copy.md`). A cite links to Stanford's address, never to these.

- *Keesing's*, 1 to 7: `1x07HlA6zbrqhnejee_lLmzckP2u_Hlo1`, `1sNm7k1-haz3e0uIzNJIFzBvZ84f98Z-7`, `1yLt7AnvprDBXbd5v473YYuWDGvWBlLDc`, `1AUxKqBMheHI1VREtBAnkjLr_UFIKrdiZ`, `1ITeHUYspXoWMqGpep3pe1U_UHlN3CM6P`, `13N99NKYpKvuWuuxmrM8ELSeSK08Cm8I8`, `1_iR-Y_Nuya88CXbuUL4FJBuu_Efu9aEi`
- FBIS: `1dNe-xcOIBIR0glkYdMHdjd3S3tcU0DlH`
- ProQuest, 1 to 6 (2,526 files, by date: 1960-62, 1962-63, 1963-65, 1965-67, 1967-69, 1969-70): `1l3CSFJ9HtrJ-NTISepjeq6ETILEETuTD`, `15mzejyTzEL4ATLy2_IP8f0FE812Dy5Xm`, `1cXT-jhVU5v18rcg4frxM3-N5EIF4yInO`, `1fXgCzTmLIUz1yjeYTQY8D1fuTw0A5Ke4`, `16jKwRQlXpixRSSeL-9ZJoPY2zcPhrtBo`, `1Cgcr0mSj1M-sh4F6IazC5NMmnmN9YNUS`
- The London *Times*, 1 to 3 (287 files: 1960-62, 1962-65, 1965-70): `1LuOapw-2-2gW_eE4c5ZBdtpZSY2Pmqpv`, `1TGj9CHTcwrFvPlWj6q1NJROtF-4k55gy`, `1F8WHAj465KmE09wPBjq5fWLb1AKE1_YS`
- *Facts on File* (467 files, 1960-70): `17dLloohkuhkusWWNEJgwHhp7C9gByFLb`

In the ZIPs a space in a file's name is an underscore. One file is empty at Stanford and left out: `1002-1963-05-04-LT-b-GK.pdf`. 244 of the 3,280 have no text layer.
