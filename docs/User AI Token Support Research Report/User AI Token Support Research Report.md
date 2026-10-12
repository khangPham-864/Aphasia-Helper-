# User AI Token Support Research Report

## 1. Initial Design Proposal: Full-Stack Implementation
In the early stages of the project, the team planned to develop a complete end-to-end payment and Token management system. This proposal aimed to implement a genuine commercial loop.

### 1.1 System Architecture Design
The initial architecture included three core modules: frontend interaction, payment gateway, and backend validation:

* **Frontend Trigger and UI:** Provide a purchase button in the user interface.
* **Payment Gateway Integration:** Planned to use Stripe Checkout. Stripe is a low-code payment integration solution that provides pre-built payment forms, redirecting users to a Stripe-hosted payment page via a Checkout Session to securely collect payment information.
* **Backend and Database:**
  * Add an `available_tokens` field to the user model in the database.
  * Set up a Webhook to listen for payment success events from Stripe.
  * Build the API Token management logic, performing balance validation before every AI request (similar to the Token management architecture logic provided by authentication platforms like Auth0).

### 1.2 Limitations of the Initial Proposal
During week 10’s meeting, the team identified the following risks with the initial proposal:
1. **High Time Cost:** Configuring a real Stripe Webhook, handling payment exceptions, and maintaining database consistency would require significant development and testing time.
2. **Deviation from Core User Needs:** Our target users are individuals with aphasia, and the core value of the project lies in providing an accessible communication aid, rather than building a perfect payment system. Diverting valuable development time to backend payment logic would compress the time available to refine the frontend accessibility experience.

---

## 2. Final Decision: Frontend-Only Mock Workflow
To ensure the completeness and timely delivery of the final Demo, the team decided to descope this task. We abandoned the genuine backend payment logic in favor of implementing a high-fidelity, frontend-only fake workflow.

### 2.1 Fake Workflow Design (Insights from me and Khang)
The entire purchase process will be completed in a closed loop within the settings page in the sidepanel:

1. **Entry Point Display:** The sidepanel displays a static "virtual balance" (e.g., 💎 Tokens: 5), accompanied by a prominent "➕ Add" button.
2. **Mock Plan Selection:** Upon clicking the button, instead of routing to a new page, a modal is invoked. The modal displays minimalist purchase options (e.g., "100 Tokens - $5.00").
3. **Mock Checkout Experience:** After selecting a purchase option, a confirmation pop-up is displayed containing a simulated payment method (like an Apple Pay or Google Pay icon).
4. **Status Feedback:** After clicking to pay, the frontend simulates a 1.5-second loading state via a timer (`setTimeout`), followed by a success prompt, and immediately updates the "virtual balance" displayed in the sidepanel. This provides a complete, closed-loop experience for the user (and the final demo) without requiring backend support.

### 2.2 Accessible UI Design for Aphasia
Upon refocusing on frontend development, the team heavily referenced the W3C guidelines on Cognitive Accessibility to ensure this "mock recharge" flow aligns with the usage habits of individuals with aphasia:

* **Minimalist and Consistent Control Design:** Users with aphasia may experience difficulty understanding complex text and unfamiliar interactions. Following W3C guidelines, we ensured that controls (such as the "Add" button and cards) are large enough, with clear boundaries and a consistent visual style.
* **Avoiding Cognitive Overload:** We avoided complex checkout forms and lengthy text descriptions. W3C suggests that to assist users with cognitive disabilities, interfaces should feature clear grouping, large buttons, and visual cues (such as intuitive icons). We directly provided one or two simple card options and paired the buttons with intuitive plus or coin icons, replacing complex terms like "Subscription".
* **Clear Visual Feedback and Association:** Interactive elements (like pop-ups) are closely associated with relevant content, using high contrast to separate them from the background, ensuring the user clearly understands their current operational stage (e.g., "selecting a plan" or "confirming payment").

---

## 3. Future Work
Due to time constraints in the final demo, the current API Token purchase flow is implemented as a frontend mock, primarily for usability testing and interaction demonstration. In the future, if want to officially implement this feature, we plan to:

* Officially integrate the Stripe payment gateway.
* Implement the backend Token deduction mechanism.
* Optimize step-by-step guidance for the payment process based on further feedback from users with aphasia, for instance, by utilizing clearer step-by-step instructions and visual aids recommended by W3C.

---

## References
1. Stripe. "How Checkout works - Payments". Stripe Documentation. https://docs.stripe.com/payments/checkout/how-checkout-works
2. Auth0. "Whitepapers - Reports, Guides and Checklists". https://auth0.com/resources/whitepapers
3. W3C. "Design Guide | Making Content Usable for People with Cognitive and Learning Disabilities". https://www.w3.org/TR/coga-usable/design_guide.html
4. W3C. "Use Clear Step-by-step Instructions | Cognitive Accessibility Design". https://www.w3.org/WAI/WCAG2/supplemental/patterns/o4p07-step-instructions/