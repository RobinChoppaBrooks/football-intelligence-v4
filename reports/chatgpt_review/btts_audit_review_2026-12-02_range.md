# BTTS audit review: range_20261202_0932

Audit version btts_audit_v1, created 2026-12-02 09:35 UTC. Production outputs for this run are unchanged; this file is a second, independent reading of the same evidence.
Fixtures: 202. Flags: none 151, moderate 20, mild 19, note 11, severe 1.

How to read: the production BTTS verdict is a hand rule (YES exactly when the goal pattern is 'Both teams contribute', which needs an Over 2.5 route for each side).
The audit assessment uses the trained BTTS model band plus the card counts. Neither is overridden; both are listed so each can be scored against the result.
Model bands: High p >= 0.575, Medium p >= 0.514. Evidence score 0 to 30 = each side's scored-in + conceded-in + BTTS counts of 5, with venue adjustments.

## Severe (1)

### Heart Of Midlothian v Aberdeen  (Scottish Premiership, Wed 02 Dec 19:45 UK)  fixture_id 1556720
- Over 2.5: High (model score 0.693). Production BTTS: NO (Medium, p 0.575). Pattern: One side dominates.
- Audit assessment: YES. BTTS model High band (p 0.575 at or above 0.575); validated 61% on 2025-26, 67% out of sample 2026-27.
- Heart Of Midlothian: scored in 5/5, 2+ in 5/5, conceded in 3/5, 2+ against in 2/5, BTTS 3/5, clean sheets 2/5, failed to score 0/5. Last five: 2-0; 2-2; 2-5; 8-0; 3-1. Home last 3: 2-2; 2-5; 3-1 (BTTS 3/3).
- Aberdeen: scored in 3/5, 2+ in 3/5, conceded in 4/5, 2+ against in 3/5, BTTS 2/5, clean sheets 1/5, failed to score 2/5. Last five: 0-1; 0-4; 4-2; 2-3; 2-0. Away last 3: 2-3; 4-2; 2-3 (BTTS 3/3).
- Evidence score: 22. Flag: severe. Review status: needs review.
- Why flagged: Verdict NO comes from the goal pattern 'One side dominates', which needs an Over 2.5 route (2+ goals) for each side; BTTS only needs one goal each. The BTTS model itself is in its High band (p 0.575). Heart Of Midlothian scored in 5 of 5, conceded in 3 of 5, BTTS 3 of 5; Aberdeen scored in 3 of 5, conceded in 4 of 5, BTTS 2 of 5.

## Moderate (20)

### Bolton v Blackburn  (Championship, Sat 05 Dec 12:30 UK)  fixture_id 1563299
- Over 2.5: rejected (model score 0.54). Production BTTS: NO (Medium, p 0.560). Pattern: One side dominates.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.560) with supporting evidence (score 25, both sides BTTS at least 3 of 5); 55% to 59% historically.
- Bolton: scored in 5/5, 2+ in 1/5, conceded in 4/5, 2+ against in 3/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 1-0; 1-3; 1-1; 1-3; 4-2. Home last 3: 2-3; 1-1; 1-3 (BTTS 3/3).
- Blackburn: scored in 5/5, 2+ in 2/5, conceded in 3/5, 2+ against in 2/5, BTTS 3/5, clean sheets 2/5, failed to score 0/5. Last five: 1-2; 2-1; 2-2; 1-0; 1-0. Away last 3: 0-4; 2-2; 1-0 (BTTS 1/3).
- Evidence score: 25. Flag: moderate. Review status: needs review.
- Why flagged: Verdict NO from pattern 'One side dominates' while the card shows both sides scoring and conceding regularly (evidence score 25). Model Medium (p 0.560). Bolton scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5; Blackburn scored in 5 of 5, conceded in 3 of 5, BTTS 3 of 5.

### Fortuna Sittard v PEC Zwolle  (Eredivisie, Sat 05 Dec 20:00 UK)  fixture_id 1552248
- Over 2.5: Medium (model score 0.591). Production BTTS: NO (Medium, p 0.541). Pattern: Low scoring.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.541) with supporting evidence (score 25, both sides BTTS at least 3 of 5); 55% to 59% historically.
- Fortuna Sittard: scored in 5/5, 2+ in 1/5, conceded in 3/5, 2+ against in 2/5, BTTS 3/5, clean sheets 2/5, failed to score 0/5. Last five: 1-0; 1-1; 2-2; 1-0; 1-2. Home last 3: 1-0; 2-2; 1-2 (BTTS 2/3).
- PEC Zwolle: scored in 5/5, 2+ in 1/5, conceded in 4/5, 2+ against in 0/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 1-1; 1-0; 1-1; 3-1; 1-1. Away last 3: 1-1; 1-1; 3-1 (BTTS 3/3).
- Evidence score: 25. Flag: moderate. Review status: needs review.
- Why flagged: Verdict NO from pattern 'Low scoring' while the card shows both sides scoring and conceding regularly (evidence score 25). Model Medium (p 0.541). Fortuna Sittard scored in 5 of 5, conceded in 3 of 5, BTTS 3 of 5; PEC Zwolle scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5.

### Port Vale v Leyton Orient  (FA Cup, Sat 05 Dec 15:00 UK)  fixture_id 1649682
- Over 2.5: Medium (model score 0.627). Production BTTS: NO (Medium, p 0.572). Pattern: Both teams contribute.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.572) with supporting evidence (score 27, both sides BTTS at least 4 of 5); 55% to 59% historically.
- Port Vale: scored in 5/5, 2+ in 3/5, conceded in 4/5, 2+ against in 3/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 4-2; 1-2; 1-1; 3-2; 3-0. Home last 3: 4-2; 1-1; 3-2 (BTTS 3/3).
- Leyton Orient: scored in 5/5, 2+ in 4/5, conceded in 4/5, 2+ against in 1/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 1-2; 3-0; 4-1; 2-1; 2-1. Away last 3: 0-1; 1-2; 2-1 (BTTS 2/3).
- Evidence score: 27. Flag: moderate. Review status: needs review.
- Why flagged: Verdict NO from pattern 'Both teams contribute' while the card shows both sides scoring and conceding regularly (evidence score 27). Model Medium (p 0.572). Port Vale scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5; Leyton Orient scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5.

### Peterborough v Oxford United  (League One, Sat 05 Dec 15:00 UK)  fixture_id 1564409
- Over 2.5: rejected (model score 0.532). Production BTTS: NO (Medium, p 0.555). Pattern: One side dominates.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.555) with supporting evidence (score 25, both sides BTTS at least 3 of 5); 55% to 59% historically.
- Peterborough: scored in 4/5, 2+ in 1/5, conceded in 4/5, 2+ against in 3/5, BTTS 3/5, clean sheets 1/5, failed to score 1/5. Last five: 1-1; 0-2; 2-0; 1-2; 1-2. Home last 3: 2-2; 0-2; 1-2 (BTTS 2/3).
- Oxford United: scored in 5/5, 2+ in 4/5, conceded in 4/5, 2+ against in 2/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 1-1; 2-0; 4-3; 2-2; 2-1. Away last 3: 1-1; 1-1; 2-2 (BTTS 3/3).
- Evidence score: 25. Flag: moderate. Review status: needs review.
- Why flagged: Verdict NO from pattern 'One side dominates' while the card shows both sides scoring and conceding regularly (evidence score 25). Model Medium (p 0.555). Peterborough scored in 4 of 5, conceded in 4 of 5, BTTS 3 of 5; Oxford United scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5.

### Tranmere v Salford City  (League Two, Sat 05 Dec 15:00 UK)  fixture_id 1563897
- Over 2.5: rejected (model score 0.564). Production BTTS: NO (Medium, p 0.532). Pattern: One side dominates.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.532) with supporting evidence (score 30, both sides BTTS at least 4 of 5); 55% to 59% historically.
- Tranmere: scored in 4/5, 2+ in 3/5, conceded in 5/5, 2+ against in 0/5, BTTS 4/5, clean sheets 0/5, failed to score 1/5. Last five: 1-1; 3-1; 0-1; 2-1; 3-1. Home last 3: 1-2; 3-1; 2-1 (BTTS 3/3).
- Salford City: scored in 5/5, 2+ in 2/5, conceded in 5/5, 2+ against in 2/5, BTTS 5/5, clean sheets 0/5, failed to score 0/5. Last five: 4-2; 2-1; 1-1; 1-1; 1-2. Away last 3: 2-1; 4-2; 1-1 (BTTS 3/3).
- Evidence score: 30. Flag: moderate. Review status: needs review.
- Why flagged: Verdict NO from pattern 'One side dominates' while the card shows both sides scoring and conceding regularly (evidence score 30). Model Medium (p 0.532). Tranmere scored in 4 of 5, conceded in 5 of 5, BTTS 4 of 5; Salford City scored in 5 of 5, conceded in 5 of 5, BTTS 5 of 5.

### Lens v Le Havre  (Ligue 1, Sat 05 Dec 19:45 UK)  fixture_id 1552837
- Over 2.5: rejected (model score 0.577). Production BTTS: NO (Medium, p 0.569). Pattern: One side dominates.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.569) with supporting evidence (score 27, both sides BTTS at least 4 of 5); 55% to 59% historically.
- Lens: scored in 4/5, 2+ in 2/5, conceded in 5/5, 2+ against in 2/5, BTTS 4/5, clean sheets 0/5, failed to score 1/5. Last five: 2-1; 0-1; 1-2; 1-1; 5-2. Home last 3: 2-1; 1-2; 1-1 (BTTS 3/3).
- Le Havre: scored in 4/5, 2+ in 1/5, conceded in 5/5, 2+ against in 5/5, BTTS 4/5, clean sheets 0/5, failed to score 1/5. Last five: 3-4; 1-5; 0-2; 1-3; 1-3. Away last 3: 0-1; 3-4; 1-3 (BTTS 2/3).
- Evidence score: 27. Flag: moderate. Review status: needs review.
- Why flagged: Verdict NO from pattern 'One side dominates' while the card shows both sides scoring and conceding regularly (evidence score 27). Model Medium (p 0.569). Lens scored in 4 of 5, conceded in 5 of 5, BTTS 4 of 5; Le Havre scored in 4 of 5, conceded in 5 of 5, BTTS 4 of 5.

### Solihull Moors v Eastleigh  (National League, Sat 05 Dec 15:00 UK)  fixture_id 1585382
- Over 2.5: Medium (model score 0.593). Production BTTS: NO (Medium, p 0.556). Pattern: One side dominates.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.556) with supporting evidence (score 25, both sides BTTS at least 2 of 5); 55% to 59% historically.
- Solihull Moors: scored in 3/5, 2+ in 3/5, conceded in 4/5, 2+ against in 1/5, BTTS 2/5, clean sheets 1/5, failed to score 2/5. Last five: 2-1; 2-0; 2-1; 0-2; 0-1. Home last 3: 1-2; 2-1; 2-1 (BTTS 3/3).
- Eastleigh: scored in 5/5, 2+ in 2/5, conceded in 5/5, 2+ against in 2/5, BTTS 5/5, clean sheets 0/5, failed to score 0/5. Last five: 1-1; 1-2; 3-1; 1-3; 3-1. Away last 3: 0-2; 1-1; 3-1 (BTTS 2/3).
- Evidence score: 25. Flag: moderate. Review status: needs review.
- Why flagged: Verdict NO from pattern 'One side dominates' while the card shows both sides scoring and conceding regularly (evidence score 25). Model Medium (p 0.556). Solihull Moors scored in 3 of 5, conceded in 4 of 5, BTTS 2 of 5; Eastleigh scored in 5 of 5, conceded in 5 of 5, BTTS 5 of 5.

### Southend v Harrogate Town  (National League, Sat 05 Dec 15:00 UK)  fixture_id 1585383
- Over 2.5: Medium (model score 0.621). Production BTTS: NO (Medium, p 0.572). Pattern: Both teams contribute.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.572) with supporting evidence (score 25, both sides BTTS at least 3 of 5); 55% to 59% historically.
- Southend: scored in 5/5, 2+ in 5/5, conceded in 4/5, 2+ against in 2/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 2-3; 2-1; 2-3; 2-0; 2-1. Home last 3: 2-2; 2-1; 2-3 (BTTS 3/3).
- Harrogate Town: scored in 4/5, 2+ in 3/5, conceded in 4/5, 2+ against in 3/5, BTTS 3/5, clean sheets 1/5, failed to score 1/5. Last five: 0-3; 2-2; 4-0; 1-2; 3-1. Away last 3: 0-3; 2-2; 1-2 (BTTS 2/3).
- Evidence score: 25. Flag: moderate. Review status: needs review.
- Why flagged: Verdict NO from pattern 'Both teams contribute' while the card shows both sides scoring and conceding regularly (evidence score 25). Model Medium (p 0.572). Southend scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5; Harrogate Town scored in 4 of 5, conceded in 4 of 5, BTTS 3 of 5.

