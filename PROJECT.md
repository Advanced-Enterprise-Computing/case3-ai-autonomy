# Project plan

## Deadline

The report is due on Moodle tonight, **Mon 30.11 at 24:00** ("Fällig: 01.12.2026, 00:00"). We don't present this case.

## Deliverables

- One PDF with all names and matriculation numbers on the front page. It's built with `tools/report_pdf/` and never committed.
- **Part A (A1):** seven use cases, A1a–A1g, one for each level of automation in the lecture (slide 21 of the AI agency lecture). Each has four points; point 4 has 2–3 sentences.
- **Part B:**
  - B1: a BPMN model of the insurer's claims process, with the autonomy level of each part visible.
  - B2: why each level fits, and why not a higher or a lower one.

## Roles and files (decided by Mohamed, team lead)

| Who | Part | File |
|---|---|---|
| Ahmed Abdelrazek | A1a–A1d: Machine-out-of-the-Loop, Machine-on-the-Loop, Machine-in-the-Loop, Hybrid Intelligence | `report/part_a1.md` |
| Ahmed Farag | A1e–A1g: Human-in-the-Loop, Human-on-the-Loop, Human-out-of-the-Loop | `report/part_a2.md` |
| Mohamed Gomaa | The Part A intro and overview table; Part B (BPMN model and justification); the PDF | `report/part_a.md`, `report/part_b.md`, `model/`, `report/img/` |

Only a file's owner edits it.

## Part A: the seven use cases

Seven different domains, so the levels can be compared side by side. Each brief below fixes the scenario, the roles, the timeline, the arguments and the neighbouring level, so the seven texts read as one design.

| Label | Level | Time | Use case | Domain | Neighbour in point 4 |
|---|---|---|---|---|---|
| A1a | Machine-out-of-the-Loop | ex-post | Classical chess tournament | Sports | Machine-on-the-Loop |
| A1b | Machine-on-the-Loop | ex-durante | Truck driving with driver-assistance systems | Mobility | Machine-in-the-Loop |
| A1c | Machine-in-the-Loop | ex-ante | Medication orders with decision support | Healthcare | Machine-on-the-Loop |
| A1d | Hybrid Intelligence | none | Generative design of an aircraft part | Manufacturing | Human-in-the-Loop |
| A1e | Human-in-the-Loop | ex-ante | Pre-screening job applications | HR | Human-on-the-Loop |
| A1f | Human-on-the-Loop | ex-durante | Algorithmic trading with a kill switch | Finance | Human-in-the-Loop |
| A1g | Human-out-of-the-Loop | ex-post | Real-time bidding for online ads | Marketing | Human-on-the-Loop |

### Format (the same for all seven)

- One section per use case, with this heading and these four bold labels:

```
## A1a – Machine-out-of-the-Loop: Classical chess tournament

**Scenario.** 3–4 sentences: the setting and goal, the human roles and the AI's role.

**Interaction pattern.** 3–5 sentences: who starts, what happens before, during and after the decision, who monitors or intervenes.

**Why this level.** 4–6 sentences built on the points in the brief (at least three of: technical design, governance and control, risk, goals, responsibility).

**Why not a neighboring level.** Exactly 2–3 sentences. Name the neighboring level.
```

- 230–320 words per use case.
- Use the level names exactly as in the lecture, and its time words: ex-ante (before), ex-durante (during), ex-post (after).
- Every fact must come from the brief or from the cited source. No invented numbers.
- Cite in APA style, e.g. (Kuperman et al., 2007). Cite laws by name and article, e.g. (Art. 22 GDPR).
- `report/part_a1.md` and `report/part_a2.md` have no `# Part A` heading; `report/part_a.md` holds the Part A intro.
- End each file with `## References`: one `- ` line per source cited, copied exactly from the list below.

