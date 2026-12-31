import { render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { pendingRun } from '../test/fixtures'
import { ApprovalPanel } from './ApprovalPanel'

describe('ApprovalPanel', () => {
  it('shows triage, citations and the draft', () => {
    render(<ApprovalPanel run={pendingRun} onDecide={() => {}} />)
    expect(screen.getByText(/ssi_mismatch/)).toBeInTheDocument()
    expect(screen.getByText(/sop-ssi-mismatch\.md/)).toBeInTheDocument()
    expect(screen.getByLabelText(/draft counterparty message/i)).toHaveValue('Dear CP-001 ...')
  })

  it('approves unchanged drafts', async () => {
    const onDecide = vi.fn()
    render(<ApprovalPanel run={pendingRun} onDecide={onDecide} />)
    await userEvent.click(screen.getByRole('button', { name: 'Approve' }))
    expect(onDecide).toHaveBeenCalledWith({ decision: 'approve', note: '' })
  })

  it('sends an edit decision when the draft was changed', async () => {
    const onDecide = vi.fn()
    render(<ApprovalPanel run={pendingRun} onDecide={onDecide} />)
    const box = screen.getByLabelText(/draft counterparty message/i)
    await userEvent.clear(box)
    await userEvent.type(box, 'Edited')
    await userEvent.click(screen.getByRole('button', { name: 'Approve' }))
    expect(onDecide).toHaveBeenCalledWith({ decision: 'edit', draft_message: 'Edited', note: '' })
  })

  it('rejects', async () => {
    const onDecide = vi.fn()
    render(<ApprovalPanel run={pendingRun} onDecide={onDecide} />)
    await userEvent.click(screen.getByRole('button', { name: 'Reject' }))
    expect(onDecide).toHaveBeenCalledWith({ decision: 'reject', note: '' })
  })

  it('hides actions once the run is done', () => {
    render(
      <ApprovalPanel run={{ ...pendingRun, status: 'done', outcome: 'actioned' }} onDecide={() => {}} />,
    )
    expect(screen.queryByRole('button', { name: 'Approve' })).not.toBeInTheDocument()
    expect(screen.getByRole('status')).toHaveTextContent('actioned')
  })

  it('warns when there are no citations', () => {
    const run = { ...pendingRun, proposal: { ...pendingRun.proposal!, citations: [] } }
    render(<ApprovalPanel run={run} onDecide={() => {}} />)
    expect(screen.getByText(/no sop citation/i)).toBeInTheDocument()
  })
})
