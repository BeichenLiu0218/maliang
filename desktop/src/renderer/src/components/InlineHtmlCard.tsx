import React, { useEffect, useState } from 'react'
import { Eye, Code2, Maximize2, Minimize2, PanelRight, Loader2, AlertTriangle } from 'lucide-react'
import hljs from 'highlight.js'
import { t } from '../i18n'
import apiClient from '../api/client'
import Tooltip from './Tooltip'
import { useWorkspaceStore } from '../store/workspaceStore'
import type { Artifact } from '../types'
import type { FileCardMeta } from './FileCard'

/**
 * An interactive HTML artifact rendered inline in the chat stream (the
 * ChatGPT/Claude "artifact card" pattern): a sandboxed iframe showing the
 * generated page directly in the bubble, with Preview/Code tabs, fullscreen
 * and open-in-preview-panel actions. Falls back to plain code display when
 * the file cannot be resolved (e.g. a history-rebuilt card that only knows
 * the relative path and the file is gone).
 */

const FULLSCREEN_Z = 90

interface InlineHtmlCardProps {
  meta: FileCardMeta
  /** Collapses back to a plain FileCard (used while the reply streams). */
  collapsed?: boolean
  /**
   * Inline HTML source (a ```html fence in the reply body). When given, the
   * card renders the code directly via srcDoc instead of resolving a written
   * workspace file — the "ChatGPT renders the fenced HTML right in the chat"
   * pattern for pages the model presents without saving a file.
   */
  inlineSource?: string
}

