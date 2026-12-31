# Ep24 handout: look up

Goes with [episode 24](https://github.com/jborevitz/regenpodcast/blob/main/audio/Ep24-Look-Up.mp3) of Ground Truth. Fly high to count the forest, fly low to weigh the tree. 30 December 2026.

## Which measure tells you about the wood?

| Measure | Evidence | Use it for |
| --- | --- | --- |
| Low stem and fork radius | Volume = π × radius² × length | The target; needs close flights |
| Branch structure (QSM) | Finds about 95% of branches over 30 cm thick, 45% of those 10 to 20 cm (Lau 2018) | Big limbs, not twigs |
| Crown × height | Trunk diameter error 9.7 cm, against 13.7 cm for height and 16.6 cm for crown width (Jucker 2017) | The whole farm |
| Crown area | R² 0.77 against 0.62 for height, in eucalypt savanna (Brede 2022) | Open-grown trees |
| Height | Explains a third of crown variation at Avonside (734 trees) | Partner to crown |

## Why radius matters: volume error if a stem reads too fat

| True radius | 1 cm too big | 2 cm | 3 cm |
| --- | --- | --- | --- |
| 5 cm | +44% | +96% | +156% |
| 10 cm | +21% | +44% | +69% |
| 20 cm | +10% | +21% | +32% |
| 40 cm | +5% | +10% | +16% |

Our December cloud cannot do this yet: circles fitted along the same trunk differ by a typical 24% (29 Duffy trees).

## Five passes round one tree

![Five drone passes: overhead, high circle, middle circles, low ring and under the crown](ep24-fig1-five-passes.png)

- One photo at least every 10° round each circle. Change the tilt gradually so the passes join.
- Four printed targets on the ground, taped apart to 5 mm. A 1% scale error adds 3% to volume.
- Bright overcast, little wind. Looking up, expose 1 to 1.5 stops brighter.

**Safety.** Satellite positioning is unreliable under leaves, and sensors may miss twigs and wires. Fly by hand, slowly, in sight, with people well back. Check the CASA rules first. With no clear gap, walk under with a camera instead.

## Six test trees at Avonside

Tape the girth before flying, only as high as you can safely reach. Radius = girth ÷ 6.28.

| Tree | Species | Girth 0.3 m | Girth 1.3 m | Below fork 1 | Limb A | Limb B |
| --- | --- | --- | --- | --- | --- | --- |
| 2251 | Snow gum | | | | | |
| 2738 | Snow gum | | | | | |
| 520 | Candlebark | | | | | |
| 1014 | Candlebark | | | | | |
| 89 | Ribbon gum | | | | | |
| 240 | Ribbon gum | | | | | |

**Pass:** radius within 7% on stems 20 cm and over, and within 15% on limbs of 10 to 20 cm. **Fail:** worse than 10% and 25%. These limits are our own proposal.

## Do first

- [ ] Reprocess the 26 December photos at full size; the current cloud used 20%
- [ ] Tape the six trees
- [ ] Fly one tree twice on the same day, and compare

## Sources

- Jucker T, Coomes DA et al. (2017) *Global Change Biology* 23:177–190. [doi:10.1111/gcb.13388](https://doi.org/10.1111/gcb.13388)
- Brede B, Herold M et al. (2022) *Remote Sensing of Environment* 280:113180. [doi:10.1016/j.rse.2022.113180](https://doi.org/10.1016/j.rse.2022.113180)
- Lau A, Herold M et al. (2018) [Branch architecture of tropical trees](https://cifor-icraf.org/publications/pdf_files/articles/ALau1802.pdf). *Trees*
- Scher CL, Griffoul E, Cannon CH (2019) *Trees* 33:1385–1397. [doi:10.1007/s00468-019-01866-x](https://doi.org/10.1007/s00468-019-01866-x). Leafless trees
- Arseniou G, MacFarlane DW, Raumonen P (2025) *Trees* 39:24. [doi:10.1007/s00468-024-02597-4](https://doi.org/10.1007/s00468-024-02597-4)
- [DJI Mini 5 Pro specifications](https://www.dji.com/ca/mini-5-pro/specs?set_region=CA): camera tilt -90° to 55°, focus from 0.5 m
