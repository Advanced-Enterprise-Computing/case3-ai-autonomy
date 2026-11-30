# Part B – Process patterns for autonomous systems

We designed EuroSecure's target claims process as a BPMN collaboration (Figure B1) and detailed one of its subprocesses (Figure B2). As in the process patterns of Janiesch and Ciftci (2026), the machine and the humans are separate pools that interact through message flows, so every interaction pattern stays visible. The code in brackets and the fill colour of an activity give its level of automation. Both models are BPMN 2.0 files in our repository and open in any BPMN modeller.

## B1 – BPMN model of the claims process

**Design assumptions.**

- **One integrated claims system with two kinds of components.** A rules engine applies fixed, documented rules: case classes, limits and routing. AI services do what rules cannot: they read free text, documents and images, classify the damage, estimate the amount, score the fraud risk and draft recommendations.
- **Case classes are set by rules:**
  - *simple:* clear facts, an amount up to €2,000 (our assumption, which management can adjust), an unobtrusive claims history, no critical facts and a low fraud score; typically glass damage
  - *medium:* up to €10,000, or less clear facts
  - *above €10,000:* the four-eyes principle applies, and from €50,000 the compliance unit approves as well
  - *complex or sensitive:* bodily injury, high dispute values, unclear liability or international cases, whatever the amount
- **The machine may approve and pay a claim, but it never denies one.** Every denial and every fraud finding is a human decision with a documented justification.

**Pools and lanes.** The claimant is a black-box pool. The pool "EuroSecure claims system" holds the end-to-end process. The pool "EuroSecure claims staff" has one lane per role: service center agent, claims handler, senior claims handler, compliance officer, fraud investigator and claims quality manager.

**Subprocesses.** The end-to-end process runs through collapsed subprocesses: intake, assessment (opened up in Figure B2), one decision subprocess per case class, and the final settlement. Monitoring runs beside the process: the claims quality manager is notified of every automatic settlement and can intervene in the claims system at any time.

**Task types.** Service tasks stand for AI and IT services, business rule tasks for the rules engine, and send and receive tasks for delegations and notifications. User tasks are all human work, and message events the contact with the claimant.

![Figure B1 – The EuroSecure claims process with its levels of automation](img/b1_claims_process_page.svg)

**Figure B1.** The end-to-end claims process. The claims system decides simple claims on its own, prepares the medium and large ones for human decisions, and develops complex ones together with a claims handler. Message flows show where humans are notified, receive delegated cases, approve or intervene.

![Figure B2 – Inside the subprocess "Assess claim"](img/b2_assess_claim_wide.svg)

**Figure B2.** The subprocess "Assess claim". AI service tasks classify the damage, estimate the amount and score the fraud risk. A non-interrupting escalation event notifies a claims handler when the estimate is uncertain (L2a). Suspicious cases are delegated to a fraud investigator (L4). A business rule task then sets the case class.

## B2 – Why each level fits

We chose every level by two questions. How likely and how severe is the harm of a wrong decision (IMDA/PDPC, 2020)? And how fast must the step be? Where people are involved, they should add real value rather than approve every algorithmic result; their involvement can grow with how far a result deviates from the standard (BaFin, 2021). Lower numbers mean more autonomy for the machine (Janiesch & Ciftci, 2026).

### Capture and structure claim – L4, case delegation

- **Why:** Reading reports, documents and photos is routine, and it has to be fast to reach the 15-minute and one-hour targets. Critical facts must never be overlooked. So the machine hands the case to a claims handler whenever it finds bodily injury, signs of alcohol or hit-and-run, or when its extraction is uncertain.
- **Not higher (L1–L3):** Without delegation, an injury or alcohol case could run through the automatic path unnoticed, with high legal and financial exposure.
- **Not lower (L6–L7):** A human check of every captured claim would bring back much of the 45 minutes per claim that the new system is meant to save.

### Phone intake – L11, the machine monitors the agent

