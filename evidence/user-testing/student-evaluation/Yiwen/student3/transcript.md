All right, let's see. Okay, um, thanks for having time for this. We're testing a browser extension called Aphasia Helper for our DECO3801 project. We are testing the tool, so there are no wrong answers. It only takes about 10 minutes. I'd like to record the screen and audio as evidence for our course. The recording is only seen by our team and course staff. Your name isn't used, and it's only used for these projects. You can skip any question or stop at any time and ask us to delete the recording. As you go, please think aloud. Say what you're looking at and what you expect to happen. Are you happy to continue?
Yes, I'm ready.
Okay, do you consent to be recorded?
Yes.
Okay, I'm going to ask you some background questions first. So you are studying, or are you working?
I'm a 3rd-year Software Engineering student.
Okay. How often do you use browser extensions?
I use them every day. I'm a heavy user, I have plenty installed on Chrome.
Have you ever used any tool that simplifies or reads out web pages before?
No, I haven't.
Do you have any experience with aphasia or accessibility?
No, I don't.
All right, so here is our prototype. Look into it, and don't click anything yet, just look. So, first question is, what do you think this tool does?
I think it's an AI-powered tool used to summarize long articles.
What do you notice about the slider? What do you think the slider does?
I think it controls the length of the generated summary. Like, whether you want a short summary or a detailed one.
So what do you think the icons next to the slider mean?
It looks like switching between a long, detailed document on the left and a short, summarized document on the right.
Okay, what do you think this Auto button does?
Whenever you open a page, it automatically applies these summary settings to it.
What about Save pages?
It probably saves the shortened content to your history, so when you reopen the page, it remains simplified.
And what about Make easy?
It runs the summarization script. It makes the text shorter based on what you picked.
All right, cool. So now I'm gonna ask you to do some tasks. Don't worry if you do something wrong. Just explore it. First task, make this page easier to read.
Okay, I'll just click Make easy.
Good. Now, try to make it as simple as it can go.
I'll drag this slider to the right and hit Make easy again.
Great. Now, go back to the original page.
I'll just pull the slider all the way to the far left and click the button. 
Right, good. Now make the extension stop saving the pages you visit.
I'll flip this Save pages toggle off.
Okay, now make the page simple again, and find the link to snprintf(3).
Okay, setting it back... scrolling to the bottom... yep, here's the link.
Okay, so after all the tests, what do you think the Auto button does now?
I still think it automatically applies the settings.
Was anything in the popup confusing or surprising?
I was a bit unsure what the default middle position of the slider meant initially. Like, is the page already slightly simplified, or is that the original state?
All right, now we're going to compare the three levels. So this is Level 3. On a scale of 1 to 5, where 1 is very hard and 5 is very easy, how easy is this version to read?
I'd give this a 5. It's very clean and easy to read.
Okay, let's look at Level 1.
I'd give this a 2. It's too dense.
And Level 2?
A 3. It's a good balance.
All right, looking at the simplest level, where does printf() send its output by default?
Standard output.
And the page warns about writing printf(foo). Why is that risky?
If it's user input, it might contain a percentage sign which could write to memory and cause a security hole. Actually, I'm glad the 'Bugs' warning section was retained even in this simplified view.
Could you tell the three levels apart?
Yes, definitely. Level 3 heavily modifies the text, while Level 2 retains a bit more of the original structure.
Which level would you choose for yourself and why?
Level 2. Even though Level 3 is the easiest to read, it omits some technical context. As an IT student, I'd be afraid of missing crucial parameter explanations in Level 3.
What was the most confusing part of Aphasia Helper?
The slider. Without text labels, it relies heavily on interpreting the icons. The middle default position is just a bit ambiguous when you first open it.
What was the most useful part?
The speed. It saves a lot of time and makes dense documentation highly readable instantly.
If you could change one thing in the popup or the simplified page, what would it be?
Add three small text labels, like Low, Med, High, above or below the slider. Relying purely on the document icons is slightly abstract for first-time users.
All right, thank you for your participation in this interview. We really appreciate it.