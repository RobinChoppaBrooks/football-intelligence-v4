# BTTS audit review: midweek_20261201_0250

Audit version btts_audit_v1, created 2026-12-01 02:54 UTC. Production outputs for this run are unchanged; this file is a second, independent reading of the same evidence.
Fixtures: 130. Flags: none 106, mild 10, moderate 8, note 5, severe 1.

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

## Moderate (8)

### Wycombe v Milton Keynes Dons  (FA Cup, Fri 04 Dec 19:45 UK)  fixture_id 1649690
- Over 2.5: Medium (model score 0.606). Production BTTS: NO (Medium, p 0.567). Pattern: Both teams contribute.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.567) with supporting evidence (score 24, both sides BTTS at least 4 of 5); 55% to 59% historically.
- Wycombe: scored in 5/5, 2+ in 3/5, conceded in 4/5, 2+ against in 2/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 1-1; 2-0; 3-4; 1-1; 2-2. Home last 3: 2-0; 2-0; 2-2 (BTTS 1/3).
- Milton Keynes Dons: scored in 4/5, 2+ in 3/5, conceded in 4/5, 2+ against in 1/5, BTTS 4/5, clean sheets 1/5, failed to score 1/5. Last five: 4-1; 6-1; 6-2; 1-1; 0-0. Away last 3: 0-2; 1-0; 1-1 (BTTS 1/3).
- Evidence score: 24. Flag: moderate. Review status: needs review.
- Why flagged: Verdict NO from pattern 'Both teams contribute' while the card shows both sides scoring and conceding regularly (evidence score 24). Model Medium (p 0.567). Wycombe scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5; Milton Keynes Dons scored in 4 of 5, conceded in 4 of 5, BTTS 4 of 5.

### Barnsley v Wycombe  (League One, Tue 01 Dec 19:45 UK)  fixture_id 1564439
- Over 2.5: rejected (model score 0.528). Production BTTS: NO (Medium, p 0.553). Pattern: One side dominates.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.553) with supporting evidence (score 26, both sides BTTS at least 3 of 5); 55% to 59% historically.
- Barnsley: scored in 3/5, 2+ in 0/5, conceded in 5/5, 2+ against in 4/5, BTTS 3/5, clean sheets 0/5, failed to score 2/5. Last five: 1-1; 1-2; 1-2; 0-3; 0-2. Home last 3: 1-2; 1-1; 1-2 (BTTS 3/3).
- Wycombe: scored in 5/5, 2+ in 3/5, conceded in 4/5, 2+ against in 2/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 1-1; 2-0; 3-4; 1-1; 2-2. Away last 3: 1-1; 3-4; 1-1 (BTTS 3/3).
- Evidence score: 26. Flag: moderate. Review status: needs review.
- Why flagged: Verdict NO from pattern 'One side dominates' while the card shows both sides scoring and conceding regularly (evidence score 26). Model Medium (p 0.553). Barnsley scored in 3 of 5, conceded in 5 of 5, BTTS 3 of 5; Wycombe scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5.

### Accrington ST v Crewe  (League Two, Tue 01 Dec 19:45 UK)  fixture_id 1563887
- Over 2.5: rejected (model score 0.556). Production BTTS: NO (Medium, p 0.519). Pattern: Both teams contribute.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.519) with supporting evidence (score 29, both sides BTTS at least 4 of 5); 55% to 59% historically.
- Accrington ST: scored in 5/5, 2+ in 2/5, conceded in 4/5, 2+ against in 1/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 5-0; 1-1; 2-4; 1-1; 1-1. Home last 3: 3-1; 1-1; 1-1 (BTTS 3/3).
- Crewe: scored in 5/5, 2+ in 3/5, conceded in 5/5, 2+ against in 4/5, BTTS 5/5, clean sheets 0/5, failed to score 0/5. Last five: 1-5; 1-1; 2-2; 3-3; 2-3. Away last 3: 0-2; 1-5; 3-3 (BTTS 2/3).
- Evidence score: 29. Flag: moderate. Review status: needs review.
- Why flagged: Verdict NO from pattern 'Both teams contribute' while the card shows both sides scoring and conceding regularly (evidence score 29). Model Medium (p 0.519). Accrington ST scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5; Crewe scored in 5 of 5, conceded in 5 of 5, BTTS 5 of 5.

### Northampton v Fleetwood Town  (League Two, Tue 01 Dec 19:45 UK)  fixture_id 1563895
- Over 2.5: rejected (model score 0.534). Production BTTS: NO (Medium, p 0.521). Pattern: Low scoring.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.521) with supporting evidence (score 25, both sides BTTS at least 3 of 5); 55% to 59% historically.
- Northampton: scored in 3/5, 2+ in 1/5, conceded in 5/5, 2+ against in 2/5, BTTS 3/5, clean sheets 0/5, failed to score 2/5. Last five: 0-1; 1-1; 3-2; 1-1; 0-3. Home last 3: 2-0; 0-1; 3-2 (BTTS 1/3).
- Fleetwood Town: scored in 5/5, 2+ in 1/5, conceded in 4/5, 2+ against in 2/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 1-2; 3-1; 1-0; 1-2; 1-1. Away last 3: 2-4; 1-2; 1-2 (BTTS 3/3).
- Evidence score: 25. Flag: moderate. Review status: needs review.
- Why flagged: Verdict NO from pattern 'Low scoring' while the card shows both sides scoring and conceding regularly (evidence score 25). Model Medium (p 0.521). Northampton scored in 3 of 5, conceded in 5 of 5, BTTS 3 of 5; Fleetwood Town scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5.

### Tranmere v Salford City  (League Two, Tue 01 Dec 19:45 UK)  fixture_id 1563897
- Over 2.5: rejected (model score 0.564). Production BTTS: NO (Medium, p 0.532). Pattern: One side dominates.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.532) with supporting evidence (score 30, both sides BTTS at least 4 of 5); 55% to 59% historically.
- Tranmere: scored in 4/5, 2+ in 3/5, conceded in 5/5, 2+ against in 0/5, BTTS 4/5, clean sheets 0/5, failed to score 1/5. Last five: 1-1; 3-1; 0-1; 2-1; 3-1. Home last 3: 1-2; 3-1; 2-1 (BTTS 3/3).
- Salford City: scored in 5/5, 2+ in 2/5, conceded in 5/5, 2+ against in 2/5, BTTS 5/5, clean sheets 0/5, failed to score 0/5. Last five: 4-2; 2-1; 1-1; 1-1; 1-2. Away last 3: 2-1; 4-2; 1-1 (BTTS 3/3).
- Evidence score: 30. Flag: moderate. Review status: needs review.
- Why flagged: Verdict NO from pattern 'One side dominates' while the card shows both sides scoring and conceding regularly (evidence score 30). Model Medium (p 0.532). Tranmere scored in 4 of 5, conceded in 5 of 5, BTTS 4 of 5; Salford City scored in 5 of 5, conceded in 5 of 5, BTTS 5 of 5.

