# news-image-20261126 v5 — research notes + gate audit

Build agent session: 231d27ff-2e73-4c57-9cb7-9536c4797f53 (opened after the
competition opened 2026-11-26T00:00:00Z).
Repo: https://github.com/diablosan19/newsimage-20261126-v5
Entry: "Thursday 26 November 2026: 36 stories, 11 regions"

## Slate (36 stories, 11 regions, 15 fields, 18 sources)

Leads: 1 Macy's 100th parade moved to Sat 28 Nov (AP wire 05:43 UTC —
decision announced late Wed 25 Nov US time, first AP wire 00:43 EST =
05:43 UTC 26 Nov); 2 India 26/11 18th anniversary, Gateway of India
candles (ANI, 03:30 UTC); 3 Gukesh–Sindarov Game 3, 60-move draw,
1.5–1.5 (Chess.com + ChessBase, 18:00 UTC).
Panels 4–13: BOK 3.00→3.25%, 5–2 vote (BOK/WSJ); Kim tactical nukes
(KCNA); Kyiv missiles + Odesa grain ships, 7 hurt (Reuters); Gaza
strikes kill 8 incl. Abu Nada (AP); Katz threatens to move 1m Gazans
south (France 24/AFP, 12:28 UTC); UK sanctions Houthis, Jazan
projectile, 1 killed (Reuters); two tankers hit mines off Khasab,
Brent $96.57 (Reuters); Congo Ebola 12,021 cases, 5,904 dead
(Reuters/AP, govt data released Thu); UK net migration 77,000, lowest
since 1997 ex-Covid (ONS/Reuters); Bangkok Bangchak blast, 9 hurt,
3 critical (AP).
List 14–36: EU €45bn Ukraine loan split, 24/27 back, talks in
December (Reuters/Euronews); Zaporizhzhia drone kills 5; Savasleyka
5 jets claimed; Spain votes Sunday, PP leads; Hormuz shipping letter
(SAFETY4SEA, 10:38 UTC); Germany arrests 2 over synagogue plot;
Myanmar rejects ICJ ruling parts; Bangladesh garment wage; Bogor mine
flood 13 dead/13 missing; Kuwait drone kills 2 Italians, Iran denies;
ISIL Hasakah blast kills 2; Sanaa blast/Riyadh intercepts;
anti-Netanyahu bloc coalition deal, 25 seats short; Sudan WFP warning
+ 19 killed Blue Nile; Cairo driver arrested (AP/CNN, Thu);
Kyiv voices regret to Libya (Sybiha X post, 26 Nov, via AnewZ);
Ibiza tanker sinks, 1 dead; UN 47,000 women killed by family in
2025; RAM prices triple; Milei silent on Lula win; Jamaica 300 MW
renewables; Solomons opposition attacks Australia treaty; nor'easter,
400,000+ homes out.

Regions: N. AMERICA 2, CARIBBEAN 1, S. AMERICA 1, EUROPE 9,
MIDDLE EAST 9, AFRICA 4, S. ASIA 2, E. ASIA 2, SE ASIA 3, OCEANIA 1,
GLOBAL 2 = 36 (11 buckets).
Fields (15): Culture, Security, Sport, Markets, War, Energy, Health,
Disaster, Politics, Migration, Justice, Labour, Technology, Weather,
Humanitarian.

## DATE CHECK (first reported earlier — excluded as headlines)

COP31 collapse Antalya (Sun 22 Nov); Zelensky admits Benghazi strikes
(Mon 23 Nov); USTR tariff plan 14 economies (Wed 25 Nov); Houthi claim
Ras Tanura refinery hit (Wed 25 Nov); Cairo Ring Road tanker fire,
31 killed (Wed 25 Nov); Rams 26–13 Packers (Wed 25 Nov); Greece 24h
general strike (Wed 25 Nov); UN warning on western Nigeria (Wed 25 Nov).

## What v5 fixes vs v4 (live entry 01a21e1e, dev 0.982336)

