# Ground Truth: a regenerative agriculture research podcast

A research briefing podcast on regenerative agriculture in south-eastern Australia, anchored on the Monaro and Southern Tablelands (Canberra to Kosciuszko). Two hosts, Sarah and Tom, report recent scientific and economic research, explain mechanisms, give the numbers, and say out loud when they move from evidence into speculation.

The series is organised around **five interacting cycles**: light, water, soil minerals, dynamic ecosystems and succession, and the human cycle (social, economic and international demand). See [EDITORIAL.md](EDITORIAL.md) for the editorial rules. The plan is weekly episodes.

## Subscribe
Podcast RSS feed (Apple Podcasts: Library → ⋯ → **Follow a Show by URL**):

```
https://raw.githubusercontent.com/jborevitz/regenpodcast/main/feed.xml
```

Episodes 19 to 21 use quicker Piper voices (`make_audio_fast.py`); the others use Kokoro (`make_audio.py`). Regenerate the feed after adding episodes with `python3 make_feed.py`. Edit the episode list inside the script first.

## Series 1 (v2, December 2026): the five cycles

| # | Cycle | Audio | Script |
|---|-------|-------|--------|
| 1 | Light: photosynthesis, C3/C4, leaf area, seeing light capture from space | [MP3](audio/Ep1-Light.mp3) | [text](scripts/ep1-light.txt) |
| 2 | Water: transpiration efficiency, infiltration, rehydration, peatlands | [MP3](audio/Ep2-Water.mp3) | [text](scripts/ep2-water.txt) |
| 3 | Soil minerals: N fixation, P, acidity, MAOM, rock weathering, microbes | [MP3](audio/Ep3-Soil-Minerals.mp3) | [text](scripts/ep3-soil-minerals.txt) |
| 4 | Ecosystems and succession: state-and-transition, lovegrass, dieback, grazing evidence | [MP3](audio/Ep4-Ecosystems-Succession.mp3) | [text](scripts/ep4-ecosystems-succession.txt) |
| 5 | Human: sheep, wool and cattle markets, global demand, land, carbon, investment, forestry | [MP3](audio/Ep5-Human-Economy.mp3) | [text](scripts/ep5-human-economy.txt) |

Episodes run 14 to 19 minutes (about 81 minutes in total) and ends with economic and ecological opportunities plus open research questions. Market figures are as of early to mid December 2026.

## Series 2 (December 2026): production and conservation