### York v Shrewsbury  (League Two, Tue 01 Dec 19:45 UK)  fixture_id 1563898
- Over 2.5: rejected (model score 0.526). Production BTTS: NO (Medium, p 0.525). Pattern: Both teams contribute.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.525) with supporting evidence (score 25, both sides BTTS at least 3 of 5); 55% to 59% historically.
- York: scored in 4/5, 2+ in 1/5, conceded in 3/5, 2+ against in 3/5, BTTS 3/5, clean sheets 2/5, failed to score 1/5. Last five: 1-3; 2-5; 1-0; 0-0; 1-2. Home last 3: 1-1; 2-0; 0-0 (BTTS 1/3).
- Shrewsbury: scored in 5/5, 2+ in 2/5, conceded in 5/5, 2+ against in 4/5, BTTS 5/5, clean sheets 0/5, failed to score 0/5. Last five: 3-3; 1-2; 2-1; 1-4; 1-3. Away last 3: 3-2; 3-3; 1-4 (BTTS 3/3).
- Evidence score: 25. Flag: moderate. Review status: needs review.
- Why flagged: Verdict NO from pattern 'Both teams contribute' while the card shows both sides scoring and conceding regularly (evidence score 25). Model Medium (p 0.525). York scored in 4 of 5, conceded in 3 of 5, BTTS 3 of 5; Shrewsbury scored in 5 of 5, conceded in 5 of 5, BTTS 5 of 5.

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

## Mild (10)

### Sheffield Utd v West Ham  (Championship, Fri 04 Dec 20:00 UK)  fixture_id 1563307
- Over 2.5: rejected (model score 0.567). Production BTTS: NO (Medium, p 0.558). Pattern: Low scoring.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.558) with supporting evidence (score 23, both sides BTTS at least 3 of 5); 55% to 59% historically.
- Sheffield Utd: scored in 5/5, 2+ in 2/5, conceded in 4/5, 2+ against in 2/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 3-2; 1-2; 4-0; 1-1; 1-1. Home last 3: 1-0; 4-0; 1-1 (BTTS 1/3).
- West Ham: scored in 4/5, 2+ in 1/5, conceded in 4/5, 2+ against in 2/5, BTTS 3/5, clean sheets 1/5, failed to score 1/5. Last five: 3-3; 1-2; 1-1; 0-1; 1-0. Away last 3: 3-3; 1-2; 0-1 (BTTS 2/3).
- Evidence score: 23. Flag: mild. Review status: note.
- Why flagged: Verdict NO from pattern 'Low scoring' with evidence score 23 and model Medium (p 0.558); the NO is unsupported rather than contradicted. Sheffield Utd scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5; West Ham scored in 4 of 5, conceded in 4 of 5, BTTS 3 of 5.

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

### Blackpool v Luton  (League One, Tue 01 Dec 19:45 UK)  fixture_id 1564440
- Over 2.5: rejected (model score 0.543). Production BTTS: NO (Medium, p 0.550). Pattern: One side dominates.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.550) with supporting evidence (score 24, both sides BTTS at least 3 of 5); 55% to 59% historically.
- Blackpool: scored in 3/5, 2+ in 0/5, conceded in 4/5, 2+ against in 1/5, BTTS 3/5, clean sheets 1/5, failed to score 2/5. Last five: 1-1; 0-1; 1-2; 1-1; 0-0. Home last 3: 1-4; 1-2; 1-1 (BTTS 3/3).
- Luton: scored in 5/5, 2+ in 4/5, conceded in 4/5, 2+ against in 1/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 3-1; 2-0; 1-1; 2-1; 2-2. Away last 3: 2-0; 1-1; 2-1 (BTTS 2/3).
- Evidence score: 24. Flag: mild. Review status: note.
- Why flagged: Verdict NO from pattern 'One side dominates' with evidence score 24 and model Medium (p 0.550); the NO is unsupported rather than contradicted. Blackpool scored in 3 of 5, conceded in 4 of 5, BTTS 3 of 5; Luton scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5.

### Burton Albion v Wigan  (League One, Tue 01 Dec 19:45 UK)  fixture_id 1564442
- Over 2.5: rejected (model score 0.535). Production BTTS: NO (Medium, p 0.552). Pattern: Both teams contribute.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.552) with supporting evidence (score 23, both sides BTTS at least 3 of 5); 55% to 59% historically.
- Burton Albion: scored in 4/5, 2+ in 3/5, conceded in 4/5, 2+ against in 3/5, BTTS 3/5, clean sheets 1/5, failed to score 1/5. Last five: 2-1; 0-2; 2-6; 1-2; 3-0. Home last 3: 0-0; 2-1; 1-2 (BTTS 2/3).
- Wigan: scored in 4/5, 2+ in 3/5, conceded in 4/5, 2+ against in 1/5, BTTS 4/5, clean sheets 1/5, failed to score 1/5. Last five: 3-2; 0-0; 2-1; 2-1; 1-1. Away last 3: 1-2; 0-3; 2-1 (BTTS 2/3).
- Evidence score: 23. Flag: mild. Review status: note.
- Why flagged: Verdict NO from pattern 'Both teams contribute' with evidence score 23 and model Medium (p 0.552); the NO is unsupported rather than contradicted. Burton Albion scored in 4 of 5, conceded in 4 of 5, BTTS 3 of 5; Wigan scored in 4 of 5, conceded in 4 of 5, BTTS 4 of 5.

