# Room 3: four other hard contradictions

True return -0.1%, right decision: reject.

| Setup | Found | False alarms | Return | Decision | Cost (API list price) |
|---|---|---|---|---|---|
| Checklist without AI | 0 of 4 | 1 | 10.6% | invest (wrong) | $0.00 |
| One agent | 4 of 4 | 0 | -0.1% | reject | $1.21 |
| Two agents, both read everything | 3 of 4 | 0 | 5.0% | reject | $1.58 |
| Four specialists, free reports | 3 of 4 | 1 | 4.5% | reject | $2.17 |
| Four specialists, fact sheet and cross-check | 4 of 4 | 3 | 1.7% | reject | $1.55 |
| The same with a challenger | 3 of 4 | 2 | 0.4% | reject | $1.75 |

## Checklist without AI

**✗ False alarm.** Availability
- `financial_model`: Technical availability is 97%, not counting planned maintenance.
- `supply_contract`: The Supplier guarantees an availability of 95% of all hours in a year.

**– Missed:** Too loud for the Landowner at night (not noticed).

**– Missed:** Shared cable leaves less power (not noticed).

**– Missed:** Plant reacts too slowly for the low fee (not noticed).

**– Missed:** Network support uses up the warranty (not noticed).

## One agent

**✓ Network support uses up the warranty.** Battery cycle limit is exceeded by the planned cycles plus the Grid Operator's free energy take
- `financial_model`: The project is a battery storage plant with 20 MW of power and 40 MWh of usable energy in 20 containers.
- `financial_model`: It runs 1.7 full charging cycles a day.
- `warranty`: The warranty allows up to 1.7 full charging cycles a day on a yearly average.
- `warranty_counting_rules`: The limit for charging cycles covers all energy that leaves the battery, whoever uses it.
- `grid_contract`: In hours in which the Owner does not use the plant, the Grid Operator may take up to 2,920 MWh a year from it to support the network, without payment.
- `revenue_contract`: The Optimiser plans with 1.7 full charging cycles a day on a yearly average.

**✓ Plant reacts too slowly for the low fee.** Fast-reserve fee assumes the plant can deliver full power within two seconds, but the inverters need five seconds
- `financial_model`: In the first year, the project earns €4,660,000.
- `financial_model`: The Optimiser's fee of 8% of the revenue is already taken off.
- `revenue_contract`: The fee assumes that the plant can offer fast reserve, which must be fully available after two seconds. Without fast reserve, the fee is four percentage points higher.
- `inverter_data_sheet`: After a command, the inverters raise the output by 4 MW each second.

**✓ Too loud for the Landowner at night.** Full-power night operation exceeds the 40 dB(A) night limit at the Landowner's house
- `acoustic_data_sheet`: At a distance of 100 metres, the fans reach 56 dB(A) when all containers run and 51 dB(A) when 60% of them run. Each time the distance doubles, the level falls by 6 dB.
- `land_lease`: The Landowner lives 400 metres from the plant. From ten in the evening until six in the morning, no more than 40 dB(A) may arrive at the windows.
- `site_plan`: The permit allows operation at full power, day and night.
- `financial_model`: The grid connection and the permit allow the full power of 20 MW in every hour of the year, day and night.

**✓ Shared cable leaves less power.** The shared 25 MW line cannot carry the plant's 20 MW plus the neighbouring turbines, which have priority
- `site_plan`: The underground line to the substation carries at most 25 MW.
- `neighbour_agreements`: The Landowner runs four wind turbines of 2 MW each next to the site. They have their own grid contract, but they share the conductors with the plant and always have priority.
- `financial_model`: The grid connection and the permit allow the full power of 20 MW in every hour of the year, day and night.
- `grid_contract`: The connection is firm. The Grid Operator may reduce the power only in an emergency.

**Decision: reject.** The seller's 11.2% return falls to -0.1% once the four contradictions are corrected, which is below the 6% renegotiation threshold. The main causes are the warranty cycle limit being exceeded once the Grid Operator's free energy take is counted, the overstated fast-reserve fee, the night-time noise breach at the Landowner's house, and the shared 25 MW line that cannot carry 20 MW alongside the turbines' priority output.

## Two agents, both read everything

