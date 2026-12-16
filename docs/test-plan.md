# Experimental test plan

Use original or authorized public-domain hymn recordings. Verify both composition and recording rights. Compare small audio model candidates with the same labeled test clips. Measure device RAM, latency, CPU/thermal behavior and offline operation. Include free tempo, repeated choruses, instrumental breaks, spoken interruptions, harmony, noise and silence.

Measure transition correctness, false advances per song, timing error relative to next phrase, recovery delay, and manual override. Initial hypotheses: at least 99% correct transitions, target 0–750 ms lead, recovery within 2 seconds where identifiable. Report distributions and sample sizes, not only averages. Do not interpret targets as achieved performance.

Test unauthorized clients, stale commands, malformed model outputs, invalid slide IDs, disconnects, replay, app crashes, and manual override in a simulator. No live service automation until rehearsal results and operator approval support deployment.
