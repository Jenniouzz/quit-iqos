# Quit IQOS 🌈

A personal dashboard for quitting heated tobacco (IQOS). It is a single web page you open in a browser: it counts the time since your last stick, gets you through cravings one at a time, and shows what you have gained by not smoking.

There is no account, no server, and nothing to install. Everything you enter stays in your own browser.

## What it does

- **Time since you quit**: a live clock from your quit date, with one of your own reasons for quitting shown underneath.
- **"I'm having a craving" button**: a 5-minute timer with guided breathing to stay with until the craving passes. You record what set it off and how strong it was, then mark it as passed or as a slip.
- **Self-care instead of a stick**: one idea at a time from six kinds: yoga poses, breathing exercises (pranayama), personal care rituals, drawing, journaling prompts, and things to listen to.
- **What you have gained**: money not spent, sticks not used, time got back, and cravings beaten.
- **Savings goal and milestones**: progress towards something you want to buy with the money saved, and the next milestone on the way.
- **What your body is doing**: the stages of nicotine withdrawal over time. It deliberately makes no claims about long-term health recovery, because that has not been studied for heated tobacco.
- **Craving patterns**: cravings by hour of day, cravings per day over the last 14 days, your top triggers, and a recent log.
- **If-then plans**: "If I want one with my coffee, then I will…" plans that appear when a craving has that trigger. It comes with seven to start from, and you can add your own.
- **Slip logging**: an honest record of sticks smoked or packs bought. A slip adjusts your totals but does not reset your clock, and the page shows what to do in the next ten minutes.
- **Support chat**: a guided chat with prewritten replies, plus a shortcut to call your support person.

## Getting started

1. Download or clone this repo.
2. Open `index.html` in a browser (it forwards to `dashboard.html`).
3. Open **Settings** at the bottom of the page, set the day and time of your last stick, and save.

The other settings start at 10 sticks a day and 4 € a pack of 20. Change them to match yours, and add your reasons for quitting, a savings goal, and a support person if you want one.

## Your data

- Your data is stored in the browser you use, on that device only. Nothing is sent anywhere.
- **Download backup** saves a copy you can keep or move to another device, and **Restore backup** loads it.
- **Erase everything** clears it.
- This repo contains only the app. It holds no quit date, craving log, or other personal data.

## Files

```
Quit-smoking/
├── index.html             # forwards to dashboard.html
├── dashboard.html         # the whole app: page, styles, and script in one file
├── build-claude-page.py   # builds claude-page.html from dashboard.html
└── claude-page.html       # generated copy for publishing as a claude.ai page
```

`dashboard.html` is the file to edit. It has no dependencies and loads nothing from the internet.

## Publishing on claude.ai (optional)

The app can also run as a page on claude.ai, where your data syncs to your account instead of staying in one browser. That version needs a copy without the outer page wrapper. After changing `dashboard.html`, rebuild it:

```bash
python3 build-claude-page.py
```

## A note

This is a self-help tool, not medical advice. If you want support with quitting, a doctor or a stop-smoking service can help.
