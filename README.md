## Security Assessment Report: SafeBank Admin Portal

**Target:** http://147.93.72.212:8085
**Vulnerability Found:** Broken Access Control / Header Manipulation
**Status:** Exploited

### Methodology
1.  **Reconnaissance:** - Identified a React frontend at port 8085.
    - Analyzed source code (`main.tsx` -> `App.tsx` -> `AdminFlag.tsx`) to find hidden API logic.
    - Discovered the actual data endpoint was on a different port: `http://147.93.72.212:3003`.

2.  **Exploitation:**
    - Attempted direct API access via Python `requests`, which returned `403 Forbidden`.
    - Identified that the server filters traffic based on HTTP Headers.
    - **Bypass Technique:** Spoofed the `User-Agent` to mimic Google Chrome and set the `Referer` header to the internal admin dashboard URL.

### Proof of Concept (Python)
Request headers used to bypass security:
- `User-Agent`: Mozilla/5.0 (Windows NT 10.0; Win64; x64)...
- `Referer`: http://147.93.72.212:8085/admin/flag
- `Authorization`: Bearer [Token]

### Result
Server returned Status 200 with the flag:
`FLAG{referrer_check_bypassed_via_dashboard_2025}`