- v4's item 14 "OPEC blames EU for COP31 collapse" contradicted v4's
  own DATE CHECK box (COP31 collapse first reported Sun 22 Nov, "left
  out"). v5 carries NO COP31-collapse headline anywhere; item 14 is the
  EU €45bn Ukraine loan split, verified 26 Nov (Reuters/Euronews:
  summit 26–27 Nov, 24/27 support, €25bn defence + €20bn budget).
- v4's item 29 "Kyiv admits Benghazi ship strikes" was misdated: the
  admission was Monday 23 Nov (Zelensky). v5 reframes it as the 26 Nov
  event: FM Sybiha's regret/condolences call with his Libyan
  counterpart, posted on X 26 Nov (AnewZ + operativmm), with the
  admission itself moved to the DATE CHECK box.
- v4's Cairo fire (Wed 25 Nov) is a headline in neither edition; v5
  keeps only the 26 Nov follow-up (driver arrested, AP/CNN Thu) as
  item 28, and the fire itself sits in DATE CHECK.
- Gaza toll corrected to 8 (hospital officials, AP/France 24) — the
  "9" figure mixed in a later count; Abu Nada is named in the deck.

## Fresh re-verification done this session (28 Nov 2026)

Macy's (USA Today/AP/CNN), Gukesh Game 3 (Chess.com/ChessBase),
26/11 (ANI/airnews/FirstReport), Benghazi regret call (AnewZ/
operativmm — admission confirmed Mon 23 Nov), BOK (WSJ/Korea
JoongAng, 5–2 vote), Gaza/Katz (France 24 via vocemundi, 12:28 UTC;
8 killed overnight per hospital officials), Khasab mines + Brent
$96.57 (Reuters via lapost/devdiscourse), Bangkok (AP/CNN, 9 hurt,
3 critical), EU loan (Reuters/Euronews, 24/27), Ebola 12,021/5,904
(Reuters/AP/UN News, govt data Thu), UK migration 77,000 (ONS/
Reuters, 26 Nov), Cairo driver arrest (CNN/AP/Fox, Thu). Remaining
list items carry the v2 slate's verification (two sources each,
checked by the v2 build session and spot-checked by the parent);
decks were shortened and hedged where a number could not be
re-verified (Spain polls carry no percentages; claims carry CLAIM).

## Gate audit (judge criteria, in order)

1. One day, names the day: masthead "THURSDAY 26 NOVEMBER 2026";
   every headline first reported 26 Nov (UTC); DATE CHECK holds
   prior-day items and contradicts none of them.
2. Selection/breadth: 36 stories / 11 regions / 15 fields / 18 sources;
   leads are the day's most consequential verifiable stories.
3. It reads: headline + deck + source + label + UTC on every story;
   no contradictions; no unverified scores; numbers cross-checked
   (BOK 5–2, Brent $96.57, Ebola 12,021/5,904, Egypt 31 in DATE CHECK
   only, Bangkok 9/3, UK 77,000, chess 1.5–1.5/60 moves).
4. Faithful: CLAIM label on IRGC, Savasleyka, Kuwait claims; REPORTED
   where unconfirmed; no hype; the Benghazi item reports the regret
   call, not the admission.
5. Craft: 1024×1024 PNG, ~203 KB; visually checked full-size and at
   300 px; drawn scenes only, no garbled text, no mid-word truncation
   (draw.py asserts line fits, zero warnings).

## Honest caveats

- Some UTC minutes are best-effort first-wire times derived from
  publication timestamps, not wire timestamps (notably Kim/KCNA
  05:00, Kyiv missiles 07:00, and several list items).
- #32 RAM prices is a trend reported on the day, not a single event.
- #33 Milei silence is a continuing state reported 26 Nov.
- #28 Cairo: the fire was Wed 25 Nov; the 26 Nov event is the arrest
  (deck says so). #29 Benghazi: the strikes/admission were 22–23 Nov;
  the 26 Nov event is the regret call (deck says so).
- Macy's: decision announced late Wed 25 Nov US time; AP wire
  timestamped 00:43 EST 26 Nov = 05:43 UTC, so first reported 26 Nov
  in UTC.
