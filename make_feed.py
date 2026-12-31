import os, subprocess, html, datetime
from email.utils import format_datetime
from PIL import Image, ImageDraw, ImageFont
R=os.path.dirname(os.path.abspath(__file__)); BASE="https://raw.githubusercontent.com/jborevitz/regenpodcast/main/"
# cover art
W=3000; im=Image.new("RGB",(W,W),(46,64,43)); d=ImageDraw.Draw(im)
for i in range(12):  # rolling hills bands
    y=1900+i*95; d.ellipse((-800+i*120, y, W+800-i*90, y+1800), fill=(70+i*6, 95+i*5, 55+i*3))
d.ellipse((2150,450,2650,950), fill=(240,200,90))
fb=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",360)
fs=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",130)
d.text((220,700),"Ground",font=fb,fill=(250,245,230)); d.text((220,1080),"Truth",font=fb,fill=(250,245,230))
d.text((230,1560),"Regenerative agriculture research",font=fs,fill=(235,230,210))
d.text((230,1720),"Light · Water · Minerals · Ecosystems · People",font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",95),fill=(220,215,195))
im.save(f"{R}/cover.jpg",quality=88)
eps=[
 ("v1/audio/Ep1-Reading-the-Monaro.mp3","v1 Ep1: Reading the Monaro from the road","Treeless basalt plains, native grasslands, ribbon gum dieback, improved pastures, lovegrass, no-till and rotational grazing, and regional comparisons.",9),
 ("v1/audio/Ep2-Sheep-Cattle-and-the-Economy.mp3","v1 Ep2: Sheep, cattle and the regional economy","Sheep, wool and cattle markets, land values, carbon buyers, Jindabyne tree changers and Bombala forestry.",10),
 ("v1/audio/Ep3-Eyes-in-the-Sky.mp3","v1 Ep3: Eyes in the sky","Sentinel-2, PaddockTS paddock time series, the shelterbelts package and TERN national tree map, and agroforestry.",11),
 ("v1/audio/Ep4-Carbon-and-Microbes.mp3","v1 Ep4: Carbon and microbes","Soil carbon ACCUs, POM vs MAOM, the Berridale trial, biochar and rock weathering, microbial products and nitrogen fixation.",12),
 ("v1/audio/Ep5-Water-and-Carbon.mp3","v1 Ep5: Water and carbon cycles","Stomata to landscapes: the soil sponge, swampy meadows and Mulloon rehydration, and Kosciuszko peatlands.",13),
 ("audio/Ep1-Light.mp3","Cycle 1: Light","Photosynthetic efficiency limits, Monteith and leaf area under grazing, C3 vs C4 and the BioCON reversal, engineering photoprotection, belowground carbon allocation, and reading light capture from Sentinel-2.",20),
 ("audio/Ep2-Water.mp3","Cycle 2: Water","Transpiration efficiency and carbon isotope breeding, water-limited yield, the soil sponge evidence, vertic clays, swampy meadows and rehydration, and alpine peatlands.",21),
 ("audio/Ep3-Soil-Minerals.mp3","Cycle 3: Soil minerals","Nitrogen fixation, acidity and rhizobia, phosphorus-efficient legumes, MAOM saturation, soil carbon credits, enhanced rock weathering, and the evidence on microbial products.",22),
 ("audio/Ep4-Ecosystems-Succession.mp3","Cycle 4: Ecosystems and succession","State-and-transition models, nutrient thresholds and sugar addition, kangaroo grass and fire, lovegrass apomixis, ribbon gum dieback, and grazing meta-analyses.",23),
 ("audio/Ep5-Human-Economy.mp3","Cycle 5: The human cycle","Livestock supply cycles, export markets, land value capitalisation, Jindabyne, carbon and natural capital investment, and the Bombala softwood gap.",24),
 ("audio/Ep6-Sparing-and-Sharing.mp3","Ep6: Spare the grassland, intensify the broken land","Conservation vs production on the Monaro: the phosphorus and stocking threshold, land sparing vs sharing, mapping never-cultivated grassland vs improved and invaded paddocks, shelterbelts and filter strips as boundaries, lovegrass controversy, and learning rates.",40),
 ("audio/Ep7-Restoration-and-Dual-Investment.mp3","Ep7: Creeks, swamps and the dual investment","Riparian fencing outcomes, swampy meadows and peat, Mulloon and natural sequence evidence, BCT, the Nature Repair Market and ACCUs, a Snowy 3.0 scale test (1M ha, 10 MtCO2/yr), and a staged ten-year plan.",41),
 ("audio/Ep8-The-Briefing.mp3","Ep8: The briefing (research report)","The research report behind Ep6 and Ep7 as a briefing: an evidence scorecard for ten claims, steelmanned controversies, a ten-year plan with decision gates and indicators, and the list of what remains unverified.",42),
 ("audio/Ep9-Rock-Weathering-Monaro.mp3","Ep9: Enhanced rock weathering on the Monaro","Basalt ERW mechanism, field evidence (Beerling 2024, Hasemer/Borevitz/Buss 2024, Queensland sugarcane, Vienne 2026, UK cores, Rineau 2026, Tefera 2026 review), acidity and nitrogen, Monaro rainfall, costs vs EU carbon prices.",50),
 ("audio/Ep10-Biochar-Rock-and-Snowy3.mp3","Ep10: Biochar, rock and a Snowy 3.0 model","Labile biomass to biochar, nitrogen and feedstock choice, biochar persistence, biochar plus basalt synergies, and a zone model of 1M ha across dry, average and wet years with costs per tonne.",51),
 ("audio/Ep11-How-DAESim-Works.mp3","Ep11: How DAESim works","The Dynamic Agro-Ecosystem Simulator: the 2022 natural capital model and DAESim2's leaf-to-canopy physiology, plant hydraulics, allocation, crop phenology, perennial pasture extensions, and how to estimate carbon and water flux under management.",52),
 ("audio/Ep12-DAESim-Results.mp3","Ep12: What the DAESim runs found","Harvestable pasture biomass, soil carbon input limits, nutrient export, net biochar carbon, water savings from defoliation, late cured harvest and the 3-cans-to-1 grazing rule at Nimmitabel and Cooma.",53),
 ("audio/Ep13-Mapping-Regen-Islands.mp3","Ep13: Mapping regen islands","Rock weathering follow-up (pH, bicarbonate durability, drainage, aggregates), then spatial design: gully and ridge points at elevation steps, applied nucleation and woodland islets, contour tree rows, connectivity conservation, staging from points to grassy woodlands.",54),
 ("audio/Ep14-Paropsisterna-Beetles.mp3","Ep14: Paropsisterna, the eucalypt leaf beetles","Taxonomy, life cycle, hosts and flush feeding, larval cyanide defence, leaf chemistry gaps, generations and diapause, a degree-day model with a flush gate, defoliation and tree water use, and how to collect data with photos, drones and Sentinel-2.",55),
 ("audio/Ep15-Old-Species-Young-Species.mp3","Ep15: Old species, young species","Why spots and shells can mislead, how mothers' lines and many nuclear genes separate old species from young ones, one health biodiversity genomics across leaf, insect and soil, where bias creeps in, and how students and citizen scientists can help with iNaturalist photos and barcoded samples.",56),
 ("audio/Ep16-Flying-the-Forest.mp3","Ep16: Flying the forest","How drone photos become tree heights: overlap at the treetops, why leaves defeat ordinary matching, the same trees flown three days apart, 81 trees found by computer, and Avonside's lidar heights. Then the flow chart: draping each visit's photos over one standing 3D forest instead of rebuilding it, what is new in that and what it saves. Figures: https://github.com/jborevitz/regenpodcast/tree/main/figures",57),
 ("audio/Ep17-How-a-Tree-Builds-Its-Stem.mp3","Ep17: How a tree builds its stem","Bark, phloem, cambium, sapwood and heartwood, why trees may grow at night, how branches form and Da Vinci's rule. Then a growth model built from yearly rings, and how a computer's drawing of a real gum tree connects to it, or doesn't yet. Figures: https://github.com/jborevitz/regenpodcast/tree/main/figures",58),
 ("audio/Ep18-Ecosystem-Wicks-and-Effective-Rain.mp3","Ep18: Ecosystem wicks and effective rain","A tree is an umbrella and a wick. Following rain at Avonside through canopy, litter and soil, why an hourly model could not see the wick, and what all this may or may not have done to ten years of tree growth. Figures: https://github.com/jborevitz/regenpodcast/tree/main/figures",59),
 ("audio/Ep19-The-Mountain-Buggy.mp3","Ep19: The Mountain Buggy","A walking-pace electric buggy built from fat-bike wheels, sharing its corners with a farm robot. Gearing against hills, why it tips, the lever that lifts it, turning on the spot, what it costs, and the hard safety questions about children on farm vehicles. A design only: nothing has been built.",60),
 ("audio/Ep20-Cutting-the-Forest-Track.mp3","Ep20: Cutting the forest track","Thirteen turns down a steep hill at Avonside: how the line was chosen, why hairpins cost so much, a creek with a bedrock floor, and what changes now that the turns turn out to be building-size rock slabs instead of soil.",61),
 ("audio/Ep21-Same-Trees-Two-Machines.mp3","Ep21: Same trees, two machines","194 trees at Avonside measured by laser in 2018 and by drone on 27 December 2026. The drone reads about 1.1 m taller. Why that is not yet growth, the candlebark that halved, and the five things to do next.",62),
 ("audio/Ep22-The-Rock-Digger.mp3","Ep22: The rock digger","A catch-up on the machine for building the forest track: how it learned to squeeze from 2 m to 1.5 m, four hinged plates that dig and carry, a winch round the centre stack that hauls it up to a big tree, and a steering motor that spins each wheel round and round to wind it up or down, all four together or one at a time. A design only: nothing has been built. Handout: https://github.com/jborevitz/regenpodcast/blob/main/handouts/ep22-the-rock-digger.md",63),
 ("audio/Ep23-Growing-the-Forest-Track.mp3","Ep23: Growing the forest track","Ten minutes on letting water widen the track: start with a rock gully, then loosen, flush and reset. Why twice the width is about four times the digging, what could undo it, and how a winch and a line of trees change the plan. A design only. Handout: https://github.com/jborevitz/regenpodcast/blob/main/handouts/ep23-growing-the-forest-track.md",64),
 ("audio/Ep24-Look-Up.mp3","Ep24: Look up: measuring stems and forks","Crown, height or stems: which tells you how much wood is in a tree? Why radius squared rules, why our own drone cloud can't weigh a tree yet, and a five-pass flight plan that ends under the crown with the camera pointing up. Plus six trees that need a tape measure. Handout: https://github.com/jborevitz/regenpodcast/blob/main/handouts/ep24-look-up.md",65),
]
items=[]
for n,(path,title,desc,minute) in enumerate(eps):
    full=f"{R}/{path}"; size=os.path.getsize(full)
    dur=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",full]).decode())
    dt=datetime.datetime(2026,12,13 if minute<40 else (14 if minute<50 else (17 if minute<54 else (21 if minute<55 else (22 if minute<56 else (23 if minute<57 else 28))))),9,min(minute,59),tzinfo=datetime.timezone.utc)
    if minute>=60: dt=datetime.datetime(2026,12,30,9,minute-60,tzinfo=datetime.timezone.utc)   # Ep19 onward
    h,m,s=int(dur//3600),int(dur%3600//60),int(dur%60)
    items.append(f"""  <item>
   <title>{html.escape(title)}</title>
   <description>{html.escape(desc)}</description>
   <itunes:summary>{html.escape(desc)}</itunes:summary>
   <enclosure url="{BASE}{path}" length="{size}" type="audio/mpeg"/>
   <guid isPermaLink="false">groundtruth-{path}</guid>
   <pubDate>{format_datetime(dt)}</pubDate>
   <itunes:duration>{h:02d}:{m:02d}:{s:02d}</itunes:duration>
   <itunes:episodeType>full</itunes:episodeType>
   <itunes:explicit>false</itunes:explicit>
  </item>""")
items.reverse()
feed=f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd" xmlns:atom="http://www.w3.org/2005/Atom">
 <channel>
  <title>Ground Truth: Regenerative Agriculture Research</title>
  <link>https://github.com/jborevitz/regenpodcast</link>
  <atom:link href="{BASE}feed.xml" rel="self" type="application/rss+xml"/>
  <language>en-au</language>
  <description>A research briefing on regenerative agriculture in south-eastern Australia, organised around five cycles: light, water, soil minerals, ecosystems and succession, and the human economy. Recent science and market data, with evidence and speculation clearly separated. Voices are synthetic (Kokoro TTS).</description>
  <itunes:author>Ground Truth</itunes:author>
  <itunes:summary>Research-led regenerative agriculture podcast anchored on the Monaro and Southern Tablelands, NSW.</itunes:summary>
  <itunes:image href="{BASE}cover.jpg"/>
  <image><url>{BASE}cover.jpg</url><title>Ground Truth: Regenerative Agriculture Research</title><link>https://github.com/jborevitz/regenpodcast</link></image>
  <itunes:category text="Science"><itunes:category text="Earth Sciences"/></itunes:category>
  <itunes:category text="Business"/>
  <itunes:explicit>false</itunes:explicit>
  <itunes:type>episodic</itunes:type>
{chr(10).join(items)}
 </channel>
</rss>
"""
open(f"{R}/feed.xml","w").write(feed); print("ok", len(items))
