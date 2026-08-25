# Validation (future)

This package is reserved for information-preservation checks. It is not implemented yet. Do not add Python modules here until that work is assigned.

Current ID checks remain in `TransformationService`:

- every input `block_id` must be unique
- output `block_id` values must match the input list in the same order

## Planned checks

- Number and price preservation
- Date and time preservation
- Warning preservation
- Negation preservation
- Block mapping
- Headline limits
- Allowed icons
- Safe fallback to original text