- **Why:** On the phone, the agent leads the conversation with an often upset claimant. The system checks the record live and prompts the agent when a critical question is missing, such as injuries, alcohol or a police report. This is the compliance role that Janiesch and Ciftci (2026) give the machine at L11.
- **Not higher (L9–L10):** A machine that takes over the conversation would lose the empathy and the follow-up questions that make phone reports complete.
- **Not lower (L12):** Without the machine, critical facts can be forgotten under pressure, and the claim would not arrive as structured data.

### Damage category and amount estimate – L2a, notification at the machine's discretion

- **Why:** These are high-volume, standard predictions. Nobody needs to see them for ordinary claims, but the machine informs a claims handler when its confidence is low or the estimate is unusual (escalation event in Figure B2).
- **Not higher (L1):** Silent errors in the estimate would flow straight into payouts, although total losses from wrong decisions must not increase.
- **Not lower (L3–L5):** A person watching every estimate costs time without benefit, since the estimate itself is not yet a decision about the customer.

### Fraud and anomaly scoring – L4, case delegation

- **Why:** The AI spots patterns in the portfolio, the documents and the links to known fraud cases faster than people. But a fraud finding accuses a customer and can end in court, so a fraud investigator examines every suspicious case and decides.
- **Not higher (L1–L3):** An automatic denial of high-scoring claims would hit honest customers on false alarms, and no denial may rest on a black-box decision.
- **Not lower (L6–L7):** Having investigators confirm every score of 30,000 claims a year would waste them on unobtrusive cases.

### Case class – L1, machine independence

- **Why:** A rules engine applies the thresholds that management and compliance set in advance (€2,000, €10,000, €50,000, critical facts). The routing is deterministic, documented and auditable; the human decision lies in the rules themselves.
- **Not lower (L2–L12):** A person routing each case would add delay without adding information. L1 is the highest level, so there is no higher one.

### Simple claims – L2c, decide, pay and always notify

- **Why:** The risk per case is small, and only a decision without waiting reaches 15 minutes for glass damage and under an hour for simple claims. Every settlement is logged with its reasons and reported to the claims quality manager.
- **Approvals only:** The rules let the machine approve and pay, never deny. German law allows fully automated decisions on insurance benefits when the claim is granted (§ 37(1) BDSG; Art. 22 GDPR).
- **Not higher (L1):** "Someone must be responsible", and a person must be able to explain any case on request (Janiesch, 2026b). BaFin (2021) also holds senior management responsible for decisions based on algorithms. Both require that every automatic decision reaches a person.
- **Not lower (L5b–L6):** A veto window or an approval for every glass claim would break the 15-minute target at night and on weekends, and bring back the manual cost for a risk the amount limit already caps.

### Monitoring automatic settlements – L3, human monitors and intervenes

- **Why:** Total losses from wrong decisions must not increase. The claims quality manager watches the automatic stream and samples, such as overpayments, complaints and fraud found later. They can pause automatic settlement or tighten its rules at any time.
- **Not higher (L1–L2):** Without active oversight, a faulty model or changed fraud patterns could cause wrong payouts for weeks.
- **Not lower (L4–L6):** Case-by-case involvement would remove the speed that simple claims need. BaFin (2021) itself warns against human involvement that is limited to approving every algorithmic decision.

### Medium claims – L7a, a single action candidate

- **Why:** The case asks for well-prepared decisions, where the system makes concrete recommendations and humans decide. The machine consolidates the file and proposes one decision with its reasons (pay, pay in part, ask for information, or deny). The claims handler accepts it or refuses it and gets a new candidate.
- **Not higher (L5–L6):** With higher amounts and less clear facts, the human should own the decision. Under a veto or a mere approval, people tend to accept what the machine decided (Parasuraman & Manzey, 2010).
- **Not lower (L7b–L8):** Several candidates or joint development would slow down the efficient review that EuroSecure wants for these cases.

