# AMIZH Academy design system

Proposed baseline for Sprint 00 review. Grounded in [AMIZH Academy’s brand identity](../brand/core-identity.md) and the Tamil-first TNPSC product. The palette is a new design proposal inspired by water and the academy’s emphasis on focus. Use the approved mottos where they serve the page.

- English: `IMMERSE. EVOLVE. EXCEL.`
- Tamil: `கல்வியில் அமிழ். மேம்படு. மிளிர்.`

The production logo remains a pending brand asset. The prototype uses the academy name as text.

## Tokens

| Token | Value | Use |
| --- | --- | --- |
| Canvas | #F7FAFA | Main surfaces |
| Surface | #FFFFFF | Forms, cards and tables |
| Ink | #102A2A | Main text |
| Muted ink | #486260 | Supporting text |
| Brand | #08665F | Primary buttons, selected navigation and links |
| Brand strong | #064C47 | Hover and pressed states |
| Brand soft | #E5F4F1 | Selected and informational surfaces |
| Divider | #CCDCD9 | Decorative separators |
| Control border | #657C79 | Interactive boundaries where needed |
| Focus | #075C9A | Visible keyboard focus |
| Success | #166534 on #ECFDF3 | Confirmed and completed |
| Warning | #854D0E on #FEF3C7 | Pending and time warnings |
| Error | #991B1B on #FEE2E2 | Failed, invalid and destructive |
| Neutral | #334155 on #F1F5F9 | Draft, archived and inactive |

Use semantic CSS variables shared across shadcn/ui components. Prefer flat surfaces and quiet borders. Use text or icons alongside color to communicate state. Verify WCAG AA contrast on actual rendered combinations.

## Typography and layout

Use Inter for Latin UI and Noto Sans Tamil for text tagged `lang="ta"`, with system fallbacks for both. Body text starts at 16 px with 1.5 line height. Allow approximately 1.6–1.75 line height for Tamil passages and check mark placement and line breaking at mobile sizes. Use 14 px for compact metadata and 20/24/32 px for headings where appropriate. Give timers and numeric scores tabular digits. Avoid forced letter spacing or uppercase transforms on Tamil text.

Use a 4 px spacing base, with 8/12/16/24/32/48 px steps. Default to 8 px control and 12 px card radii, with modest shadows reserved for overlays. Start with 16 px mobile gutters, 24 px tablet and 32 px desktop. Target 44 px touch controls.

## Component rules

| Component | Rule |
| --- | --- |
| Buttons | Primary teal, secondary outlined, quiet text actions and a labeled destructive variant. Show pending progress and preserve accessible names. |
| Forms | Persistent labels, contextual hints, inline errors and focus on the first invalid field after a failed submit. Distinguish required fields and preserve input on recoverable errors. |
| Cards | Use consistent padding and borders. Use one heading and group related actions. |
| Tables | Align numbers consistently. Use clear headers, filter and sort labels, pagination and mobile row details or scroll where needed. |
| Dialogs | Use focus trapping and focus return. Confirm destructive or final submission actions with concise copy and explicit buttons. |
| Navigation | Student navigation prioritizes Home, Test Series and My Tests. Staff layouts use grouped desktop navigation and an accessible compact drawer. All share typography, tokens and active-state patterns. |
| Charts | Directly label axes, units and periods. Distinguish series by labels or marks as well as color. Provide an accessible text or table summary. |
| Status and feedback | Use consistent badges, skeletons sized to content, an empty state with a relevant action, and recoverable error states. Announce status updates without moving focus unnecessarily. |
| Exam UI | Keep the timer and save status visible without obscuring questions. Use a collapsible question navigator on mobile and distinguish local pending changes from saved answers. |

## Page review checklist

Use realistic TNPSC Group IV samples such as “பொது தமிழ்” and “இந்திய வரலாறு”. Test at 1440, 768 and 390 px. Review keyboard navigation, focus, screen-reader names, contrast, Tamil rendering, long questions, responsive tables and forms, dialogs, dropdowns, loading, empty, errors and validation. Check compact and desktop navigation and record findings in the sprint report. Use the same components across student, teacher and admin applications.

## Sprint 00 reference mockup

Open the [role navigation mockups](role-navigation-mockups.html) to review the shared shell and route labels with Tamil Group IV samples. The text wordmark is a placeholder until the approved logo is provided. Keep the component and responsive specifications above as the review baseline for Sprint 01.
