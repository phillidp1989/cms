# Design principles

## Principles

1. **One main thing per page.** Each page has one heading, one purpose and one obvious next step.
2. **Plain English.** Use the words staff use. Explain a term where it appears, or leave it out. Use British spelling, sentence case and dates like 5 January 2027.
3. **Long forms in short parts.** Group related questions, save work as people go, and let them leave and come back.
4. **Errors help.** Say what is wrong and how to fix it, next to the answer and in a summary at the top. Never lose what someone typed.
5. **Changes are readable.** Show additions and removals with words or marks as well as colour.
6. **Quiet by default.** Colour and emphasis point to what needs attention. Nothing decorates for its own sake.
7. **Reuse before inventing.** Use an existing page element from the templates and `site.css` before adding a new one.

## Accessibility

Every page meets [WCAG 2.2 AA](https://www.w3.org/TR/WCAG22/). UK public sector rules [apply this to staff systems too](https://www.gov.uk/guidance/accessibility-requirements-for-public-sector-websites-and-apps), and require a published accessibility statement before launch.

In practice:

- Everything works with a keyboard alone, with focus always visible and in a sensible order.
- Every input has a visible label. Placeholder text is not a label.
- Start with ordinary HTML elements, and add ARIA only when HTML cannot do the job.
- Pages work from 320 pixels wide and at 400% zoom, without scrolling sideways.
- Buttons and inputs are at least 44 pixels high.

Automated checks find only some problems. A new kind of page also needs a keyboard run-through, and testing with a screen reader and with disabled staff before launch.

## Look

The current colours and system font are neutral placeholders. No institution's branding has been agreed, so do not add a logo or imitate one. Colours are named once at the top of `core/static/site.css`.
