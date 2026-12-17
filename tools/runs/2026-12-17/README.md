# The workflows stopped at 6:50 a.m., Dec. 17, 2026 (S1)

The Workflow scripts and their exact launch arguments, kept so the runs can be resumed or relaunched after 5 p.m. In the same session, resume with `Workflow({scriptPath, resumeFromRunId})` and the same args: finished agents return from the cache. In a new container the journals are gone; relaunch with the same args, after taking out of the args the units the queue lists as done.

| Run id | Script | Args |
|---|---|---|
| wf_db9aa23a-0bf | e1-merger-lane.js | e1-units.json |
| wf_f3757624-6cf | e2-readings.js | e2a-launch.json |
| wf_eaf5b126-655 | e2-readings.js | e2b-launch.json |
| wf_4fe0a0f1-802 | e3-filing.js | e3-t1.json |
| wf_c64ca4a0-7dc | e3-filing.js | e3-t2.json |
| wf_cb2385b2-c6d | e3-filing.js | e3-t3.json |
| wf_7a73d73f-39b | e3-filing.js | e3-p.json |
| wf_50b80387-3b7 | e3-filing.js | e3-n.json |
| wf_df7bcac4-485 | e5b-jobs.js | e5b-args.json |
