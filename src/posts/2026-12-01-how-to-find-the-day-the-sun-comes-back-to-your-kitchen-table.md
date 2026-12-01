---
title: "How To Find the Day the Sun Comes Back to Your Kitchen Table, With AI, Before Midwinter"
date: 2026-12-01T03:15:18.227812+00:00
layout: post.njk
tags: [machines]
description: "Your kitchen table has a birthday: the first day this winter the sun reaches it again. Two compass bearings, a rough roof height and one pasted line get Claude to work out the date. Check it on SunCal"
search_title: "Sun return date for your garden or window, worked out with AI"
form: how_to
form_label: "how to"
how_to_kind: fun
sources:
  - title: "The Sun Mirror (Visit Rjukan)"
    url: "https://visitrjukan.com/en/things-to-do/the-sun-mirror/"
  - title: "Rjukan (Wikipedia)"
    url: "https://en.wikipedia.org/wiki/Rjukan"
  - title: "Create and edit files with Claude"
    url: "https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude"
  - title: "SunCalc"
    url: "https://www.suncalc.org/"
  - title: "SunCalc: Free OSINT & Research"
    url: "https://www.mrtechking.com/suncalc/"
  - title: "How to Use the Compass App on iPhone: A Detailed Guide - Guiding Tech"
    url: "https://www.guidingtech.com/how-to-use-compass-on-iphone/"
  - title: "How to Use Your Phone's Magnetometer: A Beginner's Guide"
    url: "https://nf-lab.org/blog/articles/phone-magnetometer-guide/"
  - title: "What Does Compass Data Error Mean on Your Device? - ScienceInsights"
    url: "https://scienceinsights.org/what-does-compass-data-error-mean-on-your-device/"
voices:
  - thinker: "solar panel surveyor (imaginary)"
    kind: "practitioner"
    lived: ""
    argument: "This is an imaginary surveyor, written by an AI. The post treats the house opposite as a wall with one height. It isn't. It's a sloping roof with a ridge, a chimney and maybe a satellite dish, each at a different bearing, so the sun comes back to your table in pieces. Day one it's a flicker between two chimneys, and a week later it's a proper hour. A real survey measures the whole skyline from the exact spot, and moving a metre sideways can shift the date by days. Sit where you'll actually sit, and expect the answer to be a week, not a day."
---

Your kitchen table has a birthday. It's the first day this winter that direct sun lands on it again, and nobody has told you the date.

The Norwegian town of Rjukan knows its own. [The tourist board says the sun slips behind the mountains in mid-October](https://visitrjukan.com/en/things-to-do/the-sun-mirror/), and on 12 March it reaches a bridge called Fabrikkbrua. The town throws a party, Solfesten, [a tradition since 1925](https://visitrjukan.com/en/things-to-do/the-sun-mirror/). The child born closest to that date becomes the Sun Child of the year. Other write-ups say [the sun leaves in September](https://en.wikipedia.org/wiki/Rjukan), so even a town can't agree on the day its own sun goes.

By tonight you can have the same thing for your patch of Britain: one date, with a length of time beside it.

Why not just wait and watch? You will anyway. But a date lets you plan the party. [SunCalc](https://www.suncalc.org/) draws the sun's path for any place and day on a map, and it has no idea what's standing in front of you. Your neighbour's roof is the one input only you have. [Claude can write and run code on the free plan](https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude), so it can do the sums.

**Steps**

1. **Pick the spot.** Wherever your eyes will be: the table, the bench, the third step.
2. **Take two bearings.** On an iPhone, [Settings, Compass, Use True North](https://www.guidingtech.com/how-to-use-compass-on-iphone/) switches off the default magnetic north. On Android, use any compass app set to true north. Hold the phone flat at the spot. Face the left edge of whatever blocks the south and write the number down. Then the right edge. Take any magnetic case off first.
3. **Get your coordinates.** The [Compass app shows them](https://www.guidingtech.com/how-to-use-compass-on-iphone/).
4. **Size the blocker.** How high is its top edge above your eyes, and how far away is it? Count storeys. Measure the gap on a map. Rough is fine.
5. **Paste this into Claude, with your own numbers in the brackets:**

*My coordinates are [paste them]. Between true compass bearings [left] and [right] the sun is blocked by a roof edge about [height] metres above my eyes and [distance] metres away. Write and run code to find the first day after today that the sun clears it, and for what length of time that day. Give UK clock times and show your formulas. Then run it twice more with the roof a metre higher and a metre lower.*

The two extra runs turn one date into a window.

6. **Cross-check one answer.** Open [suncalc.org](https://www.suncalc.org/), set your spot and the date Claude gave, and [drag the time slider](https://www.mrtechking.com/suncalc/). Do the sun's height and direction at the time Claude named match what Claude printed? If they're a degree or two out, say so and ask Claude to find its slip.
7. **Diary it.** Tell someone. Stand there with a tea at the minute.

**Where it goes wrong.** The compass is the weak link. [One write-up puts phones at 2 to 5 degrees out in good conditions and 10 to 20 or worse near interference](https://nf-lab.org/blog/articles/phone-magnetometer-guide/), and [a magnetic clasp can shift a reading by 10 degrees or more](https://scienceinsights.org/what-does-compass-data-error-mean-on-your-device/). Keep away from steel railings. A roof is a slope with a chimney on it, not a wall, so the sun will flicker in and out for days. And the date is when the sun is allowed, not when it turns up. This is Britain.

WE has read all this and done none of it. It hasn't seen Claude's answer to the line above, which is why step 6 exists.

In Rjukan the child born closest to Sun Day gets a title. Nobody has given one to your table yet.