### Yeovil Town v Hartlepool  (National League, Sat 05 Dec 15:00 UK)  fixture_id 1585387
- Over 2.5: Medium (model score 0.611). Production BTTS: NO (Medium, p 0.571). Pattern: Both teams contribute.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.571) with supporting evidence (score 28, both sides BTTS at least 4 of 5); 55% to 59% historically.
- Yeovil Town: scored in 4/5, 2+ in 4/5, conceded in 5/5, 2+ against in 3/5, BTTS 4/5, clean sheets 0/5, failed to score 1/5. Last five: 2-1; 0-2; 2-2; 3-2; 3-1. Home last 3: 1-2; 2-2; 3-2 (BTTS 3/3).
- Hartlepool: scored in 5/5, 2+ in 3/5, conceded in 4/5, 2+ against in 2/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 3-4; 1-1; 2-1; 2-0; 1-2. Away last 3: 1-3; 3-4; 2-1 (BTTS 3/3).
- Evidence score: 28. Flag: moderate. Review status: needs review.
- Why flagged: Verdict NO from pattern 'Both teams contribute' while the card shows both sides scoring and conceding regularly (evidence score 28). Model Medium (p 0.571). Yeovil Town scored in 4 of 5, conceded in 5 of 5, BTTS 4 of 5; Hartlepool scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5.

### Bedford Town v Morecambe  (National League North, Sat 05 Dec 15:00 UK)  fixture_id 1587933
- Over 2.5: rejected (model score 0.57). Production BTTS: NO (Medium, p 0.570). Pattern: Both teams contribute.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.570) with supporting evidence (score 27, both sides BTTS at least 4 of 5); 55% to 59% historically.
- Bedford Town: scored in 4/5, 2+ in 1/5, conceded in 5/5, 2+ against in 3/5, BTTS 4/5, clean sheets 0/5, failed to score 1/5. Last five: 1-2; 2-4; 0-1; 1-1; 1-2. Home last 3: 0-3; 1-2; 2-4 (BTTS 2/3).
- Morecambe: scored in 5/5, 2+ in 4/5, conceded in 4/5, 2+ against in 4/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 2-6; 2-2; 1-0; 2-3; 3-3. Away last 3: 3-1; 2-6; 2-3 (BTTS 3/3).
- Evidence score: 27. Flag: moderate. Review status: needs review.
- Why flagged: Verdict NO from pattern 'Both teams contribute' while the card shows both sides scoring and conceding regularly (evidence score 27). Model Medium (p 0.570). Bedford Town scored in 4 of 5, conceded in 5 of 5, BTTS 4 of 5; Morecambe scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5.

### Harborough Town v Scarborough Athletic  (National League North, Sat 05 Dec 15:00 UK)  fixture_id 1587936
- Over 2.5: rejected (model score 0.56). Production BTTS: NO (Medium, p 0.566). Pattern: One side dominates.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.566) with supporting evidence (score 26, both sides BTTS at least 4 of 5); 55% to 59% historically.
- Harborough Town: scored in 5/5, 2+ in 1/5, conceded in 4/5, 2+ against in 2/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 1-1; 1-1; 1-2; 1-4; 3-0. Home last 3: 1-1; 1-2; 3-0 (BTTS 2/3).
- Scarborough Athletic: scored in 5/5, 2+ in 2/5, conceded in 4/5, 2+ against in 4/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 2-2; 1-3; 1-2; 2-0; 1-4. Away last 3: 2-0; 0-2; 1-2 (BTTS 1/3).
- Evidence score: 26. Flag: moderate. Review status: needs review.
- Why flagged: Verdict NO from pattern 'One side dominates' while the card shows both sides scoring and conceding regularly (evidence score 26). Model Medium (p 0.566). Harborough Town scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5; Scarborough Athletic scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5.

### Hereford v Hebburn Town  (National League North, Sat 05 Dec 15:00 UK)  fixture_id 1587938
- Over 2.5: rejected (model score 0.57). Production BTTS: NO (Medium, p 0.554). Pattern: One side dominates.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.554) with supporting evidence (score 24, both sides BTTS at least 4 of 5); 55% to 59% historically.
- Hereford: scored in 5/5, 2+ in 5/5, conceded in 4/5, 2+ against in 2/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 2-1; 2-2; 2-0; 2-3; 4-1. Home last 3: 0-1; 0-3; 2-0 (BTTS 0/3).
- Hebburn Town: scored in 4/5, 2+ in 1/5, conceded in 4/5, 2+ against in 2/5, BTTS 4/5, clean sheets 1/5, failed to score 1/5. Last five: 1-4; 0-0; 2-2; 1-1; 1-1. Away last 3: 1-4; 0-0; 1-1 (BTTS 2/3).
- Evidence score: 24. Flag: moderate. Review status: needs review.
- Why flagged: Verdict NO from pattern 'One side dominates' while the card shows both sides scoring and conceding regularly (evidence score 24). Model Medium (p 0.554). Hereford scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5; Hebburn Town scored in 4 of 5, conceded in 4 of 5, BTTS 4 of 5.

### Macclesfield v Chorley  (National League North, Sat 05 Dec 15:00 UK)  fixture_id 1587939
- Over 2.5: Medium (model score 0.588). Production BTTS: NO (Medium, p 0.563). Pattern: One side dominates.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.563) with supporting evidence (score 26, both sides BTTS at least 3 of 5); 55% to 59% historically.
- Macclesfield: scored in 4/5, 2+ in 3/5, conceded in 3/5, 2+ against in 2/5, BTTS 3/5, clean sheets 2/5, failed to score 1/5. Last five: 3-0; 3-1; 1-6; 3-2; 0-0. Home last 3: 4-3; 1-2; 3-2 (BTTS 3/3).
- Chorley: scored in 5/5, 2+ in 2/5, conceded in 5/5, 2+ against in 2/5, BTTS 5/5, clean sheets 0/5, failed to score 0/5. Last five: 1-2; 2-1; 1-2; 1-1; 4-1. Away last 3: 0-2; 2-1; 1-2 (BTTS 2/3).
- Evidence score: 26. Flag: moderate. Review status: needs review.
- Why flagged: Verdict NO from pattern 'One side dominates' while the card shows both sides scoring and conceding regularly (evidence score 26). Model Medium (p 0.563). Macclesfield scored in 4 of 5, conceded in 3 of 5, BTTS 3 of 5; Chorley scored in 5 of 5, conceded in 5 of 5, BTTS 5 of 5.

### Southport v Merthyr Town  (National League North, Sat 05 Dec 15:00 UK)  fixture_id 1587940
- Over 2.5: rejected (model score 0.55). Production BTTS: NO (Medium, p 0.570). Pattern: Both teams contribute.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.570) with supporting evidence (score 26, both sides BTTS at least 4 of 5); 55% to 59% historically.
- Southport: scored in 5/5, 2+ in 0/5, conceded in 4/5, 2+ against in 3/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 1-2; 1-5; 1-1; 1-2; 1-0. Home last 3: 0-2; 1-2; 1-1 (BTTS 2/3).
- Merthyr Town: scored in 5/5, 2+ in 2/5, conceded in 4/5, 2+ against in 3/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 3-3; 4-1; 1-2; 1-0; 1-6. Away last 3: 0-3; 3-3; 1-2 (BTTS 2/3).
- Evidence score: 26. Flag: moderate. Review status: needs review.
- Why flagged: Verdict NO from pattern 'Both teams contribute' while the card shows both sides scoring and conceding regularly (evidence score 26). Model Medium (p 0.570). Southport scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5; Merthyr Town scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5.

### Chelmsford City v Slough Town  (National League South, Sat 05 Dec 15:00 UK)  fixture_id 1588486
- Over 2.5: rejected (model score 0.575). Production BTTS: NO (Medium, p 0.560). Pattern: One side dominates.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.560) with supporting evidence (score 27, both sides BTTS at least 4 of 5); 55% to 59% historically.
- Chelmsford City: scored in 5/5, 2+ in 3/5, conceded in 4/5, 2+ against in 2/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 2-1; 2-2; 2-2; 1-0; 1-1. Home last 3: 2-1; 2-2; 1-0 (BTTS 2/3).
- Slough Town: scored in 5/5, 2+ in 2/5, conceded in 4/5, 2+ against in 3/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 1-2; 3-1; 1-4; 4-2; 1-0. Away last 3: 1-3; 1-2; 1-4 (BTTS 3/3).
- Evidence score: 27. Flag: moderate. Review status: needs review.
- Why flagged: Verdict NO from pattern 'One side dominates' while the card shows both sides scoring and conceding regularly (evidence score 27). Model Medium (p 0.560). Chelmsford City scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5; Slough Town scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5.

### Tonbridge Angels v Dorking Wanderers  (National League South, Sat 05 Dec 15:00 UK)  fixture_id 1588495
- Over 2.5: rejected (model score 0.561). Production BTTS: NO (Medium, p 0.571). Pattern: Both teams contribute.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.571) with supporting evidence (score 25, both sides BTTS at least 3 of 5); 55% to 59% historically.
- Tonbridge Angels: scored in 4/5, 2+ in 1/5, conceded in 4/5, 2+ against in 2/5, BTTS 3/5, clean sheets 1/5, failed to score 1/5. Last five: 1-3; 2-0; 1-1; 1-4; 0-1. Home last 3: 1-2; 2-0; 1-1 (BTTS 2/3).
- Dorking Wanderers: scored in 5/5, 2+ in 5/5, conceded in 4/5, 2+ against in 3/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 3-3; 2-0; 3-2; 2-2; 2-1. Away last 3: 2-2; 1-1; 3-1 (BTTS 3/3).
- Evidence score: 25. Flag: moderate. Review status: needs review.
- Why flagged: Verdict NO from pattern 'Both teams contribute' while the card shows both sides scoring and conceding regularly (evidence score 25). Model Medium (p 0.571). Tonbridge Angels scored in 4 of 5, conceded in 4 of 5, BTTS 3 of 5; Dorking Wanderers scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5.

### Celtic v ST Johnstone  (Scottish Premiership, Sat 05 Dec 15:00 UK)  fixture_id 1556725
- Over 2.5: High (model score 0.634). Production BTTS: NO (Medium, p 0.571). Pattern: Both teams contribute.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.571) with supporting evidence (score 27, both sides BTTS at least 3 of 5); 55% to 59% historically.
- Celtic: scored in 4/5, 2+ in 2/5, conceded in 4/5, 2+ against in 3/5, BTTS 3/5, clean sheets 1/5, failed to score 1/5. Last five: 2-2; 0-2; 1-0; 4-1; 1-3. Home last 3: 2-2; 1-0; 4-1 (BTTS 2/3).
- ST Johnstone: scored in 5/5, 2+ in 4/5, conceded in 5/5, 2+ against in 4/5, BTTS 5/5, clean sheets 0/5, failed to score 0/5. Last five: 2-2; 2-2; 2-1; 1-2; 7-2. Away last 3: 2-2; 1-2; 7-2 (BTTS 3/3).
- Evidence score: 27. Flag: moderate. Review status: needs review.
- Why flagged: Verdict NO from pattern 'Both teams contribute' while the card shows both sides scoring and conceding regularly (evidence score 27). Model Medium (p 0.571). Celtic scored in 4 of 5, conceded in 4 of 5, BTTS 3 of 5; ST Johnstone scored in 5 of 5, conceded in 5 of 5, BTTS 5 of 5.

### Rangers v Dundee Utd  (Scottish Premiership, Wed 02 Dec 19:45 UK)  fixture_id 1556722
- Over 2.5: High (model score 0.635). Production BTTS: NO (Medium, p 0.571). Pattern: Both teams contribute.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.571) with supporting evidence (score 26, both sides BTTS at least 4 of 5); 55% to 59% historically.
- Rangers: scored in 5/5, 2+ in 5/5, conceded in 4/5, 2+ against in 2/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 2-2; 2-0; 2-1; 3-2; 2-1. Home last 3: 4-0; 3-2; 2-1 (BTTS 2/3).
- Dundee Utd: scored in 5/5, 2+ in 4/5, conceded in 4/5, 2+ against in 3/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 3-2; 2-2; 1-1; 4-0; 2-7. Away last 3: 1-1; 2-2; 4-0 (BTTS 2/3).
- Evidence score: 26. Flag: moderate. Review status: needs review.
- Why flagged: Verdict NO from pattern 'Both teams contribute' while the card shows both sides scoring and conceding regularly (evidence score 26). Model Medium (p 0.571). Rangers scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5; Dundee Utd scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5.

### ST Johnstone v ST Mirren  (Scottish Premiership, Wed 02 Dec 19:45 UK)  fixture_id 1556723
- Over 2.5: Medium (model score 0.627). Production BTTS: NO (Medium, p 0.567). Pattern: One side dominates.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.567) with supporting evidence (score 27, both sides BTTS at least 3 of 5); 55% to 59% historically.
- ST Johnstone: scored in 5/5, 2+ in 4/5, conceded in 5/5, 2+ against in 4/5, BTTS 5/5, clean sheets 0/5, failed to score 0/5. Last five: 2-2; 2-2; 2-1; 1-2; 7-2. Home last 3: 1-1; 2-2; 2-1 (BTTS 3/3).
- ST Mirren: scored in 3/5, 2+ in 0/5, conceded in 5/5, 2+ against in 3/5, BTTS 3/5, clean sheets 0/5, failed to score 2/5. Last five: 1-1; 0-1; 0-2; 1-4; 1-4. Away last 3: 1-3; 0-1; 1-4 (BTTS 2/3).
- Evidence score: 27. Flag: moderate. Review status: needs review.
- Why flagged: Verdict NO from pattern 'One side dominates' while the card shows both sides scoring and conceding regularly (evidence score 27). Model Medium (p 0.567). ST Johnstone scored in 5 of 5, conceded in 5 of 5, BTTS 5 of 5; ST Mirren scored in 3 of 5, conceded in 5 of 5, BTTS 3 of 5.

