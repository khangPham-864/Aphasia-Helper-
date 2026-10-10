# Advertisement Page Testing

## Ad Page and Navigation Testing

### Description

The system was tested on the Fandom homepage, which contained a large advertisement. Aphasia Helper was used with Auto enabled and the simplification slider at the leftmost setting. The original and simplified pages were compared to check whether the advertisement was removed and whether useful page content remained.

The test then followed the sign-in link to the Fandom Auth page in the same tab. This checked whether Aphasia Helper could simplify the newly navigated page without leaving content from the previous page on the screen.

- Website with advertisements
  - [Fandom homepage](https://www.fandom.com/)
- Navigated webpage
  - [Fandom Auth](https://auth.fandom.com/signin)



### Test Procedure

1. Open the Fandom homepage and wait for its content and advertisements to load.
2. Capture the original Fandom page.
3. Enable **Auto** in Aphasia Helper and use the leftmost simplification setting.
4. Select **Make easy** and wait until the extension displays **DONE!**
5. Capture the simplified Fandom page.
6. Compare the original and simplified versions, focusing on the advertisement and retained content.
7. Follow the sign-in link to Fandom Auth in the same tab.
8. Capture the original Fandom Auth page before simplification finishes.
9. Wait for automatic simplification to finish and capture the simplified Fandom Auth page.
10. Compare the two Fandom Auth screenshots and check whether content from the Fandom homepage remains.



### Results
#### Fandom Before Simplification

The original screenshot shows a large **Fanatical** advertisement across the top of the Fandom homepage. Below the advertisement are the Fandom logo, search bar, and content cards. Aphasia Helper is open and ready on the right.

Evidence: `[original.png](original.png)`

![Original Fandom homepage with advertisement](original.png)

#### Fandom After Simplification

The first noticeable result was that the large advertisement was removed. The visually busy Fandom layout was replaced with a simpler text-focused layout. The captured result contains clear **Sign In** and **Create Account** sections and links.

The original Fandom logo, search area, and homepage content cards are not visible in the result screenshot. Therefore, although the advertisement removal worked, the screenshot suggests that some homepage content may also have been omitted or moved outside the captured area. Aphasia Helper displays **DONE!**, confirming that simplification completed.

Evidence: `[result/result_2.png](result/result_2.png)`

![Simplified Fandom homepage without the advertisement](result/result_2.png)

#### Fandom Auth Before Simplification

The original Fandom Auth screenshot shows the **Join Fandom Today** registration page. It contains five social account options—Google, Facebook, Twitch, Apple, and Discord—and a registration form with email, username, password, newsletter, Terms of Use, and Privacy Policy controls. Aphasia Helper displays **Ready**, showing that the captured page had not yet been simplified.

Evidence: `[original_navigated.png](original_navigated.png)`

![Original Fandom Auth page after navigation](original_navigated.png)

#### Fandom Auth After Simplification

After navigation, Aphasia Helper automatically simplified the Fandom Auth page. The screenshot shows simplified **Glossary**, **Go Back**, and **Register** sections. It does not show the previous Fanatical advertisement or the previous Fandom homepage layout, so no old-page overlap is visible.

The side panel still displays **DONE!** and provides **Show original**, which indicates that the newly navigated page completed simplification successfully.

The simplified screenshot retains the registration purpose, email field, Back link, Terms of Use, and Privacy Policy information. The social account buttons and some form controls visible in the original screenshot are not visible in the captured area of the simplified result, so the complete simplified page should be checked before concluding that they were removed.

Evidence: `[result_navigated/result_navigated.png](result_navigated/result_navigated.png)`

![Simplified Fandom Auth page after navigation](result_navigated/result_navigated.png)

## Observations

- **Advertisement removal:** Successful. The large Fanatical advertisement visible on the original page is absent after simplification.
- **Simplified presentation:** Successful. The result uses larger text, clearer spacing, and simple bordered sections.
- **Links retained:** The simplified Fandom result contains Sign In and Create Account links. The navigated result contains a Back link.
- **Navigation handling:** Successful in the captured test. Fandom Auth was automatically simplified in the same tab.
- **Previous-page content:** No advertisement or Fandom homepage content is visible on the navigated Fandom Auth page.
- **Navigated-page evidence:** Both the original and simplified Fandom Auth pages were captured and can be compared.
- **Fandom Auth content:** The Register section, Back link, Terms of Use, and Privacy Policy information remain visible after simplification.
- **Possible Fandom Auth content loss:** The social sign-in buttons and some registration controls are not visible in the captured simplified result.
- **Possible content loss:** The Fandom logo, search bar, and homepage content cards visible in the original screenshot are not visible in the simplified screenshot.
- **Visual glitches:** No overlapping old and new page elements are visible in the supplied screenshots.



## Summary and Actions


| Finding                                                                | Severity        | Action                                                                                                                  |
| ---------------------------------------------------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------- |
| The advertisement was removed                                          | Positive result | Keep excluding advertisement elements during simplification.                                                            |
| The navigated page was simplified without visible old-page overlap     | Positive result | Retain the current page-reset behaviour during navigation.                                                              |
| Original and simplified Fandom Auth evidence is available              | Positive result | Keep both screenshots as evidence for future comparisons.                                                               |


