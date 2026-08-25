# Database

The production transformation path is **stateless**. This folder is reserved for course structure. It is not used to persist transformations.

## Must not store

- Page content
- Browsing history
- URLs
- LLM prompts or responses
- Medical information
- Inferred cognitive profiles

## Reserved folders

- `schema/`
- `migrations/`
- `seed-data/`

Do not add a database client to the backend for webpage or user data.
