import { useState } from 'react'
import type { DecisionRequest, RunStatus } from '../api/types'

interface Props {
  run: RunStatus
  onDecide: (body: DecisionRequest) => void
  busy?: boolean
}

/** Human approval step (increment 2.8): nothing is sent until an analyst decides. */
export function ApprovalPanel({ run, onDecide, busy = false }: Props) {
  const [draft, setDraft] = useState(run.proposal?.draft_message ?? '')
  const [note, setNote] = useState('')
  const { triage, proposal } = run

  return (
    <section className="panel" aria-label="Proposal">
      {triage && (
        <p>
          <strong>Type:</strong> {triage.break_type} · <strong>Severity:</strong>{' '}
          {triage.severity} · <strong>Confidence:</strong> {Math.round(triage.confidence * 100)}%
        </p>
      )}

      {proposal && (
        <>
          <p>
            <strong>Proposed resolution:</strong> {proposal.resolution}
          </p>

          <h3>Sources</h3>
          {proposal.citations.length === 0 ? (
            <p className="warn">No SOP citation found — check manually.</p>
          ) : (
            <ul>
              {proposal.citations.map((c) => (
                <li key={`${c.document}#${c.section}`}>
                  {c.document} § {c.section}
                </li>
              ))}
            </ul>
          )}

          <label>
            Draft counterparty message
            <textarea rows={7} value={draft} onChange={(e) => setDraft(e.target.value)} />
          </label>
          <label>
            Reviewer note
            <input value={note} onChange={(e) => setNote(e.target.value)} />
          </label>
        </>
      )}

      {run.status === 'awaiting_approval' ? (
        <div className="actions">
          <button
            type="button"
            disabled={busy}
            onClick={() =>
              draft !== (proposal?.draft_message ?? '')
                ? onDecide({ decision: 'edit', draft_message: draft, note })
                : onDecide({ decision: 'approve', note })
            }
          >
            Approve
          </button>
          <button
            type="button"
            className="danger"
            disabled={busy}
            onClick={() => onDecide({ decision: 'reject', note })}
          >
            Reject
          </button>
        </div>
      ) : (
        <p role="status">
          Outcome: <strong>{run.outcome}</strong>
        </p>
      )}
    </section>
  )
}
