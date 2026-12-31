import { jsonResponse, sampleBreak } from '../test/fixtures'
import { api, ApiError } from './client'

describe('api client', () => {
  it('GETs breaks from /api/breaks', async () => {
    const fetchMock = vi.spyOn(globalThis, 'fetch').mockResolvedValue(jsonResponse([sampleBreak]))
    await expect(api.listBreaks()).resolves.toEqual([sampleBreak])
    expect(fetchMock.mock.calls[0][0]).toBe('/api/breaks')
  })

  it('POSTs a decision', async () => {
    const fetchMock = vi.spyOn(globalThis, 'fetch').mockResolvedValue(jsonResponse({}))
    await api.decide('t1', { decision: 'approve' })
    const [url, init] = fetchMock.mock.calls[0]
    expect(url).toBe('/api/runs/t1/decision')
    expect(init?.method).toBe('POST')
    expect(JSON.parse(init?.body as string)).toEqual({ decision: 'approve' })
  })

  it('throws ApiError on non-2xx', async () => {
    vi.spyOn(globalThis, 'fetch').mockResolvedValue(jsonResponse({}, 409))
    await expect(api.getRun('x')).rejects.toBeInstanceOf(ApiError)
  })
})