### A1a – Machine-out-of-the-Loop: Classical chess tournament (sports)
- Setting and goal: a classical over-the-board chess tournament under FIDE rules (titles, rating points, prize money). The goal is a fair competition that measures the players' own skill.
- Roles: the players decide and act (choose and play every move). The arbiter enforces the rules in the hall. Chess engines are kept out of the game; they are used only after the games, by FIDE's fair-play screening.
- Timeline:
  - During the game, humans only: no "notes, sources of information or advice" (Art. 11.3.1), and no electronic device in the playing venue unless the arbiter approved it; a player who has one loses the game (Art. 11.3.2) (FIDE, 2023).
  - After the game (ex-post), the machine comes in: FIDE presumes cheating when a FIDE-approved statistical analysis of a player's moves (Prof. Regan's method) gives a z-score above an official threshold (FIDE, 2024). The analysis only flags; humans investigate and decide on sanctions.
- Points for "Why this level":
  - Technical design: no machine output reaches the decision, not even as a recommendation. The machine's only role is an ex-post check, which matches "ex-post" and "no machine" in the lecture's figure.
  - Governance and control: written rules ban machine help, the arbiter enforces them during play, and the Fair Play Regulations define the ex-post screening.
  - Goal: the competition exists to measure human performance. Any machine help would make the result worthless, unlike business processes, where speed or cost decide.
  - Responsibility: the player alone answers for every move; ex-post findings lead to decisions by people.
- Neighbor: Machine-on-the-Loop. An engine that watches the game and warns the player of a blunder during play would be a co-pilot that improves the moves. That is exactly what Art. 11.3.1 forbids, and the result would no longer show the player's skill.
- Sources: FIDE (2023), FIDE (2024).

### A1b – Machine-on-the-Loop: Truck driving with driver-assistance systems (mobility)
- Setting and goal: a logistics company runs heavy trucks on long-haul routes. The goal is on-time delivery without accidents caused by fatigue, distraction or drifting out of the lane.
- Roles: the professional driver decides and drives (speed, lane changes, braking). The machine is a set of driver-assistance systems: lane departure warning, advanced emergency braking, and driver drowsiness and attention warning. It is a co-pilot that watches the road and the driver.
- Timeline:
  - The driver starts every action.
  - During the drive (ex-durante), the machine monitors all the time. It warns when the truck leaves its lane or the driver gets drowsy, and in an emergency it brakes by itself if the driver doesn't react.
  - The driver can override it. The systems can only be switched off one at a time, by a sequence of actions, and are on again at every start (Art. 9(4) General Safety Regulation).
  - This is level 11 of Janiesch and Ciftci (2026): "H performs decision-making and corresponding actions, and M monitors and intervenes in emergencies".
- Points for "Why this level":
  - Technical design: the machine neither plans nor drives; it warns, like an instructor, and acts only in emergencies; the human can override it.
  - Governance: the EU General Safety Regulation requires lane departure warning and advanced emergency braking for trucks and buses (Art. 9(2)) and drowsiness and attention warning for all motor vehicles (Art. 6(1)); it applies from 6 July 2022 (Art. 19).
  - Risk: heavy vehicles and long shifts. Lapses happen during the drive, so the check has to happen during the drive.
  - Function allocation: Parasuraman et al. (2000) show that automation can be set at different levels for different functions (gathering and analysing information vs. deciding and acting). Here the monitoring is highly automated, while deciding and acting stay with the driver.
  - Responsibility: the driver stays legally responsible for driving.
- Neighbor: Machine-in-the-Loop (ex-ante machine authorization). If the machine had to approve each maneuver before it happens, driving in traffic would be impossible, because decisions take fractions of a second, and fatigue builds up during the drive, not before it.
- Sources: General Safety Regulation (European Parliament & Council, 2019), Parasuraman et al. (2000), Janiesch & Ciftci (2026).

### A1c – Machine-in-the-Loop: Medication orders with decision support (healthcare)
- Setting and goal: in a hospital, physicians order medication electronically (computerized provider order entry, CPOE). The goal is the right drug and dose for the right patient, without adverse drug events.
- Roles: the physician decides the therapy and writes the order. The machine is the clinical decision support in the order system: it checks each order for allergies, dose, duplicate therapy and drug-drug interactions (Kuperman et al., 2007). A pharmacist reviews orders that were overridden.
- Timeline:
  - The physician starts: chooses the drug and the dose.
  - Before the order is released (ex-ante), the machine checks it. If the check passes, the order goes to the pharmacy and the ward. If it finds a severe problem, such as a documented allergy or a dangerous dose, it stops the order until the physician changes it or overrides it with a documented reason.
  - After release, nurses give the drug; overrides are reviewed later.