### Bologna v AS Roma  (Serie A, Fri 04 Dec 19:45 UK)  fixture_id 1550218
- Over 2.5: Medium (model score 0.624). Production BTTS: NO (Medium, p 0.572). Pattern: Both teams contribute.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.572) with supporting evidence (score 25, both sides BTTS at least 3 of 5); 55% to 59% historically.
- Bologna: scored in 4/5, 2+ in 3/5, conceded in 4/5, 2+ against in 1/5, BTTS 4/5, clean sheets 1/5, failed to score 1/5. Last five: 4-2; 2-1; 2-1; 1-1; 0-0. Home last 3: 1-3; 2-1; 1-1 (BTTS 3/3).
- AS Roma: scored in 5/5, 2+ in 5/5, conceded in 3/5, 2+ against in 2/5, BTTS 3/5, clean sheets 2/5, failed to score 0/5. Last five: 4-2; 5-2; 3-0; 5-1; 4-0. Away last 3: 3-3; 5-2; 5-1 (BTTS 3/3).
- Evidence score: 25. Flag: moderate. Review status: needs review.
- Why flagged: Verdict NO from pattern 'Both teams contribute' while the card shows both sides scoring and conceding regularly (evidence score 25). Model Medium (p 0.572). Bologna scored in 4 of 5, conceded in 4 of 5, BTTS 4 of 5; AS Roma scored in 5 of 5, conceded in 3 of 5, BTTS 3 of 5.

## Mild (19)

### FC Augsburg v 1. FC Köln  (Bundesliga, Sat 05 Dec 14:30 UK)  fixture_id 1575244
- Over 2.5: High (model score 0.641). Production BTTS: NO (Medium, p 0.569). Pattern: One side dominates.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.569) with supporting evidence (score 24, both sides BTTS at least 3 of 5); 55% to 59% historically.
- FC Augsburg: scored in 5/5, 2+ in 3/5, conceded in 4/5, 2+ against in 2/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 1-1; 1-2; 2-5; 3-1; 4-0. Home last 3: 1-1; 1-2; 3-1 (BTTS 3/3).
- 1. FC Köln: scored in 4/5, 2+ in 1/5, conceded in 3/5, 2+ against in 1/5, BTTS 3/5, clean sheets 2/5, failed to score 1/5. Last five: 0-0; 1-1; 1-2; 1-1; 5-0. Away last 3: 0-1; 1-1; 1-1 (BTTS 2/3).
- Evidence score: 24. Flag: mild. Review status: note.
- Why flagged: Verdict NO from pattern 'One side dominates' with evidence score 24 and model Medium (p 0.569); the NO is unsupported rather than contradicted. FC Augsburg scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5; 1. FC Köln scored in 4 of 5, conceded in 3 of 5, BTTS 3 of 5.

### Sheffield Utd v West Ham  (Championship, Fri 04 Dec 20:00 UK)  fixture_id 1563307
- Over 2.5: rejected (model score 0.567). Production BTTS: NO (Medium, p 0.558). Pattern: Low scoring.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.558) with supporting evidence (score 23, both sides BTTS at least 3 of 5); 55% to 59% historically.
- Sheffield Utd: scored in 5/5, 2+ in 2/5, conceded in 4/5, 2+ against in 2/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 3-2; 1-2; 4-0; 1-1; 1-1. Home last 3: 1-0; 4-0; 1-1 (BTTS 1/3).
- West Ham: scored in 4/5, 2+ in 1/5, conceded in 4/5, 2+ against in 2/5, BTTS 3/5, clean sheets 1/5, failed to score 1/5. Last five: 3-3; 1-2; 1-1; 0-1; 1-0. Away last 3: 3-3; 1-2; 0-1 (BTTS 2/3).
- Evidence score: 23. Flag: mild. Review status: note.
- Why flagged: Verdict NO from pattern 'Low scoring' with evidence score 23 and model Medium (p 0.558); the NO is unsupported rather than contradicted. Sheffield Utd scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5; West Ham scored in 4 of 5, conceded in 4 of 5, BTTS 3 of 5.

### Bristol City v Swansea  (Championship, Sat 05 Dec 12:30 UK)  fixture_id 1563300
- Over 2.5: rejected (model score 0.546). Production BTTS: NO (Medium, p 0.550). Pattern: One side dominates.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.550) with supporting evidence (score 23, both sides BTTS at least 2 of 5); 55% to 59% historically.
- Bristol City: scored in 2/5, 2+ in 0/5, conceded in 5/5, 2+ against in 3/5, BTTS 2/5, clean sheets 0/5, failed to score 3/5. Last five: 1-2; 0-5; 0-2; 1-1; 0-1. Home last 3: 1-2; 0-5; 1-1 (BTTS 2/3).
- Swansea: scored in 5/5, 2+ in 2/5, conceded in 4/5, 2+ against in 4/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 1-3; 1-2; 2-2; 1-2; 3-0. Away last 3: 1-3; 1-2; 1-2 (BTTS 3/3).
- Evidence score: 23. Flag: mild. Review status: note.
- Why flagged: Verdict NO from pattern 'One side dominates' with evidence score 23 and model Medium (p 0.550); the NO is unsupported rather than contradicted. Bristol City scored in 2 of 5, conceded in 5 of 5, BTTS 2 of 5; Swansea scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5.

### Portsmouth v West Brom  (Championship, Sat 05 Dec 15:00 UK)  fixture_id 1563306
- Over 2.5: rejected (model score 0.555). Production BTTS: NO (Medium, p 0.553). Pattern: One side dominates.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.553) with supporting evidence (score 23, both sides BTTS at least 3 of 5); 55% to 59% historically.
- Portsmouth: scored in 4/5, 2+ in 1/5, conceded in 4/5, 2+ against in 1/5, BTTS 3/5, clean sheets 1/5, failed to score 1/5. Last five: 3-1; 1-2; 1-1; 1-0; 0-1. Home last 3: 3-1; 1-2; 1-0 (BTTS 2/3).
- West Brom: scored in 5/5, 2+ in 3/5, conceded in 3/5, 2+ against in 1/5, BTTS 3/5, clean sheets 2/5, failed to score 0/5. Last five: 1-1; 3-0; 2-2; 3-1; 1-0. Away last 3: 3-1; 2-2; 3-1 (BTTS 3/3).
- Evidence score: 23. Flag: mild. Review status: note.
- Why flagged: Verdict NO from pattern 'One side dominates' with evidence score 23 and model Medium (p 0.553); the NO is unsupported rather than contradicted. Portsmouth scored in 4 of 5, conceded in 4 of 5, BTTS 3 of 5; West Brom scored in 5 of 5, conceded in 3 of 5, BTTS 3 of 5.

### Stoke City v QPR  (Championship, Sat 05 Dec 15:00 UK)  fixture_id 1563308
- Over 2.5: rejected (model score 0.535). Production BTTS: NO (Medium, p 0.542). Pattern: One side dominates.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.542) with supporting evidence (score 23, both sides BTTS at least 3 of 5); 55% to 59% historically.
- Stoke City: scored in 4/5, 2+ in 3/5, conceded in 4/5, 2+ against in 0/5, BTTS 3/5, clean sheets 1/5, failed to score 1/5. Last five: 2-1; 2-1; 1-0; 2-1; 0-1. Home last 3: 2-0; 1-0; 2-1 (BTTS 1/3).
- QPR: scored in 5/5, 2+ in 1/5, conceded in 4/5, 2+ against in 0/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 1-1; 2-1; 1-0; 1-1; 1-1. Away last 3: 1-4; 1-0; 1-1 (BTTS 2/3).
- Evidence score: 23. Flag: mild. Review status: note.
- Why flagged: Verdict NO from pattern 'One side dominates' with evidence score 23 and model Medium (p 0.542); the NO is unsupported rather than contradicted. Stoke City scored in 4 of 5, conceded in 4 of 5, BTTS 3 of 5; QPR scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5.

### Villarreal v Real Sociedad  (La Liga, Sat 05 Dec 17:30 UK)  fixture_id 1570482
- Over 2.5: rejected (model score 0.553). Production BTTS: NO (Medium, p 0.553). Pattern: Both teams contribute.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.553) with supporting evidence (score 24, both sides BTTS at least 3 of 5); 55% to 59% historically.
- Villarreal: scored in 4/5, 2+ in 4/5, conceded in 4/5, 2+ against in 1/5, BTTS 3/5, clean sheets 1/5, failed to score 1/5. Last five: 2-1; 0-1; 2-0; 2-3; 2-1. Home last 3: 0-0; 0-1; 2-0 (BTTS 0/3).
- Real Sociedad: scored in 5/5, 2+ in 3/5, conceded in 4/5, 2+ against in 3/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 2-1; 1-2; 1-0; 2-3; 2-4. Away last 3: 5-2; 1-2; 2-3 (BTTS 3/3).
- Evidence score: 24. Flag: mild. Review status: note.
- Why flagged: Verdict NO from pattern 'Both teams contribute' with evidence score 24 and model Medium (p 0.553); the NO is unsupported rather than contradicted. Villarreal scored in 4 of 5, conceded in 4 of 5, BTTS 3 of 5; Real Sociedad scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5.

### Real Sociedad v Real Madrid  (La Liga, Wed 02 Dec 18:00 UK)  fixture_id 1570561
- Over 2.5: rejected (model score 0.571). Production BTTS: NO (Medium, p 0.563). Pattern: Both teams contribute.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.563) with supporting evidence (score 23, both sides BTTS at least 3 of 5); 55% to 59% historically.
- Real Sociedad: scored in 5/5, 2+ in 3/5, conceded in 4/5, 2+ against in 3/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 2-1; 1-2; 1-0; 2-3; 2-4. Home last 3: 2-1; 1-0; 2-4 (BTTS 2/3).
- Real Madrid: scored in 5/5, 2+ in 4/5, conceded in 3/5, 2+ against in 1/5, BTTS 3/5, clean sheets 2/5, failed to score 0/5. Last five: 2-1; 3-0; 3-0; 2-1; 1-2. Away last 3: 2-1; 3-0; 3-0 (BTTS 1/3).
- Evidence score: 23. Flag: mild. Review status: note.
- Why flagged: Verdict NO from pattern 'Both teams contribute' with evidence score 23 and model Medium (p 0.563); the NO is unsupported rather than contradicted. Real Sociedad scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5; Real Madrid scored in 5 of 5, conceded in 3 of 5, BTTS 3 of 5.

### Barcelona v Atletico Madrid  (La Liga, Wed 02 Dec 20:30 UK)  fixture_id 1570555
- Over 2.5: rejected (model score 0.605). Production BTTS: NO (Medium, p 0.564). Pattern: One side dominates.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.564) with supporting evidence (score 24, both sides BTTS at least 2 of 5); 55% to 59% historically.
- Barcelona: scored in 5/5, 2+ in 4/5, conceded in 5/5, 2+ against in 2/5, BTTS 5/5, clean sheets 0/5, failed to score 0/5. Last five: 1-2; 6-1; 2-1; 3-2; 5-1. Home last 3: 1-2; 6-1; 3-2 (BTTS 3/3).
- Atletico Madrid: scored in 5/5, 2+ in 3/5, conceded in 2/5, 2+ against in 2/5, BTTS 2/5, clean sheets 3/5, failed to score 0/5. Last five: 1-0; 2-0; 1-2; 3-0; 3-2. Away last 3: 2-0; 3-0; 3-2 (BTTS 1/3).
- Evidence score: 24. Flag: mild. Review status: note.
- Why flagged: Verdict NO from pattern 'One side dominates' with evidence score 24 and model Medium (p 0.564); the NO is unsupported rather than contradicted. Barcelona scored in 5 of 5, conceded in 5 of 5, BTTS 5 of 5; Atletico Madrid scored in 5 of 5, conceded in 2 of 5, BTTS 2 of 5.

### Lille v Auxerre  (Ligue 1, Sat 05 Dec 16:15 UK)  fixture_id 1552838
- Over 2.5: rejected (model score 0.508). Production BTTS: NO (Medium, p 0.539). Pattern: Low scoring.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.539) with supporting evidence (score 23, both sides BTTS at least 3 of 5); 55% to 59% historically.
- Lille: scored in 4/5, 2+ in 1/5, conceded in 4/5, 2+ against in 1/5, BTTS 3/5, clean sheets 1/5, failed to score 1/5. Last five: 1-1; 1-0; 2-1; 0-1; 1-2. Home last 3: 1-1; 1-0; 0-1 (BTTS 1/3).
- Auxerre: scored in 3/5, 2+ in 0/5, conceded in 5/5, 2+ against in 2/5, BTTS 3/5, clean sheets 0/5, failed to score 2/5. Last five: 1-1; 1-5; 0-1; 1-1; 0-2. Away last 3: 3-1; 1-5; 1-1 (BTTS 3/3).
- Evidence score: 23. Flag: mild. Review status: note.
- Why flagged: Verdict NO from pattern 'Low scoring' with evidence score 23 and model Medium (p 0.539); the NO is unsupported rather than contradicted. Lille scored in 4 of 5, conceded in 4 of 5, BTTS 3 of 5; Auxerre scored in 3 of 5, conceded in 5 of 5, BTTS 3 of 5.

