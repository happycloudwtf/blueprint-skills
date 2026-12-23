# Manual scenarios

Adapt these to the product's supported platforms and record browser/device, assistive technology, viewport, input method, result, and limitation.

1. **Keyboard form recovery:** Navigate without a pointer, submit invalid data, verify each error is identified and associated, focus or an error summary is handled deliberately, unrelated input persists, and the corrected form can submit.
2. **Reflow and text resize:** Check 320 CSS px and 200% text resize separately. Complete the primary task without clipped controls or unnecessary two-dimensional scrolling; identify content that is intrinsically two-dimensional.
3. **Dialog focus:** Open a modal, confirm an accessible name and initial focus, cycle Tab/Shift+Tab inside it, close with the visible control and Escape when supported, and verify focus returns logically. Confirm outside content is actually inert before accepting `aria-modal`.
4. **Dynamic status:** Exercise loading, empty, success, error, and long-content states. Verify status messages are perceivable without unnecessary focus theft, and focus remains meaningful after insertion/removal.
5. **Custom composite:** Operate a tabs/listbox/menu/tree or other composite with its documented keys, pointer, and assistive technology path. Confirm one predictable tab entry, visible focus, correct selected/expanded state, and no positive `tabindex`.
6. **Visual and motion alternatives:** Check contrast and non-color cues, forced colors/high contrast where supported, keyboard focus under sticky UI, reduced motion, touch/pointer alternatives, and target sizes. Test with localized or long labels.
7. **Screen-reader/tree evidence:** Inspect the accessibility tree and, where possible, complete the task with a supported screen reader. Record the spoken/structural evidence and do not infer success from DOM attributes alone.
