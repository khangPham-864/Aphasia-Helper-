# Week 7 UI Mockup Feedback & Action Items

**To:** Team 04 
**From:** CHENGMING, Ethen
**Based on:** Informal UI check-in with Dr. Peter Worthy (Week 7)


---

## 1. Core UI Action Items 

*   **Keep "Auto-simplify", but make it visible:** The auto-simplify toggle is a good idea, but it must be placed directly in the main panel, not hidden in a settings screen. This ensures users have the autonomy to turn it off easily.
*   **Side Panel > Popup:** Aphasia users struggle to distinguish floating popups from the background web page. We should switch to a slide-out side panel (like Safari Reader). To visually separate it from different websites, use a **thick white border**.
*   **Square Buttons (Crucial for Motor Control):** Aphasia often results from strokes, meaning users frequently have impaired hand movement and struggle with small or narrow targets. We need to use **large, square buttons** (possibly stacked vertically) to make them easier to touch.
*   **Plain English Labels:** Change "Simplify" to **"Make easier"** and use **"Show original"** to revert the page.
*   **Minimal Slider Labels:** For the simplification level slider, only label the two extreme ends (e.g., "Simple" and "Standard"). Do not label every intermediate step.
*   **Primary Action First:** Even with the slider and toggles, we must retain one very obvious, simple primary button.

---

## 2. Deep Dive: Why These UI Changes Matter

Peter's feedback highlights that we need to design for both **cognitive** and **physical** limitations:

### A. Interaction Model: The Slide-out Panel
*   **The Problem:** Popups blend into the chaotic background of different websites and cannot be moved by the user, causing cognitive confusion.
*   **The Solution:** Use a predictable, fixed side panel that slides out. To solve the issue of the panel blending into differently colored websites, Peter specifically suggested adding a **thick white border** to create a hard visual boundary.

### B. Physical Accessibility: The "Square Button" Rule
*   **The Problem:** We missed a key physical constraint. Stroke survivors struggle with motor control and precision targeting. Long, thin buttons are very hard to hit accurately.
*   **The Solution:** Make buttons **large and square**. This provides a bigger tap target for shaky hands or touchscreen users. It also allows button text to wrap to two lines, saving horizontal panel width.

### C. Cognitive Load: Copywriting & Controls
*   **The Problem:** Words like "Simplify" are too formal. Too many labels on a slider increase cognitive load.
*   **The Solution:** Use everyday language like **"Make easier"** and **"Show original"**. Keep the slider clean by only putting text labels at the far ends. Always ensure the user feels in control by keeping the auto-simplify toggle front and center.

---