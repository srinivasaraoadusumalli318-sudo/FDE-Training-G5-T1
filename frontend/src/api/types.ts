// Mirrors backend/src/sdc/models.py and api/schemas.py. Keep in sync.

export type BreakType =
  | 'ssi_mismatch'
  | 'missing_or_wrong_allocation'
  | 'price_or_quantity_mismatch'
  | 'unmatched_confirmation'
  | 'corporate_action_impact'
  | 'insufficient_securities'
  | 'unknown'

export type Severity = 'low' | 'medium' | 'high' | 'critical'

export interface Break {
  break_id: string
  trade_id: string
  counterparty_id: string
  description: string
  settlement_date?: string | null
  source?: string
}

export interface TriageResult {
  break_type: BreakType
  severity: Severity
  missing_fields: string[]
  next_step: string
  confidence: number
}

export interface Citation {
  document: string
  section: string
  snippet: string
}

export interface Proposal {
  resolution: string
  draft_message: string | null
  citations: Citation[]
  requires_approval: boolean
}

export interface RunStatus {
  thread_id: string
  status: 'awaiting_approval' | 'done'
  triage: TriageResult | null
  proposal: Proposal | null
  outcome: string | null
  log: string[]
}

export type ApprovalDecision = 'approve' | 'edit' | 'reject'

export interface DecisionRequest {
  decision: ApprovalDecision
  note?: string
  draft_message?: string
}