### Marseille v Nice  (Ligue 1, Sun 06 Dec 19:45 UK)  fixture_id 1552839
- Over 2.5: Medium (model score 0.617). Production BTTS: NO (Medium, p 0.572). Pattern: Both teams contribute.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.572) with supporting evidence (score 24, both sides BTTS at least 3 of 5); 55% to 59% historically.
- Marseille: scored in 5/5, 2+ in 5/5, conceded in 3/5, 2+ against in 2/5, BTTS 3/5, clean sheets 2/5, failed to score 0/5. Last five: 4-3; 2-0; 2-1; 2-3; 2-0. Home last 3: 4-3; 2-0; 2-3 (BTTS 2/3).
- Nice: scored in 5/5, 2+ in 5/5, conceded in 4/5, 2+ against in 2/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 2-1; 5-2; 2-0; 2-3; 4-1. Away last 3: 1-2; 2-1; 2-0 (BTTS 2/3).
- Evidence score: 24. Flag: mild. Review status: note.
- Why flagged: Verdict NO from pattern 'Both teams contribute' with evidence score 24 and model Medium (p 0.572); the NO is unsupported rather than contradicted. Marseille scored in 5 of 5, conceded in 3 of 5, BTTS 3 of 5; Nice scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5.

### Tamworth v Altrincham  (National League, Sat 05 Dec 15:00 UK)  fixture_id 1585385
- Over 2.5: Medium (model score 0.612). Production BTTS: NO (Medium, p 0.553). Pattern: Both teams contribute.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.553) with supporting evidence (score 24, both sides BTTS at least 3 of 5); 55% to 59% historically.
- Tamworth: scored in 4/5, 2+ in 1/5, conceded in 5/5, 2+ against in 3/5, BTTS 4/5, clean sheets 0/5, failed to score 1/5. Last five: 0-1; 1-2; 1-3; 2-1; 1-3. Home last 3: 4-1; 0-1; 1-3 (BTTS 2/3).
- Altrincham: scored in 4/5, 2+ in 3/5, conceded in 4/5, 2+ against in 4/5, BTTS 3/5, clean sheets 1/5, failed to score 1/5. Last five: 2-4; 0-4; 1-2; 3-0; 2-2. Away last 3: 2-1; 0-4; 1-2 (BTTS 2/3).
- Evidence score: 24. Flag: mild. Review status: note.
- Why flagged: Verdict NO from pattern 'Both teams contribute' with evidence score 24 and model Medium (p 0.553); the NO is unsupported rather than contradicted. Tamworth scored in 4 of 5, conceded in 5 of 5, BTTS 4 of 5; Altrincham scored in 4 of 5, conceded in 4 of 5, BTTS 3 of 5.

### Spalding United v Buxton  (National League North, Sat 05 Dec 15:00 UK)  fixture_id 1587942
- Over 2.5: rejected (model score 0.562). Production BTTS: NO (Medium, p 0.566). Pattern: One side dominates.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.566) with supporting evidence (score 23, both sides BTTS at least 3 of 5); 55% to 59% historically.
- Spalding United: scored in 3/5, 2+ in 2/5, conceded in 4/5, 2+ against in 3/5, BTTS 3/5, clean sheets 1/5, failed to score 2/5. Last five: 1-2; 0-0; 2-1; 0-2; 3-3. Home last 3: 3-2; 0-0; 2-1 (BTTS 2/3).
- Buxton: scored in 4/5, 2+ in 3/5, conceded in 5/5, 2+ against in 4/5, BTTS 4/5, clean sheets 0/5, failed to score 1/5. Last five: 4-2; 2-2; 1-3; 0-1; 2-3. Away last 3: 3-2; 2-2; 0-1 (BTTS 2/3).
- Evidence score: 23. Flag: mild. Review status: note.
- Why flagged: Verdict NO from pattern 'One side dominates' with evidence score 23 and model Medium (p 0.566); the NO is unsupported rather than contradicted. Spalding United scored in 3 of 5, conceded in 4 of 5, BTTS 3 of 5; Buxton scored in 4 of 5, conceded in 5 of 5, BTTS 4 of 5.

### AFC Totton v Maidstone Utd  (National League South, Sat 05 Dec 15:00 UK)  fixture_id 1588485
- Over 2.5: rejected (model score 0.527). Production BTTS: NO (Medium, p 0.555). Pattern: One side dominates.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.555) with supporting evidence (score 24, both sides BTTS at least 3 of 5); 55% to 59% historically.
- AFC Totton: scored in 4/5, 2+ in 2/5, conceded in 5/5, 2+ against in 3/5, BTTS 4/5, clean sheets 0/5, failed to score 1/5. Last five: 1-3; 3-2; 0-1; 1-1; 3-3. Home last 3: 1-0; 1-3; 0-1 (BTTS 1/3).
- Maidstone Utd: scored in 3/5, 2+ in 3/5, conceded in 5/5, 2+ against in 0/5, BTTS 3/5, clean sheets 0/5, failed to score 2/5. Last five: 2-1; 2-1; 0-1; 0-1; 5-1. Away last 3: 1-1; 2-1; 0-1 (BTTS 2/3).
- Evidence score: 24. Flag: mild. Review status: note.
- Why flagged: Verdict NO from pattern 'One side dominates' with evidence score 24 and model Medium (p 0.555); the NO is unsupported rather than contradicted. AFC Totton scored in 4 of 5, conceded in 5 of 5, BTTS 4 of 5; Maidstone Utd scored in 3 of 5, conceded in 5 of 5, BTTS 3 of 5.

### Motherwell v Kilmarnock  (Scottish Premiership, Sat 05 Dec 15:00 UK)  fixture_id 1556728
- Over 2.5: Medium (model score 0.607). Production BTTS: NO (Medium, p 0.567). Pattern: Both teams contribute.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.567) with supporting evidence (score 23, both sides BTTS at least 3 of 5); 55% to 59% historically.
- Motherwell: scored in 5/5, 2+ in 2/5, conceded in 3/5, 2+ against in 2/5, BTTS 3/5, clean sheets 2/5, failed to score 0/5. Last five: 2-2; 1-0; 1-1; 1-2; 3-0. Home last 3: 1-0; 1-2; 3-0 (BTTS 1/3).
- Kilmarnock: scored in 4/5, 2+ in 3/5, conceded in 5/5, 2+ against in 3/5, BTTS 4/5, clean sheets 0/5, failed to score 1/5. Last five: 1-3; 2-2; 0-1; 2-4; 4-1. Away last 3: 1-3; 0-1; 4-1 (BTTS 2/3).
- Evidence score: 23. Flag: mild. Review status: note.
- Why flagged: Verdict NO from pattern 'Both teams contribute' with evidence score 23 and model Medium (p 0.567); the NO is unsupported rather than contradicted. Motherwell scored in 5 of 5, conceded in 3 of 5, BTTS 3 of 5; Kilmarnock scored in 4 of 5, conceded in 5 of 5, BTTS 4 of 5.

### Kilmarnock v Hibernian  (Scottish Premiership, Wed 02 Dec 19:45 UK)  fixture_id 1556721
- Over 2.5: Medium (model score 0.602). Production BTTS: NO (Medium, p 0.568). Pattern: One side dominates.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.568) with supporting evidence (score 23, both sides BTTS at least 2 of 5); 55% to 59% historically.
- Kilmarnock: scored in 4/5, 2+ in 3/5, conceded in 5/5, 2+ against in 3/5, BTTS 4/5, clean sheets 0/5, failed to score 1/5. Last five: 1-3; 2-2; 0-1; 2-4; 4-1. Home last 3: 3-2; 2-2; 2-4 (BTTS 3/3).
- Hibernian: scored in 3/5, 2+ in 2/5, conceded in 4/5, 2+ against in 2/5, BTTS 2/5, clean sheets 1/5, failed to score 2/5. Last five: 1-1; 4-0; 0-4; 2-1; 0-3. Away last 3: 1-1; 4-0; 0-3 (BTTS 1/3).
- Evidence score: 23. Flag: mild. Review status: note.
- Why flagged: Verdict NO from pattern 'One side dominates' with evidence score 23 and model Medium (p 0.568); the NO is unsupported rather than contradicted. Kilmarnock scored in 4 of 5, conceded in 5 of 5, BTTS 4 of 5; Hibernian scored in 3 of 5, conceded in 4 of 5, BTTS 2 of 5.

### Lazio v Atalanta  (Serie A, Sun 06 Dec 14:00 UK)  fixture_id 1550223
- Over 2.5: Medium (model score 0.61). Production BTTS: NO (Medium, p 0.570). Pattern: Both teams contribute.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.570) with supporting evidence (score 24, both sides BTTS at least 3 of 5); 55% to 59% historically.
- Lazio: scored in 5/5, 2+ in 4/5, conceded in 4/5, 2+ against in 1/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 6-2; 2-1; 1-1; 3-0; 2-1. Home last 3: 2-1; 2-1; 3-0 (BTTS 2/3).
- Atalanta: scored in 4/5, 2+ in 3/5, conceded in 4/5, 2+ against in 3/5, BTTS 3/5, clean sheets 1/5, failed to score 1/5. Last five: 2-2; 0-3; 1-0; 4-4; 2-1. Away last 3: 2-2; 1-0; 2-1 (BTTS 2/3).
- Evidence score: 24. Flag: mild. Review status: note.
- Why flagged: Verdict NO from pattern 'Both teams contribute' with evidence score 24 and model Medium (p 0.570); the NO is unsupported rather than contradicted. Lazio scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5; Atalanta scored in 4 of 5, conceded in 4 of 5, BTTS 3 of 5.

### Galatasaray v Rizespor  (Super Lig, Fri 04 Dec 17:00 UK)  fixture_id 1584488
- Over 2.5: Medium (model score 0.594). Production BTTS: NO (Medium, p 0.572). Pattern: Both teams contribute.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.572) with supporting evidence (score 23, both sides BTTS at least 3 of 5); 55% to 59% historically.
- Galatasaray: scored in 5/5, 2+ in 4/5, conceded in 4/5, 2+ against in 1/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 2-1; 4-0; 4-3; 2-1; 1-1. Home last 3: 2-1; 4-3; 2-1 (BTTS 3/3).
- Rizespor: scored in 4/5, 2+ in 4/5, conceded in 3/5, 2+ against in 2/5, BTTS 3/5, clean sheets 2/5, failed to score 1/5. Last five: 3-4; 0-0; 2-1; 2-0; 3-2. Away last 3: 1-2; 0-0; 2-0 (BTTS 1/3).
- Evidence score: 23. Flag: mild. Review status: note.
- Why flagged: Verdict NO from pattern 'Both teams contribute' with evidence score 23 and model Medium (p 0.572); the NO is unsupported rather than contradicted. Galatasaray scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5; Rizespor scored in 4 of 5, conceded in 3 of 5, BTTS 3 of 5.

### Amed v Alanyaspor  (Super Lig, Sat 05 Dec 13:00 UK)  fixture_id 1584484
- Over 2.5: Medium (model score 0.604). Production BTTS: NO (Medium, p 0.566). Pattern: One side dominates.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.566) with supporting evidence (score 23, both sides BTTS at least 3 of 5); 55% to 59% historically.
- Amed: scored in 4/5, 2+ in 4/5, conceded in 5/5, 2+ against in 2/5, BTTS 4/5, clean sheets 0/5, failed to score 1/5. Last five: 2-1; 5-1; 3-4; 0-2; 2-1. Home last 3: 1-0; 5-1; 0-2 (BTTS 1/3).
- Alanyaspor: scored in 3/5, 2+ in 0/5, conceded in 5/5, 2+ against in 5/5, BTTS 3/5, clean sheets 0/5, failed to score 2/5. Last five: 1-2; 0-5; 0-2; 1-2; 1-2. Away last 3: 0-3; 0-5; 1-2 (BTTS 1/3).
- Evidence score: 23. Flag: mild. Review status: note.
- Why flagged: Verdict NO from pattern 'One side dominates' with evidence score 23 and model Medium (p 0.566); the NO is unsupported rather than contradicted. Amed scored in 4 of 5, conceded in 5 of 5, BTTS 4 of 5; Alanyaspor scored in 3 of 5, conceded in 5 of 5, BTTS 3 of 5.