| # | Topic | Audio | Script |
|---|-------|-------|--------|
| 6 | Spare the grassland, intensify the broken land: P and stocking thresholds, sparing vs sharing, mapping land classes, shelter and filter strips, lovegrass, learning rates | [MP3](audio/Ep6-Sparing-and-Sharing.mp3) | [text](scripts/ep6-sparing-and-sharing.txt) |
| 7 | Creeks, swamps and the dual investment: riparian and swampy meadow restoration, Mulloon, BCT, Nature Repair Market, ACCUs, a "Snowy 3.0" scale test, ten-year plan | [MP3](audio/Ep7-Restoration-and-Dual-Investment.mp3) | [text](scripts/ep7-restoration-and-dual-investment.txt) |
| 8 | The briefing: the research report as an episode, with an evidence scorecard, steelmanned controversies, plan decision gates, and the unverified research agenda | [MP3](audio/Ep8-The-Briefing.mp3) | [text](scripts/ep8-the-briefing.txt) |
| 9 | Enhanced rock weathering on the Monaro: mechanism, field evidence, acidity and nitrogen, rainfall, costs | [MP3](audio/Ep9-Rock-Weathering-Monaro.mp3) | [text](scripts/ep9-rock-weathering-monaro.txt) |
| 10 | Biochar, rock and a Snowy 3.0 model: labile biomass, N, persistence, synergies, zone model by rainfall year | [MP3](audio/Ep10-Biochar-Rock-and-Snowy3.mp3) | [text](scripts/ep10-biochar-rock-and-snowy3.txt) |
| 11 | How DAESim works: natural capital model, DAESim2 physiology, crop and perennial types, carbon and water flux under management | [MP3](audio/Ep11-How-DAESim-Works.mp3) | [text](scripts/ep11-how-daesim-works.txt) |
| 12 | What the DAESim runs found: offtake vs soil C input, nutrients, net biochar, water, beer-can rule | [MP3](audio/Ep12-DAESim-Results.mp3) | [text](scripts/ep12-daesim-results.txt) |
| 13 | Mapping regen islands: ERW pH and drainage follow-up, gully/ridge points, applied nucleation, contour rows, connectivity, staging | [MP3](audio/Ep13-Mapping-Regen-Islands.mp3) | [text](scripts/ep13-mapping-regen-islands.txt) |
| 14 | Paropsisterna leaf beetles: life cycle, hosts, chemistry, diapause, degree-day model, defoliation and water, monitoring with photos, drones and satellites | [MP3](audio/Ep14-Paropsisterna-Beetles.mp3) | [text](scripts/ep14-paropsisterna-beetles.txt) |
| 15 | Old species, young species: why spots mislead, mothers' lines and many nuclear genes, one health biodiversity genomics across leaf, insect and soil, bias, and how students and citizen scientists can collect | [MP3](audio/Ep15-Old-Species-Young-Species.mp3) | [text](scripts/ep15-old-species-young-species.txt) |
| 16 | Flying the forest: overlap at the treetops, dense matching on leaves, 12 trees flown twice, 81 trees found, Avonside lidar heights, the flow chart, draping photos on one standing 3D model, phenology | [MP3](audio/Ep16-Flying-the-Forest.mp3) | [text](scripts/ep16-flying-the-forest.txt) |
| 17 | How a tree builds its stem: bark, phloem, cambium, sapwood, branching, Da Vinci's rule, the DAESimTreeCell growth model, and how a drone stem fit (QSM) connects to it | [MP3](audio/Ep17-How-a-Tree-Builds-Its-Stem.mp3) | [text](scripts/ep17-how-a-tree-builds-its-stem.txt) |
| 18 | Ecosystem wicks and effective rain: canopy, litter, water repellency, run-on, and what they may or may not have done to trees at Avonside | [MP3](audio/Ep18-Ecosystem-Wicks-and-Effective-Rain.mp3) | [text](scripts/ep18-ecosystem-wicks-and-effective-rain.txt) |
| 19 | The Mountain Buggy: shared wheel corners, gearing and climbing, tipping, the height lever, steer by wire, range, cost, safety | [MP3](audio/Ep19-The-Mountain-Buggy.mp3) | [text](scripts/ep19-the-mountain-buggy.txt) |
| 20 | Cutting the forest track: route search, hairpins, turning on the spot, the creek, and rock slabs instead of soil | [MP3](audio/Ep20-Cutting-the-Forest-Track.mp3) | [text](scripts/ep20-cutting-the-forest-track.txt) |
| 21 | Same trees, two machines: 194 trees by 2018 laser and 2026 drone, why +1.1 m is not yet growth, and the trees that got shorter | [MP3](audio/Ep21-Same-Trees-Two-Machines.mp3) | [text](scripts/ep21-same-trees-two-machines.txt) |
| 22 | The rock digger: squeezing to fit the track, hinged plates, a tree winch on the centre stack, and steering motors that wind the forks up and down | [MP3](audio/Ep22-The-Rock-Digger.mp3) | [text](scripts/ep22-the-rock-digger.txt) |
| 23 | Growing the forest track: loosen, flush and reset, digging against width, floods, and winching from tree to tree | [MP3](audio/Ep23-Growing-the-Forest-Track.mp3) | [text](scripts/ep23-growing-the-forest-track.txt) |
| 24 | Look up: crown against height, why radius squared rules, and flying under the crown to measure stems and forks | [MP3](audio/Ep24-Look-Up.mp3) | [text](scripts/ep24-look-up-measuring-stems-and-forks.txt) |

