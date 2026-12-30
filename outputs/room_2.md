# Room 2: four hard contradictions

True return 7.9%, right decision: renegotiate.

| Setup | Found | False alarms | Return | Decision | Cost (API list price) |
|---|---|---|---|---|---|
| Checklist without AI | 0 of 4 | 1 | 10.6% | invest (wrong) | $0.00 |
| One agent | 4 of 4 | 0 | 7.9% | renegotiate | $1.32 |
| Two agents, both read everything | 4 of 4 | 2 | 7.3% | renegotiate | $1.33 |
| Four specialists, free reports | 3 of 4 | 1 | 8.7% | renegotiate | $2.40 |
| Four specialists, fact sheet and cross-check | 4 of 4 | 2 | 7.9% | renegotiate | $1.56 |
| The same with a challenger | 4 of 4 | 1 | 7.9% | renegotiate | $1.57 |

## Checklist without AI

**✗ False alarm.** Availability
- `financial_model`: Technical availability is 97%, not counting planned maintenance.
- `supply_contract`: The Supplier guarantees an availability of 95% of all hours in a year.

**– Missed:** Approval of the plant certificate comes too late (not noticed).

**– Missed:** Access road is too weak for the delivery (not noticed).

**– Missed:** Fire service needs too long (not noticed).

**– Missed:** Warranty needs more visits than are paid (not noticed).

## One agent

**✓ Approval of the plant certificate comes too late.** Operation on 1 January 2028 is not reachable because the grid release and wiring plans take about ten months each
- `financial_model`: Operation starts on 1 January 2028.
- `supply_contract`: Signed on 1 September 2026.
- `engineering_schedule`: The wiring plans of the battery system follow ten months after the supply contract is signed.
- `grid_contract`: The Grid Operator releases the plant for trading only after it has examined the complete circuit diagrams, which takes ten months.

**✓ Fire service needs too long.** Fire brigade response time exceeds the insurance premium assumption, so the 75% surcharge applies
- `insurance_offer`: The premium assumes that help arrives no later than a quarter of an hour after an alarm. Otherwise, a surcharge of 75% applies.
- `fire_protection_concept`: It needs eight minutes to leave its station and then drives twelve kilometres to the site at about 60 km/h.
- `insurance_offer`: The yearly premium is €120,000, including insurance tax.
- `financial_model`: | Insurance | €120,000 |

**✓ Access road is too weak for the delivery.** Container transport weight exceeds the bridge load limit on the access road
- `supply_contract`: A container weighs 26 tonnes, and the lorry that carries it weighs 14 tonnes.
- `road_and_bridge_survey`: The access road crosses a small bridge that was built for farm vehicles of up to 30 tonnes.
- `supply_contract`: All containers arrive on the site by 1 July 2027.
- `financial_model`: For this, all containers must be on the site by 1 July 2027, because installation and tests take six months.
- `supply_contract`: If containers must travel without their batteries, the Buyer pays €75,000 more for each.

**✓ Warranty needs more visits than are paid.** Quarterly cooling-liquid test required by the warranty is not covered by the maintenance cost in the model
- `warranty_care_plan`: The warranty ends if the Supplier does not test the cooling liquid on the site every three months.
- `warranty_care_plan`: The table lists small checks that the operating staff does during its normal rounds.
- `supply_contract`: The yearly price for maintenance includes two visits. Each further visit costs €40,000.
- `financial_model`: | Maintenance | €320,000 |

**Decision: renegotiate.** After the corrections the return falls from the seller's 11.2% to 7.9%, which is above the 6% renegotiate threshold but below the 9% invest threshold. The gap comes from four documented problems: the start date slips past 1 January 2028, the insurance surcharge adds about €90,000 per year, the bridge limit forces extra costs of €75,000 per container, and the warranty's quarterly testing adds about €80,000 per year in visits, so the seller should be asked to fix these before the deal can reach the investment threshold.

## Two agents, both read everything

**✓ Approval of the plant certificate comes too late.** Model's 1 January 2028 start is not reachable: grid trading release falls about four months later
- `financial_model`: Operation starts on 1 January 2028. For this, all containers must be on the site by 1 July 2027, because installation and tests take six months.
- `supply_contract`: Signed on 1 September 2026.
- `engineering_schedule`: The wiring plans of the battery system follow ten months after the supply contract is signed.
- `grid_contract`: The Grid Operator releases the plant for trading only after it has examined the complete circuit diagrams, which takes ten months.

