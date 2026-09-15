# Level of Simplification
## Description
This feature would allow a user to select from three options for the level of simplification that the want the page to go to. The user interface design uses icons to show a page with many small lines on one side and a page with a few lines on the other rather than using text.

## Ethics
The level of simplification feature would allow our product to serve users of a varity of different levels. Everybody with aphasia experiences it differently and although unfortunately we can't make it perfect for everyone we can at least make it better. The other advantage of the level of simplification feature is that for someone with aphasia to recover it helps to have things to try reading that are around or slightly above your level. This feature would allow people to increase the complexity as they recover from aphasia which ideally should help the recovery process [1]. A risk of this feature is that someone could choose to stay permanently on the most simple setting because it is easier which may undermine their recovery process. A limitation of our design is that the highest complexity is around grade 6-8 level which is still fairly low, something we could consider is adding more levels in the future maybe having 5 instead of 3 to give the users more choice. 

## Security and Data Privacy
The feature doesn't require almost any data stored. The only additional thing is that cached pages would have a specific level of simplification and the program may save the last used level of simplification.

## Implementation
To implement it we first need to create a prompt for the simple, standard and complex level of simplification. The simple output should be around a grade 2-3 reading level, the standard around a grade 5 reading level and the complex around a grade 6-8 reading level. We have already created the slider design and icons for the UI so the major step would be having the frontend be able to communicate the level to the backend.

## Recommendation
The implementation in the code is fairly simple and the results from testing different prompts would be useful data regardless so this feature should be a high priority.

## Sources
- 1: Purdy et al. (2018) systematic review - This paper shows that hierarchical treatment, starting with simple tasks and then building up to harder ones, is an effective treatment for aphasia especially in mild to moderate cases.