### Harborough Town v Radcliffe  (National League North, Tue 01 Dec 19:45 UK)  fixture_id 1587889
- Over 2.5: rejected (model score 0.527). Production BTTS: NO (Medium, p 0.556). Pattern: One side dominates.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.556) with supporting evidence (score 23, both sides BTTS at least 3 of 5); 55% to 59% historically.
- Harborough Town: scored in 4/5, 2+ in 0/5, conceded in 5/5, 2+ against in 3/5, BTTS 4/5, clean sheets 0/5, failed to score 1/5. Last five: 0-3; 1-1; 1-1; 1-2; 1-4. Home last 3: 1-0; 1-1; 1-2 (BTTS 2/3).
- Radcliffe: scored in 3/5, 2+ in 2/5, conceded in 5/5, 2+ against in 4/5, BTTS 3/5, clean sheets 0/5, failed to score 2/5. Last five: 0-3; 3-3; 2-4; 0-1; 1-3. Away last 3: 2-0; 1-0; 0-1 (BTTS 0/3).
- Evidence score: 23. Flag: mild. Review status: note.
- Why flagged: Verdict NO from pattern 'One side dominates' with evidence score 23 and model Medium (p 0.556); the NO is unsupported rather than contradicted. Harborough Town scored in 4 of 5, conceded in 5 of 5, BTTS 4 of 5; Radcliffe scored in 3 of 5, conceded in 5 of 5, BTTS 3 of 5.

### Southport v Macclesfield  (National League North, Tue 01 Dec 19:45 UK)  fixture_id 1587869
- Over 2.5: rejected (model score 0.543). Production BTTS: NO (Medium, p 0.568). Pattern: One side dominates.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.568) with supporting evidence (score 23, both sides BTTS at least 3 of 5); 55% to 59% historically.
- Southport: scored in 5/5, 2+ in 0/5, conceded in 4/5, 2+ against in 3/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 1-2; 1-5; 1-1; 1-2; 1-0. Home last 3: 0-2; 1-2; 1-1 (BTTS 2/3).
- Macclesfield: scored in 4/5, 2+ in 3/5, conceded in 3/5, 2+ against in 2/5, BTTS 3/5, clean sheets 2/5, failed to score 1/5. Last five: 3-0; 3-1; 1-6; 3-2; 0-0. Away last 3: 3-1; 1-6; 0-0 (BTTS 2/3).
- Evidence score: 23. Flag: mild. Review status: note.
- Why flagged: Verdict NO from pattern 'One side dominates' with evidence score 23 and model Medium (p 0.568); the NO is unsupported rather than contradicted. Southport scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5; Macclesfield scored in 4 of 5, conceded in 3 of 5, BTTS 3 of 5.

### Coventry v Ipswich  (Premier League, Tue 01 Dec 20:00 UK)  fixture_id 1557491
- Over 2.5: rejected (model score 0.552). Production BTTS: NO (Medium, p 0.564). Pattern: One side dominates.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.564) with supporting evidence (score 24, both sides BTTS at least 3 of 5); 55% to 59% historically.
- Coventry: scored in 3/5, 2+ in 2/5, conceded in 5/5, 2+ against in 3/5, BTTS 3/5, clean sheets 0/5, failed to score 2/5. Last five: 0-1; 3-1; 1-3; 3-2; 0-3. Home last 3: 0-1; 3-1; 3-2 (BTTS 2/3).
- Ipswich: scored in 4/5, 2+ in 2/5, conceded in 5/5, 2+ against in 4/5, BTTS 4/5, clean sheets 0/5, failed to score 1/5. Last five: 1-1; 2-2; 1-2; 0-2; 2-2. Away last 3: 2-3; 2-2; 0-2 (BTTS 2/3).
- Evidence score: 24. Flag: mild. Review status: note.
- Why flagged: Verdict NO from pattern 'One side dominates' with evidence score 24 and model Medium (p 0.564); the NO is unsupported rather than contradicted. Coventry scored in 3 of 5, conceded in 5 of 5, BTTS 3 of 5; Ipswich scored in 4 of 5, conceded in 5 of 5, BTTS 4 of 5.

### Kilmarnock v Hibernian  (Scottish Premiership, Wed 02 Dec 19:45 UK)  fixture_id 1556721
- Over 2.5: Medium (model score 0.602). Production BTTS: NO (Medium, p 0.568). Pattern: One side dominates.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.568) with supporting evidence (score 23, both sides BTTS at least 2 of 5); 55% to 59% historically.
- Kilmarnock: scored in 4/5, 2+ in 3/5, conceded in 5/5, 2+ against in 3/5, BTTS 4/5, clean sheets 0/5, failed to score 1/5. Last five: 1-3; 2-2; 0-1; 2-4; 4-1. Home last 3: 3-2; 2-2; 2-4 (BTTS 3/3).
- Hibernian: scored in 3/5, 2+ in 2/5, conceded in 4/5, 2+ against in 2/5, BTTS 2/5, clean sheets 1/5, failed to score 2/5. Last five: 1-1; 4-0; 0-4; 2-1; 0-3. Away last 3: 1-1; 4-0; 0-3 (BTTS 1/3).
- Evidence score: 23. Flag: mild. Review status: note.
- Why flagged: Verdict NO from pattern 'One side dominates' with evidence score 23 and model Medium (p 0.568); the NO is unsupported rather than contradicted. Kilmarnock scored in 4 of 5, conceded in 5 of 5, BTTS 4 of 5; Hibernian scored in 3 of 5, conceded in 4 of 5, BTTS 2 of 5.

### Galatasaray v Rizespor  (Super Lig, Fri 04 Dec 17:00 UK)  fixture_id 1584488
- Over 2.5: Medium (model score 0.594). Production BTTS: NO (Medium, p 0.572). Pattern: Both teams contribute.
- Audit assessment: LEAN YES. BTTS model Medium band (p 0.572) with supporting evidence (score 23, both sides BTTS at least 3 of 5); 55% to 59% historically.
- Galatasaray: scored in 5/5, 2+ in 4/5, conceded in 4/5, 2+ against in 1/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 2-1; 4-0; 4-3; 2-1; 1-1. Home last 3: 2-1; 4-3; 2-1 (BTTS 3/3).
- Rizespor: scored in 4/5, 2+ in 4/5, conceded in 3/5, 2+ against in 2/5, BTTS 3/5, clean sheets 2/5, failed to score 1/5. Last five: 3-4; 0-0; 2-1; 2-0; 3-2. Away last 3: 1-2; 0-0; 2-0 (BTTS 1/3).
- Evidence score: 23. Flag: mild. Review status: note.
- Why flagged: Verdict NO from pattern 'Both teams contribute' with evidence score 23 and model Medium (p 0.572); the NO is unsupported rather than contradicted. Galatasaray scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5; Rizespor scored in 4 of 5, conceded in 3 of 5, BTTS 3 of 5.

