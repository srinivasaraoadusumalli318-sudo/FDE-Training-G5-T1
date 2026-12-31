import type { Break, RunStatus } from '../api/types'

export const sampleBreak: Break = {
  break_id: 'B-0001',
  trade_id: 'T-1001',
  counterparty_id: 'CP-001',
  description: 'Counterparty SSI custodian BIC does not match.',
}

export const pendingRun: RunStatus = {
  thread_id: 'thread-1',
  status: 'awaiting_approval',
  triage: {
    break_type: 'ssi_mismatch',
    severity: 'medium',
    missing_fields: [],
    next_step: 'Compare SSI',
    confidence: 0.9,
  },
  proposal: {
    resolution: 'Compare SSI',
    draft_message: 'Dear CP-001 ...',
    citations: [{ document: 'sop-ssi-mismatch.md', section: '1. Verify', snippet: '' }],
    requires_approval: true,
  },
  outcome: null,
  log: [],
}

export function jsonResponse(body: unknown, status = 200): Response {
  return new Response(JSON.stringify(body), {
    status,
    headers: { 'Content-Type': 'application/json' },
  })
}
