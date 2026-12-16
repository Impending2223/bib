# OCR survey: *Zhonggong Zhongyang wenjian xuanji*, vol. 37 (May–Aug. 1961)

Made Dec. 16, 2026, by `tools/survey/ocr.py` (a job of the session). The copy and its pages are described in `notes/book-checks/zhonggong-zhongyang-wenjian-xuanji.md`.

## What was done

- The copy: Drive id `1i6RxM9a66DDCMpU0QWPkWUkOJ-ahyxq8`, 400 PDF pages, a Duxiu scan with no text layer. The text is PDF 16–399, printed pp. 1–384 (printed page = PDF page less 15).
- Every page was OCRed with tesseract 5.3.4 in simplified Chinese (`chi_sim`), each page rendered in grey at the scan's own resolution, 223 ppi. On a test page that resolution read better than 300 or 400 dpi.
- The text is on the Drive beside the copy: `第37册(1961年5月–8月) 中共中央文件选集(1949年10月–1966年5月) -- 中央档案馆,中共中央...ng ...出版社.ocr.txt`, Drive id `1VO_MenGZOAXYkJOan8X-wEirpmyZjx3A`, 609,011 bytes. It was fetched back from the Drive and matched the local file byte for byte.
- Each page stands under a line such as "==== PDF p. 50 | printed p. 35 ====". Of the 400 pages, 366 have the printed number read on the page, 26 have it inferred from the pages on both sides (marked "(inferred)"), and 8 have none ("printed p. ?": the cover and title pages, the first page of the editors' note, of the contents and of the text, and the scanner's last page).
- The file is recorded in the book-check file.

## The five-page test

Five pages from May to August were read on the image and set against the OCR: printed pp. 21, 80, 223, 333 and 354 (PDF 36, 95, 238, 348, 369). Every date, figure and name on them was checked.

| | checked | right | wrong |
|---|---|---|---|
| Dates | 17 | 17 | 0 |
| Figures | 64 | 62 | 2 |
| Names of persons, places and bodies | 48 | 45 | 3 |
| Printed page numbers | 5 | 5 | 0 |

- The figures wrong: "(7)" read as "《7)" (p. 21); "二亩多" read as "二调多", the number right and the unit wrong (p. 333).
- The names wrong: 东北制药总厂 read as 东北制药总三 (p. 21); 洮坪林场 read as 泪坪林场 (p. 333); 一机部 read as 机部, its 一 lost (p. 354). Persons were all right: 周扬, 定一, 康生, 陈云, 彭涛, 汪道涵, 柴树藩, 顾训方.
- One date had a stray mark inside it: 一九六〇 read as 一九六@〇 (p. 333, and p. 35 too). The year count allows for it.
- Other faults seen: 厂 is often read as 三, 上 or 广 (seven times on p. 21); the list comma 、 is read as a full stop or a backquote; the note markers 〔1〕 are dropped; the last line of a page is sometimes lost or turned into a stray character (p. 223: 军运); 氮 was once read as 氨 (p. 354).
- The result: the text finds dates, figures and names well enough to locate a passage. It is not good enough to quote. Read the page image for the words, as `notes/guide/reading-a-copy.md` says.

## The machine time

- The download took 2 seconds (111 MB).
- The OCR of all 400 pages took 302 seconds of clock time on 4 cores, one tesseract a core. That is 1,005 seconds of processor time, about 2.5 seconds a page.
- Installing tesseract and its Chinese data with apt took about a minute, once.

## The years 1960 to 1970, page by page

Counted in each page's OCR text by `ocr.py years`. Arabic numerals (1961) and Chinese numerals (一九六一) are both counted, and so are the second year of a range (一九六〇——六一年度 counts 1960 and 1961) and a short year standing alone (六〇年). The running head is left out, because the odd pages' head names the month of the documents on every page. The contents pages repeat each document's date.

| year | times named | pages |
|---|---|---|
| 1960 | 34 | 24 |
| 1961 | 274 | 153 |
| 1962 | 34 | 19 |
| 1963 | 10 | 5 |
| 1964 | 8 | 6 |
| 1965 | 1 | 1 |
| 1966 | 7 | 5 |
| 1967–1970 | 0 | 0 |

