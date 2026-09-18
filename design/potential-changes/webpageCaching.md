# Webpage Caching
## Description
This feature would automatically cache websites the users access allowing for faster response times because it can take a couple of minutes for the LLM to respond normally. The simplified website would be cached, ideally not the original page.

## Ethics
The major ethical concern here is privacy both in potentially tracking the frequency of accessing webpages and in downloading webpages. The LRU cache would help reduce the privacy risk because older webpages would be automatically removed rather than building up slowly on the user's computer. The major potential harm is that the data stored in the cache may actually be more revealing than a browser history. Another potential harm is that the cache may store outdated information like an appointment from a week ago or outdated medical information.

## Security and Data Privacy
To meet the Australian Privacy Principle 11 [[1]](https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-11-app-11-security-of-personal-information), we only store the cached data locally on the computer, we could also consider encrypting the data while stored but that may be a later feature. To meet the APP 6 requirement [[2]](https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-6-app-6-use-or-disclosure-of-personal-information) we should disclose that webpages visited may be cached and potentially give users an option to disable it.

## Implementation
Two major implementation issues are having to create a whole local database system for storing the html and associated files. Another issue is the size, we would need to download not just the website but all the webpages. If the average webpage is 2.5MB[[3]](https://unlighthouse.dev/tools/page-size) (although usually smaller after simplifying) and if a user goes to 1000 then we could require as much 2.5GB of storage. A potential way to manage this would be a LRU cache to only store maybe 100 webpages. Another potential issue is webpages which are change each time you visit like the google docs website. We would have to track which websites are dynamic like that by storing the original html to compare to or another more basic solution is that the user should just resimplify the page if they think it is dynamic. We have implemented it so that the uesr has control over whether they want caching to even be enabled for privacy.

## Recommendation
This is a feasible feature but would be large and require significant time and planning and should be allocated as a potential future goal. A stepping stone could be to implement the cache without worrying about dynamic pages and leave it to the user to simplify them.

## Sources
- 1: https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-11-app-11-security-of-personal-information
- 2: https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-6-app-6-use-or-disclosure-of-personal-information
- 3: https://unlighthouse.dev/tools/page-size