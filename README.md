# Where is the space station right now?

The International Space Station flies around the Earth about 16 times a day, with people inside. Your page shows where it is at this moment.


**Run it:** right-click `make_page.py`, choose **Run**, then open `page.html` in your browser. Refresh the numbers by running it again: it has already moved.

**Start with [GUIDE.md](GUIDE.md):** it shows you how to set up your team, and how to finish a card.

## Must-do cards

Each card is a Kanban task. The file is already connected to the page: when your function returns some text, it shows up.

| Card | File | Done when |
|---|---|---|
| **Level 1.** How fast is it? | `parts/speed.py` | The page shows the speed, compared with something people know |
| **Level 1.** How high is it? | `parts/height.py` | The page shows the height in km, without decimals |
| **Level 2.** Make it look good | `style.css` | Nobody would guess that it started black and white, and it's easy to read on a phone |
| **Level 2.** Show it on a map | `parts/world_map.py` | The map has a marker where the station is |
| **Level 3.** Which country is below it? | `parts/country.py` | It shows the country, and says something nice about the ocean |
| **Level 3.** Is it in sunlight? | `parts/sunlight.py` | It says sunlight or shadow, in words |
| **Level 3.** When was this read? | `parts/read_at.py` | It shows the time in Boston |
| **Level 3.** Test a teammate's part | `test_parts.py` | Every finished part has a test, and all of them pass |

## Wow cards

Pick any, in any order. For a new part, make a new file in `parts/`, then import it and add it in `page.py`.

| Card | How to start | Done when |
|---|---|---|
| Closest big city | `cities.csv` has 100 cities. Ask AI for a function that gives the distance between two points on Earth | It names the city and the distance, and a test checks Boston to New York: about 306 km |
| Spinning 3D globe | Ask AI about globe.gl | You can turn the Earth, and the station is in the right place |
| Where will it be next? | `https://api.wheretheiss.at/v1/satellites/25544/positions?timestamps=` and up to 10 times, with commas | The page shows the next 90 minutes |
| How far is it from my city? | Read `visitor.get("city")` and look it up in `cities.csv` | Adding `?city=Tokyo` to the address changes the answer |
| Trips since your birthday | About 15.5 trips a day. Python's `date` can subtract dates | The visitor types a birthday and gets a number |
| Who is up there? | Look up the crew and write a `crew.csv` | The page shows names, and the date you checked |
| Update by itself | Ask AI for JavaScript that reloads the page every 30 seconds, and stops after 5 minutes | It moves without anyone touching it, and it stops |

**The map's address:** `https://www.openstreetmap.org/export/embed.html?bbox=LEFT,BOTTOM,RIGHT,TOP&marker=LATITUDE,LONGITUDE`. For LEFT, take the longitude minus 25. For BOTTOM, take the latitude minus 15.

**Ask gently:** the space station service allows about one question per second.
