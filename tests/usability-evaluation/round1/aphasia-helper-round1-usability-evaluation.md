# Aphasia Helper

## (Alternative) Usability Evaluation - Round 1

*Preliminary usability inspection using [Cognitive Walkthrough](https://www.nngroup.com/articles/cognitive-walkthroughs/) and [Nielsen's 10 Usability Heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/)*

## 1. Evaluation Context

The original evaluation plan for Aphasia Helper involved interviews and usability feedback from people with aphasia and relevant experts. These participants were not available during the current evaluation period. Therefore, the purpose of this Round 1 evaluation is not to replace target-user research permanently, but to **identify preliminary usability issues** that can be investigated and improved before direct user and expert evaluation becomes available.

The evaluation focuses on the current Aphasia Helper popup, particularly the process through which a user selects a simplification level and initiates webpage simplification. The current interface contains a three-position simplification slider, two document-style visual indicators, an Auto control, a Save pages control, and a primary Make easy action.

*Primary research question: Can a new user **understand how to select** an appropriate simplification level and **successfully initiate webpage simplification** using the current Aphasia Helper interface?*

## 2. Selection of Evaluation Method

Four methods provided by Nielsen Norman Group (NN/g) were reviewed: Cognitive Walkthrough, A/B Testing, Nielsen's 10 Usability Heuristics, and Usability Testing.

### 2.1 Cognitive Walkthrough - Primary Method

A Cognitive Walkthrough is a task-based usability inspection method used to evaluate whether a new user can learn how to complete a task through the interface.

For this project, the method is applied as:

Act as an evaluator, not as a person with aphasia

- Open the plugin and perform a realistic simplification task
- Walk through each interaction step
- Evaluate each step using **the four Cognitive Walkthrough questions**
- Record observable evidence and potential usability issues
- Identify what works well, what could be added, and what needs modification
- Develop preliminary recommendations for later user/expert validation

For each action, **the four Cognitive Walkthrough questions** are evaluated:

1. Will the user understand what they need to do at this point?
2. Will the user find the relevant control, button, or option?
3. Will the user understand what the control will do before using it?
4. After the action, will the user recognise that progress has been made?
   - Does the interface provide clear feedback that the action worked or the task is progressing?

### 2.2 Nielsen's 10 Usability Heuristics - Supporting Method

The heuristic framework provides general interaction-design principles against which the interface can be systematically inspected. Relevant principles include :

1. Visibility of System Status
2. Match Between the System and the Real World
3. User Control and Freedom
4. Consistency and Standards
5. Error Prevention
6. Recognition Rather than Recall
7. Flexibility and Efficiency of Use
8. Aesthetic and Minimalist Design
9. Help Users Recognize, Diagnose, and Recover from Errors
10. Help and Documentation.

### 2.3 A/B Testing - Not Appropriate for Round 1

A/B testing compares design variants using predefined behavioural outcome metrics and requires a suitable audience, controlled variation, sufficient observations, and statistical analysis.

The current project does not have an appropriate live aphasia-user sample or sufficient usage data. So A/B Testing - Not Appropriate for Round 1.

### 2.4 Usability Testing - Deferred to Round 2

Usability testing requires a facilitator, realistic tasks, and participants who are representative of the intended users. Since people with aphasia are currently unavailable, Round 1 should not be presented as target-user usability testing. Direct usability testing and expert review should instead be used later to validate, reject, or refine the preliminary findings

***Round 1 = structured usability inspection. Round 2 = target-user and expert validation.***

## 3. Actual Round 1 Evaluation

1. Open the plugin and perform a realistic simplification task

2. Walk through each interaction step

![Original](evidence/Original.png)

3. Record observable evidence and potential usability issues

![Result 1](evidence/result%201.png)

![Result 2](evidence/result%202.png)

![Result 3](evidence/result%203.png)

![Result 4](evidence/result%204.png)

![Result 5](evidence/result%205.png)

4. Evaluate each step using the four Cognitive Walkthrough questions

### 1. Will the user understand what they need to do at this point?

**Observation:** The popup presents the simplification control prominently, and after processing the page it clearly changes to a completed state.

However, the popup **do not provide explicit textual descriptions** explaining what the three slider positions represent.

**Conclusion : Unsuccess!** The overall simplification function is visually apparent, but **the intended meaning of the selected simplification level is not explicitly communicated.**

### 2. Will the user find the relevant control, button, or option?

**Observation:** The simplification slider is visually prominent near the centre of the popup. After simplification, the interface also presents a large “Show original” button and a separate refresh/reprocess control.

**Conclusion : Success!** The principal controls are **visually distinguishable and separated from secondary controls** such as Auto and Save pages.

### 3. Will the user understand what the control will do before using it?

**Observation:** Three selectable slider positions are visible, with document-style icons at the two ends, but there are **no explicit textual labels** describing the meaning or expected result of the three positions.

The popup includes a “Save pages” switch, but **no visible explanation describes what is saved, where it is stored, or what happens when the option is enabled.**

**Conclusion : Unsuccess!** The interface communicates that simplification can be adjusted, but **does not explicitly communicate how the three positions differ.** A first-time user may be unable to **predict the effect of selecting each position.** The label suggests that the feature saves something related to the page, but **its exact effect is not clear** from the interface alone.

### 4. After the action, will the user recognise that progress has been made?

**Observation:** The popup displays a large **checkmark** and the status “DONE!” after processing.

The primary action changes to “Show original”, providing additional evidence that the simplified version is currently being displayed.

The webpage itself visibly changes into a simplified presentation **with shorter statements, clearly separated content blocks, headings** such as “Word Meanings,” “Online Shopping Trends,” “Simple Shipping Solutions,” and “Business Tips,” together with prominent links and action buttons.

**Conclusion : Success!** The interface **provides clear visual feedback** that the simplification action has completed successfully.

## 5. Conclusion

### 1 ) What works well :

- The main controls are easy to locate and visually separated from secondary settings.
- The checkmark, “DONE!” status and “Show original” button clearly show that simplification has finished.
- The simplified page has visibly shorter text, clearer sections and more prominent actions.

### 2 ) What could be added :

- Add short labels to explain what each of the three slider positions means.
- Show the expected level of simplification before the user makes a selection.
- A short explanation for “Save pages”. The interface should explain what is being saved and what enabling the option does.

## 9. Limitations

This Round 1 evaluation was conducted as an interface inspection without direct participation from people with aphasia or relevant experts. Therefore, the findings identify potential usability issues, rather than proving how people with aphasia will actually understand or use Aphasia Helper.

The findings and recommendations should be validated with target users and experts before final design decisions are made..

## 10. Round 2 Validation

When access to people with aphasia and relevant experts becomes available, Round 2 should particularly validate the issues identified in Round 1, including whether users understand the three simplification levels and the purpose of controls such as “ Save pages ” and “ Auto ”.

Round 1 findings

→ Test with people with aphasia and relevant experts  
→ Observe actual difficulties and collect feedback  
→ Confirm, reject, or modify the preliminary findings  
→ Revise the design recommendations

## 11. References

Nielsen Norman Group. Cognitive Walkthroughs.  
https://www.nngroup.com/articles/cognitive-walkthroughs/

Nielsen Norman Group. A/B Testing.  
https://www.nngroup.com/articles/ab-testing/

Nielsen Norman Group. 10 Usability Heuristics for User Interface Design.  
https://www.nngroup.com/articles/ten-usability-heuristics/

Nielsen Norman Group. Usability Testing 101.  
https://www.nngroup.com/articles/usability-testing-101/
