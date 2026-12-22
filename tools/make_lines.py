#!/usr/bin/env python3
"""Works Town Episode 5 — Whyalla. Script from the Episode 5 plan ("five promises"), checked against FACTS.md.
Shape: five promises made to the town, one per chapter, each stamped KEPT / BROKEN / NOT DECIDED on a ledger as the story moves on;
plus a short 1978 interlude (the yard closes). Chapter cards are SILENT (build_film.py gives each its own hold).
Output: audio/lines.json and script.md. Entry: id, chapter, spoken text (numbers as words; names respelt for the voice by SAY), caption lines.
Quote cards (Q) carry real people's exact published words; the narrator reads them, saying who said them."""
import json, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = 'elevenlabs_nQrhhugoT2bDFBfb4NDd'   # the Works Town narrator (Australian)
C, CARDS = [], {}
def L(ch, i, spoken, *subs): C.append((ch, i, spoken, list(subs), V))
def Q(ch, i, spoken, *subs, **card): C.append((ch, i, spoken, list(subs), V)); CARDS[i] = card

# ── cold open: the Monday the furnace went cold ──
L('hook', 'h01', "On Monday, the fourteenth of September, twenty twenty-six, the administrators running the steelworks at Whyalla, in South Australia, made an announcement.",
  "On Monday, 14 September 2026, the administrators", "running the steelworks at Whyalla, in South Australia,", "made an announcement.")
L('hook', 'h02', "Its blast furnace had been out since early April. It would not be lit again.",
  "Its blast furnace had been out since early April.", "It would not be lit again.")
L('hook', 'h03', "About five hundred jobs went with it. And about a hundred more, from labour hire.",
  "About five hundred jobs went with it.", "And about a hundred more, from labour hire.")
L('hook', 'h04', "That furnace had been making iron since nineteen sixty-five. Some of the people running it had fathers and grandfathers who worked there before them.",
  "That furnace had been making iron since 1965.", "Some of the people running it had fathers and grandfathers", "who worked there before them.")
L('hook', 'h05', "It was built because of a deal. In nineteen fifty-eight, a state and a company signed an agreement, and parliament turned it into law.",
  "It was built because of a deal.", "In 1958, a state and a company signed an agreement,", "and parliament turned it into law.")
L('hook', 'h06', "That law still stands. And right now, its terms are on the table again.",
  "That law still stands.", "And right now, its terms are on the table again.")
L('hook', 'h07', "Whyalla grew out of promises. Five big ones, over a hundred and twenty-five years. Some were kept. Some were broken. One hasn't been settled yet.",
  "Whyalla grew out of promises.", "Five big ones, over a hundred and twenty-five years.", "Some were kept. Some were broken.", "One hasn't been settled yet.")
L('hook', 'h08', "This is Works Town.", "This is Works Town.")

# ── promise 1 · Ship the ore · 1901 ──
L('p1', 'a01', "Whyalla stands on Barngarla Country, on the western shore of Spencer Gulf.",
  "Whyalla stands on Barngarla Country,", "on the western shore of Spencer Gulf.")
L('p1', 'a02', "Inland, in the Middleback Range, some of the hills are made of iron ore. The best known is Iron Knob.",
  "Inland, in the Middleback Range,", "some of the hills are made of iron ore.", "The best known is Iron Knob.")
L('p1', 'a03', "In eighteen ninety-nine, the Broken Hill Proprietary Company, BHP, took out a lease to mine there.",
  "In 1899, the Broken Hill Proprietary Company, BHP,", "took out a lease to mine there.")
L('p1', 'a04', "BHP didn't want the ore for steel. Not yet. Its lead smelters at Port Pirie, across the gulf, used iron ore as a flux.",
  "BHP didn't want the ore for steel. Not yet.", "Its lead smelters at Port Pirie, across the gulf,", "used iron ore as a flux.")
L('p1', 'a05', "An Act of parliament let the company lay a tramway from Iron Knob to the coast. It opened in August nineteen-oh-one. At the end of the line was a camp called Hummock Hill.",
  "An Act of parliament let the company lay a tramway", "from Iron Knob to the coast.", "It opened in August 1901.", "At the end of the line was a camp called Hummock Hill.")
L('p1', 'a06', "By nineteen-oh-three, a jetty ran out into the gulf, and ships were loading the ore.",
  "By 1903, a jetty ran out into the gulf,", "and ships were loading the ore.")
