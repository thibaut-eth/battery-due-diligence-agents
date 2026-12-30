# Room 4: no contradiction

True return 11.2%, right decision: invest.

| Setup | Found | False alarms | Return | Decision | Cost (API list price) |
|---|---|---|---|---|---|
| Checklist without AI | 0 of 0 | 1 | 10.6% | invest | $0.00 |
| One agent | 0 of 0 | 0 | 11.2% | invest | $1.35 |
| Two agents, both read everything | 0 of 0 | 8 | 10.6% | invest | $1.68 |
| Four specialists, free reports | 0 of 0 | 10 | 5.2% | reject (wrong) | $2.12 |
| Four specialists, fact sheet and cross-check | 0 of 0 | 4 | 14.5% | renegotiate (wrong) | $1.54 |
| The same with a challenger | 0 of 0 | 2 | 11.5% | invest | $1.56 |

## Checklist without AI

**✗ False alarm.** Availability
- `financial_model`: Technical availability is 97%, not counting planned maintenance.
- `supply_contract`: The Supplier guarantees an availability of 95% of all hours in a year.

## One agent

No contradictions reported.

**Decision: invest.** The seller's model projects an 11.2% return, and it stays at 11.2% after corrections, so the figure holds up under adjustment. The model shows no internal contradictions, and the return clears the fund's 9% investment threshold.

## Two agents, both read everything

**✗ False alarm.** Unpaid network-support cycles (up to 73/yr) are not in the 1.7 cycles/day operating profile, cost base or warranty cover
- `grid_contract`: In hours in which the Owner does not use the plant, the Grid Operator may use it for network support, without payment, for up to 73 full charging cycles a year.
- `financial_model`: The grid connection and the permit allow the full power of 20 MW in every hour of the year, day and night. It runs 1.7 full charging cycles a day.
- `warranty`: The warranty allows up to 1.7 full charging cycles a day on a yearly average.
- `warranty_counting_rules`: Charging cycles for network support do not count towards the limit of the warranty.

**✗ False alarm.** Model assumes 97% availability excluding planned maintenance; the supply contract guarantees 95% with maintenance counted as downtime
- `financial_model`: Technical availability is 97%, not counting planned maintenance.
- `supply_contract`: The Supplier guarantees an availability of 95% of all hours in a year. Planned maintenance counts as downtime and takes up to 175 hours a year.

**✗ False alarm.** The only document granting 40-tonne access is described as a lease annex but is not in the lease
- `road_and_bridge_survey`: The survey was made for the Landowner in 2024 and is an annex to the lease.
- `road_and_bridge_survey`: The access road belongs to the Landowner and may be used by vehicles of up to 44 tonnes.
- `land_lease`: The Landowner leases 8,400 square metres for the construction and operation of a battery storage plant.
- `supply_contract`: The price covers delivery by lorries with a total weight of 40 tonnes. If only lighter lorries can reach the site, the Buyer pays €75,000 more for each container.

**✗ False alarm.** Fire concept states one assembly point, but its sign schedule lists about 43–44 assembly-point signs
- `fire_protection_concept`: There is one assembly point next to the gate.
- `fire_protection_concept`: The table lists the signs that must be put up.
- `fire_protection_concept`: | 31-010 | assembly point | 157 | metal | outside |
- `fire_protection_concept`: | 31-012 | assembly point | 200 | plastic | inside |

**✗ False alarm.** Customer survey claims most customers were satisfied with the monthly report; the grades do not show a majority
- `customer_survey`: In 2025, 61 customers answered the survey. Most of them were satisfied with the monthly report.
- `customer_survey`: | 27-023 | 13 | 2 | clear report |
- `customer_survey`: | 27-003 | 12 | 5 | clear report |

**✗ False alarm.** Road described as in good condition with two potholes repaired, but a third of surveyed points show patched asphalt
- `road_and_bridge_survey`: The asphalt is in good condition. Two potholes were repaired.
- `road_and_bridge_survey`: | 42-008 | 197 | 502 | 6 | patched asphalt |

**✗ False alarm.** Market report says prices are quarter-hourly, but the price table is hourly
- `market_report`: Prices are given for quarter hours.
- `market_report`: | No. | Year | Hour | Price in €/MWh | Market |

