# Snowy 3.0 on the Monaro: a zone carbon model with trees, soil C, biochar and ERW (Dec 2026)

This is a scenario model, not a forecast. Every parameter is either an assumption or anchored to a cited figure. The results are in `snowy3_zone_model.csv`.

## Zones (1,000,000 ha)
- **Intensive**, 350,000 ha: cultivated, improved and lovegrass-converted paddocks; productive pasture; no P limitation.
- **Extensive**, 550,000 ha: unfertilised native-ish pasture, low lovegrass, some woodland regeneration.
- **Riparian and wetland**, 50,000 ha; **protected grassland**, 50,000 ha, with no inputs.

## Pathways and parameters (low / central / high)
- **Trees:** cover 10% of the intensive zone and 15% of the extensive zone. They sequester 4 / 8 / 12 tCO2/ha/yr in intensive plantings and 1.5 / 3 / 5 in extensive regeneration.
- **Soil organic C:** intensive 0.4 / 1.1 / 2.2 tCO2/ha/yr; extensive 0 / 0.4 / 1.1. These are anchored to Sanderman et al. 2010 (0.1–0.6 tC/ha/yr). In a dry year the soil loses carbon.
- **Biochar from labile biomass:**
  - ANPP = WUE × (rain − 150 mm), with WUE 12 / 15 / 18 kg DM/ha/mm (intensive) and 6 / 8 / 10 (extensive).
  - Harvested surplus is 20 / 25 / 35% of ANPP (intensive) and 10 / 15 / 25% (extensive). This is multiplied by 0.2 in dry years and 1.4 in wet years.
  - Feedstock C content is 0.45. The share of C retained in biochar is 0.25 / 0.40 / 0.50; CSIRO's 2025 roadmap cites 12–25% for slow pyrolysis, so the central value may be optimistic.
  - 100-year persistence is 0.70 / 0.80 / 0.88 (Woolf et al. 2021, cool soils).
  - Process losses are 15 / 10 / 5%. A further 10% is deducted for soil C inputs forgone because the biomass is removed.
- **ERW:**
  - Basalt is applied at 10 t/ha/yr (intensive) and 5 t/ha/yr (extensive).
  - Realised CDR is 0.005 / 0.02 / 0.05 tCO2 per t rock, multiplied by 0.3 in dry years and 1.5 in wet years. The anchors are Beerling 2024 (~0.05 t/t, cation-based potential), Hasemer et al. 2024, Vienne et al. 2026, Buckingham et al. and Tefera et al. 2026.
  - Supply-chain emissions are 0.01 tCO2/t rock.
- **Riparian and wetland:** 1 / 2 / 4 tCO2/ha/yr.
- **Rainfall years:** dry 450 mm, average 650 mm, wet 850 mm. For comparison, Cooma Airport's mean is 537.5 mm (BoM 070217) and Bombala's is 650.9 mm.

## Results (Mt CO2/yr over 1M ha)
| Parameters | Dry | Average | Wet |
|---|---|---|---|
| Low | −0.08 | 0.54 | 0.88 |
| Central | −0.07 | 1.67 | 2.64 |
| High | −0.19 | 3.64 | 5.80 |

Per-hectare rates in the high case in a wet year are 8.98 tCO2/ha (intensive) and 4.28 (extensive). These are close to the targets of 10 and 5.

By pathway, central case, average year: soil C 0.70 Mt, trees 0.53, biochar 0.37, ERW 0.06.
By pathway, high case, wet year: soil C 2.22 Mt, biochar 1.92, trees 1.25, ERW 0.41.

**Arithmetic check:** even at the target rates (10 t/ha on 350k ha plus 5 t/ha on 550k ha), the total is 6.25 Mt. Reaching 10 Mt needs 10 t/ha on every hectare.

## Costs (A$, central case, average year; all my assumptions)
| Pathway | Cost assumption | Cost per tCO2 |
|---|---|---|
| Trees | $250 per planted ha per yr | ~$31–83 |
| Soil management | $100/ha (intensive), $30/ha (extensive) | ~$75–91 |
| Biochar | $160 per t DM processed | ~$374 (~$258 in the high case) |
| ERW | $35 per t rock delivered and spread | ~$3,500 |

- The blended cost is about $280/t and the total about $439M/yr.
- None of this credits the agronomic value (liming, water holding) or any energy co-products.
- For ERW to reach about A$140/t (roughly EU ETS €82 × 1.7) on carbon alone, it needs about 0.26 tCO2 net per t rock. That is near basalt's theoretical maximum.

## Key sources
- Tefera, Green, Holden, Sarkar, Bird & Nelson 2026, *Biogeochemistry*, doi:10.1007/s10533-026-01399-9 (review; read via summary only)
- Hasemer, Borevitz & Buss 2024, *Frontiers in Climate* 6:1352825, doi:10.3389/fclim.2024.1352825
- Buss, Hasemer, Sokol, Rohling & Borevitz 2024, *Communications Earth & Environment* 5:602, doi:10.1038/s43247-024-01771-3
- Beerling et al. 2024, *PNAS* 121(9):e2319436121
- Vienne et al. 2026, *SOIL* 12:421–440, doi:10.5194/soil-12-421-2026
- Rineau et al. 2026, *Biogeosciences* 23:2261–2276
- Buckingham, Henderson, Holdship & Renforth, UK soil-core ERW study (Oxford; journal not confirmed)
- Nelson & Buss 2024, *The Conversation*, reporting a North Queensland sugarcane trial (*Sci Total Environ*, doi:10.1016/j.scitotenv.2024.176568)
- Woolf et al. 2021, *Environ Sci Technol* 55:14795–14805
- CSIRO 2025 CDR Roadmap; S&P Global EUA prices (€82.40 on 5 Oct 2026)
- Lennox, Geological history of the Monaro (Snowy Monaro Regional Council): Monaro Volcanics ~1,930 km², 56–34 Ma
