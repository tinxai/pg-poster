# PageGuide — presenter notes

## 30-second introduction

“AI browser assistants can give you an answer without making it easy to check. PageGuide connects the answer to evidence on the webpage. Find highlights evidence on the current page; Guide exposes evidence along a navigation trajectory. We evaluated human verification in a within-subject study with 92 participants. With grounding enabled, verification accuracy rose from 65% to 77%, and overall verification time fell from 73 to 67 seconds. Our main message is that evaluating interactive agents should include how well people can inspect and verify their outputs.”

## Two-minute walkthrough

1. **Point to the headline.** “The problem is the gap between receiving an answer and checking its evidence. Users may have to scan a dense webpage or reconstruct what the agent did.”
2. **Point to Find.** “For a question about a page, Find returns citations that reveal the supporting text or visual evidence. In this schematic, the stream name in the answer points to the supporting passage.”
3. **Point to Guide.** “For a task that needs navigation, Guide proposes one step at a time and captures supporting evidence. On a map, an element ID alone cannot describe the spatial relationship. Annotated screenshot regions can show the hall, the parking lot, and the route.”
4. **Point to the pipeline.** “We index page elements with IDs and geometry, route the request to Find or Guide, ground the output in text or screenshot evidence, and render the evidence through highlights and citations. Guide reads the updated page state after confirmed actions.”
5. **Point to the study.** “Each participant completed eight tasks across grounding on or off, Find or Guide, and text or visual evidence. Correct and incorrect responses were counterbalanced. We measured whether people could verify agent outputs, along with time, interaction effort, and perceptions.”
6. **Point to the results.** “Verification accuracy improved by 12 percentage points overall. The benefit appears in both Find and Guide. The overall time saving was six seconds, but it varies by task and answer correctness. These results support evidence interfaces as a useful dimension of agent evaluation.”

## Questions you may get

**Is 77% the model’s answer accuracy?**
No. It is the reported overall human verification accuracy in the grounded condition. The paper separately reports model final-answer accuracy of 0.70 for Find and 0.67 for Guide (Table 1). Keep these measures distinct.

**What exactly is the baseline?**
The study compares PageGuide with highlights and references enabled against the same system with those features disabled. It is not a controlled head-to-head user study against every commercial browser agent shown in the motivating examples.

**Does grounding improve the model itself?**
The controlled study supports a claim about users’ ability to verify outputs. Do not interpret the verification result as a measured improvement to the underlying model’s reasoning accuracy.

**Does the interface work only with HTML text?**
No. Textual evidence can be anchored to indexed page elements. For visual content or spatial relationships, an evidence annotator generates shapes on a screenshot crop. Citations expose the relevant evidence. See Sections 3.4–3.5.

**Is this an autonomous agent or a copilot?**
PageGuide is presented as a mixed-initiative copilot. Guide surfaces steps and evidence so users can inspect, confirm, reject, or intervene.

**Were the improvements statistically significant?**
The paper reports p < .01 for both overall accuracy and overall verification time. Accuracy uses a logistic mixed-effects model; time uses a linear mixed-effects model accounting for participant and item effects. The modeled time difference is 5.6 seconds; the headline displayed averages are 73 and 67 seconds. Do not assign the overall p-value to every subgroup.

**What are the limitations?**
Participants were students in a controlled lab, so generalization beyond this sample needs evaluation. Find highlights do not persist across page visits and may be numerous on dense pages. Time benefits vary; incorrect-answer verification did not become faster overall. Visible evidence can still be incomplete or wrong.

**How does this fit this workshop?**
It adds a human-centered evaluation question: can people locate the supporting evidence and judge whether the agent’s answer or trajectory is correct? This complements metrics such as autonomous task success, latency, and cost.

## Delivery tips

Start with the problem and ask visitors to imagine checking an answer on a long webpage. Spend most of the conversation on the two examples and the study comparison. Keep technical details for follow-up questions. Say “12 percentage points,” rather than “12 percent.” Keep a live demo ready if you have one; the poster diagrams are labeled schematics rather than product screenshots.
