# Description
Many types of aphasia but the general symptoms are speaking in short, incomplete or sentences that don’t make sense. Being unable to find words or using unrecognisable words. Being unable to understand conversations or writing. The most common cause is a stroke but other brain damage, tumours or infections can also cause aphasia. 

How can we design a user interface that is easier for them to understand/read - what elements are the hardest to understand vs easiest

Overall, the UK Stroke Association recommend these steps to follow when making aphasia-friendly materials:

- Step 1: A short message - cull parts that are unnecessary
- Step 2: Clear sentences - can be done with llm
- Step 3: Easy words - can be done with llm
- Step 4: Good layout - minimalist layout with larger text

When making a presentation or document, be consistent. Use the same fonts, sizing, style of graphics etc

- Convey your message with short words, phrases, sentences, and paragraphs
- The UK Stroke Association recommend using about five words in a sentence 
- Minimize the use of complex sentences or vocabulary (98) 
- Only include one idea per sentence (99) 
- Use straightforward / plain speaking language, that gets straight to the point (69,100,101) and keep to the point (78) 
- Word frequency (i.e., how frequently a word is used) influences sentence reading performance (102). Therefore, use more commonly used words 
- Use highly imageable words (96) (i.e., words that are easier to evoke a clear image in a person’s mind). More imageable words can also help you pick a picture to support comprehension 
- Avoid metaphors and abstract language (98) 
- Do not use jargon (101) or acronyms 
- Use whole words, rather than slang or abbreviations. 
- Provide a glossary of any terms that a person may not be familiar with (103) and this is best placed at the beginning of the document (104) 
- Try to reduce the use of pronouns in sentences e.g., in a leaflet instead of saying ‘We have funding’, be explicit and indicate who has the resource e.g. ‘The council has funding’ (78)


## Sources
- https://www.nidcd.nih.gov/health/aphasia 
- https://www.mayoclinic.org/diseases-conditions/aphasia/symptoms-causes/syc-20369518 
- https://stroke-trials-cre.org.au/wp-content/uploads/2024/09/Developing-resources-.pdf 
- https://pubmed.ncbi.nlm.nih.gov/35905771/ 


## Potential LLM prompt
The prompt is based on the information in the stroke resources report.

- given the attached html convert it to an aphasia friendly form using these rules, your response should be only html,
- Use short words, short sentences (aim for ~5 words per sentence), and short paragraphs.
- Express only one idea per sentence avoid complex or compound sentence structures.
- Write in plain, direct language that gets straight to the point.
- Prefer common, high-frequency words over rare or technical ones.
- Choose concrete, highly imageable words ones that easily bring a clear mental picture over abstract ones.
- Avoid metaphors, idioms, and other abstract/figurative language.
- Do not use jargon or acronyms.
- Spell out whole words; avoid slang and abbreviations.
- If an unfamiliar term is unavoidable, define it in a short glossary placed at the start of the content.
- Avoid pronouns where the referent isn't obvious name the actor explicitly (e.g., "The council has funding" instead of "We have funding").
- feel free to add images and icons wherever reasonable 


## Competitors
Helperbird - a more general accessibility extension for chrome, has simplification and summarising features but they are locked behind a paywall, The design uses large icons and clear text with a sans serif font.

## Testing
For testing the report mentions the Flesch-Kincaid test, the Fry readability test and the SMOG readability formula.