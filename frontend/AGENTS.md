# Frontend-specific engineering rules

Follow root [AGENTS](../AGENTS.md). Keep source labels CAMS/OpenAQ and manual-input disclaimer conspicuous. One-point output must never be visualized as a measured 24-hour forecast curve; illustrative sparkline must stay labeled. Do not imply health/AQI alerts or real-time sensor integration. Preserve nine-feature API schema and async error/loading states. Run `npm ci` and `npm run build`; record results before PR. Never add real secrets in frontend bundles. Update docs on routing/state/API contract changes.
