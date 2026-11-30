# Designing human-AI autonomy

How much should an AI system decide on its own, and where must a person stay in charge? This project answers that question in two ways.

1. **Seven use cases, one for each level of automation.** They run from a chess tournament, where machines are banned during play, to real-time ad auctions, where no person can take part in a single decision. Each case explains who decides, who monitors, when a human or a machine steps in, and why the neighbouring level would fit worse.
2. **An insurance claims process, modelled in BPMN.** A mid-sized insurer handles about 30,000 car claims a year on paper and email. We design the digital target process and decide, step by step, how much autonomy the AI gets:
   - fast automatic payouts for clear glass damage
   - recommendations with a human decision for medium cases
   - four-eyes and compliance checks for large or sensitive claims

   The model uses the human-machine interaction patterns of Janiesch & Ciftci (2026) and shows the chosen level on every part of the process.

## Layout

| Path | Contents |
|---|---|
| `report/part_a.md`, `report/part_a1.md`, `report/part_a2.md` | Part A: the seven use cases |
| `report/part_b.md` | Part B: the claims process, its autonomy levels and why each one fits |
| `report/img/` | Figures, including the rendered BPMN model |
| `model/` | The BPMN 2.0 model, editable in Camunda Modeler or bpmn.io |
| `tools/report_pdf/` | Builds the report PDF from the Markdown files |
| `PROJECT.md` | Plan, roles and writing rules |
| `progress/` | One progress file per person |

## Team

| Name | GitHub |
|---|---|
| Mohamed Gomaa | [issamfarouk](https://github.com/issamfarouk) |
| Ahmed Farag | [AhmedWilly](https://github.com/AhmedWilly) |
| Ahmed Abdelrazek | [AhmedElngar](https://github.com/AhmedElngar) |