L('p1', 'a07', "In January nineteen fifteen, the first ore left for BHP's new steelworks at Newcastle. Two months later, the furnace there was lit, on Whyalla ore.",
  "In January 1915, the first ore left", "for BHP's new steelworks at Newcastle.", "Two months later, the furnace there was lit,", "on Whyalla ore.")
L('p1', 'a08', "Hummock Hill became a company village: the jetty, the ore bins, a railway workshop, and the cottages of the men who worked them.",
  "Hummock Hill became a company village:", "the jetty, the ore bins, a railway workshop,", "and the cottages of the men who worked them.")
L('p1', 'a09', "Around the time of the First World War, the camp took a new name: Whyalla. The town was proclaimed under it in nineteen twenty.",
  "Around the time of the First World War,", "the camp took a new name: Whyalla.", "The town was proclaimed under it in 1920.")
L('p1', 'a10', "So the first promise was kept. The ore went out, year after year. But it was feeding other towns' furnaces. Whyalla wanted a fire of its own.",
  "So the first promise was kept.", "The ore went out, year after year.", "But it was feeding other towns' furnaces.", "Whyalla wanted a fire of its own.")

# ── promise 2 · Build the ships · 1941 ──
L('p2', 'b01', "In nineteen thirty-seven, South Australia struck a new deal with BHP. The company would build a blast furnace at Whyalla, and a harbour.",
  "In 1937, South Australia struck a new deal with BHP.", "The company would build a blast furnace at Whyalla,", "and a harbour.")
L('p2', 'b02', "The town had almost no fresh water. So a pipeline was laid from the River Murray, three hundred and fifty-nine kilometres long. It began running in March nineteen forty-three.",
  "The town had almost no fresh water.", "So a pipeline was laid from the River Murray,", "359 kilometres long.", "It began running in March 1943.")
L('p2', 'b02a', "Men were short in wartime. The gangs who laid it included Italian internees, Italian fishermen from Port Pirie, and Aboriginal workers.",
  "Men were short in wartime.", "The gangs who laid it included Italian internees,", "Italian fishermen from Port Pirie, and Aboriginal workers.")
L('p2', 'b03', "The first blast furnace was blown in in May nineteen forty-one. Whyalla was making its own iron at last.",
  "The first blast furnace was blown in in May 1941.", "Whyalla was making its own iron at last.")
L('p2', 'b04', "By then, the world was at war, and next to the furnace, BHP had laid out a shipyard.",
  "By then, the world was at war,", "and next to the furnace, BHP had laid out a shipyard.")
L('p2', 'b05', "On the twelfth of May, nineteen forty-one, its first ship slid down the slipway: a corvette for the Royal Australian Navy, named HMAS Whyalla.",
  "On 12 May 1941, its first ship slid down the slipway:", "a corvette for the Royal Australian Navy,", "named HMAS Whyalla.")
L('p2', 'b06', "She was launched by Lady Barclay-Harvey, the wife of the state's governor. More warships followed her into the gulf.",
  "She was launched by Lady Barclay-Harvey,", "the wife of the state's governor.", "More warships followed her into the gulf.")
L('p2', 'b07', "After the war, the yard kept going. Ore carriers. Tankers. And in nineteen seventy-five, the Seaway Prince, recorded as the world's first gas turbine-electric ship.",
  "After the war, the yard kept going.", "Ore carriers. Tankers.", "And in 1975, the Seaway Prince,", "recorded as the world's first gas turbine-electric ship.")
L('p2', 'b08', "Boilermakers, riggers, shipwrights and welders. Over the years, more than sixty ships left Whyalla's slipways.",
  "Boilermakers, riggers, shipwrights and welders.", "Over the years, more than sixty ships", "left Whyalla's slipways.")
L('p2', 'b09', "The very first of them is still in Whyalla today. Two kilometres from the sea. We'll get to that.",
  "The very first of them is still in Whyalla today.", "Two kilometres from the sea.", "We'll get to that.")

# ── promise 3 · A steelworks for the ore · 1958 ──
L('p3', 'c01', "Whyalla had a furnace now. But it made iron, not steel. The steel was made somewhere else.",
  "Whyalla had a furnace now.", "But it made iron, not steel.", "The steel was made somewhere else.")