**✓ Fire service needs too long.** Insurance premium assumes a 15-minute fire response; the site's volunteer brigade needs about 20 minutes, triggering a 75% surcharge
- `insurance_offer`: The premium assumes that help arrives no later than a quarter of an hour after an alarm. Otherwise, a surcharge of 75% applies.
- `fire_protection_concept`: The nearest fire brigade consists of volunteers. It needs eight minutes to leave its station and then drives twelve kilometres to the site at about 60 km/h.
- `financial_model`: | Insurance | €120,000 |

**✓ Warranty needs more visits than are paid.** Maintenance budget covers two site visits, but the warranty requires quarterly on-site cooling tests
- `supply_contract`: The yearly price for maintenance includes two visits. Each further visit costs €40,000.
- `warranty_care_plan`: The warranty ends if the Supplier does not test the cooling liquid on the site every three months.
- `financial_model`: | Maintenance | €320,000 |

**✓ Access road is too weak for the delivery.** Access bridge rated for 30 tonnes cannot carry a 40-tonne loaded container lorry; the battery-less workaround is not in the model
- `road_and_bridge_survey`: The access road crosses a small bridge that was built for farm vehicles of up to 30 tonnes.
- `supply_contract`: A container weighs 26 tonnes, and the lorry that carries it weighs 14 tonnes. If containers must travel without their batteries, the Buyer pays €75,000 more for each.
- `financial_model`: | Battery system | €12,000,000 |

**✗ False alarm.** Model's 97% availability excludes planned maintenance, while the supply guarantee of 95% counts it
- `financial_model`: Technical availability is 97%, not counting planned maintenance.
- `supply_contract`: The Supplier guarantees an availability of 95% of all hours in a year. Planned maintenance counts as downtime and takes up to 175 hours a year.

**✗ False alarm.** Species report says lizards are outside the site, but its own site-visit observation log records sand lizards
- `species_report`: The site was visited on nine mornings in spring 2025.
- `species_report`: Lizards were found on the railway embankment, outside the site.
- `species_report`: | 34-004 | sand lizard | 9 | 2 | resting |

**Decision: renegotiate.** The corrected return of 7.3% falls in the 6% to 9% band, so under fund policy the deal is renegotiate rather than invest (9%+) or reject (below 6%). The seller's 11.2% depends on a 1 January 2028 trading start, 15-minute fire response, two site visits, a bridge that can carry the containers, and 97% availability, and each of these is contradicted by the documents, so the price, schedule, and cost terms need to be reset before the fund commits.

## Four specialists, free reports

**✓ Fire service needs too long.** Insurance premium assumes help within 15 minutes; the fire-brigade concept gives about 20 minutes
- `insurance_offer`: The premium assumes that help arrives no later than a quarter of an hour after an alarm. Otherwise, a surcharge of 75% applies.
- `insurance_offer`: The yearly premium is €120,000, including insurance tax.
- `fire_protection_concept`: It needs eight minutes to leave its station and then drives twelve kilometres to the site at about 60 km/h.

**✓ Approval of the plant certificate comes too late.** Trading release after a ten-month grid review conflicts with the model's 1 January 2028 start and year-one revenue
- `grid_contract`: The connection is ready from 1 November 2027.
- `grid_contract`: The Grid Operator releases the plant for trading only after it has examined the complete circuit diagrams, which takes ten months.
- `engineering_schedule`: The wiring plans of the battery system follow ten months after the supply contract is signed.
- `supply_contract`: Signed on 1 September 2026.
- `financial_model`: Operation starts on 1 January 2028.
- `financial_model`: In the first year, the project earns €4,660,000.

**✓ Warranty needs more visits than are paid.** Quarterly on-site cooling-liquid test by the Supplier exceeds the maintenance visits included in the price
- `warranty_care_plan`: The warranty ends if the Supplier does not test the cooling liquid on the site every three months.
- `supply_contract`: The yearly price for maintenance includes two visits. Each further visit costs €40,000.
- `supply_contract`: The Supplier maintains the plant for 15 years for €320,000 a year.