const InlineHtmlCard: React.FC<InlineHtmlCardProps> = ({ meta, collapsed, inlineSource }) => {
  const [tab, setTab] = useState<'preview' | 'code'>('preview')
  const [fullscreen, setFullscreen] = useState(false)
  const [resolved, setResolved] = useState<Artifact | null>(
    meta.preview_url ? (meta as Artifact) : null,
  )
  const [failed, setFailed] = useState(false)
  const [code, setCode] = useState<string | null>(inlineSource ?? null)
  const preview = useWorkspaceStore((s) => s.preview)

  // History-rebuilt cards only know rel_path/abs_path: resolve the full
  // artifact (preview_url etc.) once, so the iframe can point at /preview/.
  // Inline-source cards skip resolution entirely (nothing to resolve).
  useEffect(() => {
    if (inlineSource !== undefined || resolved) return
    let cancelled = false
    apiClient
      .workspaceResolve(meta.abs_path || meta.rel_path, useWorkspaceStore.getState().sessionId)
      .then(({ file }) => !cancelled && setResolved({ ...(meta as Artifact), ...file }))
      .catch(() => !cancelled && setFailed(true))
    return () => {
      cancelled = true
    }
  }, [resolved, meta, inlineSource])

  const fetchCode = () => {
    if (code !== null || failed || !resolved?.raw_url) return
    apiClient
      .fetchText(resolved.raw_url)
      .then(setCode)
      .catch(() => setFailed(true))
  }

  useEffect(fetchCode, [tab])

  // Escape exits fullscreen; the overlay locks page scroll behind it.
  useEffect(() => {
    if (!fullscreen) return
    const onKey = (e: KeyboardEvent) => e.key === 'Escape' && setFullscreen(false)
    window.addEventListener('keydown', onKey)
    document.body.style.overflow = 'hidden'
    return () => {
      window.removeEventListener('keydown', onKey)
      document.body.style.overflow = ''
    }
  }, [fullscreen])

  const body = () => {
    if (failed) {
      return (
        <div className="h-full min-h-[120px] flex flex-col items-center justify-center gap-1.5 text-content-tertiary text-xs">
          <AlertTriangle size={18} className="opacity-50" />
          <span>{meta.file_name}</span>
        </div>
      )
    }
    if (tab === 'preview') {
      // Inline-source card: render the fenced HTML directly via srcDoc — no
      // file, no preview URL. The iframe is sandboxed exactly like the
      // file-based one (no allow-same-origin).
      if (inlineSource !== undefined) {
        return (
          <iframe
            key={inlineSource.length}
            srcDoc={inlineSource}
            title={meta.file_name}
            className="w-full h-full border-0 bg-white"
            sandbox="allow-scripts allow-popups allow-forms allow-modals"
          />
        )
      }
      if (!resolved?.preview_url) {
        return (
          <div className="h-full min-h-[120px] flex items-center justify-center text-content-tertiary text-xs">
            <Loader2 size={16} className="animate-spin" />
          </div>
        )
      }
      const src = apiClient.getPreviewUrl(resolved.preview_url)
      return (
        <iframe
          key={src}
          src={src}
          title={resolved.file_name}
          className="w-full h-full border-0 bg-white"
          // Same policy as the preview panel: no allow-same-origin, so the
          // generated page runs in an opaque origin and can't reach app
          // storage or the backend auth cookie.
          sandbox="allow-scripts allow-popups allow-forms allow-modals"
        />
      )
    }
    // Code tab
    if (code === null) {
      return (
        <div className="h-full min-h-[120px] flex items-center justify-center text-content-tertiary">
          <Loader2 size={16} className="animate-spin" />
        </div>
      )
    }
    const lang = (resolved?.file_name || meta.file_name).split('.').pop()?.toLowerCase() || ''
    const highlighted = hljs.getLanguage(lang)
      ? hljs.highlight(code, { language: lang }).value
      : null
    return (
      <pre className="m-0 h-full overflow-auto px-3 py-2.5 text-[12px] leading-relaxed bg-surface-2">
        {highlighted ? (
          <code className="hljs" dangerouslySetInnerHTML={{ __html: highlighted }} />
        ) : (
          <code>{code}</code>
        )}
      </pre>
    )
  }

  const header = (
    <div className="flex items-center gap-1 px-2.5 h-9 border-b border-default bg-surface-2 rounded-t-xl">
      <span className="text-[12px] font-medium text-content-secondary truncate flex-1 min-w-0">
        {meta.file_name}
      </span>
      <div className="flex items-center gap-0.5 shrink-0">
        <div className="flex items-center rounded-md border border-default overflow-hidden mr-1">
          <Tooltip label={t('html_card_preview')}>
            <button
              onClick={() => {
                setTab('preview')
                fetchCode()
              }}
              className={`inline-flex items-center gap-1 px-2 h-6 text-[11px] cursor-pointer transition-colors ${
                tab === 'preview' ? 'bg-accent-soft text-accent' : 'text-content-tertiary hover:text-content'
              }`}
            >
              <Eye size={11} />
            </button>
          </Tooltip>
          <Tooltip label={t('html_card_code')}>
            <button
              onClick={() => setTab('code')}
              className={`inline-flex items-center gap-1 px-2 h-6 text-[11px] cursor-pointer transition-colors ${
                tab === 'code' ? 'bg-accent-soft text-accent' : 'text-content-tertiary hover:text-content'
              }`}
            >
              <Code2 size={11} />
            </button>
          </Tooltip>
        </div>
        <Tooltip label={t('html_card_fullscreen')}>
          <button
            onClick={() => setFullscreen(true)}
            className="w-6 h-6 flex items-center justify-center rounded-md text-content-tertiary hover:text-content hover:bg-surface transition-colors cursor-pointer"
          >
            <Maximize2 size={12} />
          </button>
        </Tooltip>
        <Tooltip label={t('html_card_open_panel')}>
          <button
            onClick={() => resolved && preview(resolved)}
            disabled={inlineSource !== undefined}
            className="w-6 h-6 flex items-center justify-center rounded-md text-content-tertiary hover:text-content hover:bg-surface transition-colors cursor-pointer disabled:opacity-30 disabled:cursor-not-allowed"
          >
            <PanelRight size={12} />
          </button>
        </Tooltip>
      </div>
    </div>
  )

  const cardBody = (
    <div className={tab === 'preview' ? 'h-[420px]' : 'h-[420px]'}>{body()}</div>
  )

  // Fullscreen: a Lightbox-style overlay owned by this card instance.
  if (fullscreen) {
    return (
      <div
        className="fixed inset-0 bg-black/70 flex items-center justify-center p-6"
        style={{ zIndex: FULLSCREEN_Z }}
        onClick={() => setFullscreen(false)}
      >
        <div
          className="w-full h-full max-w-[1100px] flex flex-col rounded-xl overflow-hidden border border-default bg-surface shadow-2xl"
          onClick={(e) => e.stopPropagation()}
        >
          <div className="flex items-center gap-1 px-2.5 h-10 border-b border-default bg-surface-2 shrink-0">
            <span className="text-[13px] font-medium text-content truncate flex-1 min-w-0">
              {meta.file_name}
            </span>
            <div className="flex items-center rounded-md border border-default overflow-hidden mr-1">
              <button
                onClick={() => {
                  setTab('preview')
                  fetchCode()
                }}
                className={`inline-flex items-center gap-1 px-2.5 h-7 text-xs cursor-pointer transition-colors ${
                  tab === 'preview' ? 'bg-accent-soft text-accent' : 'text-content-tertiary hover:text-content'
                }`}
              >
                <Eye size={12} /> {t('html_card_preview')}
              </button>
              <button
                onClick={() => setTab('code')}
                className={`inline-flex items-center gap-1 px-2.5 h-7 text-xs cursor-pointer transition-colors ${
                  tab === 'code' ? 'bg-accent-soft text-accent' : 'text-content-tertiary hover:text-content'
                }`}
              >
                <Code2 size={12} /> {t('html_card_code')}
              </button>
            </div>
            <Tooltip label={t('html_card_exit_fullscreen')}>
              <button
                onClick={() => setFullscreen(false)}
                className="w-7 h-7 flex items-center justify-center rounded-md text-content-tertiary hover:text-content hover:bg-surface transition-colors cursor-pointer"
              >
                <Minimize2 size={13} />
              </button>
            </Tooltip>
          </div>
          <div className="flex-1 min-h-0">{body()}</div>
        </div>
      </div>
    )
  }

  // Collapsed mode (streaming): plain FileCard look handled by the caller;
  // this component never renders in collapsed state, see MessageBubble.
  if (collapsed) return null

  return (
    <div
      data-artifact-path={meta.abs_path || undefined}
      className="inline-flex flex-col w-full max-w-full mt-2 rounded-xl border border-default bg-surface overflow-hidden"
    >
      {header}
      {cardBody}
    </div>
  )
}

export default InlineHtmlCard
