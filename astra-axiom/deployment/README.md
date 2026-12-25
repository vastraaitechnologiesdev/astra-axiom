# Deployment

Recommended separation:

- GPU inference host: stores/loads weights and runs the model server.
- API gateway: authentication, rate limiting, request validation, streaming proxy.
- Client: V Astra AI web/mobile apps.

A Cloudflare Worker is an API gateway, not a GPU model host. Keep provider credentials in server-side secrets, never in client applications. Add request limits, abuse controls, timeouts, logging redaction, and cost/usage monitoring before public exposure.