L('p3', 'c02', "In nineteen fifty-eight, the state and BHP signed the agreement that changed that. BHP would build a full steelworks at Whyalla. Parliament made it law, in the Steel Works Indenture Act.",
  "In 1958, the state and BHP signed the agreement", "that changed that.", "BHP would build a full steelworks at Whyalla.", "Parliament made it law, in the Steel Works Indenture Act.")
L('p3', 'c03', "The steelworks was finished in nineteen sixty-five. A second, bigger blast furnace was commissioned. It's the one that went cold in twenty twenty-six.",
  "The steelworks was finished in 1965.", "A second, bigger blast furnace was commissioned.", "It's the one that went cold in 2026.")
L('p3', 'c04', "Then the people came. In the nineteen-sixties, Whyalla doubled, from fourteen thousand to thirty thousand.",
  "Then the people came.", "In the 1960s, Whyalla doubled,", "from fourteen thousand to thirty thousand.")
L('p3', 'c05', "The Housing Trust was building five hundred houses a year. Families arrived from Britain, and from right across Europe.",
  "The Housing Trust was building five hundred houses a year.", "Families arrived from Britain,", "and from right across Europe.")
Q('p3', 'c06', "A BHP booklet from nineteen sixty-four put it like this: a city which is growing, always growing.",
  "A BHP booklet from 1964 put it like this:", "“a city which is growing, always growing”.",
  q=['“a city which is growing,', 'always growing”'], who='BHP booklet, 1964', role='AS QUOTED BY THE HISTORIAN PETER STANLEY', src='The Conversation, 2017')
L('p3', 'c07', "At the works, there were coke oven crews, rolling mill hands and the blast furnace crew. At the yard, the boilermakers and the riggers. Whole families worked for the one company.",
  "At the works, there were coke oven crews,", "rolling mill hands and the blast furnace crew.", "At the yard, the boilermakers and the riggers.", "Whole families worked for the one company.")
L('p3', 'c07a', "In time, the works became the only place in Australia that made steel rail.",
  "In time, the works became the only place in Australia", "that made steel rail.")
L('p3', 'c08', "By the middle of the nineteen-seventies, well over thirty thousand people lived in Whyalla. It was the most the city would ever hold.",
  "By the middle of the 1970s,", "well over thirty thousand people lived in Whyalla.", "It was the most the city would ever hold.")
L('p3', 'c09', "And then, one of its two big promises broke.", "And then, one of its two big promises broke.")

# ── 1978 · The yard closes ──
L('y78', 'd01', "Orders for Australian-built ships were drying up. Yards overseas could build them for less.",
  "Orders for Australian-built ships were drying up.", "Yards overseas could build them for less.")
L('y78', 'd02', "In nineteen seventy-eight, the last ship, the Iron Curtis, went down the slipway. Then the yard closed. About eighteen hundred workers were made redundant.",
  "In 1978, the last ship, the Iron Curtis,", "went down the slipway. Then the yard closed.", "About 1,800 workers were made redundant.")
Q('y78', 'd03', "Two years later, the sociologist Roy Kriegler published a book about the shipyard. He gave its final chapter this title: Company Town to Ghost Town.",
  "Two years later, the sociologist Roy Kriegler", "published a book about the shipyard.", "He gave its final chapter this title:", "“Company Town to Ghost Town”.",
  q=['“Company Town', 'to Ghost Town”'], who='Roy Kriegler', role='SOCIOLOGIST · LAST CHAPTER OF WORKING FOR THE COMPANY (1980)', src='As quoted in The Conversation, 2017')
L('y78', 'd04', "Whyalla didn't empty out. And it held on to its first ship.", "Whyalla didn't empty out.", "And it held on to its first ship.")
L('y78', 'd05', "After the war, HMAS Whyalla had been sold, renamed Rip, and spent decades tending lighthouses in Victoria. In nineteen eighty-four, the city council bought her for five thousand dollars, and a volunteer crew sailed her home.",
  "After the war, HMAS Whyalla had been sold, renamed Rip,", "and spent decades tending lighthouses in Victoria.", "In 1984, the city council bought her for $5,000,", "and a volunteer crew sailed her home.")
L('y78', 'd06', "In April nineteen eighty-seven, she was lifted out of the water and carried two kilometres inland. She stands there still, outside the Whyalla Maritime Museum.",
  "In April 1987, she was lifted out of the water", "and carried two kilometres inland.", "She stands there still,", "outside the Whyalla Maritime Museum.")
