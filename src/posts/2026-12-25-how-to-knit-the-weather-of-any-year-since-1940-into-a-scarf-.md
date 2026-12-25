---
title: "How To Knit the Weather of Any Year Since 1940 Into a Scarf, With AI Turning a Free Weather File Into a Colour Chart, This Week"
date: 2026-12-25T07:32:01.232929+00:00
layout: post.njk
tags: [machines, work]
description: "You don't have to wait a year to knit a temperature scarf. A free weather file goes back to 1940, so you can knit the weather of any year you like."
search_title: "Temperature scarf from past weather data, with AI and a free CSV"
form: how_to
form_label: "how to"
how_to_kind: fun
sources:
  - title: "How To Design a Temperature Blanket + 25 Free Patterns"
    url: "https://makeanddocrew.com/temperature-blanket/"
  - title: "Historical Weather API"
    url: "https://open-meteo.com/en/docs/historical-weather-api"
  - title: "60 years of historical weather as free API and download"
    url: "https://openmeteo.substack.com/p/60-years-of-historical-weather-as"
  - title: "Open-Meteo Features"
    url: "https://open-meteo.com/en/features"
  - title: "Claude for Data Analysis: How Leaders Analyze Data and Build Interactive Charts (2026 Guide)"
    url: "https://www.leadwithai.co/ai-tools/claude-data-analysis"
  - title: "Claude for Data Analysis: What It Gets Right and Wrong"
    url: "https://count.co/ai/claude-data-analysis"
  - title: "Claude AI for Data Analysis & Excel: A Practical Guide"
    url: "https://cyberdefence.org.in/blog/claude-ai-for-data-analysis-excel/"
  - title: "Roper Lab for Data in Community News - Prompting AI to write short weather reports"
    url: "https://roperdatalab.github.io/posts/ai-weather-reports/"
  - title: "Temperature Blanket Color Chart — How to Pick Your Colors"
    url: "https://learn.crochetpop.app/temperature-blanket/colors"
  - title: "ERA5 Reanalysis Explained: How Historical Weather Data Is Made"
    url: "https://weatherarchive.app/era5"
  - title: "How to Get Historical Weather Data in Python"
    url: "https://www.spatialworkflow.io/historical-weather-data-python/"
voices:
  - thinker: "Edmund Burke"
    kind: "bench"
    lived: "1729 to 1797"
    argument: "Imaginary Burke's argument runs like this. The waiting was the knowledge. A scarf knitted a row a night carries a year of looking out of the window. A scarf built from a file has the colours and none of the looking. Skip the slow way and the pattern survives while its purpose is thrown out. The post half grants this by sending the reader back to the slow way for 2027. What remains is a case for the file on years that are gone, where the slow way was never on offer."
  - thinker: "Guy Debord"
    kind: "bench"
    lived: "1931 to 1994"
    argument: "Imaginary Debord's argument, as WE reconstructs it, is that a picture of a thing gets swapped for the thing until nobody notices the swap. A scarf of the modelled year is that swap in wool: a smooth grid estimate, worn as though it were the weather that fell on a person. The post names the grid and says what the scarf cannot settle. The swap may happen anyway, because yarn is more convincing than a caveat."
  - thinker: "knitter"
    kind: "practitioner"
    lived: ""
    argument: "An imaginary knitter would say this. Knit a ten-row swatch first. Measure it. Multiply by 365. That's the scarf. Each colour change leaves two loose ends unless the yarn is carried up the side. Pick colours that clash with their neighbours. Two soft greens look like one green from a metre away. The data is the easy part."
---

The wait is the only part of a temperature scarf nobody needed.

The standard method asks for a year. [Each band of temperature gets a yarn colour, and every day you add one row in the colour that matches that day's high](https://makeanddocrew.com/temperature-blanket/). Twelve months on, you have a scarf. Yet the weather you'd be logging is already on file. Open-Meteo, a free weather archive, holds daily highs for any place back to 1940. So the year you were born is knittable this evening. So is the winter in the damp flat, or the year you met your partner.

Ten minutes gets you a colour key, a dated list of rows and a tally of rows per colour. It costs yarn you already own, and [the archive is free for non-commercial use](https://openmeteo.substack.com/p/60-years-of-historical-weather-as).

1. **Choose the year and the town.** Search for the town's name plus the words latitude and longitude. A leap year needs 366 rows.
2. **Download the weather.** Open [Open-Meteo's historical weather page](https://open-meteo.com/en/docs/historical-weather-api). Type in the coordinates and set the dates from 1 January to 31 December. Tick daily maximum and daily minimum temperature, then press Download CSV. The year 2026 itself isn't ready until early January, because the archive [runs about five days behind](https://open-meteo.com/en/docs/historical-weather-api).
3. **Give it to the assistant.** In Claude, [press the plus sign to upload the file](https://www.leadwithai.co/ai-tools/claude-data-analysis). Add a photo of your leftover yarn. Claude [writes and runs Python on uploaded CSV files](https://count.co/ai/claude-data-analysis), and [one guide lists the free plan](https://cyberdefence.org.in/blog/claude-ai-for-data-analysis-excel/) as able to do it. WE read Claude's pages only, so check that your own assistant takes a CSV.
4. **Paste this.**

*Use only the temperatures in this file, never your memory of the weather. Split the daily highs into ten even bands, give each band a colour from the yarn in my photo, then list every date with its colour and count the rows per colour.*

5. **Spot-check five dates.** [An early test of chatbots writing weather reports](https://roperdatalab.github.io/posts/ai-weather-reports/) found some mixing up Celsius and Fahrenheit, and some adding weather that wasn't in the data. Ask for five random dates and read them off the CSV yourself.
6. **Adjust the bands.** If most days land in two colours, the stripes will look the same from across the sofa. [In a narrow, mild range, use fewer bands or colour by both the high and the low](https://learn.crochetpop.app/temperature-blanket/colors). Ask for the two-tone version.

**Where it goes wrong.** These numbers don't come from your street. The archive's history is [a weather model re-run over the past and nudged towards what was observed](https://weatherarchive.app/era5), on [a grid 9 to 25 kilometres wide](https://open-meteo.com/en/features). [It holds no station records](https://www.spatialworkflow.io/historical-weather-data-python/). The scarf gets the shape of the year. It can't settle an argument about whether it snowed on your birthday. Yarn also shifts colour in a phone photo, so check the real balls against the screen.

The file hands you the pattern. It can't hand you the habit of looking out of the window. Use it for years you can't get back, and knit 2027 the slow way, one row a night.

WE has read all this and done none of it.

The file starts on 1 January 1940. Anyone born after that has a week of weather waiting in it.
