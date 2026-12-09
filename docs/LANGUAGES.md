# Website languages

Run `python3 scripts/build_pages.py` from the project root. It writes 12 content pages and one legacy gallery redirect for each language.

- English pages are in `dist/` and remain the default for a first visit.
- Bahasa Malaysia pages are in `dist/bm/`, with document language `ms`.
- The EN / BM control links to the matching page and preserves URL enquiry parameters and the current section.
- `dist/language.js` remembers a visitor's choice using the local preference `sacfc-language`. It works with direct links when browser storage is unavailable.
- No enquiry form data is saved by the language preference feature.
- `scripts/translations_ms.py` contains the Bahasa Malaysia copy. `scripts/bilingual.py` generates local links, accessibility labels and language metadata. A build fails if new copy needs a translation.
- Dynamic menu labels, gallery status and WhatsApp enquiry messages use the selected language through `SACFC_I18N`.
- Form option values and profile anchors stay stable in both languages. Displayed labels and names remain separate from these identifiers.

Keep the English source, Bahasa Malaysia copy and dynamic messages in sync when editing content. See the repository README for preview and publishing instructions.
