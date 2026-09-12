# Automatic Switching
## Description
This feature would allow users to have an automatic switching mode which would convert every page the user goes to without needing to press any buttons. It would be optional with a button on the popup UI.

## Ethics
A potential concern for an automatic mode is that for people with aphasia trying to read can help with recovery and a system which simplifies everything could impede and delay the recovery process. The counter is that for recovery the research says that the difficulty should be close to the person's current level of understanding so trying to read the very complex page may instead just cause the person to give up and not help at all and our potential level of simplification feature would be especially helpful here. Because we are planning on implementing an option to show the original page it means the user still has control that if a simplified page is missing important information then they can go back and look at the original. There is the privacy side in that it means that every page a user goes to is inserted into the system but the automatic feature is designed to be optional so a user can turn it off before going to a page and the system is designed to run locally on your computer as much as possible but the llm processing still happens remotely. The largest potential harm is the LLM simplifying information like medical details or a legal notice in a way that loses important meaning. Because it's automatic the user may not even consider double checking the original and even if they did try they may struggle to read the complex page.  

## Security and Data Privacy
The main security and privacy concern is that with the automatic mode every webpage the user visits will be read by the system and passed through to the LLM. The automatic system is designed to be voluntary to give users more control though. To meet the requirements of Australian Privacy Principle 8 [[2]](https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-8-app-8-cross-border-disclosure-of-personal-information) for a final product we would only use Google Gemini since on the paid tier data is not used for training or any other purposes whereas the free tier API does not have those guarantees[[3]](https://ai.google.dev/gemini-api/terms). The program meets the APP 6 [[4]](https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-6-app-6-use-or-disclosure-of-personal-information), because the data is only used for the simplification and nothing else and the paid tier means that Google doesn't use the data for anything more than necessary.

## Expert Discussion
I discussed this point with Peter Worthy and asked for his opinion on it, he said that he thought it was a good feature and that he knew people with aphasia who would want to have a feature like that. However he is just a single expert, it would be good to get feedback from multiple experts or even people who have aphasia.

## Implementation
Because this is a relatively simple feature only needing an additional button and no major backend changes it is relatively easy to implement and should not take much time.

## Recommendation
While there is a legitimate ethical concern the research shows that having the feature combined with a level of simplification control is the best option and our conversation with Peter confirms this. The feature should not be too difficult to implement and I recommend that we should do it.

## Sources
- 1: Purdy et al. (2018) systematic review - This paper shows that hierarchical treatment, starting with simple tasks and then building up to harder ones, is an effective treatment for aphasia especially in mild to moderate cases.
- 2: https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-8-app-8-cross-border-disclosure-of-personal-information
- 3: https://ai.google.dev/gemini-api/terms
- 4: https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-6-app-6-use-or-disclosure-of-personal-information