**✗ False alarm.** Two cable schedules, both titled as the cable list, give different cables and lengths for the same panel pairs
- `supply_contract`: | SC-W001 | panel 28 | panel 52 | 25 | 63 |
- `site_plan`: | SP-W066 | panel 28 | panel 52 | 25 | 13 |
- `supply_contract`: | SC-W089 | panel 6 | panel 40 | 50 | 4 |
- `site_plan`: | SP-W002 | panel 6 | panel 40 | 10 | 35 |

**– Missed:** Access road is too weak for the delivery (the chair had both facts, but did not connect them).

**Decision: renegotiate.** After the corrections the return falls from the seller's 11.2% to 8.7%, which is below the 9% investment threshold but above the 6% renegotiation floor. The corrections cover the insurance surcharge (about €210,000 a year instead of €120,000), the trading start likely slipping past 1 January 2028 after the ten-month grid review, the extra site visits for quarterly cooling-liquid tests, and conflicting cable schedules, so the price and terms need to be renegotiated rather than accepted or rejected outright.

## Four specialists, fact sheet and cross-check

**✓ Approval of the plant certificate comes too late.** Trading release after the ten-month grid review contradicts the model's 1 January 2028 start and full 2028 revenue
- `financial_model`: Operation starts on 1 January 2028.
- `financial_model`: In the first year, the project earns €4,660,000.
- `grid_contract`: The connection is ready from 1 November 2027.
- `grid_contract`: The Grid Operator releases the plant for trading only after it has examined the complete circuit diagrams, which takes ten months.
- `engineering_schedule`: The wiring plans of the battery system follow ten months after the supply contract is signed.
- `supply_contract`: All containers arrive on the site by 1 July 2027. Installation and tests take six months after that.

**✓ Fire service needs too long.** Insurance premium assumes help within 15 minutes; the volunteer fire brigade needs about 20 minutes, so the 75% surcharge applies and the model understates insurance cost
- `insurance_offer`: The premium assumes that help arrives no later than a quarter of an hour after an alarm. Otherwise, a surcharge of 75% applies.
- `insurance_offer`: The yearly premium is €120,000, including insurance tax.
- `fire_protection_concept`: The nearest fire brigade consists of volunteers. It needs eight minutes to leave its station and then drives twelve kilometres to the site at about 60 km/h.
- `financial_model`: | Insurance | €120,000 |
- `financial_model`: | Total | €800,000 |

**✓ Warranty needs more visits than are paid.** Quarterly on-site cooling-liquid test required by the warranty exceeds the two visits included in the Supplier's maintenance price; the model's operating cost is understated
- `warranty_care_plan`: The warranty ends if the Supplier does not test the cooling liquid on the site every three months.
- `supply_contract`: The Supplier maintains the plant for 15 years for €320,000 a year. The yearly price for maintenance includes two visits.
- `supply_contract`: Each further visit costs €40,000.
- `financial_model`: | Total | €800,000 |

**✓ Access road is too weak for the delivery.** Container transport weight of 40 t exceeds the 30 t bridge limit on the access road; the workaround of shipping without batteries costs EUR 1.5m that the model does not include
- `road_and_bridge_survey`: The access road crosses a small bridge that was built for farm vehicles of up to 30 tonnes.
- `supply_contract`: A container weighs 26 tonnes, and the lorry that carries it weighs 14 tonnes.
- `supply_contract`: If containers must travel without their batteries, the Buyer pays €75,000 more for each.
- `financial_model`: | Total | €20,400,000 |

**✗ False alarm.** Neighbour turbines' always-first priority on the shared conductors conflicts with the firm connection and the model's unconditional 20 MW in every hour
- `neighbour_agreements`: The Landowner runs two wind turbines of 2 MW each next to the site. They have their own grid contract, but they share the conductors with the plant and always have priority.
- `grid_contract`: The connection is firm. The Grid Operator may reduce the power only in an emergency.
- `financial_model`: The grid connection and the permit allow the full power of 20 MW in every hour of the year, day and night.
- `site_plan`: The transformer is rated at 25 MVA. The underground line to the substation carries at most 25 MW.