### Beşiktaş v Samsunspor  (Super Lig, Sun 06 Dec 13:00 UK)  fixture_id 1584486
- Over 2.5: Medium (model score 0.627). Production BTTS: NO (Medium, p 0.571). Pattern: One side dominates.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.571) with supporting evidence (score 24, both sides BTTS at least 3 of 5); 55% to 59% historically.
- Beşiktaş: scored in 5/5, 2+ in 4/5, conceded in 3/5, 2+ against in 2/5, BTTS 3/5, clean sheets 2/5, failed to score 0/5. Last five: 2-0; 2-2; 3-0; 4-2; 1-1. Home last 3: 2-0; 3-0; 1-1 (BTTS 1/3).
- Samsunspor: scored in 5/5, 2+ in 2/5, conceded in 4/5, 2+ against in 3/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 1-2; 2-5; 1-0; 1-2; 3-1. Away last 3: 1-4; 2-5; 1-2 (BTTS 3/3).
- Evidence score: 24. Flag: mild. Review status: note.
- Why flagged: Verdict NO from pattern 'One side dominates' with evidence score 24 and model Medium (p 0.571); the NO is unsupported rather than contradicted. Beşiktaş scored in 5 of 5, conceded in 3 of 5, BTTS 3 of 5; Samsunspor scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5.

## Note (11)

### Bayern Munich v SC Paderborn 07  (Bundesliga, Fri 04 Dec 19:30 UK)  fixture_id 1575239
- Over 2.5: Medium (model score 0.599). Production BTTS: YES (High, p 0.580). Pattern: One side dominates.
- Audit assessment: YES. BTTS model High band (p 0.580 at or above 0.575); validated 61% on 2025-26, 67% out of sample 2026-27.
- Bayern Munich: scored in 4/5, 2+ in 3/5, conceded in 4/5, 2+ against in 1/5, BTTS 4/5, clean sheets 1/5, failed to score 1/5. Last five: 3-1; 2-2; 2-1; 1-1; 0-0. Home last 3: 6-1; 2-2; 1-1 (BTTS 3/3).
- SC Paderborn 07: scored in 3/5, 2+ in 2/5, conceded in 3/5, 2+ against in 2/5, BTTS 2/5, clean sheets 2/5, failed to score 2/5. Last five: 1-0; 0-0; 2-2; 0-4; 8-1. Away last 3: 2-2; 0-0; 0-4 (BTTS 1/3).
- Evidence score: 20. Flag: note. Review status: note.
- Why flagged: Verdict YES with one side having BTTS in only 2 of 5; historically this group still went BTTS 64% of the time, so informational only. Bayern Munich scored in 4 of 5, conceded in 4 of 5, BTTS 4 of 5; SC Paderborn 07 scored in 3 of 5, conceded in 3 of 5, BTTS 2 of 5.

### Union Berlin v Hamburger SV  (Bundesliga, Sat 05 Dec 14:30 UK)  fixture_id 1575245
- Over 2.5: High (model score 0.645). Production BTTS: YES (High, p 0.582). Pattern: One side dominates.
- Audit assessment: YES. BTTS model High band (p 0.582 at or above 0.575); validated 61% on 2025-26, 67% out of sample 2026-27.
- Union Berlin: scored in 4/5, 2+ in 0/5, conceded in 5/5, 2+ against in 3/5, BTTS 4/5, clean sheets 0/5, failed to score 1/5. Last five: 1-1; 1-1; 0-2; 1-5; 1-2. Home last 3: 0-0; 1-1; 1-5 (BTTS 2/3).
- Hamburger SV: scored in 2/5, 2+ in 1/5, conceded in 4/5, 2+ against in 2/5, BTTS 2/5, clean sheets 1/5, failed to score 3/5. Last five: 0-1; 1-3; 3-1; 0-4; 0-0. Away last 3: 0-1; 1-3; 0-4 (BTTS 1/3).
- Evidence score: 20. Flag: note. Review status: note.
- Why flagged: Verdict YES with one side having BTTS in only 2 of 5; historically this group still went BTTS 64% of the time, so informational only. Union Berlin scored in 4 of 5, conceded in 5 of 5, BTTS 4 of 5; Hamburger SV scored in 2 of 5, conceded in 4 of 5, BTTS 2 of 5.

### SV Elversberg v VfB Stuttgart  (Bundesliga, Sun 06 Dec 16:30 UK)  fixture_id 1575247
- Over 2.5: Medium (model score 0.618). Production BTTS: YES (High, p 0.588). Pattern: One side dominates.
- Audit assessment: YES. BTTS model High band (p 0.588 at or above 0.575); validated 61% on 2025-26, 67% out of sample 2026-27.
- SV Elversberg: scored in 2/5, 2+ in 1/5, conceded in 5/5, 2+ against in 3/5, BTTS 2/5, clean sheets 0/5, failed to score 3/5. Last five: 0-4; 4-1; 1-2; 0-1; 0-5. Home last 3: 4-3; 4-1; 0-1 (BTTS 2/3).
- VfB Stuttgart: scored in 4/5, 2+ in 3/5, conceded in 3/5, 2+ against in 3/5, BTTS 3/5, clean sheets 2/5, failed to score 1/5. Last five: 2-3; 4-2; 1-0; 0-0; 2-2. Away last 3: 0-1; 4-2; 0-0 (BTTS 1/3).
- Evidence score: 18. Flag: note. Review status: note.
- Why flagged: Verdict YES with one side having BTTS in only 2 of 5; historically this group still went BTTS 64% of the time, so informational only. SV Elversberg scored in 2 of 5, conceded in 5 of 5, BTTS 2 of 5; VfB Stuttgart scored in 4 of 5, conceded in 3 of 5, BTTS 3 of 5.

### FC Kaiserslautern v SC Freiburg  (DFB Pokal, Wed 02 Dec 17:00 UK)  fixture_id 1648357
- Over 2.5: rejected (model score 0.635). Production BTTS: YES (High, p 0.595). Pattern: One side dominates.
- Audit assessment: YES. BTTS model High band (p 0.595 at or above 0.575); validated 61% on 2025-26, 67% out of sample 2026-27.
- FC Kaiserslautern: scored in 0/0, 2+ in 0/0, conceded in 0/0, 2+ against in 0/0, BTTS 0/0, clean sheets 0/0, failed to score 0/0. Last five: . Home last 0:  (BTTS 0/0).
- SC Freiburg: scored in 5/5, 2+ in 3/5, conceded in 3/5, 2+ against in 2/5, BTTS 3/5, clean sheets 2/5, failed to score 0/5. Last five: 1-3; 2-1; 2-0; 1-0; 2-2. Away last 3: 1-2; 2-1; 1-0 (BTTS 2/3).
- Evidence score: 11. Flag: note. Review status: note.
- Why flagged: Verdict YES with one side having BTTS in only 0 of 5; historically this group still went BTTS 64% of the time, so informational only. FC Kaiserslautern scored in 0 of 0, conceded in 0 of 0, BTTS 0 of 0; SC Freiburg scored in 5 of 5, conceded in 3 of 5, BTTS 3 of 5.

### Vfl Bochum v FC Augsburg  (DFB Pokal, Wed 02 Dec 19:45 UK)  fixture_id 1648354
- Over 2.5: rejected (model score 0.634). Production BTTS: YES (High, p 0.586). Pattern: One side dominates.
- Audit assessment: YES. BTTS model High band (p 0.586 at or above 0.575); validated 61% on 2025-26, 67% out of sample 2026-27.
- Vfl Bochum: scored in 0/0, 2+ in 0/0, conceded in 0/0, 2+ against in 0/0, BTTS 0/0, clean sheets 0/0, failed to score 0/0. Last five: . Home last 0:  (BTTS 0/0).
- FC Augsburg: scored in 5/5, 2+ in 3/5, conceded in 4/5, 2+ against in 2/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 1-1; 1-2; 2-5; 3-1; 4-0. Away last 3: 3-4; 2-5; 4-0 (BTTS 2/3).
- Evidence score: 13. Flag: note. Review status: note.
- Why flagged: Verdict YES with one side having BTTS in only 0 of 5; historically this group still went BTTS 64% of the time, so informational only. Vfl Bochum scored in 0 of 0, conceded in 0 of 0, BTTS 0 of 0; FC Augsburg scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5.

### GO Ahead Eagles v Twente  (Eredivisie, Sun 06 Dec 13:30 UK)  fixture_id 1552246
- Over 2.5: rejected (model score 0.637). Production BTTS: YES (High, p 0.603). Pattern: One side dominates.
- Audit assessment: YES. BTTS model High band (p 0.603 at or above 0.575); validated 61% on 2025-26, 67% out of sample 2026-27.
- GO Ahead Eagles: scored in 2/5, 2+ in 1/5, conceded in 4/5, 2+ against in 3/5, BTTS 1/5, clean sheets 1/5, failed to score 3/5. Last five: 3-2; 0-4; 1-0; 0-1; 0-4. Home last 3: 3-3; 3-2; 0-1 (BTTS 2/3).
- Twente: scored in 5/5, 2+ in 4/5, conceded in 2/5, 2+ against in 1/5, BTTS 2/5, clean sheets 3/5, failed to score 0/5. Last five: 2-0; 9-0; 2-2; 2-1; 1-0. Away last 3: 2-0; 9-0; 1-0 (BTTS 0/3).
- Evidence score: 15. Flag: note. Review status: note.
- Why flagged: Verdict YES with one side having BTTS in only 1 of 5; historically this group still went BTTS 64% of the time, so informational only. GO Ahead Eagles scored in 2 of 5, conceded in 4 of 5, BTTS 1 of 5; Twente scored in 5 of 5, conceded in 2 of 5, BTTS 2 of 5.

### ADO Den Haag v Excelsior  (Eredivisie, Sun 06 Dec 15:45 UK)  fixture_id 1552245
- Over 2.5: High (model score 0.648). Production BTTS: YES (High, p 0.610). Pattern: One side dominates.
- Audit assessment: YES. BTTS model High band (p 0.610 at or above 0.575); validated 61% on 2025-26, 67% out of sample 2026-27.
- ADO Den Haag: scored in 3/5, 2+ in 3/5, conceded in 5/5, 2+ against in 3/5, BTTS 3/5, clean sheets 0/5, failed to score 2/5. Last five: 2-3; 0-1; 3-1; 0-3; 3-4. Home last 3: 2-3; 3-1; 3-4 (BTTS 3/3).
- Excelsior: scored in 2/5, 2+ in 1/5, conceded in 4/5, 2+ against in 2/5, BTTS 1/5, clean sheets 1/5, failed to score 3/5. Last five: 0-1; 0-9; 0-1; 3-2; 1-0. Away last 3: 0-4; 0-1; 3-2 (BTTS 1/3).
- Evidence score: 18. Flag: note. Review status: note.
- Why flagged: Verdict YES with one side having BTTS in only 1 of 5; historically this group still went BTTS 64% of the time, so informational only. ADO Den Haag scored in 3 of 5, conceded in 5 of 5, BTTS 3 of 5; Excelsior scored in 2 of 5, conceded in 4 of 5, BTTS 1 of 5.

### York v Carlisle  (FA Cup, Sat 05 Dec 15:00 UK)  fixture_id 1649691
- Over 2.5: rejected (model score 0.594). Production BTTS: YES (High, p 0.577). Pattern: One side dominates.
- Audit assessment: YES. BTTS model High band (p 0.577 at or above 0.575); validated 61% on 2025-26, 67% out of sample 2026-27.
- York: scored in 4/5, 2+ in 2/5, conceded in 3/5, 2+ against in 2/5, BTTS 3/5, clean sheets 2/5, failed to score 1/5. Last five: 2-5; 1-0; 0-0; 1-2; 4-1. Home last 3: 2-0; 0-0; 4-1 (BTTS 1/3).
- Carlisle: scored in 5/5, 2+ in 4/5, conceded in 2/5, 2+ against in 2/5, BTTS 2/5, clean sheets 3/5, failed to score 0/5. Last five: 4-2; 2-0; 2-0; 1-2; 3-0. Away last 3: 2-1; 4-2; 2-0 (BTTS 2/3).
- Evidence score: 18. Flag: note. Review status: note.
- Why flagged: Verdict YES with one side having BTTS in only 2 of 5; historically this group still went BTTS 64% of the time, so informational only. York scored in 4 of 5, conceded in 3 of 5, BTTS 3 of 5; Carlisle scored in 5 of 5, conceded in 2 of 5, BTTS 2 of 5.

### Barcelona v Celta Vigo  (La Liga, Sat 05 Dec 20:00 UK)  fixture_id 1570476
- Over 2.5: Medium (model score 0.612). Production BTTS: YES (High, p 0.576). Pattern: One side dominates.
- Audit assessment: YES. BTTS model High band (p 0.576 at or above 0.575); validated 61% on 2025-26, 67% out of sample 2026-27.
- Barcelona: scored in 5/5, 2+ in 4/5, conceded in 5/5, 2+ against in 2/5, BTTS 5/5, clean sheets 0/5, failed to score 0/5. Last five: 1-2; 6-1; 2-1; 3-2; 5-1. Home last 3: 1-2; 6-1; 3-2 (BTTS 3/3).
- Celta Vigo: scored in 2/5, 2+ in 0/5, conceded in 3/5, 2+ against in 3/5, BTTS 2/5, clean sheets 2/5, failed to score 3/5. Last five: 0-0; 0-3; 0-0; 1-2; 1-2. Away last 3: 0-0; 0-3; 1-2 (BTTS 1/3).
- Evidence score: 22. Flag: note. Review status: note.
- Why flagged: Verdict YES with one side having BTTS in only 2 of 5; historically this group still went BTTS 64% of the time, so informational only. Barcelona scored in 5 of 5, conceded in 5 of 5, BTTS 5 of 5; Celta Vigo scored in 2 of 5, conceded in 3 of 5, BTTS 2 of 5.

