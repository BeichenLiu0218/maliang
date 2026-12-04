import { useEffect, useState } from 'react'
import { ChevronDown, ChevronRight, Circle, CircleCheckBig, CircleDashed, Loader2 } from 'lucide-react'
import { useChatStore } from '../store/chatStore'
import { t } from '../i18n'
import type { TaskItem } from '../types'

/**
 * Live task axis, shown above the composer while a run is going. The agent
 * maintains the list through its task_plan tool; this renders what is done,
 * what is in progress and what is still pending, so a multi-step run reads as
 * a plan instead of an opaque spinner. Collapsible: the header keeps the
 * progress count visible when folded.
 */

const STATUS_ICON = {
  completed: <CircleCheckBig size={13} className="text-emerald-500 flex-shrink-0" />,
  in_progress: <Loader2 size={13} className="animate-spin text-accent flex-shrink-0" />,
  pending: <CircleDashed size={13} className="text-content-tertiary flex-shrink-0" />,
}

const STATUS_TEXT = {
  completed: 'text-content-tertiary line-through',
  in_progress: 'text-content font-medium',
  pending: 'text-content-secondary',
}

function TaskLine({ item }: { item: TaskItem }) {
  return (
    <div className="flex items-center gap-2 py-0.5">
      {STATUS_ICON[item.status] ?? STATUS_ICON.pending}
      <span className={`text-xs truncate ${STATUS_TEXT[item.status] ?? STATUS_TEXT.pending}`} title={item.content}>
        {item.content}
      </span>
      {item.status === 'in_progress' && (
        <span className="text-[10px] text-accent flex-shrink-0">{t('task_in_progress')}</span>
      )}
      {item.status === 'completed' && (
        <span className="text-[10px] text-emerald-500 flex-shrink-0">{t('task_done')}</span>
      )}
    </div>
  )
}

const TaskTimeline = ({ sessionId }: { sessionId: string }) => {
  const isStreaming = useChatStore((s) => s.sessions[sessionId]?.isStreaming ?? false)
  const runTasks = useChatStore((s) => s.sessions[sessionId]?.runTasks ?? [])
  const runActivity = useChatStore((s) => s.sessions[sessionId]?.runActivity ?? '')
  // Folded by default once the user collapsed it; a fresh run reopens it so
  // the new plan is visible without a click.
  const [folded, setFolded] = useState(false)
  useEffect(() => {
    if (isStreaming) setFolded(false)
  }, [isStreaming])

  if (!isStreaming || runTasks.length === 0) return null

  const done = runTasks.filter((it) => it.status === 'completed').length
  const current = runTasks.find((it) => it.status === 'in_progress')
  // When folded the header shows what is running right now, so progress stays
  // readable without expanding.
  const headerNow = current ? current.content : (runActivity || t('run_status_thinking'))
  return (
    <div className="max-w-3xl mx-auto px-4 pb-1.5">
      <div className="rounded-xl border border-default bg-surface-2 px-3.5 py-2">
        <button
          type="button"
          onClick={() => setFolded((f) => !f)}
          className="w-full flex items-center gap-2 text-xs text-content-secondary pb-1 text-left"
          title={folded ? t('task_axis_expand') : t('task_axis_fold')}
        >
          {folded
            ? <ChevronRight size={12} className="text-content-tertiary flex-shrink-0" />
            : <ChevronDown size={12} className="text-content-tertiary flex-shrink-0" />}
          <Circle size={11} className="text-accent flex-shrink-0" />
          <span className="font-medium text-content">{t('task_axis_title')}</span>
          <span className="text-content-tertiary">
            {t('task_axis_progress').replace('{done}', String(done)).replace('{total}', String(runTasks.length))}
          </span>
          {folded && (
            <span className="truncate text-content-secondary" title={headerNow}>
              · {current ? <>{current.content} <span className="text-accent">{t('task_in_progress')}</span></> : headerNow}
            </span>
          )}
        </button>
        {!folded && (
          <div className="divide-y divide-transparent">
            {runTasks.map((it) => (
              <TaskLine key={it.id} item={it} />
            ))}
          </div>
        )}
      </div>
    </div>
  )
}

export default TaskTimeline
