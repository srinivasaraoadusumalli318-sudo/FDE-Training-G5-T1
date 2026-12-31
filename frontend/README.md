# SDC frontend (ops console)

React 19 + TypeScript + Vite. Tests: Vitest + Testing Library (jsdom). Lint: oxlint.

```bash
npm install
npm run dev          # http://localhost:5173, proxies /api -> backend on :8000
npm test             # run tests once (npm run test:watch for watch mode)
npm run coverage
npm run lint
npm run build        # typecheck + production build
```

| Path | Purpose |
|---|---|
| `src/api/types.ts` | TS mirror of backend models. Keep in sync with `backend/src/sdc/models.py` |
| `src/api/client.ts` | Typed fetch wrapper for the backend API |
| `src/components/BreakList.tsx` | Open-break queue |
| `src/components/ApprovalPanel.tsx` | Triage, citations, draft, approve / edit / reject (increment 2.8) |
| `src/test/` | Test setup + shared fixtures |
