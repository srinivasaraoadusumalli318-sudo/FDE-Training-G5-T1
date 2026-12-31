import type { Break, DecisionRequest, RunStatus, TriageResult } from './types'

const BASE = import.meta.env.VITE_API_BASE_URL ?? '/api'

export class ApiError extends Error {
  readonly status: number
  constructor(status: number, message: string) {
    super(message)
    this.status = status
  }
}

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const res = await fetch(`${BASE}${path}`, {
    headers: { 'Content-Type': 'application/json' },
    ...init,
  })
  if (!res.ok) {
    throw new ApiError(res.status, `${res.status} ${res.statusText}`)
  }
  return (await res.json()) as T
}

export const api = {
  health: () => request<{ status: string; version: string; stub_llm: boolean }>('/health'),
  listBreaks: () => request<Break[]>('/breaks'),
  triage: (brk: Break) =>
    request<TriageResult>('/breaks/triage', { method: 'POST', body: JSON.stringify(brk) }),
  startRun: (brk: Break) =>
    request<RunStatus>('/runs', { method: 'POST', body: JSON.stringify(brk) }),
  getRun: (threadId: string) => request<RunStatus>(`/runs/${threadId}`),
  decide: (threadId: string, body: DecisionRequest) =>
    request<RunStatus>(`/runs/${threadId}/decision`, {
      method: 'POST',
      body: JSON.stringify(body),
    }),
}