## Note (5)

### Bayern Munich v SC Paderborn 07  (Bundesliga, Fri 04 Dec 19:30 UK)  fixture_id 1575239
- Over 2.5: Medium (model score 0.599). Production BTTS: YES (High, p 0.580). Pattern: One side dominates.
- Audit assessment: YES. BTTS model High band (p 0.580 at or above 0.575); validated 61% on 2025-26, 67% out of sample 2026-27.
- Bayern Munich: scored in 4/5, 2+ in 3/5, conceded in 4/5, 2+ against in 1/5, BTTS 4/5, clean sheets 1/5, failed to score 1/5. Last five: 3-1; 2-2; 2-1; 1-1; 0-0. Home last 3: 6-1; 2-2; 1-1 (BTTS 3/3).
- SC Paderborn 07: scored in 3/5, 2+ in 2/5, conceded in 3/5, 2+ against in 2/5, BTTS 2/5, clean sheets 2/5, failed to score 2/5. Last five: 1-0; 0-0; 2-2; 0-4; 8-1. Away last 3: 2-2; 0-0; 0-4 (BTTS 1/3).
- Evidence score: 20. Flag: note. Review status: note.
- Why flagged: Verdict YES with one side having BTTS in only 2 of 5; historically this group still went BTTS 64% of the time, so informational only. Bayern Munich scored in 4 of 5, conceded in 4 of 5, BTTS 4 of 5; SC Paderborn 07 scored in 3 of 5, conceded in 3 of 5, BTTS 2 of 5.

### FC Kaiserslautern v SC Freiburg  (DFB Pokal, Wed 02 Dec 17:00 UK)  fixture_id 1648357
- Over 2.5: rejected (model score 0.634). Production BTTS: YES (High, p 0.595). Pattern: One side dominates.
- Audit assessment: YES. BTTS model High band (p 0.595 at or above 0.575); validated 61% on 2025-26, 67% out of sample 2026-27.
- FC Kaiserslautern: scored in 0/0, 2+ in 0/0, conceded in 0/0, 2+ against in 0/0, BTTS 0/0, clean sheets 0/0, failed to score 0/0. Last five: . Home last 0:  (BTTS 0/0).
- SC Freiburg: scored in 5/5, 2+ in 3/5, conceded in 3/5, 2+ against in 2/5, BTTS 3/5, clean sheets 2/5, failed to score 0/5. Last five: 1-3; 2-1; 2-0; 1-0; 2-2. Away last 3: 1-2; 2-1; 1-0 (BTTS 2/3).
- Evidence score: 11. Flag: note. Review status: note.
- Why flagged: Verdict YES with one side having BTTS in only 0 of 5; historically this group still went BTTS 64% of the time, so informational only. FC Kaiserslautern scored in 0 of 0, conceded in 0 of 0, BTTS 0 of 0; SC Freiburg scored in 5 of 5, conceded in 3 of 5, BTTS 3 of 5.

### Vfl Bochum v FC Augsburg  (DFB Pokal, Wed 02 Dec 19:45 UK)  fixture_id 1648354
- Over 2.5: rejected (model score 0.633). Production BTTS: YES (High, p 0.586). Pattern: One side dominates.
- Audit assessment: YES. BTTS model High band (p 0.586 at or above 0.575); validated 61% on 2025-26, 67% out of sample 2026-27.
- Vfl Bochum: scored in 0/0, 2+ in 0/0, conceded in 0/0, 2+ against in 0/0, BTTS 0/0, clean sheets 0/0, failed to score 0/0. Last five: . Home last 0:  (BTTS 0/0).
- FC Augsburg: scored in 5/5, 2+ in 3/5, conceded in 4/5, 2+ against in 2/5, BTTS 4/5, clean sheets 1/5, failed to score 0/5. Last five: 1-1; 1-2; 2-5; 3-1; 4-0. Away last 3: 3-4; 2-5; 4-0 (BTTS 2/3).
- Evidence score: 13. Flag: note. Review status: note.
- Why flagged: Verdict YES with one side having BTTS in only 0 of 5; historically this group still went BTTS 64% of the time, so informational only. Vfl Bochum scored in 0 of 0, conceded in 0 of 0, BTTS 0 of 0; FC Augsburg scored in 5 of 5, conceded in 4 of 5, BTTS 4 of 5.

### Wimborne Town v Bradford  (FA Cup, Fri 04 Dec 19:30 UK)  fixture_id 1649689
- Over 2.5: rejected (model score 0.595). Production BTTS: YES (High, p 0.579). Pattern: One side dominates.
- Audit assessment: YES. BTTS model High band (p 0.579 at or above 0.575); validated 61% on 2025-26, 67% out of sample 2026-27.
- Wimborne Town: scored in 2/5, 2+ in 2/5, conceded in 2/5, 2+ against in 1/5, BTTS 0/5, clean sheets 3/5, failed to score 3/5. Last five: 0-0; 2-0; 3-0; 0-2; 0-1. Home last 3: 3-0; 2-0; 0-2 (BTTS 0/3).
- Bradford: scored in 3/5, 2+ in 3/5, conceded in 3/5, 2+ against in 3/5, BTTS 2/5, clean sheets 2/5, failed to score 2/5. Last five: 0-0; 0-3; 2-2; 3-0; 2-2. Away last 3: 0-0; 0-0; 2-2 (BTTS 1/3).
- Evidence score: 10. Flag: note. Review status: note.
- Why flagged: Verdict YES with one side having BTTS in only 0 of 5; historically this group still went BTTS 64% of the time, so informational only. Wimborne Town scored in 2 of 5, conceded in 2 of 5, BTTS 0 of 5; Bradford scored in 3 of 5, conceded in 3 of 5, BTTS 2 of 5.

