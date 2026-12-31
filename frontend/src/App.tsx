import { useEffect, useState } from 'react'
import { api } from './api/client'
import type { Break, DecisionRequest, RunStatus } from './api/types'
import { ApprovalPanel } from './components/ApprovalPanel'
import { BreakList } from './components/BreakList'

export default function App() {
  const [breaks, setBreaks] = useState<Break[]>([])
  const [selected, setSelected] = useState<Break | null>(null)
  const [run, setRun] = useState<RunStatus | null>(null)
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    api
      .listBreaks()
      .then(setBreaks)
      .catch((e: Error) => setError(e.message))
  }, [])

  async function guarded(fn: () => Promise<void>) {
    setBusy(true)
    setError(null)
    try {
      await fn()
    } catch (e) {
      setError((e as Error).message)
    } finally {
      setBusy(false)
    }
  }

  const startRun = (brk: Break) => guarded(async () => setRun(await api.startRun(brk)))
  const decide = (body: DecisionRequest) =>
    guarded(async () => {
      if (run) setRun(await api.decide(run.thread_id, body))
    })

  return (
    <main>
      <header>
        <h1>Settlement Desk Copilot</h1>
        <p className="subtitle">Northbridge Securities · settlement operations</p>
      </header>

      {error && <p role="alert">Error: {error}</p>}

      <div className="layout">
        <aside>
          <h2>Open breaks</h2>
          <BreakList
            breaks={breaks}
            selectedId={selected?.break_id ?? null}
            onSelect={(b) => {
              setSelected(b)
              setRun(null)
            }}
          />
        </aside>

        <section>
          {selected ? (
            <>
              <h2>{selected.break_id}</h2>
              <p>{selected.description}</p>
              {!run && (
                <button type="button" disabled={busy} onClick={() => startRun(selected)}>
                  Run copilot
                </button>
              )}
              {run && <ApprovalPanel key={run.thread_id} run={run} onDecide={decide} busy={busy} />}
            </>
          ) : (
            <p>Select a break to start.</p>
          )}
        </section>
      </div>
    </main>
  )
}
