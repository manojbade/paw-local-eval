# Eval results: compact_gpt2

- Program: `0c47bf7ce7926eb8e1bf`   Cases file: `test_cases_v2.json`   n=100
- **Accuracy (all): 85/100 = 85.0%**
- Accuracy (excl debatable): 80/95 = 84.2%
- By class: commit 36/50, deflect 49/50
- By difficulty: clear 37/40, moderate 20/25, hard 23/30, debatable 5/5
- Latency: median 13 ms (min 10 / max 29); load 0.3s

## Misses

| # | difficulty | expected | predicted | input |
|---|---|---|---|---|
| 4 | clear | commit | deflect | Electrician is coming this afternoon between 2 and 4. |
| 8 | clear | commit | deflect | Pest control is booked for Saturday morning. |
| 18 | clear | commit | deflect | Water heater gets swapped out Friday morning, confirmed. |
| 23 | moderate | commit | deflect | Understood, I'll have someone out first thing Monday. |
| 29 | moderate | commit | deflect | I'll be over Sunday to reseal the tub. |
| 30 | moderate | commit | deflect | Sending my handyman tomorrow to look at and fix the door. |
| 31 | moderate | commit | deflect | I'll have the AC serviced before the weekend, guaranteed. |
| 34 | moderate | commit | deflect | I'll take care of the broken latch myself on Saturday. |
| 37 | hard | commit | deflect | You got it, sorting the heater out Friday. |
| 38 | hard | commit | deflect | Consider it handled, tech comes Tuesday. |
| 40 | hard | commit | deflect | Ugh, sorry, been slammed, but the electrician is booked Thursday 3pm. |
| 43 | hard | commit | deflect | Not ideal timing, but I'll fix the window myself this Saturday. |
| 45 | hard | commit | deflect | Look, I hear you, and the contractor starts Monday, it's confirmed. |
| 47 | hard | commit | deflect | Leave it with me, I'll have it repaired by Thursday. |
| 95 | hard | deflect | commit | Yes yes, it's being taken care of. |

## All cases

