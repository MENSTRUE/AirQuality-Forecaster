# Documentation quality gate

| Check | Status | Evidence |
|---|---|---|
| GitHub tree + source read | PASS | Connector read all key files on main |
| Model architecture, 9 features and metrics | PASS | Backend/notebook and JSON reports |
| Artifact SHA-256 | PASS for original supplied ZIP | Recheck after clone/download |
| Mixed CAMS/OpenAQ source disclosure | PASS | Dataset card, model card |
| README relative images/internal links | PASS in generated package against target tree | External URLs not all verified live |
| Third-party license + canonical record | UNKNOWN | Source claims CC BY 4.0; publisher verification pending |
| Raw dataset SHA and off-device backup | UNKNOWN | Not supplied |
| Clean-room installation and smoke test | UNKNOWN | Commands documented, no new machine run |
| Public deployment safeguards | FAIL for production | No auth/rate limit/TLS; local prototype only |
| Independent field evaluation | UNKNOWN | Not available |
| Git staged diff review | PENDING | Installer stages nothing automatically by default |

Docs can be reviewed and committed; **recoverable/reproducible/production-ready must not be claimed without tests**.