**✗ False alarm.** Land rent starts in 2027, but the model's cost base and timeline start in 2028
- `land_lease`: The lease starts on 1 January 2027 and runs for 20 years.
- `land_lease`: The yearly rent is €60,000. It is due on 31 January of each year and stays the same for the whole term.
- `financial_model`: Operation starts on 1 January 2028.

**Decision: invest.** The corrected return of 10.6% clears the fund's 9% investment threshold, with the availability correction taking the seller's 11.2% down to that level. Investment should be conditional on the seller confirming the 40-tonne access right (the €1.5m lighter-lorry surcharge risk) and pricing or capping the unpaid grid network-support cycles before closing, since neither is in the 10.6% figure.

## Four specialists, free reports

**✗ False alarm.** Grid connection capacity: 20 MW in every hour vs. 4 MW of the cable reserved for the Landowner
- `financial_model`: The grid connection and the permit allow the full power of 20 MW in every hour of the year, day and night.
- `neighbour_agreements`: The Landowner keeps 4 MW of the cable to the substation for its own use at all times.

**✗ False alarm.** Funding of the €20.4 million build: share capital and no debt vs. the investment total
- `financial_model`: The share capital of the project company is €25,000.
- `financial_model`: | Total | €20,400,000 |
- `company_register_extract`: It has not taken on any debt.

**✗ False alarm.** Grid connection ready on 1 November 2027 vs. drawing handover on 1 February 2027 plus ten-month grid approval
- `grid_contract`: The connection is ready from 1 November 2027. Commercial operation may start only when the Grid Operator has approved the electrical drawings.
- `grid_contract`: The approval takes ten months from the day on which it receives them.
- `engineering_schedule`: The Supplier hands over the electrical drawings on 1 February 2027.

**✗ False alarm.** Access road: survey says it is a lease annex, but the lease does not attach it
- `road_and_bridge_survey`: The survey was made for the Landowner in 2024 and is an annex to the lease.
- `land_lease`: Annex A. Inspection list
- `road_and_bridge_survey`: The access road belongs to the Landowner and may be used by vehicles of up to 44 tonnes.
- `supply_contract`: The price covers delivery by lorries with a total weight of 40 tonnes.

**✗ False alarm.** Fire concept: one assembly point vs. 43 assembly-point signs
- `fire_protection_concept`: There is one assembly point next to the gate.
- `fire_protection_concept`: The table lists the signs that must be put up.
- `fire_protection_concept`: | 31-010 | assembly point | 157 | metal | outside |

**✗ False alarm.** Lizard observations: 'found outside the site' vs. 55 sand lizard entries in the site-visit table
- `species_report`: The site was visited on nine mornings in spring 2025. No protected birds breed on the site.
- `species_report`: Lizards were found on the railway embankment, outside the site.
- `species_report`: | 34-004 | sand lizard | 9 | 2 | resting |

**✗ False alarm.** Rainwater basin of 180 m³ vs. recorded rainfall on an 8,400 m² site
- `site_plan`: The site covers 8,400 square metres.
- `site_plan`: Rainwater flows into a basin of 180 cubic metres.
- `drainage_concept`: | 35-048 | 2014 | 14 | 58 | 5 |
- `drainage_concept`: The concept uses rain data from a station 9 kilometres away.
- `drainage_concept`: The water authority checked the concept and had no remarks.

**✗ False alarm.** Warranty cycle allowance vs. test-field counter increments
- `warranty`: The warranty allows up to 1.7 full charging cycles a day on a yearly average.
- `warranty_counting_rules`: Charging cycles for network support do not count towards the limit of the warranty.
- `warranty_counting_rules`: | 40-002 | 360 | 684 | 1587 | read |
- `financial_model`: It runs 1.7 full charging cycles a day.

**✗ False alarm.** 15-year maintenance price vs. spare parts that expire within the term and are unpriced
- `supply_contract`: The Supplier maintains the plant for 15 years for €320,000 a year.
- `supply_contract`: Parts that are often needed are stored near the site in a dry and lockable room.
- `spare_parts_list`: Prices are not included.
- `spare_parts_list`: The list is updated when a part is no longer made.

**✗ False alarm.** Engineering workload vs. 1 February 2027 drawing handover
- `engineering_schedule`: The Supplier hands over the electrical drawings on 1 February 2027.
- `engineering_schedule`: The table lists the work packages. Their numbers do not show an order.
- `engineering_schedule`: | 29-001 | cable names | 72 | JT | open |