Of the seven 1966s, six are the set's span (1949 to 1966) on the title pages, in the editors' note and on the scanner's page. The seventh (p. 152) is an OCR fault: the book has 一九六一——六二年度, and OCR lost "一——", leaving 一九六六二. No year after 1966 is named in the volume.

165 of the 400 pages name a year from 1960 to 1970:

| printed page | PDF page | years named (times) |
|---|---|---|
| title pages | 3 | 1961, 1966 |
| title pages | 4 | 1961, 1966 ×3 |
| editors' note, p. 1 | 5 | 1966 |
| contents, p. 1 | 8 | 1961 ×6 |
| contents, p. 2 | 9 | 1961 ×9 |
| contents, p. 3 | 10 | 1961 ×10 |
| contents, p. 4 | 11 | 1961 ×8, 1962, 1964 |
| contents, p. 5 | 12 | 1961 ×9 |
| contents, p. 6 | 13 | 1961 ×10 |
| contents, p. 7 | 14 | 1961 ×8, 1963 |
| contents, p. 8 | 15 | 1961 ×3 |
| — | 16 | 1961 ×2 |
| 2 | 17 | 1961 |
| 4 | 19 | 1961 |
| 5 | 20 | 1961 |
| 6 | 21 | 1961 ×2 |
| 7 | 22 | 1961 ×2 |
| 10 | 25 | 1961 |
| 11 | 26 | 1961 ×2 |
| 13 | 28 | 1961 |
| 18 | 33 | 1961 |
| 19 | 34 | 1961 ×2 |
| 24 | 39 | 1961 |
| 25 | 40 | 1961 ×2 |
| 27 | 42 | 1961 |
| 28 | 43 | 1961 ×2 |
| 30 | 45 | 1961 |
| 31 | 46 | 1961 ×2 |
| 32 | 47 | 1961 ×4 |
| 35 | 50 | 1960 ×2, 1961 ×3 |
| 36 | 51 | 1961 ×2 |
| 42 | 57 | 1961 |
| 43 | 58 | 1961 ×2 |
| 44 | 59 | 1961 |
| 45 | 60 | 1960 |
| 53 | 68 | 1961 |
| 73 | 88 | 1960, 1961 ×2, 1962, 1963 |
| 74 | 89 | 1961 ×4, 1962 ×3 |
| 75 | 90 | 1961 ×2, 1962 ×2, 1963 ×3, 1964 |
| 76 | 91 | 1961 |
| 78 | 93 | 1961 |
| 79 | 94 | 1961 ×2 |
| 87 | 102 | 1961 |
| 88 | 103 | 1961 |
| 89 | 104 | 1961 |
| 90 | 105 | 1961 |
| 92 | 107 | 1960, 1961 ×2 |
| 98 | 113 | 1961 |
| 111 | 126 | 1961 |
| 122 | 137 | 1961 ×2 |
| 123 | 138 | 1961 ×2 |
| 129 | 144 | 1960, 1961 |
| 130 | 145 | 1961 ×2 |
| 132 | 147 | 1961 |
| 133 | 148 | 1961 ×2 |
| 141 | 156 | 1961 |
| 142 | 157 | 1961 ×2 |
| 143 | 158 | 1961 |
| 145 | 160 | 1961 |
| 148 | 163 | 1961 ×2 |
| 149 | 164 | 1960 |
| 150 | 165 | 1960, 1961 |
| 151 | 166 | 1961 |
| 152 | 167 | 1960 ×2, 1961 ×4, 1966 |
| 153 | 168 | 1960, 1961 ×2, 1962 |
| 155 | 170 | 1961, 1962 |
| 156 | 171 | 1961 |
| 157 | 172 | 1961 |
| 165 | 180 | 1960, 1961, 1962 ×4, 1964 ×2, 1965 |
| 166 | 181 | 1961 |
| 167 | 182 | 1961 |
| 171 | 186 | 1961 |
| 172 | 187 | 1961 ×2 |
| 173 | 188 | 1961 ×2 |
| 175 | 190 | 1961 |
| 177 | 192 | 1961 ×3 |
| 178 | 193 | 1961 |
| 182 | 197 | 1961 |
| 183 | 198 | 1960 |
| 185 | 200 | 1961 |
| 186 | 201 | 1961 |
| 190 | 205 | 1961 |
| 191 | 206 | 1961 |
| 192 | 207 | 1961 |
| 193 | 208 | 1961 |
| 196 | 211 | 1961 |
| 197 | 212 | 1961 ×2 |
| 198 | 213 | 1961, 1962 |
| 200 | 215 | 1961 |
| 201 | 216 | 1961 |
| 202 | 217 | 1961 |
| 206 | 221 | 1960 ×2 |
| 207 | 222 | 1961 |
| 208 | 223 | 1960, 1961 ×2 |
| 209 | 224 | 1960 ×2 |
| 214 | 229 | 1961 |
| 215 | 230 | 1961 |
| 216 | 231 | 1961 |
| 217 | 232 | 1961 |
| 218 | 233 | 1961 |
| 219 | 234 | 1960 |
| 222 | 237 | 1961 |
| 224 | 239 | 1961 |
| 225 | 240 | 1961 ×2 |
| 227 | 242 | 1961 |
| 228 | 243 | 1961 |
| 230 | 245 | 1961 |
| 256 | 271 | 1961 |
| 257 | 272 | 1961 |
| 280 | 295 | 1961 |
| 282 | 297 | 1961 |
| 283 | 298 | 1961 ×2 |
| 287 | 302 | 1961 |
| 290 | 305 | 1961 |
| 291 | 306 | 1961 ×2 |
| 293 | 308 | 1961 |
| 294 | 309 | 1961 ×2 |
| 295 | 310 | 1961 ×2 |
| 297 | 312 | 1961 |
| 299 | 314 | 1961 ×2 |
| 300 | 315 | 1961 |
| 303 | 318 | 1961 ×3 |
| 306 | 321 | 1961 ×2 |
| 308 | 323 | 1960 |
| 310 | 325 | 1961 |
| 311 | 326 | 1961 ×2 |
| 312 | 327 | 1961 |
| 313 | 328 | 1961, 1962 ×2 |
| 318 | 333 | 1961 |
| 323 | 338 | 1961 |
| 324 | 339 | 1960, 1961 ×3 |
| 325 | 340 | 1960, 1961 ×2, 1962 |
| 326 | 341 | 1961, 1962 |
| 327 | 342 | 1961 ×3, 1962 ×2 |
| 329 | 344 | 1961, 1962 |
| 330 | 345 | 1961, 1962 ×3 |
| 331 | 346 | 1961 ×2 |
| 333 | 348 | 1960 ×4 |
| 336 | 351 | 1961 |
| 337 | 352 | 1961 ×3 |
| 339 | 354 | 1961 ×2 |
| 342 | 357 | 1961 ×2 |
| 344 | 359 | 1961 |
| 345 | 360 | 1961 ×2, 1962 |
| 346 | 361 | 1960 ×2, 1962, 1964 |
| 347 | 362 | 1961 |
| 349 | 364 | 1960 ×2, 1961, 1962 ×3, 1963 ×3, 1964 ×2 |
| 350 | 365 | 1960 ×2, 1962 |
| 354 | 369 | 1961 ×3 |
| 357 | 372 | 1961 |
| 359 | 374 | 1960, 1961, 1962 ×4, 1963 ×2, 1964 |
| 361 | 376 | 1961 ×3 |
| 363 | 378 | 1960 |
| 365 | 380 | 1961 ×3 |
| 373 | 388 | 1961 |
| 374 | 389 | 1961 ×2 |
| 377 | 392 | 1961 |
| 378 | 393 | 1961 |
| 379 | 394 | 1961 |
| 380 | 395 | 1961 |
| 381 | 396 | 1961 |
| 382 | 397 | 1961 |
| 383 | 398 | 1961 |
| 384 | 399 | 1961 |
| scanner's page | 400 | 1961, 1966 |