- Points for "Why this level":
  - Technical design: the machine doesn't choose the therapy and proposes nothing on its own. It is a gate on the human's decision ("machine supervisor, machine authorization" in the lecture's figure). Overrides need a reason, and severe cases go to the pharmacist.
  - Governance: the hospital's drug committee decides which checks stop an order and which only warn; override logs are audited.
  - Risk: patient safety. An error has to be stopped before the drug reaches the patient, so the check must come before execution.
  - Goals: fewer adverse drug events without slowing down routine orders. Kuperman et al. (2007) recommend that only the most important alerts interrupt the physician, because too many alerts get ignored.
  - Responsibility: the physician stays responsible for the therapy; the check and every override are documented.
- Neighbor: Machine-on-the-Loop. A warning that comes while the drug is being given, or afterwards, is too late to prevent the harm the check exists for.
- Sources: Kuperman et al. (2007).

### A1d – Hybrid Intelligence: Generative design of an aircraft part (manufacturing)
- Setting and goal: an aerospace supplier designs a lightweight structural part, for example a bracket in the cabin, that will be 3D-printed. The goal is the lowest weight that still meets the loads, safety and certification rules, and can be manufactured.
- Roles: design engineers set goals and constraints and judge feasibility. A generative-design AI generates design candidates and evaluates them by simulation. A certification engineer signs off the final part.
- Timeline:
  - It's a loop, not a fixed order. Engineers set loads, material, keep-out zones and the manufacturing method. The AI generates candidates with their weight and strength. The engineers drop some, change constraints and combine ideas, and the AI generates again.
  - Human and machine define the candidates together. The engineer takes the final decision, and the machine does the detailed work (final geometry, simulation, print files).
  - This is level 8 of Janiesch and Ciftci (2026): "M and H collaboratively define action candidates and either M or H performs decision-making and executes the corresponding tasks". The lecture's figure gives this level no ex-ante/ex-durante/ex-post, because both work together the whole time ("machine colleague").
- Points for "Why this level":
  - Technical design: neither side proposes alone; the candidates come out of the loop. The AI searches a design space far too large for people, and the engineers add what the model doesn't know (assembly, inspection, certification).
  - Hybrid intelligence: humans and AI together reach results neither would reach alone, and they keep learning from each other (Dellermann et al., 2019). Seidel et al. (2019) describe design work with such autonomous tools as learning loops between designers and machine.
  - Risk: the part is safety-relevant, but tests and certification control that risk before it ever flies, so open co-creation is acceptable in the design phase.
  - Goals: innovation and weight savings, not throughput.
  - Responsibility: the engineering team and the certification engineer sign off the design.
- Neighbor: Human-in-the-Loop. If the AI produced one final design that the engineer only approves or rejects, constraints the model doesn't know (assembly, inspection, certification) would show up too late, and the engineer would become a rubber stamp.
- Sources: Dellermann et al. (2019), Seidel et al. (2019), Janiesch & Ciftci (2026).

### A1e – Human-in-the-Loop: Pre-screening job applications (HR)
- Setting and goal: a large company gets thousands of applications for its trainee programme. The goal is a fast and fair shortlist for interviews.
- Roles: an AI screening system reads and ranks the applications and proposes "invite" or "reject" for each, with its main reasons. A recruiter authorizes every proposal. Hiring managers run the interviews. You may mention that our Case 2 audit showed how a hiring model learns bias from past decisions.
- Timeline:
  - The machine starts: it scores each application and proposes a decision.
  - Before anything is sent to an applicant (ex-ante), a recruiter reviews the proposal and its reasons and approves, changes or rejects it.
  - Afterwards, HR checks the selection rates by group, for example with the Disparate Impact from Case 2.
  - This is level 6/7a of Janiesch and Ciftci (2026): the machine's decision is carried out only after the human's approval.
- Points for "Why this level":
  - Technical design: the machine recommends and the human authorizes; no rejection goes out automatically; the reasons shown make a real review possible.
  - Governance: the AI Act lists AI systems "intended to be used for the recruitment or selection of natural persons, in particular … to analyse and filter job applications" as high-risk (Annex III 4(a) AI Act). Art. 14(4) AI Act requires that the people overseeing such a system can monitor it, stay aware of automation bias, interpret its output and override it.
  - Law: under Art. 22(1) GDPR, applicants have the right not to be subject to a decision based solely on automated processing that significantly affects them.
  - Risk: discrimination, legal exposure, reputation.
  - Goals: the AI saves reading time, and the human keeps the decision fair and compliant.
  - Responsibility: the recruiter, and so the company, answers for every decision.
  - Caveat: people tend to over-trust automated advice (Parasuraman & Manzey, 2010), so recruiters need time and the reasons; otherwise the approval becomes a rubber stamp.
- Neighbor: Human-on-the-Loop. If rejections went out automatically unless a recruiter vetoed them in time, most applicants would get a decision based solely on automated processing, against Art. 22 GDPR, and under time pressure recruiters would let most proposals pass.
- Sources: AI Act (European Parliament & Council, 2024), GDPR (European Parliament & Council, 2016), Parasuraman & Manzey (2010), Janiesch & Ciftci (2026).

### A1f – Human-on-the-Loop: Algorithmic trading with a kill switch (finance)
- Setting and goal: an investment firm trades shares on European exchanges with an algorithm, for example to execute large client orders at good prices. The goal is speed and good prices within risk limits.
- Roles: the trading algorithm decides and sends orders by itself, many per second. The trader in charge of the algorithm and an independent risk control function watch it in real time and can stop it. Compliance reviews the trading afterwards.
- Timeline:
  - The machine starts and carries out every decision.
  - During trading (ex-durante), the humans watch dashboards and alerts. When something looks wrong, they pause the strategy or use the "kill functionality", which cancels all unexecuted orders at once.
  - Limits are set beforehand (pre-trade controls, Art. 15 RTS 6), but in the running process the human's role is the veto.
  - This is level 5a of Janiesch and Ciftci (2026): "M performs decision-making and corresponding actions until H vetoes against them".
- Points for "Why this level":
  - Technical design: the machine executes at machine speed, and the humans can stop it at any moment.
  - Governance: the EU rules for algorithmic trading (RTS 6, Delegated Regulation (EU) 2017/589) require a kill functionality to "cancel immediately, as an emergency measure, any or all of its unexecuted orders" (Art. 12), and real-time monitoring by the trader in charge and the risk management function, who must start remedial action where necessary (Art. 16).
  - Risk: very high financial impact within minutes. Knight Capital lost more than $460 million in the first 45 minutes after the market opened on 1 August 2012, and the SEC found its controls inadequate (U.S. Securities and Exchange Commission, 2013).
  - Goals: speed and profit; approving each order would make the strategy useless.
  - Responsibility: the firm must be able to tell which algorithm and which trader is responsible for each order (Art. 12(3) RTS 6).
- Neighbor: Human-in-the-Loop. Approving each order before it is sent is impossible at the speed of electronic markets and would defeat the purpose of the strategy.
- Sources: RTS 6 (European Commission, 2017), U.S. Securities and Exchange Commission (2013), Janiesch & Ciftci (2026).

### A1g – Human-out-of-the-Loop: Real-time bidding for online ads (marketing)
- Setting and goal: an online retailer buys display ads through real-time bidding (RTB). Every time a user opens a web page, an auction decides which ad is shown. The goal is to reach likely buyers at the lowest cost per sale within the campaign budget.
- Roles: the bidding algorithm decides for each ad impression whether and how much to bid, and places the bid. The campaign manager sets the budget, the target group and brand-safety rules beforehand, and reads the reports afterwards.
- Timeline:
  - The machine decides and acts alone, for every single impression. The whole auction takes less than 100 milliseconds (Wang et al., 2017), so no person can take part in a single decision.
  - People set the frame before the campaign (budget caps, targeting, excluded websites) and are informed afterwards (ex-post): daily reports, dashboards on request, and alerts when spending looks unusual.
  - These are levels 2a–2c of Janiesch and Ciftci (2026): the machine decides and acts, and notifies the human at its own discretion, on request, or at all times.
- Points for "Why this level":
  - Technical design: deciding and executing are fully automated; the humans receive notifications.
  - Governance: campaign rules (budget caps, blocklists) limit what the machine can do, and the reports allow audits.
  - Risk: a single decision is worth a fraction of a cent. Errors are capped by the budget and can be corrected for the next day.
  - Goals: efficiency at a volume no human team could handle.
  - Responsibility: the marketing team stays accountable for the campaign settings and the budget.
- Neighbor: Human-on-the-Loop. A human veto per bid is impossible, because the auction ends within milliseconds, and watching in real time would add cost without lowering a risk that the budget cap already limits.
- Sources: Wang et al. (2017), Janiesch & Ciftci (2026).

### References for Part A

- Dellermann, D., Ebel, P., Söllner, M., & Leimeister, J. M. (2019). Hybrid intelligence. *Business & Information Systems Engineering, 61*(5), 637–643. https://doi.org/10.1007/s12599-019-00595-2
- European Commission. (2017). Commission Delegated Regulation (EU) 2017/589 (RTS 6, organisational requirements for algorithmic trading). *Official Journal of the European Union, L 87*. http://data.europa.eu/eli/reg_del/2017/589/oj
- European Parliament & Council of the European Union. (2016). Regulation (EU) 2016/679 (General Data Protection Regulation). *Official Journal of the European Union, L 119*. http://data.europa.eu/eli/reg/2016/679/oj
- European Parliament & Council of the European Union. (2019). Regulation (EU) 2019/2144 (General Safety Regulation). *Official Journal of the European Union, L 325*. http://data.europa.eu/eli/reg/2019/2144/oj
- European Parliament & Council of the European Union. (2024). Regulation (EU) 2024/1689 (Artificial Intelligence Act). *Official Journal of the European Union, L 2024/1689*. http://data.europa.eu/eli/reg/2024/1689/oj
- FIDE. (2023). *FIDE Laws of Chess taking effect from 1 January 2023*. https://handbook.fide.com/chapter/E012023
- FIDE. (2024). *Fair play regulations*. https://handbook.fide.com/files/handbook/FPL_Regulations_2024.pdf
- Janiesch, C., & Ciftci, S. A. (2026). Levels of automation revisited: Standardizing human-machine interaction with process patterns. *Business Process Management Workshops*, 109–126. https://doi.org/10.1007/978-3-032-13426-4_9
- Kuperman, G. J., Bobb, A., Payne, T. H., Avery, A. J., Gandhi, T. K., Burns, G., Classen, D. C., & Bates, D. W. (2007). Medication-related clinical decision support in computerized provider order entry systems: A review. *Journal of the American Medical Informatics Association, 14*(1), 29–40. https://doi.org/10.1197/jamia.M2170
- Parasuraman, R., & Manzey, D. H. (2010). Complacency and bias in human use of automation: An attentional integration. *Human Factors, 52*(3), 381–410. https://doi.org/10.1177/0018720810376055
- Parasuraman, R., Sheridan, T. B., & Wickens, C. D. (2000). A model for types and levels of human interaction with automation. *IEEE Transactions on Systems, Man, and Cybernetics – Part A: Systems and Humans, 30*(3), 286–297. https://doi.org/10.1109/3468.844354
- Seidel, S., Berente, N., Lindberg, A., Lyytinen, K., & Nickerson, J. V. (2019). Autonomous tools and design. *Communications of the ACM, 62*(1), 50–57. https://doi.org/10.1145/3210753
- U.S. Securities and Exchange Commission. (2013, October 16). *SEC charges Knight Capital with violations of market access rule* [Press release]. https://www.sec.gov/newsroom/press-releases/2013-222
- Wang, J., Zhang, W., & Yuan, S. (2017). Display advertising with real-time bidding (RTB) and behavioural targeting. *Foundations and Trends in Information Retrieval, 11*(4–5), 297–435. https://doi.org/10.1561/1500000049

## Report PDF

From the repo folder, with the private `team.json` (names, matriculation numbers, emails) one folder up:

```bash
python3 tools/report_pdf/make_pdf.py --team ../team.json --out ../case3_report.pdf
```

The PDF stays outside the repo.

## Git

- `git pull` before you start. Write only in your own file, then commit and push on `main`.
- Course material (the case sheet, the slides) never goes into this repo.
