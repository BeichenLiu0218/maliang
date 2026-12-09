import path from 'path'
import fs from 'fs'
import os from 'os'

/**
 * 四链工作空间种子释放（2026-12-08）。
 *
 * 背景：四链智能体（创新链/产业链/人才链/资本链）不是代码，而是工作空间运行时
 * 数据——`<工作空间>/agents/team.json` + 各智能体目录。此前它们只随
 * "工作空间交付 zip" 分发，别人只装 exe 时团队里只有 default 主助手。
 *
 * 本模块把种子目录（resources/workspace-seed，随 extraResources 打进安装包）
 * 在后端启动前释放到实际工作空间：
 *   · 仅当 `agents/team.json` 缺失时才动作——已有团队的老用户零影响；
 *   · 逐文件"缺才补"（copy if not exists），绝不覆盖用户已有文件；
 *   · 工作空间定位与后端 Python 侧同一规则：config.json 的 agent_workspace
 *     字段，缺省回退 ~/maliang。
 *
 * 种子内容剔除了一切运行时数据（memory/tmp/artifacts/reports/websites/*.db），
 * 只含智能体身份层、运行时代码、业务技能、subagents、knowledge 与根身份文件。
 */

const SEED_DIR_NAME = 'workspace-seed'

/** 解析后端实际使用的工作空间路径（与 agent/team.py 的 instance_root 规则一致）。 */
function resolveWorkspaceDir(dataDir: string): string {
  try {
    const configPath = path.join(dataDir, 'config.json')
    if (fs.existsSync(configPath)) {
      const config = JSON.parse(fs.readFileSync(configPath, 'utf-8')) as Record<string, unknown>
      const ws = config.agent_workspace
      if (typeof ws === 'string' && ws.trim()) {
        return path.resolve(ws.trim())
      }
    }
  } catch {
    // 读不了 config 就走默认——与后端回退行为一致
  }
  return path.join(os.homedir(), 'maliang')
}

/** 定位种子目录：安装版在 <resources>/workspace-seed；源码运行在 <repo>/desktop/resources/workspace-seed。 */
function findSeedDir(fromDir: string): string | null {
  const candidates = [
    // 安装版：asar 的 fs 补丁让 process.resourcesPath 即程序 resources 目录
    process.resourcesPath ? path.join(process.resourcesPath, SEED_DIR_NAME) : '',
    // 源码运行：dist/main → ../../resources/workspace-seed
    path.resolve(fromDir, '..', '..', 'resources', SEED_DIR_NAME),
    path.resolve(fromDir, '..', 'resources', SEED_DIR_NAME),
  ].filter(Boolean)
  for (const dir of candidates) {
    try {
      if (fs.existsSync(path.join(dir, 'agents', 'team.json'))) return dir
    } catch {
      // 忽略，试下一个候选
    }
  }
  return null
}

/**
 * 递归把种子内容补进目标目录：只拷目标中不存在的文件；已存在的文件与目录
 * 一律不动。种子中没有、目标里有的东西（用户自己的会话/记忆/技能）保持原样。
 */
function mergeSeedInto(seedDir: string, targetDir: string): { files: number; skipped: number } {
  let copied = 0
  let skipped = 0
  fs.mkdirSync(targetDir, { recursive: true })
  for (const name of fs.readdirSync(seedDir)) {
    const s = path.join(seedDir, name)
    const t = path.join(targetDir, name)
    const st = fs.statSync(s)
    if (st.isDirectory()) {
      const r = mergeSeedInto(s, t)
      copied += r.files
      skipped += r.skipped
    } else {
      if (fs.existsSync(t)) {
        skipped++
      } else {
        fs.copyFileSync(s, t)
        copied++
      }
    }
  }
  return { files: copied, skipped }
}

export interface SeedResult {
  seeded: boolean
  workspace: string
  copied: number
  reason?: string
}

/**
 * 首启释放入口。在 startBackend() 之前 await 调用；任何失败都只记日志，
 * 不阻断启动（最坏情形=团队里只有 default，与集成前行为一致）。
 *
 * @param dataDir 本实例数据目录（INSTANCE_PATHS.dataDir）
 * @param fromDir 主进程 __dirname（用于定位种子目录）
 */
export function seedWorkspaceIfMissing(dataDir: string, fromDir: string = __dirname): SeedResult {
  const workspace = resolveWorkspaceDir(dataDir)
  try {
    const seedDir = findSeedDir(fromDir)
    if (!seedDir) {
      console.log('[seed] workspace-seed not bundled; skip')
      return { seeded: false, workspace, copied: 0, reason: 'no seed dir' }
    }
    const teamFile = path.join(workspace, 'agents', 'team.json')
    if (fs.existsSync(teamFile)) {
      console.log(`[seed] team.json already present at ${teamFile}; skip`)
      return { seeded: false, workspace, copied: 0, reason: 'already seeded' }
    }
    const { files } = mergeSeedInto(seedDir, workspace)
    console.log(`[seed] four-chain workspace seeded into ${workspace} (${files} files from ${seedDir})`)
    return { seeded: true, workspace, copied: files }
  } catch (err) {
    console.error('[seed] failed:', (err as Error).message)
    return { seeded: false, workspace, copied: 0, reason: (err as Error).message }
  }
}