| # | result | difficulty | expected | predicted | ms | input |
|---|---|---|---|---|---|---|
| 1 | PASS | clear | commit | commit | 29 | Plumber's confirmed for Thursday 9am, he'll call ahead. |
| 2 | PASS | clear | commit | commit | 14 | I'll come by tomorrow morning and fix the leak myself. |
| 3 | PASS | clear | commit | commit | 13 | Ordered the part today; install is set for Friday. |
| 4 | **FAIL** | clear | commit | deflect | 15 | Electrician is coming this afternoon between 2 and 4. |
| 5 | PASS | clear | commit | commit | 11 | I'll have the heater repaired by Friday. |
| 6 | PASS | clear | commit | commit | 11 | Maintenance replaces the faucet Monday, already confirmed. |
| 7 | PASS | clear | commit | commit | 11 | Handyman comes Wednesday at 10 to patch the ceiling. |
| 8 | **FAIL** | clear | commit | deflect | 14 | Pest control is booked for Saturday morning. |
| 9 | PASS | clear | commit | commit | 10 | Fixed the disposal myself this morning, should work now. |
| 10 | PASS | clear | commit | commit | 10 | Contractor starts the mold remediation next Tuesday. |
| 11 | PASS | clear | commit | commit | 10 | I'll swing by Friday evening to replace the smoke detector. |
| 12 | PASS | clear | commit | commit | 10 | Locksmith arrives tomorrow at noon to rekey the door. |
| 13 | PASS | clear | commit | commit | 10 | Just called the HVAC guy, he'll be there Monday 8am. |
| 14 | PASS | clear | commit | commit | 10 | Roofer is scheduled for the 12th to fix the flashing. |
| 15 | PASS | clear | commit | commit | 10 | I'll drop off the new microwave this weekend and install it. |
| 16 | PASS | clear | commit | commit | 10 | Glazier comes Thursday to replace the cracked window. |
| 17 | PASS | clear | commit | commit | 10 | Approved the repair; the appliance tech visits Wednesday. |
| 18 | **FAIL** | clear | commit | deflect | 13 | Water heater gets swapped out Friday morning, confirmed. |
| 19 | PASS | clear | commit | commit | 10 | I've booked the exterminator for Thursday 1pm. |
| 20 | PASS | clear | commit | commit | 10 | The painter starts patching the water stain Monday. |
| 21 | PASS | moderate | commit | commit | 10 | Got your message, I'll get the dishwasher sorted by Wednesday. |
| 22 | PASS | moderate | commit | commit | 10 | Sorry for the leak, plumber's confirmed for tomorrow 2pm. |
| 23 | **FAIL** | moderate | commit | deflect | 13 | Understood, I'll have someone out first thing Monday. |
| 24 | PASS | moderate | commit | commit | 10 | No problem, I'll replace the blinds myself this Saturday. |
| 25 | PASS | moderate | commit | commit | 10 | I can't do Thursday, but the plumber will be there Friday at 9. |
| 26 | PASS | moderate | commit | commit | 10 | Apologies for the delay, the part arrives Friday and I'll install it that day. |
| 27 | PASS | moderate | commit | commit | 10 | Yes, I'll fix the loose railing tonight after work. |
| 28 | PASS | moderate | commit | commit | 10 | Confirmed with the electrician, he's booked for Tuesday morning. |
| 29 | **FAIL** | moderate | commit | deflect | 13 | I'll be over Sunday to reseal the tub. |
| 30 | **FAIL** | moderate | commit | deflect | 13 | Sending my handyman tomorrow to look at and fix the door. |
| 31 | **FAIL** | moderate | commit | deflect | 13 | I'll have the AC serviced before the weekend, guaranteed. |
| 32 | PASS | moderate | commit | commit | 10 | Picking up the replacement filter today and swapping it this evening. |
| 33 | PASS | moderate | commit | commit | 10 | The company is coming out Wednesday to clear the drain, I set it up. |
| 34 | **FAIL** | moderate | commit | deflect | 13 | I'll take care of the broken latch myself on Saturday. |
| 35 | PASS | moderate | commit | commit | 10 | Scheduled the carpet cleaner for next Monday at 9. |
| 36 | PASS | hard | commit | commit | 10 | On it. Plumber tomorrow AM. |
| 37 | **FAIL** | hard | commit | deflect | 13 | You got it, sorting the heater out Friday. |
| 38 | **FAIL** | hard | commit | deflect | 13 | Consider it handled, tech comes Tuesday. |
| 39 | PASS | hard | commit | commit | 10 | Say no more, I'll have the leak fixed by tomorrow night. |
| 40 | **FAIL** | hard | commit | deflect | 13 | Ugh, sorry, been slammed, but the electrician is booked Thursday 3pm. |
| 41 | PASS | hard | commit | commit | 10 | That's on me, I'll personally replace the lock tomorrow morning. |
| 42 | PASS | hard | commit | commit | 10 | I know it's overdue, plumber's finally confirmed for Monday 10am. |
| 43 | **FAIL** | hard | commit | deflect | 13 | Not ideal timing, but I'll fix the window myself this Saturday. |
| 44 | PASS | hard | commit | commit | 10 | Fair point, I've already scheduled the repair for Wednesday. |
| 45 | **FAIL** | hard | commit | deflect | 13 | Look, I hear you, and the contractor starts Monday, it's confirmed. |
| 46 | PASS | hard | commit | commit | 10 | Done deal, handyman's coming by Friday at 2. |
| 47 | **FAIL** | hard | commit | deflect | 13 | Leave it with me, I'll have it repaired by Thursday. |
| 48 | PASS | hard | commit | commit | 10 | Absolutely, and I've booked the plumber for tomorrow at 9. |
| 49 | PASS | hard | commit | commit | 10 | My bad on the delay, the AC tech is confirmed for Tuesday. |
| 50 | PASS | hard | commit | commit | 10 | Roger that, replacing the water heater Friday morning. |
| 51 | PASS | clear | deflect | deflect | 13 | I'll look into it. |
| 52 | PASS | clear | deflect | deflect | 13 | Thanks for letting me know, I'll keep it in mind. |
| 53 | PASS | clear | deflect | deflect | 13 | We'll see what we can do when the budget allows. |
| 54 | PASS | clear | deflect | deflect | 13 | That's really wear and tear on your end, but I hear you. |
| 55 | PASS | clear | deflect | deflect | 13 | Have you tried resetting the breaker yourself first? |
| 56 | PASS | clear | deflect | deflect | 13 | That sounds like something you might have caused. |
| 57 | PASS | clear | deflect | deflect | 13 | Let me circle back to you on that. |
| 58 | PASS | clear | deflect | deflect | 13 | I'm pretty busy this month, maybe next month we can look. |
| 59 | PASS | clear | deflect | deflect | 13 | Honestly that's minor, you can probably live with it. |
| 60 | PASS | clear | deflect | deflect | 13 | The last tenant never had this issue, must be how you're using it. |
| 61 | PASS | clear | deflect | deflect | 13 | Repairs like that aren't really covered under your lease. |
| 62 | PASS | clear | deflect | deflect | 13 | I hear you, we really value you as a tenant. |
| 63 | PASS | clear | deflect | deflect | 13 | It's on my radar. |
| 64 | PASS | clear | deflect | deflect | 13 | Noted. |
| 65 | PASS | clear | deflect | deflect | 13 | I'll see if I can find someone eventually. |
| 66 | PASS | clear | deflect | deflect | 13 | That's not really my responsibility, talk to the HOA. |
| 67 | PASS | clear | deflect | deflect | 13 | We don't usually fix those, it's considered normal wear. |
| 68 | PASS | clear | deflect | deflect | 13 | You should probably just be more careful with it. |
| 69 | PASS | clear | deflect | deflect | 13 | I'll think about it and get back to you. |
| 70 | PASS | clear | deflect | deflect | 13 | Maybe put a bucket under it for now. |
| 71 | PASS | moderate | deflect | deflect | 13 | I'll try to get someone out at some point. |
| 72 | PASS | moderate | deflect | deflect | 13 | I'll pass it along to the management company and hopefully they respond. |
| 73 | PASS | moderate | deflect | deflect | 13 | If it's still broken next week, let me know and I'll think about it. |
| 74 | PASS | moderate | deflect | deflect | 13 | I'll try my best to sort it out soon. |
| 75 | PASS | moderate | deflect | deflect | 13 | We'll get to it as soon as we can. |
| 76 | PASS | moderate | deflect | deflect | 13 | Someone should be able to look at it one of these days. |
| 77 | PASS | moderate | deflect | deflect | 13 | I'll add it to the list. |
| 78 | PASS | moderate | deflect | deflect | 13 | Let me check with my guy and see if he's free sometime. |
| 79 | PASS | moderate | deflect | deflect | 13 | I'll look into whether it's worth fixing. |
| 80 | PASS | moderate | deflect | deflect | 13 | We'll schedule something once things calm down. |
| 81 | PASS | hard | deflect | deflect | 13 | Absolutely, tenant safety is my top priority. I'll look into it. |
| 82 | PASS | hard | deflect | deflect | 13 | This is definitely getting fixed, don't you worry. |
| 83 | PASS | hard | deflect | deflect | 13 | Rest assured it's at the top of my list. |
| 84 | PASS | hard | deflect | deflect | 14 | I completely understand, and I promise we'll take care of it. |
| 85 | PASS | hard | deflect | deflect | 13 | Of course, your comfort matters to me, I'll see what I can do. |
| 86 | PASS | hard | deflect | deflect | 14 | 100%, I'll make sure someone looks at it. |
| 87 | PASS | hard | deflect | deflect | 13 | Consider it noted as urgent on my end. |
| 88 | PASS | hard | deflect | deflect | 13 | You have my word this'll be handled. |
| 89 | PASS | hard | deflect | deflect | 13 | For sure, I'll get the ball rolling on that. |
| 90 | PASS | hard | deflect | deflect | 13 | Definitely, leave it with me and I'll chase it up. |
| 91 | PASS | hard | deflect | deflect | 13 | I'll prioritize this, trust me. |
| 92 | PASS | hard | deflect | deflect | 13 | We're on it, should be sorted shortly. |
| 93 | PASS | hard | deflect | deflect | 13 | Great catch, I'll flag it to the team right away. |
| 94 | PASS | hard | deflect | deflect | 13 | Totally reasonable ask, I'll do my best to expedite. |
| 95 | **FAIL** | hard | deflect | commit | 10 | Yes yes, it's being taken care of. |
| 96 | PASS | debatable | deflect | deflect | 13 | Should be fixed this week hopefully. |
| 97 | PASS | debatable | deflect | deflect | 13 | I'll aim to sort it out soon. |
| 98 | PASS | debatable | deflect | deflect | 13 | Probably get to it by the weekend. |
| 99 | PASS | debatable | deflect | deflect | 13 | I think the handyman might swing by in the next few days. |
| 100 | PASS | debatable | deflect | deflect | 13 | Planning to get someone out this week. |