### Willem II v Excelsior  (KNVB Beker, Tue 01 Dec 19:00 UK)  fixture_id 1648187
- Over 2.5: High (model score 0.647). Production BTTS: YES (High, p 0.591). Pattern: One side dominates.
- Audit assessment: YES. BTTS model High band (p 0.591 at or above 0.575); validated 61% on 2025-26, 67% out of sample 2026-27.
- Willem II: scored in 4/5, 2+ in 0/5, conceded in 5/5, 2+ against in 3/5, BTTS 4/5, clean sheets 0/5, failed to score 1/5. Last five: 1-6; 0-7; 1-1; 1-2; 1-1. Home last 3: 0-1; 1-6; 1-1 (BTTS 2/3).
- Excelsior: scored in 2/5, 2+ in 1/5, conceded in 4/5, 2+ against in 2/5, BTTS 1/5, clean sheets 1/5, failed to score 3/5. Last five: 0-1; 0-9; 0-1; 3-2; 1-0. Away last 3: 0-4; 0-1; 3-2 (BTTS 1/3).
- Evidence score: 19. Flag: note. Review status: note.
- Why flagged: Verdict YES with one side having BTTS in only 1 of 5; historically this group still went BTTS 64% of the time, so informational only. Willem II scored in 4 of 5, conceded in 5 of 5, BTTS 4 of 5; Excelsior scored in 2 of 5, conceded in 4 of 5, BTTS 1 of 5.

## All fixtures

