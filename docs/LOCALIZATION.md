# Localization and translation workflow

The web preview registers English plus all 22 languages in the Eighth Schedule of the Constitution of India. The first translated UI set is English, Hindi, Kannada and Tamil. Other languages are visibly marked as coming soon and are disabled in the selector; they are not falsely presented as translated.

## Language codes

| Code | Language | Preview |
|---|---|---|
| en | English | Available |
| hi | Hindi | Available |
| kn | Kannada | Available |
| ta | Tamil | Available |
| as | Assamese | Planned |
| bn | Bengali | Planned |
| brx | Bodo | Planned |
| doi | Dogri | Planned |
| gu | Gujarati | Planned |
| ks | Kashmiri | Planned |
| kok | Konkani | Planned |
| mai | Maithili | Planned |
| ml | Malayalam | Planned |
| mni | Manipuri | Planned |
| mr | Marathi | Planned |
| ne | Nepali | Planned |
| or | Odia | Planned |
| pa | Punjabi | Planned |
| sa | Sanskrit | Planned |
| sat | Santali | Planned |
| sd | Sindhi | Planned |
| te | Telugu | Planned |
| ur | Urdu | Planned |

## Workflow

1. Add UI copy to `apps/web/src/locales.ts` with English as the source.
2. Translate with native-language review; preserve meaning, tone, accessibility and layout constraints.
3. For clinical content, use the content governance workflow. UI translation approval does not equal clinical translation approval.
4. Test script rendering, line wrapping, screen readers, date/number formats and right-to-left layouts (notably Urdu and Kashmiri).
5. Enable a language only after the UI and all required safety/consent content have been reviewed.

The current UI selector disables planned languages. Full localization of every screen, clinical content and mobile clients remains future work.
