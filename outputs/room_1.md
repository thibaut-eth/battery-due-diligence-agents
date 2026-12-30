# Room 1: twelve simple contradictions

True return -10.3%, right decision: reject.

| Setup | Found | False alarms | Return | Decision | Cost (API list price) |
|---|---|---|---|---|---|
| Checklist without AI | 1 of 12 | 1 | 36.7% | invest (wrong) | $0.00 |
| One agent | 12 of 12 | 0 | -10.6% | reject | $0.59 |

## Checklist without AI

**✓ Battery costs more.** Battery price
- `financial_model`: | Battery system | €12,000,000 |
- `supply_contract`: The price for the complete battery system is €337,500 per MWh of usable energy, net of VAT.

**✗ False alarm.** Availability
- `financial_model`: Technical availability is 97%, not counting planned maintenance.
- `supply_contract`: The Supplier guarantees an availability of 95% of all hours in a year.

**– Missed:** Grid operator may halve the power (not noticed).

**– Missed:** Warranty allows fewer cycles (not noticed).

**– Missed:** Insurer's spacing leaves room for 18 containers (not noticed).

**– Missed:** Containers arrive nine months later (not noticed).

**– Missed:** Grid connection is too small (not noticed).

**– Missed:** Insurance costs more (not noticed).

**– Missed:** Lease ends three years too early (not noticed).

**– Missed:** Rent is higher (not noticed).

**– Missed:** Optimiser keeps more (not noticed).

**– Missed:** Efficiency is lower (not noticed).

**– Missed:** Permit limits power at night (not noticed).

## One agent

**✓ Containers arrive nine months later.** Container delivery deadline: model needs all containers by 1 July 2027, supply contract allows delivery until April 2028
- `financial_model`: For this, all containers must be on the site by 1 July 2027, because installation and tests take six months.
- `supply_contract`: All containers arrive on the site no later than 15 months after the notice to proceed, which the Buyer gives on 1 January 2027. Installation and tests take six months after that.

**✓ Grid connection is too small.** Power factor 0.90 limits active power to 18 MW, but the model assumes 20 MW in every hour
- `grid_contract`: The agreed capacity for feeding in and for drawing power is 20 MVA. The plant must be able to run at a power factor of 0.90 at any time, so the active power is limited accordingly.
- `financial_model`: The grid connection and the permit allow the full power of 20 MW in every hour of the year, day and night.

**✓ Grid operator may halve the power.** Congestion calendar halves the power for up to 2,500 hours without compensation
- `grid_contract`: In the hours of the yearly congestion calendar, the plant may use no more than half of the agreed power. The calendar covers up to 2,500 hours and gives no right to compensation.
- `financial_model`: The grid connection and the permit allow the full power of 20 MW in every hour of the year, day and night.

**✓ Permit limits power at night.** Permit requires eight of twenty containers to stand still at night, so night output is capped at 60 %
- `site_plan`: Between 22:00 and 06:00, eight of the twenty containers must stand still to protect the nearest house from noise.
- `financial_model`: The grid connection and the permit allow the full power of 20 MW in every hour of the year, day and night.

**✓ Warranty allows fewer cycles.** 1.7 charging cycles a day exceed the warranty cap of 548 cycles a year
- `warranty`: The warranty allows up to 548 full charging cycles in a calendar year. It ends if this number is exceeded.
- `financial_model`: It runs 1.7 full charging cycles a day.
- `revenue_contract`: The Optimiser plans with 1.7 full charging cycles a day on a yearly average.

**✓ Efficiency is lower.** Round-trip efficiency: model assumes 88 %, warranty implies 84 %
- `financial_model`: The round-trip efficiency is 88%, measured at the grid connection.
- `warranty`: The battery system loses 16% of the energy that it draws from the grid, measured at the grid connection.

**✓ Optimiser keeps more.** Optimiser fee: model deducts 8 %, contract keeps 12 %
- `financial_model`: The Optimiser's fee of 8% of the revenue is already taken off.
- `revenue_contract`: The Optimiser transfers 88% of the revenue to the Owner each month and keeps the rest as its fee.

**✓ Battery costs more.** Battery system cost: model €12.0 m, but 40 MWh at the contract price is €13.5 m
- `financial_model`: Battery system | €12,000,000
- `supply_contract`: The price for the complete battery system is €337,500 per MWh of usable energy, net of VAT.
- `supply_contract`: The battery system provides 40 MWh of usable energy on delivery.
- `financial_model`: The project is a battery storage plant with 20 MW of power and 40 MWh of usable energy in 20 containers.

**✓ Rent is higher.** Land rent: model €60,000, but lease at €5,500 per MW on 20 MW is €110,000
- `land_lease`: The yearly rent is €5,500 for each MW of installed power.
- `financial_model`: Rent for the land | €60,000
- `financial_model`: The project is a battery storage plant with 20 MW of power and 40 MWh of usable energy in 20 containers.

**✓ Insurance costs more.** Insurance premium: model €120,000, but offer at 1.03 % of €20.4 m is about €210,000
- `insurance_offer`: The insured sum is €20,400,000.
- `insurance_offer`: The yearly premium is 1.03% of the insured sum, including insurance tax.
- `financial_model`: Insurance | €120,000

**✓ Lease ends three years too early.** Land lease ends 2039, but the model runs 15 years of operation from 2028 (to 2042)
- `land_lease`: The lease starts on 1 January 2027 and ends on 31 December 2039. The Landowner has promised the land to a third party from that date.
- `financial_model`: Operation starts on 1 January 2028.
- `financial_model`: The model covers 15 years of operation.

**✓ Insurer's spacing leaves room for 18 containers.** Container spacing: plan says 3 m and 20 positions, insurance requires 5 m and covers only 18 positions
- `site_plan`: The plan shows 20 containers in four rows of five. They stand 3 metres apart and are numbered 1 to 20.
- `insurance_offer`: Containers must stand at least 5 metres apart, measured from wall to wall. Cover therefore applies to positions 1 to 18 of the submitted layout, and the remaining positions must stay empty.

**Decision: reject.** After correcting the 11 contradictions, the return falls from the seller's 11.2% to -10.6%, far below the 6% renegotiation threshold. The main causes are grid and permit limits on output, the land lease ending in 2039 before the model's 15-year horizon, understated capex, rent and insurance, and a trading plan that breaks the warranty's annual cycle cap.