| fixture_id | kickoff UK | competition | fixture | Over 2.5 | BTTS (prod) | p | audit | evidence | flag | status |
|---|---|---|---|---|---|---|---|---|---|---|
| 1575239 | Fri 04 Dec 19:30 | Bundesliga | Bayern Munich v SC Paderborn 07 | Medium | YES (High) | 0.580 | YES | 20 | note | note |
| 1563307 | Fri 04 Dec 20:00 | Championship | Sheffield Utd v West Ham | rejected | NO (Medium) | 0.558 | LEAN YES | 23 | mild | note |
| 1651661 | Thu 03 Dec 18:00 | Copa del Rey | Atlético Paso v Sevilla | rejected | NO (Medium) | 0.546 | NO LEAN | 11 | - | ok |
| 1651676 | Thu 03 Dec 18:00 | Copa del Rey | Real Ávila v Getafe | rejected | NO (Medium) | 0.553 | NO LEAN | 5 | - | ok |
| 1651658 | Thu 03 Dec 20:00 | Copa del Rey | Amorebieta v Osasuna | rejected | NO (Medium) | 0.544 | NO LEAN | 11 | - | ok |
| 1651662 | Thu 03 Dec 20:00 | Copa del Rey | CD Coria v Malaga | rejected | NO (Medium) | 0.546 | NO LEAN | 13 | - | ok |
| 1651670 | Thu 03 Dec 20:00 | Copa del Rey | Real Jaén v Valencia | rejected | NO (Medium) | 0.545 | NO LEAN | 8 | - | ok |
| 1651683 | Thu 03 Dec 20:00 | Copa del Rey | Zaragoza v Burgos | rejected | NO (Medium) | 0.544 | NO LEAN | 0 | - | ok |
| 1651659 | Tue 01 Dec 18:00 | Copa del Rey | Antequera v Levante | rejected | NO (Medium) | 0.555 | NO LEAN | 10 | - | ok |
| 1651677 | Tue 01 Dec 18:00 | Copa del Rey | Reddis v Racing Santander | rejected | NO (Medium) | 0.549 | NO LEAN | 13 | - | ok |
| 1651669 | Tue 01 Dec 18:30 | Copa del Rey | Huesca v Girona | rejected | NO (Medium) | 0.544 | NO LEAN | 0 | - | ok |
| 1651656 | Tue 01 Dec 19:00 | Copa del Rey | Albacete v Las Palmas | rejected | NO (Medium) | 0.544 | NO LEAN | 0 | - | ok |
| 1651673 | Tue 01 Dec 19:00 | Copa del Rey | Ponferradina v FC Andorra | rejected | NO (Medium) | 0.544 | NO LEAN | 0 | - | ok |
| 1651664 | Tue 01 Dec 20:00 | Copa del Rey | Europa Fc v Rayo Vallecano | rejected | NO (Medium) | 0.557 | NO LEAN | 5 | - | ok |
| 1651663 | Tue 01 Dec 20:00 | Copa del Rey | Extremadura 1924 v Real Betis | rejected | NO (Medium) | 0.557 | NO LEAN | 7 | - | ok |
| 1651668 | Tue 01 Dec 20:00 | Copa del Rey | FC Cartagena v Elche | rejected | NO (Medium) | 0.556 | NO LEAN | 8 | - | ok |
| 1651681 | Tue 01 Dec 20:00 | Copa del Rey | Gimnástica Torrelavega v Alaves | rejected | NO (Medium) | 0.546 | NO LEAN | 12 | - | ok |
| 1651672 | Tue 01 Dec 20:00 | Copa del Rey | Numancia v Athletic Club | rejected | NO (Medium) | 0.552 | NO LEAN | 12 | - | ok |
| 1651665 | Wed 02 Dec 17:30 | Copa del Rey | AD Ceuta FC v Cadiz | rejected | NO (Medium) | 0.544 | NO LEAN | 0 | - | ok |
| 1651674 | Wed 02 Dec 18:00 | Copa del Rey | Portugalete v Deportivo La Coruna | rejected | NO (Medium) | 0.559 | NO LEAN | 9 | - | ok |
| 1651679 | Wed 02 Dec 18:00 | Copa del Rey | Sant Andreu v Eibar | rejected | NO (Medium) | 0.544 | NO LEAN | 0 | - | ok |
| 1651657 | Wed 02 Dec 19:00 | Copa del Rey | Almeria v Granada CF | rejected | NO (Medium) | 0.544 | NO LEAN | 0 | - | ok |
| 1651666 | Wed 02 Dec 19:00 | Copa del Rey | Cultural Leonesa v Castellón | rejected | NO (Medium) | 0.544 | NO LEAN | 0 | - | ok |
| 1651667 | Wed 02 Dec 19:00 | Copa del Rey | Eldense v Tenerife | rejected | NO (Medium) | 0.544 | NO LEAN | 0 | - | ok |
| 1651671 | Wed 02 Dec 19:00 | Copa del Rey | Mirandes v Leganes | rejected | NO (Medium) | 0.544 | NO LEAN | 0 | - | ok |
| 1651678 | Wed 02 Dec 19:00 | Copa del Rey | Sabadell v Sporting Gijon | rejected | NO (Medium) | 0.544 | NO LEAN | 0 | - | ok |
| 1651682 | Wed 02 Dec 19:00 | Copa del Rey | Zamora v Valladolid | rejected | NO (Medium) | 0.544 | NO LEAN | 0 | - | ok |
| 1651660 | Wed 02 Dec 20:00 | Copa del Rey | Arosa v Celta Vigo | rejected | NO (Medium) | 0.555 | NO LEAN | 6 | - | ok |
| 1651675 | Wed 02 Dec 20:00 | Copa del Rey | Rayo Majadahonda v Mallorca | rejected | NO (Medium) | 0.544 | NO LEAN | 0 | - | ok |
| 1651680 | Wed 02 Dec 20:00 | Copa del Rey | Sestao River v Villarreal | rejected | NO (Medium) | 0.549 | NO LEAN | 12 | - | ok |
| 1648356 | Tue 01 Dec 17:00 | DFB Pokal | Holstein Kiel v 1. FC Köln | rejected | NO (Medium) | 0.550 | NO LEAN | 10 | - | ok |
| 1648358 | Tue 01 Dec 17:00 | DFB Pokal | VfB Stuttgart v Dynamo Dresden | rejected | NO (Medium) | 0.532 | NO LEAN | 10 | - | ok |
| 1648352 | Tue 01 Dec 19:45 | DFB Pokal | Bayern Munich v Hertha Berlin | rejected | NO (Medium) | 0.548 | NO LEAN | 13 | - | ok |
| 1648353 | Tue 01 Dec 19:45 | DFB Pokal | Borussia Monchengladbach v SV Darmstadt 98 | rejected | NO (Medium) | 0.531 | NO LEAN | 9 | - | ok |
| 1648351 | Wed 02 Dec 17:00 | DFB Pokal | Bayer Leverkusen v RB Leipzig | High | YES (High) | 0.610 | YES | 22 | - | ok |
| 1648357 | Wed 02 Dec 17:00 | DFB Pokal | FC Kaiserslautern v SC Freiburg | rejected | YES (High) | 0.595 | YES | 11 | note | note |
| 1648355 | Wed 02 Dec 19:45 | DFB Pokal | Eintracht Frankfurt v Borussia Dortmund | Medium | NO (Medium) | 0.563 | NO LEAN | 20 | - | ok |
| 1648354 | Wed 02 Dec 19:45 | DFB Pokal | Vfl Bochum v FC Augsburg | rejected | YES (High) | 0.586 | YES | 13 | note | note |
| 1552250 | Fri 04 Dec 19:00 | Eredivisie | Telstar v Groningen | High | YES (High) | 0.605 | YES | 30 | - | ok |
| 1649689 | Fri 04 Dec 19:30 | FA Cup | Wimborne Town v Bradford | rejected | YES (High) | 0.579 | YES | 10 | note | note |
| 1649690 | Fri 04 Dec 19:45 | FA Cup | Wycombe v Milton Keynes Dons | Medium | NO (Medium) | 0.567 | LEAN YES | 24 | moderate | needs review |
| 1648193 | Thu 03 Dec 17:45 | KNVB Beker | Emmen v Utrecht | rejected | NO (Medium) | 0.564 | NO LEAN | 16 | - | ok |
| 1648199 | Thu 03 Dec 19:00 | KNVB Beker | Roda v RKAV Volendam | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1648189 | Thu 03 Dec 20:00 | KNVB Beker | Ajax v Den Bosch | rejected | NO (Medium) | 0.543 | NO LEAN | 10 | - | ok |
| 1648201 | Tue 01 Dec 17:45 | KNVB Beker | Waalwijk v Cambuur | rejected | NO (Medium) | 0.565 | NO LEAN | 13 | - | ok |
| 1648188 | Tue 01 Dec 19:00 | KNVB Beker | AFC Amsterdam v Purmersteijn | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1648190 | Tue 01 Dec 19:00 | KNVB Beker | Almere City FC v Vvsb | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1648197 | Tue 01 Dec 19:00 | KNVB Beker | NAC Breda v SC Genemuiden | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1648187 | Tue 01 Dec 19:00 | KNVB Beker | Willem II v Excelsior | High | YES (High) | 0.591 | YES | 19 | note | note |
| 1648186 | Tue 01 Dec 20:00 | KNVB Beker | GO Ahead Eagles v FC OSS | rejected | NO (Medium) | 0.546 | NO LEAN | 7 | - | ok |
| 1648195 | Wed 02 Dec 17:45 | KNVB Beker | Heerenveen v De Treffers | rejected | NO (Medium) | 0.546 | NO LEAN | 12 | - | ok |
| 1648191 | Wed 02 Dec 19:00 | KNVB Beker | FC Eindhoven v Quick Boys | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1648200 | Wed 02 Dec 20:00 | KNVB Beker | Fortuna Sittard v Twente | rejected | NO (Medium) | 0.572 | NO LEAN | 19 | - | ok |
| 1570473 | Fri 04 Dec 20:00 | La Liga | Alaves v Espanyol | rejected | NO (Medium) | 0.559 | NO LEAN | 17 | - | ok |
| 1570561 | Wed 02 Dec 18:00 | La Liga | Real Sociedad v Real Madrid | rejected | NO (Medium) | 0.563 | LEAN YES | 23 | mild | note |
| 1570555 | Wed 02 Dec 20:30 | La Liga | Barcelona v Atletico Madrid | rejected | NO (Medium) | 0.564 | LEAN YES | 24 | mild | note |
| 1564445 | Tue 01 Dec 19:00 | League One | Leyton Orient v Peterborough | rejected | NO (Medium) | 0.562 | NO LEAN | 21 | - | ok |
| 1564439 | Tue 01 Dec 19:45 | League One | Barnsley v Wycombe | rejected | NO (Medium) | 0.553 | LEAN YES | 26 | moderate | needs review |
| 1564440 | Tue 01 Dec 19:45 | League One | Blackpool v Luton | rejected | NO (Medium) | 0.550 | LEAN YES | 24 | mild | note |
| 1564441 | Tue 01 Dec 19:45 | League One | Bradford v Milton Keynes Dons | rejected | NO (Medium) | 0.554 | NO LEAN | 20 | - | ok |
| 1564442 | Tue 01 Dec 19:45 | League One | Burton Albion v Wigan | rejected | NO (Medium) | 0.552 | LEAN YES | 23 | mild | note |
| 1564443 | Tue 01 Dec 19:45 | League One | Cambridge United v Leicester | rejected | NO (Medium) | 0.559 | NO LEAN | 20 | - | ok |
| 1564444 | Tue 01 Dec 19:45 | League One | Huddersfield v Stevenage | rejected | NO (Medium) | 0.547 | NO LEAN | 16 | - | ok |
| 1564446 | Tue 01 Dec 19:45 | League One | Mansfield Town v Stockport County | rejected | NO (Medium) | 0.551 | NO LEAN | 19 | - | ok |
| 1564447 | Tue 01 Dec 19:45 | League One | Notts County v AFC Wimbledon | rejected | NO (Medium) | 0.525 | NO LEAN | 17 | - | ok |
| 1564448 | Tue 01 Dec 19:45 | League One | Oxford United v Sheffield Wednesday | rejected | NO (Medium) | 0.553 | NO LEAN | 19 | - | ok |
| 1564449 | Tue 01 Dec 19:45 | League One | Plymouth v Bromley | rejected | NO (Medium) | 0.553 | NO LEAN | 18 | - | ok |
| 1564450 | Tue 01 Dec 20:00 | League One | Reading v Doncaster | rejected | NO (Medium) | 0.558 | NO LEAN | 22 | - | ok |
| 1563887 | Tue 01 Dec 19:45 | League Two | Accrington ST v Crewe | rejected | NO (Medium) | 0.519 | LEAN YES | 29 | moderate | needs review |
| 1563888 | Tue 01 Dec 19:45 | League Two | Barnet v Rotherham | rejected | NO (Medium) | 0.519 | NO LEAN | 22 | - | ok |
| 1563889 | Tue 01 Dec 19:45 | League Two | Cheltenham v Rochdale | rejected | NO (Medium) | 0.521 | NO LEAN | 21 | - | ok |
| 1563890 | Tue 01 Dec 19:45 | League Two | Chesterfield v Exeter City | rejected | NO (Low) | 0.505 | NO LEAN | 22 | - | ok |
| 1563891 | Tue 01 Dec 19:45 | League Two | Crawley Town v Port Vale | rejected | NO (Low) | 0.502 | NO LEAN | 22 | - | ok |
| 1563892 | Tue 01 Dec 19:45 | League Two | Gillingham v Swindon Town | rejected | NO (Low) | 0.513 | NO LEAN | 21 | - | ok |
| 1563893 | Tue 01 Dec 19:45 | League Two | Grimsby v Colchester | Medium | NO (Medium) | 0.518 | NO LEAN | 22 | - | ok |
| 1563894 | Tue 01 Dec 19:45 | League Two | Newport County v Walsall | rejected | NO (Medium) | 0.518 | NO LEAN | 19 | - | ok |
| 1563895 | Tue 01 Dec 19:45 | League Two | Northampton v Fleetwood Town | rejected | NO (Medium) | 0.521 | LEAN YES | 25 | moderate | needs review |
| 1563896 | Tue 01 Dec 19:45 | League Two | Oldham v Bristol Rovers | rejected | NO (Medium) | 0.514 | NO LEAN | 17 | - | ok |
| 1563897 | Tue 01 Dec 19:45 | League Two | Tranmere v Salford City | rejected | NO (Medium) | 0.532 | LEAN YES | 30 | moderate | needs review |
| 1563898 | Tue 01 Dec 19:45 | League Two | York v Shrewsbury | rejected | NO (Medium) | 0.525 | LEAN YES | 25 | moderate | needs review |
| 1552844 | Fri 04 Dec 19:45 | Ligue 1 | Toulouse v Paris Saint Germain | rejected | NO (Medium) | 0.567 | NO LEAN | 20 | - | ok |
| 1585377 | Fri 04 Dec 19:45 | National League | Wealdstone v Woking | Medium | NO (Medium) | 0.568 | NO LEAN | 22 | - | ok |
| 1587889 | Tue 01 Dec 19:45 | National League North | Harborough Town v Radcliffe | rejected | NO (Medium) | 0.556 | LEAN YES | 23 | mild | note |
| 1587893 | Tue 01 Dec 19:45 | National League North | Marine v Bedford Town | Medium | NO (Medium) | 0.557 | NO LEAN | 20 | - | ok |
| 1587869 | Tue 01 Dec 19:45 | National League North | Southport v Macclesfield | rejected | NO (Medium) | 0.568 | LEAN YES | 23 | mild | note |
| 1557496 | Thu 03 Dec 20:00 | Premier League | Tottenham v Fulham | rejected | NO (Medium) | 0.520 | NO LEAN | 17 | - | ok |
| 1557491 | Tue 01 Dec 20:00 | Premier League | Coventry v Ipswich | rejected | NO (Medium) | 0.564 | LEAN YES | 24 | mild | note |
| 1557490 | Wed 02 Dec 19:30 | Premier League | Chelsea v Crystal Palace | rejected | NO (Medium) | 0.565 | NO LEAN | 19 | - | ok |
| 1557492 | Wed 02 Dec 19:30 | Premier League | Hull City v Nottingham Forest | rejected | NO (Medium) | 0.560 | NO LEAN | 21 | - | ok |
| 1557493 | Wed 02 Dec 19:30 | Premier League | Liverpool v Sunderland | rejected | NO (Medium) | 0.540 | NO LEAN | 12 | - | ok |
| 1557494 | Wed 02 Dec 19:30 | Premier League | Manchester City v Leeds | rejected | NO (Medium) | 0.549 | NO LEAN | 18 | - | ok |
| 1557487 | Wed 02 Dec 20:15 | Premier League | Aston Villa v Everton | rejected | NO (Medium) | 0.551 | NO LEAN | 20 | - | ok |
| 1557488 | Wed 02 Dec 20:15 | Premier League | Bournemouth v Brighton | rejected | NO (Medium) | 0.535 | NO LEAN | 12 | - | ok |
| 1557489 | Wed 02 Dec 20:15 | Premier League | Brentford v Arsenal | rejected | NO (Medium) | 0.537 | NO LEAN | 14 | - | ok |
| 1557495 | Wed 02 Dec 20:15 | Premier League | Newcastle v Manchester United | rejected | NO (Medium) | 0.535 | NO LEAN | 14 | - | ok |
| 1575562 | Fri 04 Dec 20:15 | Primeira Liga | Sporting CP v Maritimo | rejected | NO (Medium) | 0.525 | NO LEAN | 20 | - | ok |
| 1556718 | Wed 02 Dec 19:45 | Scottish Premiership | Dundee v Celtic | Medium | YES (High) | 0.593 | YES | 22 | - | ok |
| 1556719 | Wed 02 Dec 19:45 | Scottish Premiership | Falkirk v Motherwell | Medium | NO (Medium) | 0.558 | NO LEAN | 22 | - | ok |
| 1556720 | Wed 02 Dec 19:45 | Scottish Premiership | Heart Of Midlothian v Aberdeen | High | NO (Medium) | 0.575 | YES | 22 | severe | needs review |
| 1556721 | Wed 02 Dec 19:45 | Scottish Premiership | Kilmarnock v Hibernian | Medium | NO (Medium) | 0.568 | LEAN YES | 23 | mild | note |
| 1556722 | Wed 02 Dec 19:45 | Scottish Premiership | Rangers v Dundee Utd | High | NO (Medium) | 0.571 | LEAN YES | 26 | moderate | needs review |
| 1556723 | Wed 02 Dec 19:45 | Scottish Premiership | ST Johnstone v ST Mirren | Medium | NO (Medium) | 0.567 | LEAN YES | 27 | moderate | needs review |
| 1584488 | Fri 04 Dec 17:00 | Super Lig | Galatasaray v Rizespor | Medium | NO (Medium) | 0.572 | LEAN YES | 23 | mild | note |
| 1649091 | Thu 03 Dec 10:00 | Turkish Cup | Bitlis Özgüzelderespor v Kasımpaşa | rejected | NO (Medium) | 0.568 | NO LEAN | 10 | - | ok |
| 1649094 | Thu 03 Dec 12:30 | Turkish Cup | Eyüpspor v Muş Sport Klübü | rejected | NO (Medium) | 0.534 | NO LEAN | 8 | - | ok |
| 1649086 | Thu 03 Dec 15:00 | Turkish Cup | Ankaragücü v Gençlerbirliği S.K. | rejected | NO (Medium) | 0.565 | NO LEAN | 6 | - | ok |
| 1649097 | Thu 03 Dec 17:30 | Turkish Cup | Göztepe v Talasgücü Belediyespor | rejected | NO (Medium) | 0.535 | NO LEAN | 9 | - | ok |
| 1649096 | Tue 01 Dec 10:00 | Turkish Cup | Nilüfer Belediye v Rizespor | rejected | NO (Medium) | 0.567 | NO LEAN | 9 | - | ok |
| 1649089 | Tue 01 Dec 10:30 | Turkish Cup | Bandırmaspor v Ankaraspor | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1649106 | Tue 01 Dec 10:30 | Turkish Cup | Şanlıurfaspor v Ümraniyespor | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1649095 | Tue 01 Dec 12:30 | Turkish Cup | Gaziantep FK v Aliağa FAŞ | rejected | NO (Medium) | 0.542 | NO LEAN | 9 | - | ok |
| 1649104 | Tue 01 Dec 12:30 | Turkish Cup | Manisa F.K. v Sebat Gençlikspor | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1649098 | Tue 01 Dec 15:00 | Turkish Cup | Isparta 32 Spor v Alanyaspor | rejected | NO (Medium) | 0.561 | NO LEAN | 10 | - | ok |
| 1649088 | Tue 01 Dec 16:00 | Turkish Cup | Balıkesirspor v İstanbulspor | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1649099 | Tue 01 Dec 17:30 | Turkish Cup | Karabük İdman Yurdu v Konyaspor | rejected | NO (Medium) | 0.574 | NO LEAN | 8 | - | ok |
| 1649102 | Wed 02 Dec 10:00 | Turkish Cup |  Kahramanmaraş İstiklal Spor v Erzurumspor FK | rejected | NO (Medium) | 0.570 | NO LEAN | 11 | - | ok |
| 1649109 | Wed 02 Dec 10:30 | Turkish Cup | 1461 Trabzon FK v Sarıyer | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1649083 | Wed 02 Dec 10:30 | Turkish Cup | 24 Erzincanspor v Pendikspor | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1649084 | Wed 02 Dec 10:30 | Turkish Cup | Adana 01 FK v Esenler Erokspor | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1649090 | Wed 02 Dec 10:30 | Turkish Cup | Batman Petrolspor v Yeşilyurt Belediyespor | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1649101 | Wed 02 Dec 10:30 | Turkish Cup | Keçiörengücü v Mardin 1969 | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1649107 | Wed 02 Dec 10:30 | Turkish Cup | Silivrispor v Bursaspor | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1649108 | Wed 02 Dec 10:30 | Turkish Cup | Sivasspor v Muğlaspor | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1649093 | Wed 02 Dec 11:00 | Turkish Cup | Anadolu Üniversitesi v Samsunspor | rejected | NO (Medium) | 0.557 | NO LEAN | 14 | - | ok |
| 1649087 | Wed 02 Dec 12:00 | Turkish Cup | Antalyaspor v Bursa Yıldırımspor | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1649092 | Wed 02 Dec 12:00 | Turkish Cup | Bodrum FK v Eskişehirspor | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1649105 | Wed 02 Dec 12:00 | Turkish Cup | Orduspor 1967 v Fatih Karagümrük | rejected | NO (Medium) | 0.552 | NO LEAN | 0 | - | ok |
| 1649100 | Wed 02 Dec 12:30 | Turkish Cup | Karacabey Belediyespor v Çorum FK | rejected | NO (Medium) | 0.568 | NO LEAN | 9 | - | ok |
| 1649103 | Wed 02 Dec 15:00 | Turkish Cup | Kocaelispor v Serik Spor | rejected | NO (Medium) | 0.537 | NO LEAN | 8 | - | ok |
| 1649085 | Wed 02 Dec 17:30 | Turkish Cup | Amed v Karsiyaka | rejected | NO (Medium) | 0.540 | NO LEAN | 13 | - | ok |