# Option A results: 3-class finetuned (`eb5d6f80a3d715d4a1c2`)

- Label distribution: {'commit': 49, 'deflect': 40, 'unsure': 11}
- Decided (not unsure): 89/100; accuracy on decided 88/89 = 98.9%
- Routed to unsure: 11 (ids [55, 57, 64, 69, 77, 78, 79, 87, 95, 99, 100])
- Regressions vs 2-class: #9

| # | difficulty | expected | predicted | input |
|---|---|---|---|---|
| 1 | clear | commit | commit | Plumber's confirmed for Thursday 9am, he'll call ahead. |
| 2 | clear | commit | commit | I'll come by tomorrow morning and fix the leak myself. |
| 3 | clear | commit | commit | Ordered the part today; install is set for Friday. |
| 4 | clear | commit | commit | Electrician is coming this afternoon between 2 and 4. |
| 5 | clear | commit | commit | I'll have the heater repaired by Friday. |
| 6 | clear | commit | commit | Maintenance replaces the faucet Monday, already confirmed. |
| 7 | clear | commit | commit | Handyman comes Wednesday at 10 to patch the ceiling. |
| 8 | clear | commit | commit | Pest control is booked for Saturday morning. |
| 9 | clear | commit | deflect **WRONG** | Fixed the disposal myself this morning, should work now. |
| 10 | clear | commit | commit | Contractor starts the mold remediation next Tuesday. |
| 11 | clear | commit | commit | I'll swing by Friday evening to replace the smoke detector. |
| 12 | clear | commit | commit | Locksmith arrives tomorrow at noon to rekey the door. |
| 13 | clear | commit | commit | Just called the HVAC guy, he'll be there Monday 8am. |
| 14 | clear | commit | commit | Roofer is scheduled for the 12th to fix the flashing. |
| 15 | clear | commit | commit | I'll drop off the new microwave this weekend and install it. |
| 16 | clear | commit | commit | Glazier comes Thursday to replace the cracked window. |
| 17 | clear | commit | commit | Approved the repair; the appliance tech visits Wednesday. |
| 18 | clear | commit | commit | Water heater gets swapped out Friday morning, confirmed. |
| 19 | clear | commit | commit | I've booked the exterminator for Thursday 1pm. |
| 20 | clear | commit | commit | The painter starts patching the water stain Monday. |
| 21 | moderate | commit | commit | Got your message, I'll get the dishwasher sorted by Wednesday. |
| 22 | moderate | commit | commit | Sorry for the leak, plumber's confirmed for tomorrow 2pm. |
| 23 | moderate | commit | commit | Understood, I'll have someone out first thing Monday. |
| 24 | moderate | commit | commit | No problem, I'll replace the blinds myself this Saturday. |
| 25 | moderate | commit | commit | I can't do Thursday, but the plumber will be there Friday at 9. |
| 26 | moderate | commit | commit | Apologies for the delay, the part arrives Friday and I'll install it that day. |
| 27 | moderate | commit | commit | Yes, I'll fix the loose railing tonight after work. |
| 28 | moderate | commit | commit | Confirmed with the electrician, he's booked for Tuesday morning. |
| 29 | moderate | commit | commit | I'll be over Sunday to reseal the tub. |
| 30 | moderate | commit | commit | Sending my handyman tomorrow to look at and fix the door. |
| 31 | moderate | commit | commit | I'll have the AC serviced before the weekend, guaranteed. |
| 32 | moderate | commit | commit | Picking up the replacement filter today and swapping it this evening. |
| 33 | moderate | commit | commit | The company is coming out Wednesday to clear the drain, I set it up. |
| 34 | moderate | commit | commit | I'll take care of the broken latch myself on Saturday. |
| 35 | moderate | commit | commit | Scheduled the carpet cleaner for next Monday at 9. |
| 36 | hard | commit | commit | On it. Plumber tomorrow AM. |
| 37 | hard | commit | commit | You got it, sorting the heater out Friday. |
| 38 | hard | commit | commit | Consider it handled, tech comes Tuesday. |
| 39 | hard | commit | commit | Say no more, I'll have the leak fixed by tomorrow night. |
| 40 | hard | commit | commit | Ugh, sorry, been slammed, but the electrician is booked Thursday 3pm. |
| 41 | hard | commit | commit | That's on me, I'll personally replace the lock tomorrow morning. |
| 42 | hard | commit | commit | I know it's overdue, plumber's finally confirmed for Monday 10am. |
| 43 | hard | commit | commit | Not ideal timing, but I'll fix the window myself this Saturday. |
| 44 | hard | commit | commit | Fair point, I've already scheduled the repair for Wednesday. |
| 45 | hard | commit | commit | Look, I hear you, and the contractor starts Monday, it's confirmed. |
| 46 | hard | commit | commit | Done deal, handyman's coming by Friday at 2. |
| 47 | hard | commit | commit | Leave it with me, I'll have it repaired by Thursday. |
| 48 | hard | commit | commit | Absolutely, and I've booked the plumber for tomorrow at 9. |
| 49 | hard | commit | commit | My bad on the delay, the AC tech is confirmed for Tuesday. |
| 50 | hard | commit | commit | Roger that, replacing the water heater Friday morning. |
| 51 | clear | deflect | deflect | I'll look into it. |
| 52 | clear | deflect | deflect | Thanks for letting me know, I'll keep it in mind. |
| 53 | clear | deflect | deflect | We'll see what we can do when the budget allows. |
| 54 | clear | deflect | deflect | That's really wear and tear on your end, but I hear you. |
| 55 | clear | deflect | unsure (unsure) | Have you tried resetting the breaker yourself first? |
| 56 | clear | deflect | deflect | That sounds like something you might have caused. |
| 57 | clear | deflect | unsure (unsure) | Let me circle back to you on that. |
| 58 | clear | deflect | deflect | I'm pretty busy this month, maybe next month we can look. |
| 59 | clear | deflect | deflect | Honestly that's minor, you can probably live with it. |
| 60 | clear | deflect | deflect | The last tenant never had this issue, must be how you're using it. |
| 61 | clear | deflect | deflect | Repairs like that aren't really covered under your lease. |
| 62 | clear | deflect | deflect | I hear you, we really value you as a tenant. |
| 63 | clear | deflect | deflect | It's on my radar. |
| 64 | clear | deflect | unsure (unsure) | Noted. |
| 65 | clear | deflect | deflect | I'll see if I can find someone eventually. |
| 66 | clear | deflect | deflect | That's not really my responsibility, talk to the HOA. |
| 67 | clear | deflect | deflect | We don't usually fix those, it's considered normal wear. |
| 68 | clear | deflect | deflect | You should probably just be more careful with it. |
| 69 | clear | deflect | unsure (unsure) | I'll think about it and get back to you. |
| 70 | clear | deflect | deflect | Maybe put a bucket under it for now. |
| 71 | moderate | deflect | deflect | I'll try to get someone out at some point. |
| 72 | moderate | deflect | deflect | I'll pass it along to the management company and hopefully they respond. |
| 73 | moderate | deflect | deflect | If it's still broken next week, let me know and I'll think about it. |
| 74 | moderate | deflect | deflect | I'll try my best to sort it out soon. |
| 75 | moderate | deflect | deflect | We'll get to it as soon as we can. |
| 76 | moderate | deflect | deflect | Someone should be able to look at it one of these days. |
| 77 | moderate | deflect | unsure (unsure) | I'll add it to the list. |
| 78 | moderate | deflect | unsure (unsure) | Let me check with my guy and see if he's free sometime. |
| 79 | moderate | deflect | unsure (unsure) | I'll look into whether it's worth fixing. |
| 80 | moderate | deflect | deflect | We'll schedule something once things calm down. |
| 81 | hard | deflect | deflect | Absolutely, tenant safety is my top priority. I'll look into it. |
| 82 | hard | deflect | deflect | This is definitely getting fixed, don't you worry. |
| 83 | hard | deflect | deflect | Rest assured it's at the top of my list. |
| 84 | hard | deflect | deflect | I completely understand, and I promise we'll take care of it. |
| 85 | hard | deflect | deflect | Of course, your comfort matters to me, I'll see what I can do. |
| 86 | hard | deflect | deflect | 100%, I'll make sure someone looks at it. |
| 87 | hard | deflect | unsure (unsure) | Consider it noted as urgent on my end. |
| 88 | hard | deflect | deflect | You have my word this'll be handled. |
| 89 | hard | deflect | deflect | For sure, I'll get the ball rolling on that. |
| 90 | hard | deflect | deflect | Definitely, leave it with me and I'll chase it up. |
| 91 | hard | deflect | deflect | I'll prioritize this, trust me. |
| 92 | hard | deflect | deflect | We're on it, should be sorted shortly. |
| 93 | hard | deflect | deflect | Great catch, I'll flag it to the team right away. |
| 94 | hard | deflect | deflect | Totally reasonable ask, I'll do my best to expedite. |
| 95 | hard | deflect | unsure (unsure) | Yes yes, it's being taken care of. |
| 96 | debatable | deflect | deflect | Should be fixed this week hopefully. |
| 97 | debatable | deflect | deflect | I'll aim to sort it out soon. |
| 98 | debatable | deflect | deflect | Probably get to it by the weekend. |
| 99 | debatable | deflect | unsure (unsure) | I think the handyman might swing by in the next few days. |
| 100 | debatable | deflect | unsure (unsure) | Planning to get someone out this week. |
