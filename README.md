# Ocean Park Resident Digital Twin

One 3D map for where to eat, play and relax in Vinhomes Ocean Park 1, Hanoi.

Course project for COMP5320FAL26 Advanced Software Engineering (S.CECS, MSCS).

**Status:** proposal stage. No application code yet. Read the [one-page proposal](proposal.pdf).

![Concept of the 3D map, showing an online kitchen that delivers to a resident](figures/concept.png)

*Concept only. The layout, kitchen and post count are examples.*

## Problem

Many Ocean Park food sellers are online only, with no shop to walk into. Reviews are scattered across social posts, mostly in Vietnamese. We collect them, organise them and place them on a 3D map.

## Features

The first six features make up version one. The rest follow if time allows.

| No. | Feature | Part | Version one |
| --- | --- | --- | --- |
| 001 | Find online-only food sellers | Directory | Yes |
| 002 | Explore food and fun by building | 3D map | Yes |
| 003 | Read scattered reviews as one summary | Reviews | Yes |
| 004 | See hottest, popular and most talked about | Ranking | Yes |
| 005 | Get suggestions that fit your taste | For you | Yes |
| 006 | Search Vietnamese without accents | Search | Yes |
| 007 | Filter by dish, price, distance and delivery | Search | Later |
| 008 | Save, rate or correct a listing | Feedback | Later |
| 009 | Sellers claim and update their page | Sellers | Later |

## How it works

![System diagram: sources feed the crawler, Vietnamese AI and database, which serve the 3D map and suggestions](figures/system.png)

Each member leads one component.

| Component | Responsibility | Lead |
| --- | --- | --- |
| 1. Crawler | Collect posts and remove spam | To be agreed |
| 2. Vietnamese AI | Extract seller, dish, price and opinion | To be agreed |
| 3. Database | Merge and store listings, serve the API | To be agreed |
| 4. 3D map | Show sellers and places by building | To be agreed |
| 5. Suggestions | Rank listings and match them to each resident | To be agreed |

## How suggestions are ranked

| List | Rule |
| --- | --- |
| Hottest | Fastest rise in posts over 7 days |
| Popular | Best ratings and most saves over 90 days |
| Most talked about | Most separate posts over 30 days |
| For you | Closest to your tastes, budget and building |

## Technical requirements

| No. | Requirement | Target |
| --- | --- | --- |
| 010 | Collect Threads posts through its API | Daily |
| 011 | Extract seller, dish, price and opinion | 80% F1 |
| 012 | Merge posts about the same seller correctly | 90% |
| 013 | List verified sellers and places | 150 |
| 014 | Answer a search | Within 2 seconds |
| 015 | Load the 3D map on a phone | Within 5 seconds |
| 016 | Link to the original post and store no usernames | All posts |
| 017 | Test and review every code change | All changes |

## Data and privacy

- **Threads:** we use the official [keyword search API](https://developers.facebook.com/documentation/threads/keyword-search). Searching other people's public posts needs approval from Meta. Until then, we use posts collected by hand and links that sellers or residents submit.
- **Maps:** building and road outlines come from [OpenStreetMap](https://www.openstreetmap.org/copyright), © OpenStreetMap contributors, under the Open Database License.
- **Home sellers:** we show a building or delivery area, never an exact home address without the seller's consent.

## Team

- Pham Doan Phuong Anh
- Arman Bakhytuly Akhylbekov
- Nguyen Hoang Long
- Nguyen Quoc Linh
- Phung Hai Dang

## Repository contents

| Path | Contents |
| --- | --- |
| `proposal.pdf` | One-page proposal |
| `proposal.tex` | LaTeX source of the proposal |
| `figures/` | Images, and the Python script that draws them |

To rebuild the proposal, run this from the repository root:

```bash
pdflatex proposal.tex
```

To redraw the figures, install the Liberation Sans font, then run:

```bash
pip install matplotlib
cd figures
python draw_figures.py
```