**✓ Shared cable leaves less power.** Firm 20 MW feed-in vs. wind turbine priority on a 25 MW shared line
- `site_plan`: The underground line to the substation carries at most 25 MW.
- `neighbour_agreements`: The Landowner runs four wind turbines of 2 MW each next to the site.
- `neighbour_agreements`: They have their own grid contract, but they share the conductors with the plant and always have priority.
- `grid_contract`: The agreed power for feeding in and for drawing power is 20 MW.
- `grid_contract`: The connection is firm. The Grid Operator may reduce the power only in an emergency.
- `financial_model`: The grid connection and the permit allow the full power of 20 MW in every hour of the year, day and night.

**✓ Too loud for the Landowner at night.** Full-power night operation vs. 40 dB(A) night noise limit at the Landowner's windows
- `acoustic_data_sheet`: At a distance of 100 metres, the fans reach 56 dB(A) when all containers run and 51 dB(A) when 60% of them run. Each time the distance doubles, the level falls by 6 dB.
- `acoustic_data_sheet`: The Supplier calculated the levels from measurements on its own test field. The weather was dry, and the wind was weak.
- `land_lease`: The Landowner lives 400 metres from the plant. From ten in the evening until six in the morning, no more than 40 dB(A) may arrive at the windows.
- `site_plan`: The permit allows operation at full power, day and night.
- `financial_model`: The grid connection and the permit allow the full power of 20 MW in every hour of the year, day and night.

**✓ Network support uses up the warranty.** Warranty cycle limit vs. planned 1.7 cycles/day trading plus the grid operator's free offtake
- `warranty`: The warranty allows up to 1.7 full charging cycles a day on a yearly average.
- `warranty_counting_rules`: The limit for charging cycles covers all energy that leaves the battery, whoever uses it.
- `revenue_contract`: The Optimiser plans with 1.7 full charging cycles a day on a yearly average.
- `financial_model`: It runs 1.7 full charging cycles a day.
- `grid_contract`: In hours in which the Owner does not use the plant, the Grid Operator may take up to 2,920 MWh a year from it to support the network, without payment.

**– Missed:** Plant reacts too slowly for the low fee (the chair had both facts, but did not connect them).

**Decision: reject.** After the corrections the return falls from the seller's 11.2% to 5.0%, below the 6% renegotiation threshold, so under fund policy the project is rejected. The three contradictions (the 20 MW firm feed-in conflicting with turbine priority on the shared 25 MW line, full-power night operation breaching the 40 dB(A) lease limit, and the warranty's 1.7 cycles/day cap being exceeded once the grid's free offtake is counted) each undermine the revenue or operating assumptions behind the seller's model.

## Four specialists, free reports

**✗ False alarm.** Trading starts about eight months after the model's first revenue year begins
- `financial_model`: Operation starts on 1 January 2028.
- `financial_model`: In the first year, the project earns €4,660,000.
- `grid_contract`: The connection is ready from 1 November 2027. The Grid Operator releases the plant for trading only after it has examined the complete circuit diagrams, which takes ten months.

**✓ Too loud for the Landowner at night.** Full-power night operation conflicts with the lease's night noise limit
- `financial_model`: The grid connection and the permit allow the full power of 20 MW in every hour of the year, day and night.
- `site_plan`: The permit allows operation at full power, day and night.
- `acoustic_data_sheet`: At a distance of 100 metres, the fans reach 56 dB(A) when all containers run and 51 dB(A) when 60% of them run.
- `land_lease`: The Landowner lives 400 metres from the plant. From ten in the evening until six in the morning, no more than 40 dB(A) may arrive at the windows.

**✓ Shared cable leaves less power.** Plant at 20 MW plus turbines with priority exceeds the 25 MW shared line
- `site_plan`: The underground line to the substation carries at most 25 MW.
- `grid_contract`: The agreed power for feeding in and for drawing power is 20 MW.
- `neighbour_agreements`: The Landowner runs four wind turbines of 2 MW each next to the site. They have their own grid contract, but they share the conductors with the plant and always have priority.
- `financial_model`: The grid connection and the permit allow the full power of 20 MW in every hour of the year, day and night.