L('y78', 'd07', "In October two thousand, BHP split its steel business off into a new company, OneSteel, later renamed Arrium. The company that built Whyalla had stepped away from its steelworks.",
  "In October 2000, BHP split its steel business off", "into a new company, OneSteel, later renamed Arrium.", "The company that built Whyalla", "had stepped away from its steelworks.")

# ── promise 4 · The town that saved itself · 2017 ──
L('p4', 'e01', "In twenty sixteen, Arrium went into administration. About three thousand steelworkers waited to hear if their jobs would survive.",
  "In 2016, Arrium went into administration.", "About three thousand steelworkers waited", "to hear if their jobs would survive.")
L('p4', 'e02', "They voted for a ten per cent pay cut, to help keep the works alive. And in September twenty seventeen, a buyer arrived: the GFG Alliance of the British businessman Sanjeev Gupta.",
  "They voted for a ten per cent pay cut,", "to help keep the works alive.", "And in September 2017, a buyer arrived:", "the GFG Alliance of the British businessman Sanjeev Gupta.")
L('p4', 'e03', "GFG talked of a billion-dollar overhaul, and of making green steel, the first in the country.",
  "GFG talked of a billion-dollar overhaul,", "and of making green steel, the first in the country.")
L('p4', 'e04', "In twenty eighteen, the ABC's Australian Story told it as The Town that Saved Itself.",
  "In 2018, the ABC's Australian Story", "told it as “The Town that Saved Itself”.")
L('p4', 'e05', "The overhaul didn't happen. Bills went unpaid, including about fifteen million dollars to SA Water.",
  "The overhaul didn't happen.", "Bills went unpaid,", "including about $15 million to SA Water.")
L('p4', 'e06', "On the nineteenth of February, twenty twenty-five, the state government changed the nineteen fifty-eight Act, and put the steelworks into administration. KordaMentha was appointed to run it.",
  "On 19 February 2025, the state government", "changed the 1958 Act,", "and put the steelworks into administration.", "KordaMentha was appointed to run it.")
L('p4', 'e07', "The next day, a support package was announced, from the state and federal governments, worth two point four billion dollars.",
  "The next day, a support package was announced,", "from the state and federal governments,", "worth $2.4 billion.")
L('p4', 'e08', "The town had been saved before. This time, the furnace didn't wait.",
  "The town had been saved before.", "This time, the furnace didn't wait.")

# ── promise 5 · Make steel again · 2026 ──
L('p5', 'f01', "In early April twenty twenty-six, the sixty-year-old blast furnace went offline. The Premier said it would be out for a number of weeks.",
  "In early April 2026, the sixty-year-old blast furnace", "went offline.", "The Premier said it would be out for a number of weeks.")
L('p5', 'f02', "The weeks became months.", "The weeks became months.")
L('p5', 'f03', "On the fourteenth of September, the administrators said recovery was no longer sustainable. Up to five hundred employees, and about a hundred labour hire workers, would go.",
  "On 14 September, the administrators said", "recovery was no longer sustainable.", "Up to five hundred employees,", "and about a hundred labour hire workers, would go.")
Q('p5', 'f04', "Steve McMillan, a former steelworker, told InDaily: there are people who are currently working at the blast furnace whose fathers or grandfathers worked there.",
  "Steve McMillan, a former steelworker, told InDaily:", "“There are people who are currently working", "at the blast furnace", "whose fathers or grandfathers worked there.”",
  q=['“There are people who are currently', 'working at the blast furnace whose', 'fathers or grandfathers worked there.”'], who='Steve McMillan', role='FORMER STEELWORKER, AMWU', src='InDaily, 15 September 2026')
L('p5', 'f05', "The mines and the port kept going. Ore still comes down from the Middleback Range to the coast, as it has since nineteen-oh-one.",
  "The mines and the port kept going.", "Ore still comes down from the Middleback Range", "to the coast, as it has since 1901.")
Q('p5', 'f06', "And the mayor, Phill Stone, said: at least we can start moving forward.",
  "And the mayor, Phill Stone, said:", "“At least we can start moving forward.”",
  q=['“At least we can', 'start moving forward.”'], who='Phill Stone', role='MAYOR OF WHYALLA', src='InDaily, 15 September 2026')