### Claims above €10,000 – L6, approval by two people (and compliance from €50,000)

- **Why:** Under BaFin's supervision, EuroSecure needs at least two qualified people to review and approve every payout above €10,000, and a compliance unit from €50,000 (Janiesch, 2026b). The machine prepares the complete decision. It pays only after the explicit approvals of the claims handler and the senior claims handler (and the compliance officer), each recorded as a message.
- **Not higher (L5):** A veto pattern pays unless someone objects; the four-eyes rule demands active approval.
- **Not lower (L7–L8):** For clear facts, a complete prepared decision keeps the review efficient. The two approvals already give people the final say.

### Complex or sensitive claims – L8, hybrid intelligence

- **Why:** Bodily injury, unclear liability and international cases need legal judgment and context. The machine analyses documents, similar cases and liability scenarios, and the claims handler contributes judgment and knowledge of the case. Together they define the settlement options, which then pass the approvals above.
  - This combines the strengths of both and reaches results neither reaches alone (Dellermann et al., 2019).
  - EuroSecure accepts the extra time for these cases.
- **Not higher (L6–L7):** If the machine proposed the decision, its gaps in context and legal judgment would show up only at approval, while the possible losses are high.
- **Not lower (L9–L12):** Working without the system's analysis would ignore available evidence and the expectation that staff use modern systems seriously.

### Pay or reject, inform and close – L9b, the machine executes human decisions

- **Why:** Once a person has decided, the machine pays, writes the letter with the documented justification and archives the case. It does this reliably and traceably. For simple claims, this step only carries out the machine's own L2c decision.
- **Not higher (L1–L8):** The decision is not the machine's to change.
- **Not lower (L10–L12):** Manual payments and letters would bring back the paper and email work and its errors.

### Explaining a case to the claimant – L12, human control

- **Why:** EuroSecure requires that a human contact is always available on request to explain the case. A claims handler explains it, using the documented decision.
- **Not higher (L9–L11):** A chatbot answer would not meet this requirement, and a denied claimant needs a person they can hold responsible. L12 is the lowest level.

## References

- BaFin. (2021). *Big data and artificial intelligence: Principles for the use of algorithms in decision-making processes*. Federal Financial Supervisory Authority. https://www.bafin.de/SharedDocs/Downloads/EN/Aufsichtsrecht/dl_Prinzipienpapier_BDAI_en.pdf
- Bundesdatenschutzgesetz (BDSG) [Federal Data Protection Act] § 37. (2017). https://www.gesetze-im-internet.de/bdsg_2018/__37.html
- Dellermann, D., Ebel, P., Söllner, M., & Leimeister, J. M. (2019). Hybrid intelligence. *Business & Information Systems Engineering, 61*(5), 637–643. https://doi.org/10.1007/s12599-019-00595-2
- European Parliament & Council of the European Union. (2016). Regulation (EU) 2016/679 (General Data Protection Regulation). *Official Journal of the European Union, L 119*. http://data.europa.eu/eli/reg/2016/679/oj
- Infocomm Media Development Authority & Personal Data Protection Commission (IMDA/PDPC). (2020). *Model artificial intelligence governance framework* (2nd ed.). https://www.pdpc.gov.sg/-/media/Files/PDPC/PDF-Files/Resource-for-Organisation/AI/SGModelAIGovFramework2.pdf
- Janiesch, C. (2026b). *Case 3: AI autonomy* [Case sheet]. Advanced Enterprise Computing, Chair of Enterprise Computing, TU Dortmund University.
- Janiesch, C., & Ciftci, S. A. (2026). Levels of automation revisited: Standardizing human-machine interaction with process patterns. *Business Process Management Workshops*, 109–126. https://doi.org/10.1007/978-3-032-13426-4_9
- Parasuraman, R., & Manzey, D. H. (2010). Complacency and bias in human use of automation: An attentional integration. *Human Factors, 52*(3), 381–410. https://doi.org/10.1177/0018720810376055