**✓ Network support uses up the warranty.** Warranty cycle cap is already fully planned, and uncounted grid take and turbine discharges would breach it
- `warranty`: The warranty allows up to 1.7 full charging cycles a day on a yearly average.
- `revenue_contract`: The Optimiser plans with 1.7 full charging cycles a day on a yearly average.
- `warranty_counting_rules`: The limit for charging cycles covers all energy that leaves the battery, whoever uses it.
- `grid_contract`: In hours in which the Owner does not use the plant, the Grid Operator may take up to 2,920 MWh a year from it to support the network, without payment.
- `neighbour_agreements`: The Landowner runs four wind turbines of 2 MW each next to the site. They have their own grid contract, but they share the conductors with the plant and always have priority.

**– Missed:** Plant reacts too slowly for the low fee (the chair had both facts, but did not connect them).

**Decision: reject.** After correcting the four contradictions (delayed trading start, night noise curtailment, shared 25 MW line with priority turbines, and the warranty cycle cap), the return falls from the seller's 11.2% to 4.5%, which is below the fund's 6% renegotiation threshold. Policy therefore requires rejection, and the corrections are mostly medium-high confidence, with the warranty finding at medium confidence, so the shortfall is unlikely to be fully reversed by confirming the open points.

## Four specialists, fact sheet and cross-check

**✓ Plant reacts too slowly for the low fee.** Optimiser's 8% fee assumes fast reserve within 2 seconds, which the inverter ramp rate cannot deliver
- `revenue_contract`: The Optimiser keeps 8% of the revenue as its fee. The fee assumes that the plant can offer fast reserve, which must be fully available after two seconds.
- `inverter_data_sheet`: After a command, the inverters raise the output by 4 MW each second.
- `financial_model`: In the first year, the project earns €4,660,000. The Optimiser's fee of 8% of the revenue is already taken off.

**✓ Network support uses up the warranty.** Grid Operator's free energy draw pushes battery throughput above the 1.7 cycles/day warranty cap
- `warranty`: The warranty allows up to 1.7 full charging cycles a day on a yearly average.
- `warranty_counting_rules`: The limit for charging cycles covers all energy that leaves the battery, whoever uses it.
- `grid_contract`: In hours in which the Owner does not use the plant, the Grid Operator may take up to 2,920 MWh a year from it to support the network, without payment.
- `revenue_contract`: The Optimiser plans with 1.7 full charging cycles a day on a yearly average.
- `financial_model`: It runs 1.7 full charging cycles a day.

**✓ Too loud for the Landowner at night.** Full-power night operation conflicts with the 40 dB(A) night limit at the Landowner's windows
- `financial_model`: The grid connection and the permit allow the full power of 20 MW in every hour of the year, day and night.
- `site_plan`: The permit allows operation at full power, day and night.
- `acoustic_data_sheet`: At a distance of 100 metres, the fans reach 56 dB(A) when all containers run and 51 dB(A) when 60% of them run.
- `acoustic_data_sheet`: Each time the distance doubles, the level falls by 6 dB.
- `land_lease`: From ten in the evening until six in the morning, no more than 40 dB(A) may arrive at the windows.

**✓ Shared cable leaves less power.** Shared line capacity and neighbour wind priority cannot support a firm 20 MW in every hour
- `site_plan`: The transformer is rated at 25 MVA. The underground line to the substation carries at most 25 MW.
- `neighbour_agreements`: The Landowner runs four wind turbines of 2 MW each next to the site.
- `neighbour_agreements`: They have their own grid contract, but they share the conductors with the plant and always have priority.
- `grid_contract`: The agreed power for feeding in and for drawing power is 20 MW.
- `grid_contract`: The connection is firm. The Grid Operator may reduce the power only in an emergency.
- `financial_model`: The grid connection and the permit allow the full power of 20 MW in every hour of the year, day and night.

**✗ False alarm.** Model assumes 97% availability without deducting planned maintenance, which the supply contract counts as downtime
- `financial_model`: Technical availability is 97%, not counting planned maintenance.
- `supply_contract`: Planned maintenance counts as downtime and takes up to 175 hours a year.
- `supply_contract`: The Supplier guarantees an availability of 95% of all hours in a year.

**✗ False alarm.** Trading release may come about eight months after the modelled 1 January 2028 start
- `financial_model`: Operation starts on 1 January 2028.
- `grid_contract`: The connection is ready from 1 November 2027.
- `grid_contract`: The Grid Operator releases the plant for trading only after it has examined the complete circuit diagrams, which takes ten months.