**✗ False alarm.** The grid operator's unpaid withdrawal of up to 2,920 MWh a year adds about 0.2 physical cycles a day that the model and the warranty do not count
- `grid_contract`: In hours in which the Owner does not use the plant, the Grid Operator may take up to 2,920 MWh a year from it to support the network, without payment.
- `warranty`: The warranty allows up to 1.7 full charging cycles a day on a yearly average.
- `warranty_counting_rules`: The limit for charging cycles covers only the energy that the Owner sells.
- `financial_model`: It runs 1.7 full charging cycles a day.

**Decision: renegotiate.** The corrected return of 7.9% falls below the 9% invest threshold but above the 6% reject threshold, so the project is in the renegotiate band. The seller's 11.2% overstates the return because the documents contradict the model on the trading start date, the insurance surcharge, the quarterly cooling-liquid visits, the 40 t container weight over the 30 t bridge, and the unpaid grid withdrawal, so the price and terms should be renegotiated to reflect these costs and risks.

## The same with a challenger

**✓ Approval of the plant certificate comes too late.** Trading release after the ten-month grid review contradicts the model's 1 January 2028 start and full 2028 revenue
- `financial_model`: Operation starts on 1 January 2028.
- `financial_model`: In the first year, the project earns €4,660,000.
- `grid_contract`: The connection is ready from 1 November 2027.
- `grid_contract`: The Grid Operator releases the plant for trading only after it has examined the complete circuit diagrams, which takes ten months.
- `engineering_schedule`: The wiring plans of the battery system follow ten months after the supply contract is signed.
- `supply_contract`: All containers arrive on the site by 1 July 2027. Installation and tests take six months after that.

**✓ Fire service needs too long.** Insurance premium assumes help within 15 minutes; the volunteer fire brigade needs about 20 minutes, so the 75% surcharge applies and the model understates insurance cost
- `insurance_offer`: The premium assumes that help arrives no later than a quarter of an hour after an alarm. Otherwise, a surcharge of 75% applies.
- `insurance_offer`: The yearly premium is €120,000, including insurance tax.
- `fire_protection_concept`: The nearest fire brigade consists of volunteers. It needs eight minutes to leave its station and then drives twelve kilometres to the site at about 60 km/h.
- `financial_model`: | Insurance | €120,000 |
- `financial_model`: | Total | €800,000 |

**✓ Warranty needs more visits than are paid.** Quarterly on-site cooling-liquid test required by the warranty exceeds the two visits included in the Supplier's maintenance price; the model's operating cost is understated
- `warranty_care_plan`: The warranty ends if the Supplier does not test the cooling liquid on the site every three months.
- `supply_contract`: The Supplier maintains the plant for 15 years for €320,000 a year. The yearly price for maintenance includes two visits.
- `supply_contract`: Each further visit costs €40,000.
- `financial_model`: | Total | €800,000 |

**✓ Access road is too weak for the delivery.** Container transport weight of 40 t exceeds the 30 t bridge limit on the access road; the workaround of shipping without batteries costs EUR 1.5m that the model does not include
- `road_and_bridge_survey`: The access road crosses a small bridge that was built for farm vehicles of up to 30 tonnes.
- `supply_contract`: A container weighs 26 tonnes, and the lorry that carries it weighs 14 tonnes.
- `supply_contract`: If containers must travel without their batteries, the Buyer pays €75,000 more for each.
- `financial_model`: | Total | €20,400,000 |

**✗ False alarm.** The grid operator's unpaid withdrawal of up to 2,920 MWh a year adds about 0.2 physical cycles a day that the model and the warranty do not count
- `grid_contract`: In hours in which the Owner does not use the plant, the Grid Operator may take up to 2,920 MWh a year from it to support the network, without payment.
- `warranty`: The warranty allows up to 1.7 full charging cycles a day on a yearly average.
- `warranty_counting_rules`: The limit for charging cycles covers only the energy that the Owner sells.
- `financial_model`: It runs 1.7 full charging cycles a day.

**Decision: renegotiate.** After the corrections, the return falls from the seller's 11.2% to 7.9%, which is below the 9% investment threshold but above the 6% renegotiation floor. The five contradictions (the delayed trading release, the insurance surcharge, the extra warranty test visits, the bridge-weight workaround, and the unpaid grid withdrawals) should be resolved with the seller on price, schedule, or cost allocation before the project is considered for investment.