**Decision: reject.** After the corrections the return falls from the seller's 11.2% to 5.2%, below our 6% renegotiation threshold, so the project does not meet fund policy even before the unresolved issues are priced. The most serious contradictions (the 4 MW cable reservation that overstates export capacity, the €20.4 million build with only €25,000 of share capital and no debt shown, and the grid readiness date that the drawing schedule cannot meet) would each push the return lower or leave the funding unproven.

## Four specialists, fact sheet and cross-check

**✗ False alarm.** Model availability of 97% exceeds the Supplier's guaranteed 95% that counts planned maintenance as downtime
- `financial_model`: Technical availability is 97%, not counting planned maintenance.
- `supply_contract`: The Supplier guarantees an availability of 95% of all hours in a year. Planned maintenance counts as downtime and takes up to 175 hours a year.

**✗ False alarm.** Landowner's 4 MW reservation on the substation cable leaves too little margin for the firm 20 MW that the model assumes at all hours
- `grid_contract`: The agreed power for feeding in and for drawing power is 20 MW.
- `grid_contract`: The connection is firm.
- `site_plan`: The transformer is rated at 25 MVA.
- `site_plan`: The cable from the site to the substation carries at most 25 MW.
- `neighbour_agreements`: The Landowner keeps 4 MW of the cable to the substation for its own use at all times.
- `financial_model`: The grid connection and the permit allow the full power of 20 MW in every hour of the year, day and night.

**✗ False alarm.** Free network-support cycles of up to 73 a year are outside the model's 1.7 cycles a day and outside the warranty count
- `grid_contract`: In hours in which the Owner does not use the plant, the Grid Operator may use it for network support, without payment, for up to 73 full charging cycles a year.
- `warranty_counting_rules`: Charging cycles for network support do not count towards the limit of the warranty.
- `warranty`: The warranty allows up to 1.7 full charging cycles a day on a yearly average.
- `financial_model`: It runs 1.7 full charging cycles a day.
- `revenue_contract`: The Optimiser plans with 1.7 full charging cycles a day on a yearly average.

**✗ False alarm.** Model's 15-year horizon and the 15-year maintenance and warranty end before the 2046 lease and grid contract end
- `financial_model`: The model covers 15 years of operation.
- `revenue_contract`: The contract runs for 15 years from the start of operation.
- `supply_contract`: The Supplier maintains the plant for 15 years for €320,000 a year.
- `warranty`: The warranty covers the battery system for 15 years from the final test.
- `land_lease`: The lease starts on 1 January 2027 and runs for 20 years.
- `grid_contract`: The contract runs until 31 December 2046.

**Decision: renegotiate.** The seller's 11.2% return clears the 9% invest threshold, but the four contradictions all reduce energy, revenue, or cost coverage, so the corrected return should fall below 11.2%, and the stated 14.5% after corrections cannot be right and must be verified. Renegotiation should resolve the availability and maintenance mismatch, the 4 MW landowner reservation, the unpaid 73 network-support cycles, and the 2043–2046 term gap before the fund commits capital.

## The same with a challenger

**✗ False alarm.** Model availability of 97% exceeds the Supplier's guaranteed 95% that counts planned maintenance as downtime
- `financial_model`: Technical availability is 97%, not counting planned maintenance.
- `supply_contract`: The Supplier guarantees an availability of 95% of all hours in a year. Planned maintenance counts as downtime and takes up to 175 hours a year.

**✗ False alarm.** Model's 15-year horizon and the 15-year maintenance and warranty end before the 2046 lease and grid contract end
- `financial_model`: The model covers 15 years of operation.
- `revenue_contract`: The contract runs for 15 years from the start of operation.
- `supply_contract`: The Supplier maintains the plant for 15 years for €320,000 a year.
- `warranty`: The warranty covers the battery system for 15 years from the final test.
- `land_lease`: The lease starts on 1 January 2027 and runs for 20 years.
- `grid_contract`: The contract runs until 31 December 2046.

**Decision: invest.** After the corrections the return is 11.5%, which clears the fund's 9% investment threshold by 2.5 points, and the seller's own 11.2% also clears it. The corrected figure is higher than the seller's model even though the availability and term corrections should reduce cash flows, so the 11.5% should be checked before final sign-off.