L('p5', 'f07', "On Thursday, the tenth of December, the Prime Minister told workers at the steelworks that the governments had picked a preferred buyer: M Resources, a Brisbane company founded by Matt Latimore.",
  "On Thursday, 10 December, the Prime Minister", "told workers at the steelworks", "that the governments had picked a preferred buyer:", "M Resources, a Brisbane company founded by Matt Latimore.")
L('p5', 'f08', "BlueScope, the steelmaker, kept the right to match its offer.",
  "BlueScope, the steelmaker,", "kept the right to match its offer.")
L('p5', 'f09', "And the talks include the terms of the South Australian indenture: the deal this whole story grew from.",
  "And the talks include the terms of the South Australian indenture:", "the deal this whole story grew from.")

# ── close ──
L('close', 'z01', "So the agreement of nineteen fifty-eight is open again. Whyalla has been written off before: in nineteen seventy-eight, in twenty sixteen, in twenty twenty-five.",
  "So the agreement of 1958 is open again.", "Whyalla has been written off before:", "in 1978, in 2016, in 2025.")
L('close', 'z02', "The furnace is cold. The town is still here. And the fifth promise hasn't been kept, or broken. Not yet.",
  "The furnace is cold. The town is still here.", "And the fifth promise hasn't been kept, or broken.", "Not yet.")
L('close', 'z03', "Was your family part of the works? The shipyard, the blast furnace, the rolling mill, the coke ovens, or the mines at Iron Knob? Leave us a comment, and tell us which.",
  "Was your family part of the works?", "The shipyard, the blast furnace, the rolling mill,", "the coke ovens, or the mines at Iron Knob?", "Leave us a comment, and tell us which.")
L('close', 'z04', "Coming up on Works Town: we head west, to the goldfields, and Gwalia.",
  "Coming up on Works Town:", "we head west, to the goldfields, and Gwalia.")

# spoken-text respellings for the voice (captions keep the real spelling). Order matters: longer names first.
SAY = {'Barngarla': 'Barn-garla', 'KordaMentha': 'Korda Mentha', 'Barclay-Harvey': 'Barclay Harvey', 'Latimore': 'Lattimore',
       'Port Pirie': 'Port Peery', 'Middleback': 'Middle-back', 'OneSteel': 'One Steel', 'HMAS': 'H.M.A.S.'}
SAY_LINE = {}
def say(s, i=None):
    for a, b in SAY.items(): s = s.replace(a, b)
    for a, b in SAY_LINE.get(i, []): s = s.replace(a, b)
    return s
os.makedirs(os.path.join(D, 'audio'), exist_ok=True)
json.dump([dict(id=i, chapter=ch, voice=v, text=say(sp, i), subs=su, **({'card': CARDS[i]} if i in CARDS else {})) for ch, i, sp, su, v in C],
          open(os.path.join(D, 'audio', 'lines.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
names = {'hook': 'Cold open · The Monday the furnace went cold', 'p1': 'Promise 1 of 5 · Ship the ore · 1901', 'p2': 'Promise 2 of 5 · Build the ships · 1941',
         'p3': 'Promise 3 of 5 · A steelworks for the ore · 1958', 'y78': '1978 · The yard closes', 'p4': 'Promise 4 of 5 · The town that saved itself · 2017',
         'p5': 'Promise 5 of 5 · Make steel again · 2026', 'close': 'Close · What Whyalla is waiting for'}
out, last = ['# This Australian Town\'s Furnace Burned for 60 Years. Then It Stopped. — script', '',
             'Works Town, Episode 5 (Whyalla). Follows the Episode 5 plan: five promises, each stamped on a ledger as the story moves on. Chapter cards are silent. Quote cards carry real people\'s published words, read by the narrator with who said them.', ''], None
for ch, i, sp, su, v in C:
    if ch != last: out += ['', f'## {names[ch]}', '', '*[chapter card, silent]*' if ch not in ('hook', 'close') else '']; last = ch
    tag = ' *[quote card]*' if i in CARDS else ''
    out.append(f'**{i}**{tag} ' + ' '.join(su))
open(os.path.join(D, 'script.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
w = sum(len(sp.split()) for _, _, sp, _, _ in C); print(len(C), 'lines', w, 'words', f'~{w / 145:.1f} min of speech', 'chars', sum(len(sp) for _, _, sp, _, _ in C))
long = [(i, s) for _, i, _, su, _ in C for s in su if len(s) > 66]; print('long caption lines:', long)