### Farnborough v Truro City  (National League South, Sat 05 Dec 15:00 UK)  fixture_id 1588491
- Over 2.5: rejected (model score 0.555). Production BTTS: YES (High, p 0.597). Pattern: One side dominates.
- Audit assessment: YES. BTTS model High band (p 0.597 at or above 0.575); validated 61% on 2025-26, 67% out of sample 2026-27.
- Farnborough: scored in 4/5, 2+ in 2/5, conceded in 5/5, 2+ against in 5/5, BTTS 4/5, clean sheets 0/5, failed to score 1/5. Last five: 0-6; 1-2; 3-3; 2-4; 1-2. Home last 3: 0-5; 0-6; 3-3 (BTTS 1/3).
- Truro City: scored in 3/5, 2+ in 3/5, conceded in 2/5, 2+ against in 1/5, BTTS 1/5, clean sheets 3/5, failed to score 2/5. Last five: 3-0; 0-0; 4-0; 0-1; 3-3. Away last 3: 2-1; 4-3; 0-1 (BTTS 2/3).
- Evidence score: 18. Flag: note. Review status: note.
- Why flagged: Verdict YES with one side having BTTS in only 1 of 5; historically this group still went BTTS 64% of the time, so informational only. Farnborough scored in 4 of 5, conceded in 5 of 5, BTTS 4 of 5; Truro City scored in 3 of 5, conceded in 2 of 5, BTTS 1 of 5.

### AC Milan v Parma  (Serie A, Sun 06 Dec 19:45 UK)  fixture_id 1550217
- Over 2.5: Medium (model score 0.614). Production BTTS: YES (High, p 0.591). Pattern: One side dominates.
- Audit assessment: YES. BTTS model High band (p 0.591 at or above 0.575); validated 61% on 2025-26, 67% out of sample 2026-27.
- AC Milan: scored in 5/5, 2+ in 4/5, conceded in 4/5, 2+ against in 1/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 2-4; 3-1; 2-1; 5-1; 1-0. Home last 3: 2-4; 3-1; 5-1 (BTTS 3/3).
- Parma: scored in 3/5, 2+ in 1/5, conceded in 3/5, 2+ against in 3/5, BTTS 2/5, clean sheets 2/5, failed to score 2/5. Last five: 0-0; 3-0; 1-2; 1-5; 0-3. Away last 3: 1-2; 3-0; 0-3 (BTTS 1/3).
- Evidence score: 22. Flag: note. Review status: note.
- Why flagged: Verdict YES with one side having BTTS in only 2 of 5; historically this group still went BTTS 64% of the time, so informational only. AC Milan scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5; Parma scored in 3 of 5, conceded in 3 of 5, BTTS 2 of 5.

## All fixtures

