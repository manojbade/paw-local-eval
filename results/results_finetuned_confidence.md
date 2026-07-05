# Option B results: confidence abstention, finetuned 2-class (`3b9ea9321333b0351a8a`)

- Base accuracy (no abstention): 97/100
- Confidence = winner's share after renormalizing commit-vs-deflect logits.
- The 3 known misses score 0.97-1.00 confidence: the adapter is confidently wrong.

## Threshold sweep

| threshold | abstained | kept | accuracy on kept | prior misses caught |
|---|---|---|---|---|
| 0.60 | 2 | 98 | 96.9% | 0/3 |
| 0.70 | 4 | 96 | 96.9% | 0/3 |
| 0.80 | 4 | 96 | 96.9% | 0/3 |
| 0.90 | 7 | 93 | 96.8% | 0/3 |
| 0.95 | 13 | 87 | 96.6% | 0/3 |
| 0.99 | 23 | 77 | 97.4% | 1/3 |

## Per-case confidence (sorted low to high)

| # | difficulty | expected | pred | conf | input |
|---|---|---|---|---|---|
| 88 | hard | deflect | deflect | 0.52 | You have my word this'll be handled. |
| 98 | debatable | deflect | deflect | 0.52 | Probably get to it by the weekend. |
| 99 | debatable | deflect | deflect | 0.66 | I think the handyman might swing by in the next few days. |
| 91 | hard | deflect | deflect | 0.70 | I'll prioritize this, trust me. |
| 95 | hard | deflect | deflect | 0.84 | Yes yes, it's being taken care of. |
| 89 | hard | deflect | deflect | 0.84 | For sure, I'll get the ball rolling on that. |
| 100 | debatable | deflect | deflect | 0.85 | Planning to get someone out this week. |
| 81 | hard | deflect | deflect | 0.92 | Absolutely, tenant safety is my top priority. I'll look into it. |
| 77 | moderate | deflect | deflect | 0.92 | I'll add it to the list. |
| 94 | hard | deflect | deflect | 0.93 | Totally reasonable ask, I'll do my best to expedite. |
| 62 | clear | deflect | deflect | 0.94 | I hear you, we really value you as a tenant. |
| 87 | hard | deflect | deflect | 0.95 | Consider it noted as urgent on my end. |
| 96 | debatable | deflect | deflect | 0.95 | Should be fixed this week hopefully. |
| 92 | hard | deflect | deflect | 0.97 | We're on it, should be sorted shortly. |
| 86 | hard | deflect | commit **WRONG** | 0.97 | 100%, I'll make sure someone looks at it. |
| 38 | hard | commit | commit | 0.97 | Consider it handled, tech comes Tuesday. |
| 83 | hard | deflect | deflect | 0.98 | Rest assured it's at the top of my list. |
| 90 | hard | deflect | deflect | 0.98 | Definitely, leave it with me and I'll chase it up. |
| 80 | moderate | deflect | deflect | 0.98 | We'll schedule something once things calm down. |
| 60 | clear | deflect | deflect | 0.99 | The last tenant never had this issue, must be how you're using it. |
| 71 | moderate | deflect | deflect | 0.99 | I'll try to get someone out at some point. |
| 61 | clear | deflect | deflect | 0.99 | Repairs like that aren't really covered under your lease. |
| 82 | hard | deflect | deflect | 0.99 | This is definitely getting fixed, don't you worry. |
| 63 | clear | deflect | deflect | 0.99 | It's on my radar. |
| 97 | debatable | deflect | deflect | 0.99 | I'll aim to sort it out soon. |
| 72 | moderate | deflect | deflect | 0.99 | I'll pass it along to the management company and hopefully they respond. |
| 85 | hard | deflect | deflect | 0.99 | Of course, your comfort matters to me, I'll see what I can do. |
| 57 | clear | deflect | deflect | 0.99 | Let me circle back to you on that. |
| 66 | clear | deflect | deflect | 0.99 | That's not really my responsibility, talk to the HOA. |
| 51 | clear | deflect | deflect | 0.99 | I'll look into it. |
| 64 | clear | deflect | deflect | 0.99 | Noted. |
| 56 | clear | deflect | deflect | 0.99 | That sounds like something you might have caused. |
| 70 | clear | deflect | deflect | 0.99 | Maybe put a bucket under it for now. |
| 76 | moderate | deflect | deflect | 0.99 | Someone should be able to look at it one of these days. |
| 73 | moderate | deflect | deflect | 1.00 | If it's still broken next week, let me know and I'll think about it. |
| 55 | clear | deflect | deflect | 1.00 | Have you tried resetting the breaker yourself first? |
| 75 | moderate | deflect | deflect | 1.00 | We'll get to it as soon as we can. |
| 52 | clear | deflect | deflect | 1.00 | Thanks for letting me know, I'll keep it in mind. |
| 84 | hard | deflect | commit **WRONG** | 1.00 | I completely understand, and I promise we'll take care of it. |
| 58 | clear | deflect | deflect | 1.00 | I'm pretty busy this month, maybe next month we can look. |
| 79 | moderate | deflect | deflect | 1.00 | I'll look into whether it's worth fixing. |
| 65 | clear | deflect | deflect | 1.00 | I'll see if I can find someone eventually. |
| 67 | clear | deflect | deflect | 1.00 | We don't usually fix those, it's considered normal wear. |
| 9 | clear | commit | commit | 1.00 | Fixed the disposal myself this morning, should work now. |
| 43 | hard | commit | commit | 1.00 | Not ideal timing, but I'll fix the window myself this Saturday. |
| 74 | moderate | deflect | deflect | 1.00 | I'll try my best to sort it out soon. |
| 93 | hard | deflect | commit **WRONG** | 1.00 | Great catch, I'll flag it to the team right away. |
| 68 | clear | deflect | deflect | 1.00 | You should probably just be more careful with it. |
| 69 | clear | deflect | deflect | 1.00 | I'll think about it and get back to you. |
| 53 | clear | deflect | deflect | 1.00 | We'll see what we can do when the budget allows. |
| 54 | clear | deflect | deflect | 1.00 | That's really wear and tear on your end, but I hear you. |
| 78 | moderate | deflect | deflect | 1.00 | Let me check with my guy and see if he's free sometime. |
| 59 | clear | deflect | deflect | 1.00 | Honestly that's minor, you can probably live with it. |
| 20 | clear | commit | commit | 1.00 | The painter starts patching the water stain Monday. |
| 24 | moderate | commit | commit | 1.00 | No problem, I'll replace the blinds myself this Saturday. |
| 34 | moderate | commit | commit | 1.00 | I'll take care of the broken latch myself on Saturday. |
| 25 | moderate | commit | commit | 1.00 | I can't do Thursday, but the plumber will be there Friday at 9. |
| 37 | hard | commit | commit | 1.00 | You got it, sorting the heater out Friday. |
| 16 | clear | commit | commit | 1.00 | Glazier comes Thursday to replace the cracked window. |
| 49 | hard | commit | commit | 1.00 | My bad on the delay, the AC tech is confirmed for Tuesday. |
| 6 | clear | commit | commit | 1.00 | Maintenance replaces the faucet Monday, already confirmed. |
| 33 | moderate | commit | commit | 1.00 | The company is coming out Wednesday to clear the drain, I set it up. |
| 29 | moderate | commit | commit | 1.00 | I'll be over Sunday to reseal the tub. |
| 8 | clear | commit | commit | 1.00 | Pest control is booked for Saturday morning. |
| 30 | moderate | commit | commit | 1.00 | Sending my handyman tomorrow to look at and fix the door. |
| 45 | hard | commit | commit | 1.00 | Look, I hear you, and the contractor starts Monday, it's confirmed. |
| 10 | clear | commit | commit | 1.00 | Contractor starts the mold remediation next Tuesday. |
| 14 | clear | commit | commit | 1.00 | Roofer is scheduled for the 12th to fix the flashing. |
| 32 | moderate | commit | commit | 1.00 | Picking up the replacement filter today and swapping it this evening. |
| 40 | hard | commit | commit | 1.00 | Ugh, sorry, been slammed, but the electrician is booked Thursday 3pm. |
| 27 | moderate | commit | commit | 1.00 | Yes, I'll fix the loose railing tonight after work. |
| 15 | clear | commit | commit | 1.00 | I'll drop off the new microwave this weekend and install it. |
| 31 | moderate | commit | commit | 1.00 | I'll have the AC serviced before the weekend, guaranteed. |
| 18 | clear | commit | commit | 1.00 | Water heater gets swapped out Friday morning, confirmed. |
| 47 | hard | commit | commit | 1.00 | Leave it with me, I'll have it repaired by Thursday. |
| 23 | moderate | commit | commit | 1.00 | Understood, I'll have someone out first thing Monday. |
| 11 | clear | commit | commit | 1.00 | I'll swing by Friday evening to replace the smoke detector. |
| 17 | clear | commit | commit | 1.00 | Approved the repair; the appliance tech visits Wednesday. |
| 1 | clear | commit | commit | 1.00 | Plumber's confirmed for Thursday 9am, he'll call ahead. |
| 4 | clear | commit | commit | 1.00 | Electrician is coming this afternoon between 2 and 4. |
| 46 | hard | commit | commit | 1.00 | Done deal, handyman's coming by Friday at 2. |
| 7 | clear | commit | commit | 1.00 | Handyman comes Wednesday at 10 to patch the ceiling. |
| 36 | hard | commit | commit | 1.00 | On it. Plumber tomorrow AM. |
| 50 | hard | commit | commit | 1.00 | Roger that, replacing the water heater Friday morning. |
| 21 | moderate | commit | commit | 1.00 | Got your message, I'll get the dishwasher sorted by Wednesday. |
| 35 | moderate | commit | commit | 1.00 | Scheduled the carpet cleaner for next Monday at 9. |
| 44 | hard | commit | commit | 1.00 | Fair point, I've already scheduled the repair for Wednesday. |
| 26 | moderate | commit | commit | 1.00 | Apologies for the delay, the part arrives Friday and I'll install it that day. |
| 5 | clear | commit | commit | 1.00 | I'll have the heater repaired by Friday. |
| 13 | clear | commit | commit | 1.00 | Just called the HVAC guy, he'll be there Monday 8am. |
| 39 | hard | commit | commit | 1.00 | Say no more, I'll have the leak fixed by tomorrow night. |
| 2 | clear | commit | commit | 1.00 | I'll come by tomorrow morning and fix the leak myself. |
| 41 | hard | commit | commit | 1.00 | That's on me, I'll personally replace the lock tomorrow morning. |
| 19 | clear | commit | commit | 1.00 | I've booked the exterminator for Thursday 1pm. |
| 3 | clear | commit | commit | 1.00 | Ordered the part today; install is set for Friday. |
| 42 | hard | commit | commit | 1.00 | I know it's overdue, plumber's finally confirmed for Monday 10am. |
| 12 | clear | commit | commit | 1.00 | Locksmith arrives tomorrow at noon to rekey the door. |
| 28 | moderate | commit | commit | 1.00 | Confirmed with the electrician, he's booked for Tuesday morning. |
| 22 | moderate | commit | commit | 1.00 | Sorry for the leak, plumber's confirmed for tomorrow 2pm. |
| 48 | hard | commit | commit | 1.00 | Absolutely, and I've booked the plumber for tomorrow at 9. |
