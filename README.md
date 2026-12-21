# My portfolio site, step by step

I'm Sunil Kumar, a video editor and motion designer. This is the code for my portfolio site, and the 30 steps it took to get here, from 12 to 20 December 2026. It isn't live yet and some text is still placeholder.

![About section: me in sunglasses, with the text revealing word by word](screenshots/26a.jpg)

It is one `index.html` with no framework and no build step. The film at the top is drawn with WebGL, and [GSAP](https://gsap.com) handles the scroll animation. I directed it and made the design choices, and Claude Code wrote the code.

## Read the history

Every step below is one commit. I kept a dated copy of the page each time I changed direction, then turned those copies into commits afterwards, so the commit dates are the dates on the copies. Steps 27 to 29 were made on 17 December and committed on the 20th. Client names and clips are removed throughout.

```bash
git log --reverse --stat
```

## How I built it

### 1. Finding the look (12 December)

**1. Video hero.** I started with my intro film full screen, where the mouse ripples the picture and splits its colours. [lusion.co](https://lusion.co) gave me the idea.

**2. Light rebuild.** The scroll effects got in the way of the work, so I went back to a plain page with clear sections.

**3. Film fades into the site.** The film stays pinned, sinks to black, and the site rises over it. The pinned film is still how the site opens today.

**4. Editor look.** It looked too much like a product page, so I tried big Syne caps, film strips and a running timecode.

![Step 4: big caps](screenshots/04.jpg)

**5 to 7. Calmer type.** The caps were too loud. I tried Google Sans, then Helvetica Neue in five weights, then cut that to two.

**8. Editorial.** White page, quiet headings, and one big italic red word in each.

![Step 8: white page with one red word](screenshots/08.jpg)

**9 and 10. Galleries.** Each category became a row of big cards you swipe sideways, and each section slides over the one before it.

### 2. Going dark and green (13 and 14 December)

**11. Black.** Video looks better on black, so the whole site switched.

**12. My own green.** I dropped the red and took the green straight from my intro film (`#89d343`). Headings went down to one line at one size.

![Step 12: black page, green accent](screenshots/12b.jpg)

**13. Tighter type.** Helvetica Neue Medium packed close, with Bodoni 72 Book Italic for the green word.

**14 to 17. A moving strip.** A row of edits drifts past under the intro line and pauses when you hover.

### 3. Real work, and me (14 and 15 December)

**18. Zoom.** The film now grows slowly from 1x to 1.3x as it fades. That came from [valentin-cheval.netlify.app](https://valentin-cheval.netlify.app), which also inspired the closing panel, the About section and its text reveal.

**19 and 20. Closing panel.** A grainy glow rises out of black. I tried orange first and kept the green.

| Orange | Green |
|---|---|
| ![Orange glow](screenshots/19a.jpg) | ![Green glow](screenshots/19b.jpg) |

**21 and 22. Me, keyed and lit.** I made a still from my own photo in Gemini, turned it into a short clip in Flow, and keyed it. The light on it moves with the mouse.

![Step 22: the cut-out on the closing panel](screenshots/22.jpg)

**23. Five real sections.** Motion design, talking heads, ads, travel and story films, each with its own layout.

**24. About, driven by scroll.** The camera starts close on my face and pulls out while I put on sunglasses. Scrolling plays 120 still frames, so it runs forwards and backwards.

| Start | Scrolled |
|---|---|
| ![Close on my face](screenshots/24a.jpg) | ![Putting on sunglasses](screenshots/24b.jpg) |

**25. Less boxy.** I removed the lines under the labels and the corner marks on the videos. Hovering a clip now lifts it with a soft white glow.

**26. Words that light up.** The About text goes from dim grey, through a soft blur, to white as you scroll.

### 4. Finishing touches (17 and 20 December)

**27. One glow colour.** The white hover glow looked like it came from another site. Cards, buttons and links now glow in the same green.

**28. No hard line.** The glow still had a thin ring around it. I took the ring out and kept the soft halo.

**29. Squircles.** Every corner is a smooth squircle where the browser supports it, and a normal round corner where it doesn't. The grey phone body around the talking-head clips is gone too.

**30. A quieter ending.** The closing panel repeated the contact links right above it, so the second list went. What's left is one line, the copyright and a way back to the top.

### 5. Reordering and a 3-D timeline (22 December)

**31. Fewer labels, more room.** The 01/02 numbers went, and motion design got a grid with space for four wide videos.

**32. New sections.** Ads and films came out. Travel is a straight drifting row, the service cards glow on hover, the process became a drawn edit timeline, and the page ends on a green contact section.

**33. Me, earlier.** About now comes right after the work, and the contact section fits on one screen.

**34. A timeline with depth.** The edit timeline lies at a slant and crosses the screen in one short scroll. The playhead makes the cuts, and each step and clip lights up as it gets there.

![Step 34: the slanted edit timeline](screenshots/34.jpg)

**35. Gliding.** Menu links race through the page and slow into place. When the intro film ends, the page moves on by itself, unless you've already scrolled.

## Run it

```bash
python3 -m http.server 5173
```

Then open http://localhost:5173. The work sections show empty boxes because client videos aren't in this repo. The numbers, brand names, reviews and contact details in this copy are placeholders. It is built for desktop only so far.

## What's in here

| Path | What it is |
|---|---|
| `index.html` | The whole site |
| `media/` | My intro film and the 120 About frames |
| `tools/build_media.py` | Makes the loops, posters and 720p versions from finished edits |
| `tools/build_avatar_seq.sh` | Keys a green-screen clip into the About frames |
| `screenshots/` | One or two pictures per step, numbered by step |
