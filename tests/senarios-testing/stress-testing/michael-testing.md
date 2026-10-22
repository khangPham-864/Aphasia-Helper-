# Stress Testing

## Edge Case Testing
### Description
The model will be tested by going to the page and attempting to simplify the content using the middle setting for level of simplification. The tester will observe the output and compare with the input and document any issues like missing information or for the more complex pages whether it worked at all.
- Long websites with a significant amount of text 
  - https://en.wikipedia.org/wiki/Australia
  - https://man7.org/linux/man-pages/man3/printf.3.html
- Websites with very little content
  - https://info.cern.ch/hypertext/WWW/TheProject.html
- Non-English page
  - https://www.lemonde.fr/?preferred_lang=fr
  - https://www3.nhk.or.jp/nhkworld/ja/
- Complex pages
  - https://docs.google.com/document/u/0/

### Results
| Date | Commit    | Model                     | Browser        |
| --- |-----------|---------------------------|----------------|
| 5th October 2026 | ff4b129   | Gemini 3.5 Flash Free API | Google Chrome Version 152.0.7977.76 (Official Build) (arm64) |


#### A significant amount of text
When I tested the Wikipedia page it instantly overran the free Gemini account quota, unfortunately because I don't have a pro account I cannot test it fully. Instead I decided to switch to the printf man page which also has a significant amount of text. For the printf page the system did a good job of retaining enough information while still simplifying the content. The links on the original page were also there on the simplified version and the date was correct as well.

#### Very little content
The resultant page was simplified and retained the correct links although if anything the simplified page was longer than the original because of the added explanation.

#### Non-English pages
When I tested the French news website the simplifier automatically translated the result to English. This is an issue and needs to be changed so that it retains the original language so that anyone can use the system. Interestingly when I tested with a Japanese news website it didn't automatically translate to English.

#### Complex Pages
For Google Docs I could see my documents but I could not click on them to edit, creating a new document simply took me back to the original page. There was also a glitch where some of the original UI was still there with the simplified page. ![Google Docs glitch](DocsGlitch.png)

## Summary and Actions
| Finding                                                | Severity | Action                                                                                                                                                                                                                                     |
|--------------------------------------------------------| --- |--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Large pages exceed the free API quota                  | High | Use a paid account for the final version and a page size limit with a useful error message                                                                                                                                                 |
| French was translated to English                       | High | Adjust the prompt to mention keeping the original language                                                                                                                                                                                 |
| Web apps like Google Docs broken                       | High | Stop users from trying to simplify pages like those with a simple block list                                                                                                                                                               |
| Short pages get longer                                 | Low | Add a part to the prompt saying not to add new information                                                                                                                                                                                 |
| Private information on websites is shared with the LLM | Medium | A paid account for Google Gemini significantly reduces the privacy risk as discussed in the automatic switching investigation. The dynamic websites which would be in the blocklist are usually the ones with the most private information |