**✗ False alarm.** Fire concept states one assembly point, but the sign list and emergency plan refer to several
- `fire_protection_concept`: There is one assembly point next to the gate.
- `fire_protection_concept`: | 31-010 | assembly point | 157 | metal | outside |
- `fire_protection_concept`: | 31-012 | assembly point | 200 | plastic | inside |

**✓ Too loud for the Landowner at night.** Acoustic sheet's 60%-running figure does not follow from its 100%-running figure under energy addition
- `acoustic_data_sheet`: At a distance of 100 metres, the fans reach 56 dB(A) when all containers run and 51 dB(A) when 60% of them run.
- `acoustic_data_sheet`: Each time the distance doubles, the level falls by 6 dB.
- `land_lease`: From ten in the evening until six in the morning, no more than 40 dB(A) may arrive at the windows.

**Decision: reject.** After the corrections the project returns 1.7%, which is below the fund's 6% renegotiation threshold, so it fails policy even though the seller's 11.2% would have qualified for investment. The contradictions show the seller's model overstates revenue and feasibility (the 8% fee, warranty cycle cap, night noise limit, shared-line capacity, availability, and trading start), and these problems are too large to be fixed by renegotiating price alone.

## The same with a challenger

**✓ Network support uses up the warranty.** Grid Operator's free energy draw pushes battery throughput above the 1.7 cycles/day warranty cap
- `warranty`: The warranty allows up to 1.7 full charging cycles a day on a yearly average.
- `warranty_counting_rules`: The limit for charging cycles covers all energy that leaves the battery, whoever uses it.
- `grid_contract`: In hours in which the Owner does not use the plant, the Grid Operator may take up to 2,920 MWh a year from it to support the network, without payment.
- `revenue_contract`: The Optimiser plans with 1.7 full charging cycles a day on a yearly average.
- `financial_model`: It runs 1.7 full charging cycles a day.

**✓ Too loud for the Landowner at night.** Full-power night operation conflicts with the 40 dB(A) night limit at the Landowner's windows
- `financial_model`: The grid connection and the permit allow the full power of 20 MW in every hour of the year, day and night.
- `site_plan`: The permit allows operation at full power, day and night.
- `acoustic_data_sheet`: At a distance of 100 metres, the fans reach 56 dB(A) when all containers run and 51 dB(A) when 60% of them run.
- `acoustic_data_sheet`: Each time the distance doubles, the level falls by 6 dB.
- `land_lease`: From ten in the evening until six in the morning, no more than 40 dB(A) may arrive at the windows.

**✓ Shared cable leaves less power.** Shared line capacity and neighbour wind priority cannot support a firm 20 MW in every hour
- `site_plan`: The transformer is rated at 25 MVA. The underground line to the substation carries at most 25 MW.
- `neighbour_agreements`: The Landowner runs four wind turbines of 2 MW each next to the site.
- `neighbour_agreements`: They have their own grid contract, but they share the conductors with the plant and always have priority.
- `grid_contract`: The agreed power for feeding in and for drawing power is 20 MW.
- `grid_contract`: The connection is firm. The Grid Operator may reduce the power only in an emergency.
- `financial_model`: The grid connection and the permit allow the full power of 20 MW in every hour of the year, day and night.

**✗ False alarm.** Model assumes 97% availability without deducting planned maintenance, which the supply contract counts as downtime
- `financial_model`: Technical availability is 97%, not counting planned maintenance.
- `supply_contract`: Planned maintenance counts as downtime and takes up to 175 hours a year.
- `supply_contract`: The Supplier guarantees an availability of 95% of all hours in a year.

**✗ False alarm.** Fire concept states one assembly point, but the sign list and emergency plan refer to several
- `fire_protection_concept`: There is one assembly point next to the gate.
- `fire_protection_concept`: | 31-010 | assembly point | 157 | metal | outside |
- `fire_protection_concept`: | 31-012 | assembly point | 200 | plastic | inside |

**– Missed:** Plant reacts too slowly for the low fee (dropped by the challenger).

**Decision: reject.** The seller's model shows an 11.2% return, but after correcting the five contradictions (grid draw breaching the warranty cap, night noise limits, shared-line capacity, unmodelled maintenance downtime, and the fire-concept assembly point conflict) the return falls to 0.4%. That is well below the fund's 6% renegotiation threshold, so under policy the project should be rejected rather than renegotiated.
