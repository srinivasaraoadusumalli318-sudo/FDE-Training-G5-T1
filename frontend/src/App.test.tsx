import { render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import App from './App'
import { jsonResponse, pendingRun, sampleBreak } from './test/fixtures'

describe('App', () => {
  it('runs the copilot on a break and approves the proposal', async () => {
    vi.spyOn(globalThis, 'fetch').mockImplementation(async (input, init) => {
      const url = String(input)
      if (url === '/api/breaks') return jsonResponse([sampleBreak])
      if (url === '/api/runs' && init?.method === 'POST') return jsonResponse(pendingRun, 201)
      if (url.endsWith('/decision'))
        return jsonResponse({ ...pendingRun, status: 'done', outcome: 'actioned' })
      return jsonResponse({}, 404)
    })

    render(<App />)
    await userEvent.click(await screen.findByRole('button', { name: /B-0001/ }))
    await userEvent.click(screen.getByRole('button', { name: /run copilot/i }))
    await userEvent.click(await screen.findByRole('button', { name: 'Approve' }))
    expect(await screen.findByRole('status')).toHaveTextContent('actioned')
  })

  it('shows an error when the backend is down', async () => {
    vi.spyOn(globalThis, 'fetch').mockResolvedValue(jsonResponse({}, 500))
    render(<App />)
    expect(await screen.findByRole('alert')).toHaveTextContent('500')
  })
})
