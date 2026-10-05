# Team Meeting Notes
**Date:** September 25, 2026 

## Main discussion points: 

### 1. Current Issues & Bugs
* The system returns a 503 error (high server load or unavailable) during peak hours when using the free model. 
* The team suggested updating this error message to something more user-friendly, like "cannot connect, please try again later". 
* There is an active bug where users are unable to switch simplification levels once the page has been saved to the cache. 
* The auto mode is currently turned off by default, which prevents the page from rendering automatically. 

### 2. UI/UX Improvements
* Following the tutor's advice, descriptions or hover popups need to be added to the toggle buttons so users clearly understand their functions. 
* More space needs to be allocated for text in the side panel to prevent it from looking visually cluttered. 
* Prompt formatting must be kept consistent across all levels, and these updates need to be pushed to GitHub. 
* To help users focus and understand their next steps, the simplification level UI should be merged from two lists into a single list (using boxes arranged from left to right). 
* Click feedback and pop-up explanations should be implemented for features that users might not intuitively understand. 

### 3. User Interviews & Testing
* User interviews will be conducted next week, with a plan to invite 3 to 5 students to participate. 
* The interviews will be divided into three parts:
  * **Part 1:** Will test whether users can naturally understand the popups and functions without any prior instructions. 
  * **Part 2:** Will evaluate the content layout and simplification levels. 
  * **Part 3:** Will serve as the interview conclusion and summary. 
* Ethan and the team will need to finish testing the system and fix the prompts before the actual interviews take place. 

### 4. Technical Tasks & Next Steps
* The cache time setting in `background.js` needs to be increased to 7 days. 
* The team will start developing the AI switching feature, which includes building the settings page and the underlying logic. 
* Bug fixing (such as resolving page navigation issues) will be an ongoing task until the end of the semester.