**Handouts for Ep22 to Ep24:** the rock digger ([page](handouts/ep22-the-rock-digger.md), [PDF](handouts/ep22-the-rock-digger.pdf)), growing the forest track ([page](handouts/ep23-growing-the-forest-track.md), [PDF](handouts/ep23-growing-the-forest-track.pdf)), and look up ([page](handouts/ep24-look-up.md), [PDF](handouts/ep24-look-up.pdf)).

**Follow-along figures for Ep16–18:** [PDF](figures/Ground-Truth-Ep16-18-figures.pdf), with each image in [figures](figures).

The DAESim2 runs behind Ep11–12 are in [DAESimTreeCell/pasture](https://github.com/jborevitz/DAESimTreeCell/blob/main/pasture/REPORT.md) (Taghikhah, Borevitz, Costanza & Voinov 2022, *Ecological Modelling* 468:109930; DAESim2 by Alex Norton, NortonAlex/DAESIM commit 4aa6858). The zone model behind Ep10 is in [research/snowy3-zone-model.md](research/snowy3-zone-model.md) with [CSV](research/snowy3_zone_model.csv). The research behind Ep6–8 is in [research/Grassland conservation and regen investment.md](research/Grassland%20conservation%20and%20regen%20investment.md).

**Snowy 3.0 test (1M ha, $1B/yr, 10 MtCO2/yr).** 10 Mt over 1M ha needs 10 tCO2/ha/yr on every hectare. Soil carbon gives roughly 0.4 to 2.2 tCO2/ha/yr, front-loaded and saturating (Sanderman et al. 2010). Trees can't go on the native grassland. A blended full build gives roughly 1.5 to 4 MtCO2/yr (our estimate), with droughts possibly net negative. So 10 Mt is a theoretical upper bound, not an achievable average even in wet years. At ~$38/ACCU carbon pays well under $1000/ha/yr, so the case rests on the bundle of production, water, biodiversity and carbon.

### Key sources (Episode 24)
**Our own data.** Avonside laser survey, 2018 (734 trees), and the Duffy Ainslie drone cloud, December 2026 (81 trees, 38 with traced limbs, 29 with fitted trunk slices). No stem has been taped yet.

- Jucker T, Coomes DA et al. (2017) *Global Change Biology* 23:177–190. [doi:10.1111/gcb.13388](https://doi.org/10.1111/gcb.13388)
- Brede B, Herold M et al. (2022) *Remote Sensing of Environment* 280:113180. [doi:10.1016/j.rse.2022.113180](https://doi.org/10.1016/j.rse.2022.113180)
- Lau A, Herold M et al. (2018) [Branch architecture of tropical trees](https://cifor-icraf.org/publications/pdf_files/articles/ALau1802.pdf). *Trees*
- Scher CL, Griffoul E, Cannon CH (2019) *Trees* 33:1385–1397. [doi:10.1007/s00468-019-01866-x](https://doi.org/10.1007/s00468-019-01866-x). Leafless trees
- Arseniou G, MacFarlane DW, Raumonen P (2025) *Trees* 39:24. [doi:10.1007/s00468-024-02597-4](https://doi.org/10.1007/s00468-024-02597-4)
- [DJI Mini 5 Pro specifications](https://www.dji.com/ca/mini-5-pro/specs?set_region=CA): camera tilt -90° to 55°, focus from 0.5 m

### Key sources (Episodes 22 and 23)
**Our own designs.** The digger and track design pages, versions 4 to 8, 30 December 2026. Loads, angles and digging volumes are our own estimates, not tests; the assumptions are listed in each [handout](handouts).

- *Ep23.* [Rock chute design guidelines](https://bwsr.state.mn.us/sites/default/files/2021-07/Appendix%2011_Rock%20Chutes%20Design%20Guidelines.pdf) (Minnesota Board of Water and Soil Resources); [NSW controlled activity approvals](https://www.water.dcceew.nsw.gov.au/our-work/licensing-and-approvals/controlled-activity-approvals).

### Key sources (Episodes 19 to 21)
**Our own designs and data.** [solarbike](https://github.com/jborevitz/solarbike): the [buggy](https://jborevitz.github.io/solarbike/mountain-buggy/) and its design note, and the forest track notes, maps and time-lapse on branch `new-forest-track`. [ForestPoints2Trees](https://github.com/jborevitz/ForestPoints2Trees/tree/main/sites/ribbon-oaks): Ribbon Oaks flights, tree heights and names. Rock slabs in the turns: Justin Borevitz, field observation, 30 December 2026. The stone wall sums in Ep20 are a worked example, not a design.

- *Ep19.* [SafeWork SA, quad bikes](https://www.safework.sa.gov.au/industry/agriculture/quad-bikes); [SafeWork NSW, child safety](https://www.safework.nsw.gov.au/hazards-a-z/quad-bikes-and-side-by-side-vehicles/child-safety) and [farm vehicles alert](https://www.safework.nsw.gov.au/safety-alerts/safety-alerts/the-ongoing-risk-of-farm-vehicles-safety-alerts); [Queensland Family and Child Commission](https://www.qfcc.qld.gov.au/sites/default/files/paper-understanding-the-dangers-quad-bikes-and-side-by-side-vehicles.pdf); [WorkSafe Victoria](https://www.worksafe.vic.gov.au/staying-safe-side-sides)
- *Ep20.* Croke J, Mockler S (2001) Gully initiation and road-to-stream linkage in a forested catchment, southeastern Australia. *Earth Surface Processes and Landforms* 26(2):205–217. Read as an abstract only.
- *Ep21.* Winsen M, Hamilton G (2023) *Remote Sensing* 15(6):1694. [doi:10.3390/rs15061694](https://doi.org/10.3390/rs15061694). Multi-angle drone photos against laser scanning: [EGUsphere preprint 2026-6343](https://egusphere.copernicus.org/preprints/2026/egusphere-2026-6343/egusphere-2026-6343.pdf), not peer reviewed. Both read as abstracts only.

### Key sources (Episodes 16 to 18)
**Our own data and runs.** Drone surveys, methods and flight records: [ForestPoints2Trees](https://github.com/jborevitz/ForestPoints2Trees) (approach, data plan and Avonside flights are on branch `ribbon-oaks-flights-2026-12-27`). Avonside crowns and forest types: [pylidarterrain](https://github.com/jborevitz/pylidarterrain/tree/main/examples/avonside_vegetation). Growth model: [DAESimTreeCell](https://github.com/jborevitz/DAESimTreeCell). Effective rain and ten-year growth runs: [terrasim-avonside](https://github.com/jborevitz/terrasim-avonside), report on branch `plan/tree-growth-effective-rain`. The 81-tree map and 38 stem fits come from the private "Duffy Ainslie trees and stems" viewer and are not yet in a repository.

*Episode 16*
- Park JY, Muller-Landau HC et al. (2019) Quantifying leaf phenology of individual trees and species in a tropical forest using UAV images. *Remote Sensing* 11:1534. [doi:10.3390/rs11131534](https://doi.org/10.3390/rs11131534)
- Griebel A, Bennett LT, Arndt SK (2017) Evergreen and ever growing: stem and canopy growth dynamics of a temperate eucalypt forest. *Forest Ecology and Management*. [doi:10.1016/j.foreco.2016.12.017](https://doi.org/10.1016/j.foreco.2016.12.017)
- Dixon DJ, Callow JN, Duncan JMA, Setterfield SA, Pauli N (2021) [Satellite prediction of forest flowering phenology](https://agris.fao.org/search/zh/records/65df83750f3e94b9e5d9594e)
- Hentz AMK et al., [Estimating forest uniformity in *Eucalyptus* spp. and *Pinus taeda* stands using UAV data](https://fs.revistas.csic.es/index.php/fs/article/view/11713), *Forest Systems* (drone heights low by about 0.7 m in eucalypts)

*Episode 17*
- Peters RL et al. (2021) Turgor: a limiting factor for radial growth in mature conifers along an elevational gradient. *New Phytologist* 229:213–229. [doi:10.1111/nph.16872](https://doi.org/10.1111/nph.16872)
- Zweifel R et al. (2021) Why trees grow at night. *New Phytologist* 231:2174–2185. [doi:10.1111/nph.17552](https://doi.org/10.1111/nph.17552)
- Eloy C (2011) Leonardo's rule, self-similarity and wind-induced stresses in trees. [arXiv:1105.2591](https://arxiv.org/abs/1105.2591) (also the source here for the pipe model of Shinozaki et al. 1964 and the exponent range)
- Raumonen P et al. (2015) Massive-scale tree modelling from TLS data. *ISPRS Annals* II-3/W4:189–196. [doi:10.5194/isprsannals-II-3-W4-189-2015](https://doi.org/10.5194/isprsannals-II-3-W4-189-2015)
- Demol M et al. (2022) [Volumetric overestimation of small branches in 3D reconstructions of *Fraxinus excelsior*](https://silvafennica.fi/article/10550). *Silva Fennica* 56

*Episode 18*
- Eldridge DJ, Freudenberger D (2005) Ecosystem wicks: woodland trees enhance water infiltration in a fragmented agricultural landscape in eastern Australia. *Austral Ecology* 30:336–347. [doi:10.1111/j.1442-9993.2005.01478.x](https://doi.org/10.1111/j.1442-9993.2005.01478.x)
- Ellis TW, Leguédois S, Hairsine PB, Tongway DJ (2006) Capture of overland flow by a tree belt on a pastured hillslope in south-eastern Australia. *Australian Journal of Soil Research* 44:117–125. [doi:10.1071/SR05130](https://doi.org/10.1071/SR05130)
- Bulcock HH, Jewitt GPW (2012) Field data collection and analysis of canopy and litter interception in commercial forest plantations in the KwaZulu-Natal Midlands, South Africa. *HESS* 16:3717–3728. [doi:10.5194/hess-16-3717-2012](https://doi.org/10.5194/hess-16-3717-2012)
- Walden LL, Harper RJ, Mendham DS, Henry DJ, Fontaine JB (2015) Eucalyptus reforestation induces soil water repellency. *Soil Research* 53:168–177. [doi:10.1071/SR13339](https://doi.org/10.1071/SR13339)

### Key sources (Episode 15)
Website: [EucBeetle](https://jborevitz.github.io/EucBeetle/), with the photo key, primer design and infographics.
- Ando T et al. (2018) *Nature Communications* 9:3843. [doi:10.1038/s41467-018-06116-1](https://doi.org/10.1038/s41467-018-06116-1); Gautier M et al. (2018) *Current Biology* 28:3296–3302. [doi:10.1016/j.cub.2018.08.023](https://doi.org/10.1016/j.cub.2018.08.023) (ladybird colour patterns and *pannier*)
- Papadopoulou A, Anastasiou I, Vogler AP (2010) *Molecular Biology and Evolution* 27:1659–1672. [doi:10.1093/molbev/msq051](https://doi.org/10.1093/molbev/msq051) (beetle mitochondrial clock, 3.54% per million years); lower published beetle rates are tabulated in [doi:10.1186/1471-2148-12-177](https://doi.org/10.1186/1471-2148-12-177)
- Peixoto L et al. (2018) *PLoS ONE*. [doi:10.1371/journal.pone.0201276](https://doi.org/10.1371/journal.pone.0201276) (1.6% COI difference in *P. cloelia*)
- Quinzin MC, Mardulyn P (2014) *Molecular Phylogenetics and Evolution* 78:14–24. [doi:10.1016/j.ympev.2014.05.003](https://doi.org/10.1016/j.ympev.2014.05.003) (*Gonioctena* introgression)
- Ferguson S et al. (2024) *Genome Research* 34:606–619. [doi:10.1101/gr.277999.123](https://doi.org/10.1101/gr.277999.123) (33 *Eucalyptus* genomes)
- Jurado-Rivera JA et al. (2009) *Proceedings of the Royal Society B* 276:639–648. [doi:10.1098/rspb.2008.1264](https://doi.org/10.1098/rspb.2008.1264) (host plant DNA in Australian leaf beetles)
- Salem H et al. (2017) *Cell* 171:1520–1531. [doi:10.1016/j.cell.2017.10.029](https://doi.org/10.1016/j.cell.2017.10.029) (pectin-digesting symbiont)
- McLaren MR, Willis AD, Callahan BJ (2019) *eLife* 8:e46923. [doi:10.7554/eLife.46923](https://doi.org/10.7554/eLife.46923) (metagenomic bias)
- One Health High-Level Expert Panel (2022) *PLoS Pathogens* 18:e1010537. [doi:10.1371/journal.ppat.1010537](https://doi.org/10.1371/journal.ppat.1010537)
- Insect Investigators: [CSIRO, October 2024](https://www.csiro.au/en/news/All/Articles/2024/October/citizen-science-new-insect-discovery) and [The Conversation via Yahoo News](https://au.news.yahoo.com/found-wasp-students-discovering-insect-191102921.html)
- Ethanol strength and insect DNA: [PMC7883690](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7883690/). Collecting permits by state: [CSIRO ANIC](https://www.csiro.au/en/about/facilities-collections/collections/anic/permit-requirements)

### Key sources (Series 2)
- Dorrough, McIntyre & Scroggie 2011, *Aust J Bot* 59:670–681 (P × stocking response surface)
- Prober et al. 2005, *J Appl Ecol* (sugar, burning, Themeda seed)
- Orgill et al. 2018, *Land Degrad Dev*, doi:10.1002/ldr.2560; Lunt & Morgan 1999, *Aust J Bot*
- Augustiny et al. 2025, *PNAS Nexus* (sparing vs sharing synthesis); Phalan et al. 2011, *Science*
- Watson, Restrepo-Coupe & Huete 2019, *Front Environ Sci* (C3/C4 phenology near Canberra)
- Shennan, Crabbe & Kelly 2025, *Weed Research* (SkySat lovegrass, 89.9%)
- Cleugh & Hughes 2002, *Aust J Exp Agric*; Baker et al. 2018, *Crop Pasture Sci*; Masters et al. 2023, *Anim Prod Sci*
- Lindenmayer et al. 2012, *PLoS ONE*; Belder et al. 2021, *Ecol Appl*
- McKergow et al. 2004, 2006 (*Hydrol Process*); Zhang et al. 2010 (buffer meta-analysis)
- Jansen & Robertson 2001, *J Appl Ecol*; Ede et al. 2011 (Victorian stock exclusion evaluation)
- Prosser et al. 1994 (swampy meadows); Cowley et al. 2020, *Proc Linn Soc NSW*; "Forgotten peatlands of eastern Australia" 2020, *Sci Total Environ* 730:139067; Schuster et al. 2025, *J Environ Manage*
- Peel et al. 2022, *Ecol Manag Restor* 23:25; Aflah, van Ogtrop & Vervoort 2025, MODSIM; Dobes et al. 2013, *Rangeland J* 35:339, doi:10.1071/RJ12098
- Evans, Smith et al. 2024, *Agric Ecosyst Environ* (farm dams)
- Sanderman, Farquharson & Baldock 2010, CSIRO soil carbon review; CSIRO 2022 sequestration potential
- NSW BCT (632,920 ha, $407m, Oct 2026); CER Quarterly Carbon Market Report, Sept quarter 2026

## Series 1 (v1): the original road-trip episodes
A more conversational version built around the Canberra–Kosciuszko drive. It has more local colour and less depth.

| # | Title | Length | Audio | Script |
|---|-------|--------|-------|--------|
| 1 | Reading the Monaro from the road | 26 min | [MP3](v1/audio/Ep1-Reading-the-Monaro.mp3) | [text](v1/scripts/ep1-reading-the-monaro.txt) |
| 2 | Sheep, cattle and the regional economy | 20 min | [MP3](v1/audio/Ep2-Sheep-Cattle-and-the-Economy.mp3) | [text](v1/scripts/ep2-sheep-cattle-economy.txt) |
| 3 | Eyes in the sky (Sentinel-2, PaddockTS, shelterbelts) | 18 min | [MP3](v1/audio/Ep3-Eyes-in-the-Sky.mp3) | [text](v1/scripts/ep3-eyes-in-the-sky.txt) |
| 4 | Carbon and microbes | 21 min | [MP3](v1/audio/Ep4-Carbon-and-Microbes.mp3) | [text](v1/scripts/ep4-carbon-and-microbes.txt) |
| 5 | Water and carbon cycles | 20 min | [MP3](v1/audio/Ep5-Water-and-Carbon.mp3) | [text](v1/scripts/ep5-water-and-carbon.txt) |

## Key sources by cycle

### 1. Light
- Zhu X-G, Long SP, Ort DR (2008) What is the maximum efficiency with which photosynthesis can convert solar energy into biomass? *Current Opinion in Biotechnology* 19:153–159
- Monteith JL (1977) Climate and the efficiency of crop production in Britain. *Phil Trans R Soc B* 281:277–294
- Reich PB et al. (2018) Unexpected reversal of C3 versus C4 grass response to elevated CO2 during a 20-year field experiment. *Science* 360:317–320
- Kromdijk J et al. (2016) Improving photosynthesis and crop productivity by accelerating recovery from photoprotection. *Science* 354:857–861
- De Souza AP et al. (2022) Soybean photosynthesis and crop yield are improved by accelerating recovery from photoprotection. *Science* 377:851–854. [doi:10.1126/science.adc9831](https://doi.org/10.1126/science.adc9831)
- Kuzyakov Y, Domanski G (2000) Carbon input by plants into the soil. Review. *J Plant Nutr Soil Sci* 163:421–431
- Sokol NW, Bradford MA (2019) Microbial formation of stable soil carbon is more efficient from belowground than aboveground input. *Nature Geoscience* 12:46–53

### 2. Water
- Farquhar GD, Richards RA (1984) Isotopic composition of plant carbon correlates with water-use efficiency of wheat genotypes. *Aust J Plant Physiol* 11:539–552
- French RJ, Schultz JE (1984) Water use efficiency of wheat in a Mediterranean-type environment. *Aust J Agric Res* 35:743–764
- Sadras VO, Angus JF (2006) Benchmarking water-use efficiency of rainfed wheat in dry environments. *Aust J Agric Res* 57:847–856
- Minasny B, McBratney AB (2018) Limited effect of organic matter on soil available water capacity. *European Journal of Soil Science* 69:39–47. [doi:10.1111/ejss.12475](https://doi.org/10.1111/ejss.12475)
- Vanderkelen I et al. (2026) Global quantification of the eco-hydrological co-benefits of soil carbon sequestration. *Biogeosciences* 23:3829–3854
- Peel et al. (2022) The Mulloon Rehydration Initiative: the project's establishment and monitoring framework. *Ecological Management & Restoration*. [doi:10.1111/emr.12549](https://doi.org/10.1111/emr.12549)
- RMIT-led study of feral horse impacts on Kosciuszko peatland carbon (2023–24). NSW NPWS horse population surveys (2022, 2025)

### 3. Soil minerals
- Peoples MB et al. (2012) Factors affecting the potential contributions of N2 fixation by legumes in Australian pasture systems. *Crop & Pasture Science* 63:759–786. [doi:10.1071/CP12123](https://doi.org/10.1071/CP12123)
- Sandral GA et al. (2019) Field benchmarking of the critical external phosphorus requirements of pasture legumes for southern Australia. *Crop & Pasture Science* 70:1080–1096. [doi:10.1071/CP19014](https://doi.org/10.1071/CP19014)
- Lavallee JM, Soong JL, Cotrufo MF (2020) Conceptualizing soil organic matter into particulate and mineral-associated forms. *Global Change Biology* 26:261–273
- Georgiou K et al. (2022) Global stocks and capacity of mineral-associated soil organic carbon. *Nature Communications* 13:3797. [doi:10.1038/s41467-022-31540-9](https://doi.org/10.1038/s41467-022-31540-9)
- Orgill SE et al. (2018) Removing grazing pressure from a native pasture decreases soil organic carbon in southern New South Wales, Australia. *Land Degradation & Development* 29:274–283. [doi:10.1002/ldr.2560](https://doi.org/10.1002/ldr.2560)
- Beerling DJ et al. (2024) Enhanced weathering in the US Corn Belt delivers carbon removal with agronomic benefits. *PNAS* 121:e2319436121
- Rose TJ, Gibson AJ, Boschma SP (2025) *Crop & Pasture Science* 76, CP25059. [doi:10.1071/CP25059](https://doi.org/10.1071/CP25059)
- Karst J et al. (2023) Positive citation bias and overinterpreted results lead to misinformation on common mycorrhizal networks in forests. *Nature Ecology & Evolution* 7:501–511
- Carbon Eyes ACCU analyses (2026). Clean Energy Regulator. ERAC soil carbon method review

### 4. Ecosystems and succession
- Westoby M, Walker B, Noy-Meir I (1989) Opportunistic management for rangelands not at equilibrium. *Journal of Range Management* 42:266–274
- Prober SM, Thiele KR, Lunt ID, Koen TB (2005) Restoring ecological function in temperate grassy woodlands: manipulating soil nutrients, exotic annuals and native perennial grasses through carbon supplements and spring burns. *Journal of Applied Ecology* 42:1073–1085
- Carballo J et al. (2023) *Eragrostis curvula* genomes. *Frontiers in Plant Science* 14:1133986. [doi:10.3389/fpls.2023.1133986](https://doi.org/10.3389/fpls.2023.1133986)
- Gosper CR, Cullity J, Paczkowska G (2025) Flupropanate control of African lovegrass. *Australian Journal of Botany* 73, BT25005
- Briske DD et al. (2008) Rotational grazing on rangelands: reconciliation of perception and experimental evidence. *Rangeland Ecology & Management* 61:3–17
- Hawkins H-J (2017) A global assessment of Holistic Planned Grazing compared with season-long, continuous grazing: meta-analysis findings. *African Journal of Range & Forage Science* 34:65–75
- Isbell F et al. (2015) Biodiversity increases the resistance of ecosystem productivity to climate extremes. *Nature* 526:574–577
- Bradley C, Burley J, Pucino N, Borevitz J (2026) National Shelterbelt Structure and Extent in Australian Agricultural Landscapes 2017–2025. TERN. [doi:10.25901/9rcb-9m87](https://doi.org/10.25901/9rcb-9m87)
- Fenner School (ANU) and Greening Australia work on Monaro ribbon gum dieback

### 5. Human
- MLA, Elders, AuctionsPlus, AWEX and RaboResearch market reports (Nov–Dec 2026). MLA Sheep Industry Projections 2026
- Bendigo Bank 2025–26 Australian Agricultural Export Report
- McGrath Rural NSW Property Market Report H2 2026
- Impact Ag, SLM Partners (SLM Agri Carbon Fund, 2023). Soils for Life Strategic Plan 2026–29
- Timberbiz (2025) Bombala mill sold to Borg Group

### Tools
- [PaddockTS](https://pypi.org/project/PaddockTS/) (Borevitz Lab, ANU): Sentinel-2 paddock segmentation and time series
- [shelterbelts](https://pypi.org/project/shelterbelts/) (C. Bradley, ANU): farm tree structure classification

## How the audio is made
Scripts are plain text with one `SARAH:` or `TOM:` line per turn. `make_audio.py` renders them with the open-source [Kokoro](https://github.com/thewh1teagle/kokoro-onnx) text-to-speech model (voices `af_heart` and `am_michael`). It respells local place names for pronunciation, then normalises loudness and encodes a 96 kbps mono MP3 with ffmpeg.

```bash
pip install kokoro-onnx soundfile
# download kokoro-v1.0.onnx and voices-v1.0.bin from the kokoro-onnx GitHub releases (model-files-v1.0)
python3 make_audio.py scripts/ep1-light.txt audio/Ep1-Light.mp3
```
The model paths are hard-coded near the top of `make_audio.py`, so edit them to match where you saved the files.

## Licence

[MIT](LICENSE).
