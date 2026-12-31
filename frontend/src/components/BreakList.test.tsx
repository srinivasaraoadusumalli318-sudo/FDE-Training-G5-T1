import { render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { sampleBreak } from '../test/fixtures'
import { BreakList } from './BreakList'

describe('BreakList', () => {
  it('shows an empty state', () => {
    render(<BreakList breaks={[]} selectedId={null} onSelect={() => {}} />)
    expect(screen.getByText(/no open breaks/i)).toBeInTheDocument()
  })

  it('calls onSelect with the clicked break', async () => {
    const onSelect = vi.fn()
    render(<BreakList breaks={[sampleBreak]} selectedId={null} onSelect={onSelect} />)
    await userEvent.click(screen.getByRole('button', { name: /B-0001/ }))
    expect(onSelect).toHaveBeenCalledWith(sampleBreak)
  })
})