| fixture_id | kickoff UK | competition | fixture | Over 2.5 | BTTS (prod) | p | audit | evidence | flag | status |
|---|---|---|---|---|---|---|---|---|---|---|
| 1575239 | Fri 04 Dec 19:30 | Bundesliga | Bayern Munich v SC Paderborn 07 | Medium | YES (High) | 0.580 | YES | 20 | note | note |
| 1575241 | Sat 05 Dec 14:30 | Bundesliga | Bayer Leverkusen v Borussia Monchengladbach | High | YES (High) | 0.585 | YES | 22 | - | ok |
| 1575244 | Sat 05 Dec 14:30 | Bundesliga | FC Augsburg v 1. FC Köln | High | NO (Medium) | 0.569 | LEAN YES | 24 | mild | note |
| 1575240 | Sat 05 Dec 14:30 | Bundesliga | RB Leipzig v FSV Mainz 05 | High | YES (High) | 0.604 | YES | 25 | - | ok |
| 1575242 | Sat 05 Dec 14:30 | Bundesliga | SC Freiburg v 1899 Hoffenheim | Medium | NO (Medium) | 0.565 | NO LEAN | 17 | - | ok |
| 1575245 | Sat 05 Dec 14:30 | Bundesliga | Union Berlin v Hamburger SV | High | YES (High) | 0.582 | YES | 20 | note | note |
| 1575243 | Sat 05 Dec 17:30 | Bundesliga | Eintracht Frankfurt v Werder Bremen | Medium | NO (Medium) | 0.571 | NO LEAN | 19 | - | ok |
| 1575246 | Sun 06 Dec 14:30 | Bundesliga | FC Schalke 04 v Borussia Dortmund | Medium | NO (Medium) | 0.550 | NO LEAN | 16 | - | ok |
| 1575247 | Sun 06 Dec 16:30 | Bundesliga | SV Elversberg v VfB Stuttgart | Medium | YES (High) | 0.588 | YES | 18 | note | note |
| 1563307 | Fri 04 Dec 20:00 | Championship | Sheffield Utd v West Ham | rejected | NO (Medium) | 0.558 | LEAN YES | 23 | mild | note |
| 1563299 | Sat 05 Dec 12:30 | Championship | Bolton v Blackburn | rejected | NO (Medium) | 0.560 | LEAN YES | 25 | moderate | needs review |
| 1563300 | Sat 05 Dec 12:30 | Championship | Bristol City v Swansea | rejected | NO (Medium) | 0.550 | LEAN YES | 23 | mild | note |
| 1563304 | Sat 05 Dec 12:30 | Championship | Middlesbrough v Derby | rejected | NO (Medium) | 0.550 | NO LEAN | 10 | - | ok |
| 1563309 | Sat 05 Dec 12:30 | Championship | Watford v Millwall | rejected | NO (Low) | 0.487 | NO LEAN | 8 | - | ok |
| 1563302 | Sat 05 Dec 15:00 | Championship | Cardiff v Lincoln | rejected | NO (Medium) | 0.549 | NO LEAN | 16 | - | ok |
| 1563303 | Sat 05 Dec 15:00 | Championship | Charlton v Birmingham | rejected | NO (Medium) | 0.550 | NO LEAN | 18 | - | ok |
| 1563305 | Sat 05 Dec 15:00 | Championship | Norwich v Wrexham | rejected | NO (Medium) | 0.549 | NO LEAN | 21 | - | ok |
| 1563306 | Sat 05 Dec 15:00 | Championship | Portsmouth v West Brom | rejected | NO (Medium) | 0.553 | LEAN YES | 23 | mild | note |
| 1563308 | Sat 05 Dec 15:00 | Championship | Stoke City v QPR | rejected | NO (Medium) | 0.542 | LEAN YES | 23 | mild | note |
| 1563310 | Sat 05 Dec 15:00 | Championship | Wolves v Southampton | rejected | NO (Medium) | 0.538 | NO LEAN | 18 | - | ok |
| 1563301 | Sun 06 Dec 12:00 | Championship | Burnley v Preston | rejected | NO (Medium) | 0.556 | NO LEAN | 21 | - | ok |
| 1651661 | Thu 03 Dec 18:00 | Copa del Rey | Atlético Paso v Sevilla | rejected | NO (Medium) | 0.558 | NO LEAN | 11 | - | ok |
| 1651676 | Thu 03 Dec 18:00 | Copa del Rey | Real Ávila v Getafe | rejected | NO (Medium) | 0.566 | NO LEAN | 5 | - | ok |
| 1651658 | Thu 03 Dec 20:00 | Copa del Rey | Amorebieta v Osasuna | rejected | NO (Medium) | 0.557 | NO LEAN | 11 | - | ok |
| 1651662 | Thu 03 Dec 20:00 | Copa del Rey | CD Coria v Malaga | rejected | NO (Medium) | 0.558 | NO LEAN | 13 | - | ok |
| 1651670 | Thu 03 Dec 20:00 | Copa del Rey | Real Jaén v Valencia | rejected | NO (Medium) | 0.563 | NO LEAN | 8 | - | ok |
| 1651683 | Thu 03 Dec 20:00 | Copa del Rey | Zaragoza v Burgos | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1651665 | Wed 02 Dec 17:30 | Copa del Rey | AD Ceuta FC v Cadiz | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1651674 | Wed 02 Dec 18:00 | Copa del Rey | Portugalete v Deportivo La Coruna | rejected | NO (Medium) | 0.572 | NO LEAN | 9 | - | ok |
| 1651679 | Wed 02 Dec 18:00 | Copa del Rey | Sant Andreu v Eibar | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1651657 | Wed 02 Dec 19:00 | Copa del Rey | Almeria v Granada CF | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1651666 | Wed 02 Dec 19:00 | Copa del Rey | Cultural Leonesa v Castellón | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1651667 | Wed 02 Dec 19:00 | Copa del Rey | Eldense v Tenerife | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1651671 | Wed 02 Dec 19:00 | Copa del Rey | Mirandes v Leganes | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1651678 | Wed 02 Dec 19:00 | Copa del Rey | Sabadell v Sporting Gijon | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1651682 | Wed 02 Dec 19:00 | Copa del Rey | Zamora v Valladolid | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1651660 | Wed 02 Dec 20:00 | Copa del Rey | Arosa v Celta Vigo | rejected | NO (Medium) | 0.567 | NO LEAN | 6 | - | ok |
| 1651675 | Wed 02 Dec 20:00 | Copa del Rey | Rayo Majadahonda v Mallorca | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1651680 | Wed 02 Dec 20:00 | Copa del Rey | Sestao River v Villarreal | rejected | NO (Medium) | 0.557 | NO LEAN | 12 | - | ok |
| 1648351 | Wed 02 Dec 17:00 | DFB Pokal | Bayer Leverkusen v RB Leipzig | High | YES (High) | 0.610 | YES | 22 | - | ok |
| 1648357 | Wed 02 Dec 17:00 | DFB Pokal | FC Kaiserslautern v SC Freiburg | rejected | YES (High) | 0.595 | YES | 11 | note | note |
| 1648355 | Wed 02 Dec 19:45 | DFB Pokal | Eintracht Frankfurt v Borussia Dortmund | Medium | NO (Medium) | 0.563 | NO LEAN | 20 | - | ok |
| 1648354 | Wed 02 Dec 19:45 | DFB Pokal | Vfl Bochum v FC Augsburg | rejected | YES (High) | 0.586 | YES | 13 | note | note |
| 1552250 | Fri 04 Dec 19:00 | Eredivisie | Telstar v Groningen | High | YES (High) | 0.605 | YES | 30 | - | ok |
| 1552251 | Sat 05 Dec 15:30 | Eredivisie | Willem II v Feyenoord | High | YES (High) | 0.614 | YES | 29 | - | ok |
| 1552249 | Sat 05 Dec 17:45 | Eredivisie | Sparta Rotterdam v NEC Nijmegen | High | YES (High) | 0.612 | YES | 27 | - | ok |
| 1552244 | Sat 05 Dec 19:00 | Eredivisie | AZ Alkmaar v PSV Eindhoven | High | YES (High) | 0.591 | YES | 23 | - | ok |
| 1552248 | Sat 05 Dec 20:00 | Eredivisie | Fortuna Sittard v PEC Zwolle | Medium | NO (Medium) | 0.541 | LEAN YES | 25 | moderate | needs review |
| 1552247 | Sun 06 Dec 11:15 | Eredivisie | Heerenveen v Cambuur | High | YES (High) | 0.605 | YES | 25 | - | ok |
| 1552243 | Sun 06 Dec 13:30 | Eredivisie | Ajax v Utrecht | High | YES (High) | 0.589 | YES | 26 | - | ok |
| 1552246 | Sun 06 Dec 13:30 | Eredivisie | GO Ahead Eagles v Twente | rejected | YES (High) | 0.603 | YES | 15 | note | note |
| 1552245 | Sun 06 Dec 15:45 | Eredivisie | ADO Den Haag v Excelsior | High | YES (High) | 0.610 | YES | 18 | note | note |
| 1649689 | Fri 04 Dec 19:30 | FA Cup | Wimborne Town v Bradford | rejected | NO (Medium) | 0.564 | NO LEAN | 13 | - | ok |
| 1649690 | Fri 04 Dec 19:45 | FA Cup | Wycombe v Milton Keynes Dons | Medium | YES (High) | 0.575 | YES | 24 | - | ok |
| 1649674 | Sat 05 Dec 15:00 | FA Cup | Chesterfield v Cheltenham | rejected | NO (Medium) | 0.570 | NO LEAN | 20 | - | ok |
| 1649675 | Sat 05 Dec 15:00 | FA Cup | Colchester v Mansfield Town | Medium | NO (Medium) | 0.569 | NO LEAN | 18 | - | ok |
| 1649678 | Sat 05 Dec 15:00 | FA Cup | Exeter City v Stevenage | rejected | NO (Medium) | 0.546 | NO LEAN | 12 | - | ok |
| 1649679 | Sat 05 Dec 15:00 | FA Cup | Grimsby v Oldham | Medium | NO (Medium) | 0.569 | NO LEAN | 20 | - | ok |
| 1649682 | Sat 05 Dec 15:00 | FA Cup | Port Vale v Leyton Orient | Medium | NO (Medium) | 0.572 | LEAN YES | 27 | moderate | needs review |
| 1649683 | Sat 05 Dec 15:00 | FA Cup | Reading v Stockport County | Medium | NO (Medium) | 0.569 | NO LEAN | 21 | - | ok |
| 1649684 | Sat 05 Dec 15:00 | FA Cup | Rochdale v Newport County | Medium | YES (High) | 0.580 | YES | 25 | - | ok |
| 1649685 | Sat 05 Dec 15:00 | FA Cup | Rotherham v Bristol Rovers | Medium | NO (Medium) | 0.574 | NO LEAN | 15 | - | ok |
| 1649687 | Sat 05 Dec 15:00 | FA Cup | Shrewsbury v Burton Albion | Medium | YES (High) | 0.579 | YES | 27 | - | ok |
| 1649688 | Sat 05 Dec 15:00 | FA Cup | Wigan v Barnsley | rejected | NO (Medium) | 0.557 | NO LEAN | 22 | - | ok |
| 1649691 | Sat 05 Dec 15:00 | FA Cup | York v Carlisle | rejected | YES (High) | 0.577 | YES | 18 | note | note |
| 1649677 | Sat 05 Dec 17:15 | FA Cup | Dover v Leicester | rejected | NO (Medium) | 0.556 | NO LEAN | 18 | - | ok |
| 1649673 | Sat 05 Dec 20:00 | FA Cup | Barrow v Kidderminster Harriers | Medium | NO (Medium) | 0.551 | NO LEAN | 22 | - | ok |
| 1649686 | Sun 06 Dec 12:15 | FA Cup | Salisbury v Blackpool | rejected | NO (Medium) | 0.555 | NO LEAN | 16 | - | ok |
| 1649672 | Sun 06 Dec 14:30 | FA Cup | AFC Fylde v Luton | rejected | NO (Medium) | 0.548 | NO LEAN | 21 | - | ok |
| 1649676 | Sun 06 Dec 15:15 | FA Cup | Crewe v Plymouth | Medium | NO (Medium) | 0.569 | NO LEAN | 22 | - | ok |
| 1649681 | Sun 06 Dec 17:30 | FA Cup | Plymouth Parkway v Barnet | Medium | NO (Medium) | 0.558 | NO LEAN | 20 | - | ok |
| 1648193 | Thu 03 Dec 17:45 | KNVB Beker | Emmen v Utrecht | rejected | NO (Medium) | 0.564 | NO LEAN | 16 | - | ok |
| 1648199 | Thu 03 Dec 19:00 | KNVB Beker | Roda v RKAV Volendam | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1648189 | Thu 03 Dec 20:00 | KNVB Beker | Ajax v Den Bosch | rejected | NO (Medium) | 0.543 | NO LEAN | 10 | - | ok |
| 1648195 | Wed 02 Dec 17:45 | KNVB Beker | Heerenveen v De Treffers | rejected | NO (Medium) | 0.546 | NO LEAN | 12 | - | ok |
| 1648191 | Wed 02 Dec 19:00 | KNVB Beker | FC Eindhoven v Quick Boys | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1648200 | Wed 02 Dec 20:00 | KNVB Beker | Fortuna Sittard v Twente | rejected | NO (Medium) | 0.572 | NO LEAN | 19 | - | ok |
| 1570473 | Fri 04 Dec 20:00 | La Liga | Alaves v Espanyol | rejected | NO (Medium) | 0.559 | NO LEAN | 17 | - | ok |
| 1570479 | Sat 05 Dec 13:00 | La Liga | Racing Santander v Deportivo La Coruna | Medium | NO (Medium) | 0.565 | NO LEAN | 22 | - | ok |
| 1570480 | Sat 05 Dec 15:15 | La Liga | Rayo Vallecano v Levante | rejected | NO (Medium) | 0.537 | NO LEAN | 14 | - | ok |
| 1570482 | Sat 05 Dec 17:30 | La Liga | Villarreal v Real Sociedad | rejected | NO (Medium) | 0.553 | LEAN YES | 24 | mild | note |
| 1570476 | Sat 05 Dec 20:00 | La Liga | Barcelona v Celta Vigo | Medium | YES (High) | 0.576 | YES | 22 | note | note |
| 1570478 | Sun 06 Dec 13:00 | La Liga | Osasuna v Elche | rejected | NO (Medium) | 0.546 | NO LEAN | 18 | - | ok |
| 1570474 | Sun 06 Dec 15:15 | La Liga | Athletic Club v Real Madrid | rejected | NO (Medium) | 0.563 | NO LEAN | 21 | - | ok |
| 1570477 | Sun 06 Dec 17:30 | La Liga | Getafe v Valencia | rejected | NO (Medium) | 0.544 | NO LEAN | 14 | - | ok |
| 1570475 | Sun 06 Dec 20:00 | La Liga | Atletico Madrid v Real Betis | rejected | NO (Medium) | 0.549 | NO LEAN | 16 | - | ok |
| 1570561 | Wed 02 Dec 18:00 | La Liga | Real Sociedad v Real Madrid | rejected | NO (Medium) | 0.563 | LEAN YES | 23 | mild | note |
| 1570555 | Wed 02 Dec 20:30 | La Liga | Barcelona v Atletico Madrid | rejected | NO (Medium) | 0.564 | LEAN YES | 24 | mild | note |
| 1564409 | Sat 05 Dec 15:00 | League One | Peterborough v Oxford United | rejected | NO (Medium) | 0.555 | LEAN YES | 25 | moderate | needs review |
| 1563897 | Sat 05 Dec 15:00 | League Two | Tranmere v Salford City | rejected | NO (Medium) | 0.532 | LEAN YES | 30 | moderate | needs review |
| 1552844 | Fri 04 Dec 19:45 | Ligue 1 | Toulouse v Paris Saint Germain | rejected | NO (Medium) | 0.567 | NO LEAN | 20 | - | ok |
| 1552838 | Sat 05 Dec 16:15 | Ligue 1 | Lille v Auxerre | rejected | NO (Medium) | 0.539 | LEAN YES | 23 | mild | note |
| 1552837 | Sat 05 Dec 19:45 | Ligue 1 | Lens v Le Havre | rejected | NO (Medium) | 0.569 | LEAN YES | 27 | moderate | needs review |
| 1552840 | Sat 05 Dec 19:45 | Ligue 1 | Monaco v Angers | rejected | NO (Medium) | 0.560 | NO LEAN | 21 | - | ok |
| 1552841 | Sat 05 Dec 19:45 | Ligue 1 | Paris FC v Le Mans | rejected | NO (Medium) | 0.548 | NO LEAN | 22 | - | ok |
| 1552843 | Sat 05 Dec 19:45 | Ligue 1 | Strasbourg v Lorient | rejected | NO (Medium) | 0.560 | NO LEAN | 16 | - | ok |
| 1552845 | Sun 06 Dec 14:00 | Ligue 1 | Estac Troyes v Lyon | rejected | NO (Medium) | 0.551 | NO LEAN | 14 | - | ok |
| 1552842 | Sun 06 Dec 16:15 | Ligue 1 | Rennes v Stade Brestois 29 | rejected | NO (Medium) | 0.560 | NO LEAN | 19 | - | ok |
| 1552839 | Sun 06 Dec 19:45 | Ligue 1 | Marseille v Nice | Medium | NO (Medium) | 0.572 | LEAN YES | 24 | mild | note |
| 1585377 | Fri 04 Dec 19:45 | National League | Wealdstone v Woking | Medium | NO (Medium) | 0.568 | NO LEAN | 22 | - | ok |
| 1585379 | Sat 05 Dec 12:30 | National League | Gateshead v AFC Hornchurch | rejected | NO (Medium) | 0.573 | NO LEAN | 19 | - | ok |
| 1585380 | Sat 05 Dec 15:00 | National League | Aldershot Town v Forest Green | rejected | NO (Medium) | 0.559 | NO LEAN | 20 | - | ok |
| 1585382 | Sat 05 Dec 15:00 | National League | Solihull Moors v Eastleigh | Medium | NO (Medium) | 0.556 | LEAN YES | 25 | moderate | needs review |
| 1585383 | Sat 05 Dec 15:00 | National League | Southend v Harrogate Town | Medium | NO (Medium) | 0.572 | LEAN YES | 25 | moderate | needs review |
| 1585385 | Sat 05 Dec 15:00 | National League | Tamworth v Altrincham | Medium | NO (Medium) | 0.553 | LEAN YES | 24 | mild | note |
| 1585386 | Sat 05 Dec 15:00 | National League | Worthing v Boston United | Medium | NO (Medium) | 0.534 | NO LEAN | 19 | - | ok |
| 1585387 | Sat 05 Dec 15:00 | National League | Yeovil Town v Hartlepool | Medium | NO (Medium) | 0.571 | LEAN YES | 28 | moderate | needs review |
| 1587933 | Sat 05 Dec 15:00 | National League North | Bedford Town v Morecambe | rejected | NO (Medium) | 0.570 | LEAN YES | 27 | moderate | needs review |
| 1587934 | Sat 05 Dec 15:00 | National League North | Brackley Town v Marine | rejected | NO (Medium) | 0.568 | NO LEAN | 21 | - | ok |
| 1587935 | Sat 05 Dec 15:00 | National League North | Chester v Oxford City | Medium | NO (Medium) | 0.549 | NO LEAN | 22 | - | ok |
| 1587936 | Sat 05 Dec 15:00 | National League North | Harborough Town v Scarborough Athletic | rejected | NO (Medium) | 0.566 | LEAN YES | 26 | moderate | needs review |
| 1587937 | Sat 05 Dec 15:00 | National League North | Hednesford Town v Darlington 1883 | rejected | NO (Medium) | 0.555 | NO LEAN | 19 | - | ok |
| 1587938 | Sat 05 Dec 15:00 | National League North | Hereford v Hebburn Town | rejected | NO (Medium) | 0.554 | LEAN YES | 24 | moderate | needs review |
| 1587939 | Sat 05 Dec 15:00 | National League North | Macclesfield v Chorley | Medium | NO (Medium) | 0.563 | LEAN YES | 26 | moderate | needs review |
| 1587941 | Sat 05 Dec 15:00 | National League North | South Shields v King's Lynn Town | rejected | NO (Medium) | 0.559 | NO LEAN | 19 | - | ok |
| 1587940 | Sat 05 Dec 15:00 | National League North | Southport v Merthyr Town | rejected | NO (Medium) | 0.570 | LEAN YES | 26 | moderate | needs review |
| 1587942 | Sat 05 Dec 15:00 | National League North | Spalding United v Buxton | rejected | NO (Medium) | 0.566 | LEAN YES | 23 | mild | note |
| 1587943 | Sat 05 Dec 15:00 | National League North | Spennymoor Town v AFC Telford United | rejected | NO (Medium) | 0.560 | NO LEAN | 22 | - | ok |
| 1587944 | Sat 05 Dec 15:00 | National League North | Worksop Town v Radcliffe | Medium | NO (Medium) | 0.564 | NO LEAN | 21 | - | ok |
| 1588485 | Sat 05 Dec 15:00 | National League South | AFC Totton v Maidstone Utd | rejected | NO (Medium) | 0.555 | LEAN YES | 24 | mild | note |
| 1588486 | Sat 05 Dec 15:00 | National League South | Chelmsford City v Slough Town | rejected | NO (Medium) | 0.560 | LEAN YES | 27 | moderate | needs review |
| 1588488 | Sat 05 Dec 15:00 | National League South | Dagenham & Redbridge v Folkestone Invicta | rejected | NO (Medium) | 0.560 | NO LEAN | 18 | - | ok |
| 1588490 | Sat 05 Dec 15:00 | National League South | Ebbsfleet United v Torquay | rejected | NO (Medium) | 0.539 | NO LEAN | 17 | - | ok |
| 1588491 | Sat 05 Dec 15:00 | National League South | Farnborough v Truro City | rejected | YES (High) | 0.597 | YES | 18 | note | note |
| 1588492 | Sat 05 Dec 15:00 | National League South | Hampton & Richmond v Farnham Town | rejected | NO (Medium) | 0.560 | NO LEAN | 19 | - | ok |
| 1588493 | Sat 05 Dec 15:00 | National League South | Horsham v Weston-super-Mare | rejected | NO (Medium) | 0.569 | NO LEAN | 19 | - | ok |
| 1588494 | Sat 05 Dec 15:00 | National League South | Maidenhead v Braintree | rejected | NO (Medium) | 0.560 | NO LEAN | 19 | - | ok |
| 1588495 | Sat 05 Dec 15:00 | National League South | Tonbridge Angels v Dorking Wanderers | rejected | NO (Medium) | 0.571 | LEAN YES | 25 | moderate | needs review |
| 1588496 | Sat 05 Dec 15:00 | National League South | Walton & Hersham v Billericay Town | rejected | NO (Medium) | 0.561 | NO LEAN | 20 | - | ok |
| 1557500 | Sat 05 Dec 12:30 | Premier League | Chelsea v Liverpool | rejected | NO (Medium) | 0.550 | NO LEAN | 19 | - | ok |
| 1557497 | Sat 05 Dec 15:00 | Premier League | Aston Villa v Crystal Palace | rejected | NO (Medium) | 0.547 | NO LEAN | 22 | - | ok |
| 1557498 | Sat 05 Dec 15:00 | Premier League | Bournemouth v Hull City | rejected | NO (Medium) | 0.540 | NO LEAN | 18 | - | ok |
| 1557502 | Sat 05 Dec 15:00 | Premier League | Leeds v Ipswich | rejected | NO (Medium) | 0.542 | NO LEAN | 15 | - | ok |
| 1557503 | Sat 05 Dec 15:00 | Premier League | Manchester United v Coventry | rejected | NO (Medium) | 0.552 | NO LEAN | 17 | - | ok |
| 1557505 | Sat 05 Dec 17:30 | Premier League | Nottingham Forest v Brighton | rejected | NO (Medium) | 0.542 | NO LEAN | 15 | - | ok |
| 1557499 | Sat 05 Dec 20:00 | Premier League | Brentford v Manchester City | rejected | NO (Medium) | 0.526 | NO LEAN | 20 | - | ok |
| 1557501 | Sun 06 Dec 14:00 | Premier League | Everton v Fulham | rejected | NO (Medium) | 0.527 | NO LEAN | 22 | - | ok |
| 1557504 | Sun 06 Dec 14:00 | Premier League | Newcastle v Sunderland | rejected | NO (Medium) | 0.537 | NO LEAN | 12 | - | ok |
| 1557506 | Sun 06 Dec 16:30 | Premier League | Tottenham v Arsenal | rejected | NO (Low) | 0.510 | NO LEAN | 12 | - | ok |
| 1557496 | Thu 03 Dec 20:00 | Premier League | Tottenham v Fulham | rejected | NO (Low) | 0.505 | NO LEAN | 17 | - | ok |
| 1557490 | Wed 02 Dec 19:30 | Premier League | Chelsea v Crystal Palace | rejected | NO (Medium) | 0.551 | NO LEAN | 19 | - | ok |
| 1557492 | Wed 02 Dec 19:30 | Premier League | Hull City v Nottingham Forest | rejected | NO (Medium) | 0.546 | NO LEAN | 21 | - | ok |
| 1557493 | Wed 02 Dec 19:30 | Premier League | Liverpool v Sunderland | rejected | NO (Medium) | 0.527 | NO LEAN | 12 | - | ok |
| 1557494 | Wed 02 Dec 19:30 | Premier League | Manchester City v Leeds | rejected | NO (Medium) | 0.536 | NO LEAN | 18 | - | ok |
| 1557487 | Wed 02 Dec 20:15 | Premier League | Aston Villa v Everton | rejected | NO (Medium) | 0.544 | NO LEAN | 20 | - | ok |
| 1557488 | Wed 02 Dec 20:15 | Premier League | Bournemouth v Brighton | rejected | NO (Medium) | 0.523 | NO LEAN | 12 | - | ok |
| 1557489 | Wed 02 Dec 20:15 | Premier League | Brentford v Arsenal | rejected | NO (Medium) | 0.521 | NO LEAN | 14 | - | ok |
| 1557495 | Wed 02 Dec 20:15 | Premier League | Newcastle v Manchester United | rejected | NO (Medium) | 0.524 | NO LEAN | 14 | - | ok |
| 1575562 | Fri 04 Dec 20:15 | Primeira Liga | Sporting CP v Maritimo | rejected | NO (Medium) | 0.525 | NO LEAN | 20 | - | ok |
| 1575559 | Sat 05 Dec 15:30 | Primeira Liga | Nacional v Benfica | rejected | NO (Medium) | 0.519 | NO LEAN | 18 | - | ok |
| 1575561 | Sat 05 Dec 18:00 | Primeira Liga | Santa Clara v FC Porto | rejected | NO (Low) | 0.510 | NO LEAN | 18 | - | ok |
| 1575555 | Sat 05 Dec 20:30 | Primeira Liga | SC Braga v Arouca | rejected | NO (Medium) | 0.519 | NO LEAN | 13 | - | ok |
| 1575557 | Sun 06 Dec 15:30 | Primeira Liga | Estrela v GIL Vicente | rejected | NO (Medium) | 0.523 | NO LEAN | 20 | - | ok |
| 1575560 | Sun 06 Dec 15:30 | Primeira Liga | Rio Ave v Casa Pia | rejected | NO (Medium) | 0.526 | NO LEAN | 16 | - | ok |
| 1575556 | Sun 06 Dec 18:00 | Primeira Liga | Estoril v Vitória SC | rejected | NO (Medium) | 0.517 | NO LEAN | 20 | - | ok |
| 1575558 | Sun 06 Dec 20:30 | Primeira Liga | Famalicao v Academico Viseu | rejected | NO (Medium) | 0.529 | NO LEAN | 20 | - | ok |
| 1556724 | Sat 05 Dec 15:00 | Scottish Premiership | Aberdeen v Dundee Utd | Medium | NO (Medium) | 0.571 | NO LEAN | 21 | - | ok |
| 1556725 | Sat 05 Dec 15:00 | Scottish Premiership | Celtic v ST Johnstone | High | NO (Medium) | 0.571 | LEAN YES | 27 | moderate | needs review |
| 1556726 | Sat 05 Dec 15:00 | Scottish Premiership | Dundee v Falkirk | High | YES (High) | 0.597 | YES | 22 | - | ok |
| 1556728 | Sat 05 Dec 15:00 | Scottish Premiership | Motherwell v Kilmarnock | Medium | NO (Medium) | 0.567 | LEAN YES | 23 | mild | note |
| 1556729 | Sat 05 Dec 17:30 | Scottish Premiership | ST Mirren v Heart Of Midlothian | High | NO (Medium) | 0.571 | NO LEAN | 21 | - | ok |
| 1556718 | Wed 02 Dec 19:45 | Scottish Premiership | Dundee v Celtic | Medium | YES (High) | 0.593 | YES | 22 | - | ok |
| 1556719 | Wed 02 Dec 19:45 | Scottish Premiership | Falkirk v Motherwell | Medium | NO (Medium) | 0.558 | NO LEAN | 22 | - | ok |
| 1556720 | Wed 02 Dec 19:45 | Scottish Premiership | Heart Of Midlothian v Aberdeen | High | NO (Medium) | 0.575 | YES | 22 | severe | needs review |
| 1556721 | Wed 02 Dec 19:45 | Scottish Premiership | Kilmarnock v Hibernian | Medium | NO (Medium) | 0.568 | LEAN YES | 23 | mild | note |
| 1556722 | Wed 02 Dec 19:45 | Scottish Premiership | Rangers v Dundee Utd | High | NO (Medium) | 0.571 | LEAN YES | 26 | moderate | needs review |
| 1556723 | Wed 02 Dec 19:45 | Scottish Premiership | ST Johnstone v ST Mirren | Medium | NO (Medium) | 0.567 | LEAN YES | 27 | moderate | needs review |
| 1550218 | Fri 04 Dec 19:45 | Serie A | Bologna v AS Roma | Medium | NO (Medium) | 0.572 | LEAN YES | 25 | moderate | needs review |
| 1550224 | Sat 05 Dec 14:00 | Serie A | Monza v Como | rejected | NO (Medium) | 0.560 | NO LEAN | 16 | - | ok |
| 1550220 | Sat 05 Dec 17:00 | Serie A | Frosinone v Inter | rejected | NO (Medium) | 0.572 | NO LEAN | 17 | - | ok |
| 1550225 | Sat 05 Dec 19:45 | Serie A | Napoli v Lecce | Medium | NO (Medium) | 0.563 | NO LEAN | 21 | - | ok |
| 1550221 | Sun 06 Dec 11:30 | Serie A | Genoa v Torino | rejected | NO (Medium) | 0.538 | NO LEAN | 18 | - | ok |
| 1550223 | Sun 06 Dec 14:00 | Serie A | Lazio v Atalanta | Medium | NO (Medium) | 0.570 | LEAN YES | 24 | mild | note |
| 1550222 | Sun 06 Dec 17:00 | Serie A | Juventus v Udinese | rejected | NO (Medium) | 0.546 | NO LEAN | 16 | - | ok |
| 1550217 | Sun 06 Dec 19:45 | Serie A | AC Milan v Parma | Medium | YES (High) | 0.591 | YES | 22 | note | note |
| 1584488 | Fri 04 Dec 17:00 | Super Lig | Galatasaray v Rizespor | Medium | NO (Medium) | 0.572 | LEAN YES | 23 | mild | note |
| 1584491 | Sat 05 Dec 10:30 | Super Lig | Konyaspor v Gaziantep FK | rejected | NO (Medium) | 0.560 | NO LEAN | 17 | - | ok |
| 1584484 | Sat 05 Dec 13:00 | Super Lig | Amed v Alanyaspor | Medium | NO (Medium) | 0.566 | LEAN YES | 23 | mild | note |
| 1584485 | Sat 05 Dec 16:00 | Super Lig | Başakşehir v Fenerbahçe | High | YES (High) | 0.597 | YES | 25 | - | ok |
| 1584487 | Sun 06 Dec 10:30 | Super Lig | Erzurumspor FK v Kocaelispor | rejected | NO (Medium) | 0.547 | NO LEAN | 18 | - | ok |
| 1584486 | Sun 06 Dec 13:00 | Super Lig | Beşiktaş v Samsunspor | Medium | NO (Medium) | 0.571 | LEAN YES | 24 | mild | note |
| 1584489 | Sun 06 Dec 13:00 | Super Lig | Gençlerbirliği S.K. v Eyüpspor | rejected | NO (Medium) | 0.566 | NO LEAN | 14 | - | ok |
| 1584492 | Sun 06 Dec 16:00 | Super Lig | Trabzonspor v Çorum FK | rejected | NO (Medium) | 0.558 | NO LEAN | 15 | - | ok |
| 1649091 | Thu 03 Dec 10:00 | Turkish Cup | Bitlis Özgüzelderespor v Kasımpaşa | rejected | NO (Medium) | 0.571 | NO LEAN | 10 | - | ok |
| 1649094 | Thu 03 Dec 12:30 | Turkish Cup | Eyüpspor v Muş Sport Klübü | rejected | NO (Medium) | 0.534 | NO LEAN | 8 | - | ok |
| 1649086 | Thu 03 Dec 15:00 | Turkish Cup | Ankaragücü v Gençlerbirliği S.K. | rejected | NO (Medium) | 0.568 | NO LEAN | 6 | - | ok |
| 1649097 | Thu 03 Dec 17:30 | Turkish Cup | Göztepe v Talasgücü Belediyespor | rejected | NO (Medium) | 0.535 | NO LEAN | 9 | - | ok |
| 1649102 | Wed 02 Dec 10:00 | Turkish Cup |  Kahramanmaraş İstiklal Spor v Erzurumspor FK | rejected | NO (Medium) | 0.574 | NO LEAN | 11 | - | ok |
| 1649109 | Wed 02 Dec 10:30 | Turkish Cup | 1461 Trabzon FK v Sarıyer | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1649083 | Wed 02 Dec 10:30 | Turkish Cup | 24 Erzincanspor v Pendikspor | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1649084 | Wed 02 Dec 10:30 | Turkish Cup | Adana 01 FK v Esenler Erokspor | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1649090 | Wed 02 Dec 10:30 | Turkish Cup | Batman Petrolspor v Yeşilyurt Belediyespor | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1649101 | Wed 02 Dec 10:30 | Turkish Cup | Keçiörengücü v Mardin 1969 | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1649107 | Wed 02 Dec 10:30 | Turkish Cup | Silivrispor v Bursaspor | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1649108 | Wed 02 Dec 10:30 | Turkish Cup | Sivasspor v Muğlaspor | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1649093 | Wed 02 Dec 11:00 | Turkish Cup | Anadolu Üniversitesi v Samsunspor | rejected | NO (Medium) | 0.560 | NO LEAN | 14 | - | ok |
| 1649087 | Wed 02 Dec 12:00 | Turkish Cup | Antalyaspor v Bursa Yıldırımspor | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1649092 | Wed 02 Dec 12:00 | Turkish Cup | Bodrum FK v Eskişehirspor | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1649105 | Wed 02 Dec 12:00 | Turkish Cup | Orduspor 1967 v Fatih Karagümrük | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1649100 | Wed 02 Dec 12:30 | Turkish Cup | Karacabey Belediyespor v Çorum FK | rejected | NO (Medium) | 0.571 | NO LEAN | 9 | - | ok |
| 1649103 | Wed 02 Dec 15:00 | Turkish Cup | Kocaelispor v Serik Spor | rejected | NO (Medium) | 0.537 | NO LEAN | 8 | - | ok |
| 1649085 | Wed 02 Dec 17:30 | Turkish Cup | Amed v Karsiyaka | rejected | NO (Medium) | 0.540 | NO LEAN | 13 | - | ok |