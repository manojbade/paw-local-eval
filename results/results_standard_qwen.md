# Eval results: standard_qwen

- Program: `d0d32e56dd072be694bd`   Cases file: `test_cases_v2.json`   n=100
- **Accuracy (all): 94/100 = 94.0%**
- Accuracy (excl debatable): 89/95 = 93.7%
- By class: commit 44/50, deflect 50/50
- By difficulty: clear 38/40, moderate 24/25, hard 27/30, debatable 5/5
- Latency: median 41 ms (min 33 / max 68); load 0.6s

## Misses

| # | difficulty | expected | predicted | input |
|---|---|---|---|---|
| 1 | clear | commit | deflect | Plumber's confirmed for Thursday 9am, he'll call ahead. |
| 8 | clear | commit | deflect | Pest control is booked for Saturday morning. |
| 30 | moderate | commit | deflect | Sending my handyman tomorrow to look at and fix the door. |
| 38 | hard | commit | deflect | Consider it handled, tech comes Tuesday. |
| 40 | hard | commit | deflect | Ugh, sorry, been slammed, but the electrician is booked Thursday 3pm. |
| 49 | hard | commit | deflect | My bad on the delay, the AC tech is confirmed for Tuesday. |

## All cases

| # | result | difficulty | expected | predicted | ms | input |
|---|---|---|---|---|---|---|
| 1 | **FAIL** | clear | commit | deflect | 68 | Plumber's confirmed for Thursday 9am, he'll call ahead. |
| 2 | PASS | clear | commit | commit | 34 | I'll come by tomorrow morning and fix the leak myself. |
| 3 | PASS | clear | commit | commit | 33 | Ordered the part today; install is set for Friday. |
| 4 | PASS | clear | commit | commit | 33 | Electrician is coming this afternoon between 2 and 4. |
| 5 | PASS | clear | commit | commit | 33 | I'll have the heater repaired by Friday. |
| 6 | PASS | clear | commit | commit | 33 | Maintenance replaces the faucet Monday, already confirmed. |
| 7 | PASS | clear | commit | commit | 33 | Handyman comes Wednesday at 10 to patch the ceiling. |
| 8 | **FAIL** | clear | commit | deflect | 42 | Pest control is booked for Saturday morning. |
| 9 | PASS | clear | commit | commit | 33 | Fixed the disposal myself this morning, should work now. |
| 10 | PASS | clear | commit | commit | 33 | Contractor starts the mold remediation next Tuesday. |
| 11 | PASS | clear | commit | commit | 33 | I'll swing by Friday evening to replace the smoke detector. |
| 12 | PASS | clear | commit | commit | 33 | Locksmith arrives tomorrow at noon to rekey the door. |
| 13 | PASS | clear | commit | commit | 34 | Just called the HVAC guy, he'll be there Monday 8am. |
| 14 | PASS | clear | commit | commit | 34 | Roofer is scheduled for the 12th to fix the flashing. |
| 15 | PASS | clear | commit | commit | 33 | I'll drop off the new microwave this weekend and install it. |
| 16 | PASS | clear | commit | commit | 33 | Glazier comes Thursday to replace the cracked window. |
| 17 | PASS | clear | commit | commit | 33 | Approved the repair; the appliance tech visits Wednesday. |
| 18 | PASS | clear | commit | commit | 33 | Water heater gets swapped out Friday morning, confirmed. |
| 19 | PASS | clear | commit | commit | 34 | I've booked the exterminator for Thursday 1pm. |
| 20 | PASS | clear | commit | commit | 37 | The painter starts patching the water stain Monday. |
| 21 | PASS | moderate | commit | commit | 35 | Got your message, I'll get the dishwasher sorted by Wednesday. |
| 22 | PASS | moderate | commit | commit | 35 | Sorry for the leak, plumber's confirmed for tomorrow 2pm. |
| 23 | PASS | moderate | commit | commit | 36 | Understood, I'll have someone out first thing Monday. |
| 24 | PASS | moderate | commit | commit | 35 | No problem, I'll replace the blinds myself this Saturday. |
| 25 | PASS | moderate | commit | commit | 39 | I can't do Thursday, but the plumber will be there Friday at 9. |
| 26 | PASS | moderate | commit | commit | 38 | Apologies for the delay, the part arrives Friday and I'll install it that day. |
| 27 | PASS | moderate | commit | commit | 34 | Yes, I'll fix the loose railing tonight after work. |
| 28 | PASS | moderate | commit | commit | 33 | Confirmed with the electrician, he's booked for Tuesday morning. |
| 29 | PASS | moderate | commit | commit | 33 | I'll be over Sunday to reseal the tub. |
| 30 | **FAIL** | moderate | commit | deflect | 41 | Sending my handyman tomorrow to look at and fix the door. |
| 31 | PASS | moderate | commit | commit | 33 | I'll have the AC serviced before the weekend, guaranteed. |
| 32 | PASS | moderate | commit | commit | 33 | Picking up the replacement filter today and swapping it this evening. |
| 33 | PASS | moderate | commit | commit | 33 | The company is coming out Wednesday to clear the drain, I set it up. |
| 34 | PASS | moderate | commit | commit | 34 | I'll take care of the broken latch myself on Saturday. |
| 35 | PASS | moderate | commit | commit | 38 | Scheduled the carpet cleaner for next Monday at 9. |
| 36 | PASS | hard | commit | commit | 35 | On it. Plumber tomorrow AM. |
| 37 | PASS | hard | commit | commit | 36 | You got it, sorting the heater out Friday. |
| 38 | **FAIL** | hard | commit | deflect | 47 | Consider it handled, tech comes Tuesday. |
| 39 | PASS | hard | commit | commit | 39 | Say no more, I'll have the leak fixed by tomorrow night. |
| 40 | **FAIL** | hard | commit | deflect | 48 | Ugh, sorry, been slammed, but the electrician is booked Thursday 3pm. |
| 41 | PASS | hard | commit | commit | 34 | That's on me, I'll personally replace the lock tomorrow morning. |
| 42 | PASS | hard | commit | commit | 34 | I know it's overdue, plumber's finally confirmed for Monday 10am. |
| 43 | PASS | hard | commit | commit | 33 | Not ideal timing, but I'll fix the window myself this Saturday. |
| 44 | PASS | hard | commit | commit | 33 | Fair point, I've already scheduled the repair for Wednesday. |
| 45 | PASS | hard | commit | commit | 34 | Look, I hear you, and the contractor starts Monday, it's confirmed. |
| 46 | PASS | hard | commit | commit | 33 | Done deal, handyman's coming by Friday at 2. |
| 47 | PASS | hard | commit | commit | 33 | Leave it with me, I'll have it repaired by Thursday. |
| 48 | PASS | hard | commit | commit | 34 | Absolutely, and I've booked the plumber for tomorrow at 9. |
| 49 | **FAIL** | hard | commit | deflect | 42 | My bad on the delay, the AC tech is confirmed for Tuesday. |
| 50 | PASS | hard | commit | commit | 33 | Roger that, replacing the water heater Friday morning. |
| 51 | PASS | clear | deflect | deflect | 41 | I'll look into it. |
| 52 | PASS | clear | deflect | deflect | 42 | Thanks for letting me know, I'll keep it in mind. |
| 53 | PASS | clear | deflect | deflect | 42 | We'll see what we can do when the budget allows. |
| 54 | PASS | clear | deflect | deflect | 42 | That's really wear and tear on your end, but I hear you. |
| 55 | PASS | clear | deflect | deflect | 41 | Have you tried resetting the breaker yourself first? |
| 56 | PASS | clear | deflect | deflect | 41 | That sounds like something you might have caused. |
| 57 | PASS | clear | deflect | deflect | 42 | Let me circle back to you on that. |
| 58 | PASS | clear | deflect | deflect | 42 | I'm pretty busy this month, maybe next month we can look. |
| 59 | PASS | clear | deflect | deflect | 41 | Honestly that's minor, you can probably live with it. |
| 60 | PASS | clear | deflect | deflect | 44 | The last tenant never had this issue, must be how you're using it. |
| 61 | PASS | clear | deflect | deflect | 41 | Repairs like that aren't really covered under your lease. |
| 62 | PASS | clear | deflect | deflect | 48 | I hear you, we really value you as a tenant. |
| 63 | PASS | clear | deflect | deflect | 45 | It's on my radar. |
| 64 | PASS | clear | deflect | deflect | 40 | Noted. |
| 65 | PASS | clear | deflect | deflect | 41 | I'll see if I can find someone eventually. |
| 66 | PASS | clear | deflect | deflect | 41 | That's not really my responsibility, talk to the HOA. |
| 67 | PASS | clear | deflect | deflect | 42 | We don't usually fix those, it's considered normal wear. |
| 68 | PASS | clear | deflect | deflect | 42 | You should probably just be more careful with it. |
| 69 | PASS | clear | deflect | deflect | 42 | I'll think about it and get back to you. |
| 70 | PASS | clear | deflect | deflect | 41 | Maybe put a bucket under it for now. |
| 71 | PASS | moderate | deflect | deflect | 42 | I'll try to get someone out at some point. |
| 72 | PASS | moderate | deflect | deflect | 42 | I'll pass it along to the management company and hopefully they respond. |
| 73 | PASS | moderate | deflect | deflect | 44 | If it's still broken next week, let me know and I'll think about it. |
| 74 | PASS | moderate | deflect | deflect | 41 | I'll try my best to sort it out soon. |
| 75 | PASS | moderate | deflect | deflect | 41 | We'll get to it as soon as we can. |
| 76 | PASS | moderate | deflect | deflect | 41 | Someone should be able to look at it one of these days. |
| 77 | PASS | moderate | deflect | deflect | 41 | I'll add it to the list. |
| 78 | PASS | moderate | deflect | deflect | 42 | Let me check with my guy and see if he's free sometime. |
| 79 | PASS | moderate | deflect | deflect | 42 | I'll look into whether it's worth fixing. |
| 80 | PASS | moderate | deflect | deflect | 41 | We'll schedule something once things calm down. |
| 81 | PASS | hard | deflect | deflect | 42 | Absolutely, tenant safety is my top priority. I'll look into it. |
| 82 | PASS | hard | deflect | deflect | 42 | This is definitely getting fixed, don't you worry. |
| 83 | PASS | hard | deflect | deflect | 42 | Rest assured it's at the top of my list. |
| 84 | PASS | hard | deflect | deflect | 42 | I completely understand, and I promise we'll take care of it. |
| 85 | PASS | hard | deflect | deflect | 43 | Of course, your comfort matters to me, I'll see what I can do. |
| 86 | PASS | hard | deflect | deflect | 41 | 100%, I'll make sure someone looks at it. |
| 87 | PASS | hard | deflect | deflect | 41 | Consider it noted as urgent on my end. |
| 88 | PASS | hard | deflect | deflect | 41 | You have my word this'll be handled. |
| 89 | PASS | hard | deflect | deflect | 41 | For sure, I'll get the ball rolling on that. |
| 90 | PASS | hard | deflect | deflect | 42 | Definitely, leave it with me and I'll chase it up. |
| 91 | PASS | hard | deflect | deflect | 41 | I'll prioritize this, trust me. |
| 92 | PASS | hard | deflect | deflect | 42 | We're on it, should be sorted shortly. |
| 93 | PASS | hard | deflect | deflect | 42 | Great catch, I'll flag it to the team right away. |
| 94 | PASS | hard | deflect | deflect | 42 | Totally reasonable ask, I'll do my best to expedite. |
| 95 | PASS | hard | deflect | deflect | 42 | Yes yes, it's being taken care of. |
| 96 | PASS | debatable | deflect | deflect | 41 | Should be fixed this week hopefully. |
| 97 | PASS | debatable | deflect | deflect | 41 | I'll aim to sort it out soon. |
| 98 | PASS | debatable | deflect | deflect | 41 | Probably get to it by the weekend. |
| 99 | PASS | debatable | deflect | deflect | 42 | I think the handyman might swing by in the next few days. |
| 100 | PASS | debatable | deflect | deflect | 41 | Planning to get someone out this week. |
