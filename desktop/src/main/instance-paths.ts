import path from 'path'
import fs from 'fs'
import os from 'os'

/**
 * 多实例隔离的路径解析（maliang-4chain，2026-11-26）。
 *
 * 背景：本机上还装着另一个 maliang 实例（E:\maliang，数据 ~/.maliang，
 * 工作空间 ~/maliang，端口 9876）。原版把数据目录和 Electron 的 userData 都
 * 写死成单一位置，两个实例会互相踩：
 *   · MALIANG_DATA_DIR 恒为 ~/.maliang → 两实例共写同一份 config.json / run.log
 *   · userData 恒为 %APPDATA%/maliang  → requestSingleInstanceLock() 按 userData
 *     加锁，后启动的一方直接 app.quit()，表现为"双击图标毫无反应"
 *
 * 解析优先级：
 *   1. 显式环境变量（MALIANG_DATA_DIR / MALIANG_USER_DATA）——最高，便于临时指定；
 *   2. 向上查找 INSTANCE.json 哨兵文件——本实例的默认方式。用它而不是环境变量，
 *      是为了让桌面快捷方式能直接指向 electron.exe，不必再经过一个中间启动脚本：
 *      少一层进程，就少一处"父进程退出把子进程带走"的失败面。
 *   3. 都没有 → 返回原版行为（~/.maliang、空 userData 覆盖），逐字节不变。
 */

const SENTINEL = 'INSTANCE.json'
const MAX_WALK = 12

/** 哨兵文件里可选的显式路径覆盖（安装版用：程序目录与数据目录分离）。 */
interface SentinelOverride {
  dataDir?: string
}

function readSentinelOverride(sentinelFile: string): SentinelOverride {
  try {
    const parsed = JSON.parse(fs.readFileSync(sentinelFile, 'utf8')) as Record<string, unknown>
    const out: SentinelOverride = {}
    if (typeof parsed.data_dir === 'string' && parsed.data_dir.trim()) {
      out.dataDir = path.resolve(parsed.data_dir.trim())
    }
    return out
  } catch {
    return {}
  }
}

export interface InstancePaths {
  /** 可写数据目录：config.json / run.log / 浏览器配置。 */
  dataDir: string
  /** Electron userData；为空表示不覆盖默认值（即原版行为）。 */
  userData: string
  /** 是否处于隔离实例模式。 */
  isolated: boolean
  /** 命中的哨兵文件路径，便于日志与排查。 */
  sentinelPath: string | null
}

/** 从 startDir 逐级向上找 INSTANCE.json，找到即返回其所在目录。 */
function findSentinelDir(startDir: string): string | null {
  let dir = path.resolve(startDir)
  for (let i = 0; i < MAX_WALK; i++) {
    const candidate = path.join(dir, SENTINEL)
    try {
      if (fs.existsSync(candidate) && fs.statSync(candidate).isFile()) {
        return dir
      }
    } catch {
      // 读不了就继续往上走，不因为一次 IO 异常放弃隔离
    }
    const parent = path.dirname(dir)
    if (!parent || parent === dir) break
    dir = parent
  }
  return null
}

/**
 * @param fromDir 起始目录。主进程传 __dirname 即可（dev 下是 <root>/src/desktop/dist/main）。
 */
export function resolveInstancePaths(fromDir: string = __dirname): InstancePaths {
  const envData = process.env.MALIANG_DATA_DIR
  const envUserData = process.env.MALIANG_USER_DATA

  // 两种命中方式，殊途同归：
  //   · 源码/开发版：从 __dirname 向上爬，命中实例根的 INSTANCE.json；
  //   · 安装版：asar 的 fs 补丁让向上爬同样能命中 resources/INSTANCE.json
  //     （随 extraResources 打进安装包）。
  // 关键：命中后一律读取哨兵内的 data_dir 显式覆盖。安装版的程序目录
  // （如 E:\maliang\resources）不是数据目录，若不读覆盖，dataDir 会
  // 落到 resources/data——一份空目录，config.json 读不到，端口与工作
  // 空间全部回退默认值，从而与现有马良实例撞库。
  let sentinelDir = findSentinelDir(fromDir)

  let override: SentinelOverride = {}
  if (sentinelDir) {
    override = readSentinelOverride(path.join(sentinelDir, SENTINEL))
  } else if (process.resourcesPath) {
    // 兜底：向上爬没找到时，直接查 resources 目录（安装版正常不应走到这里）。
    const packagedSentinel = path.join(process.resourcesPath, SENTINEL)
    try {
      if (fs.existsSync(packagedSentinel) && fs.statSync(packagedSentinel).isFile()) {
        sentinelDir = process.resourcesPath
        override = readSentinelOverride(packagedSentinel)
      }
    } catch {
      // 读不了就退回默认行为
    }
  }

  const dataDir = envData
    ? path.resolve(envData)
    : override.dataDir
      ? override.dataDir
      : sentinelDir && sentinelDir !== process.resourcesPath
        ? path.join(sentinelDir, 'data')
        : path.join(os.homedir(), '.maliang')

  // userData 必须落在数据目录里，否则它会退回 %APPDATA%/maliang 与另一实例撞锁。
  const userData = envUserData
    ? path.resolve(envUserData)
    : sentinelDir || envData
      ? path.join(dataDir, 'electron-userdata')
      : ''

  return {
    dataDir,
    userData,
    isolated: Boolean(sentinelDir || envData || envUserData),
    sentinelPath: sentinelDir ? path.join(sentinelDir, SENTINEL) : null,
  }
}

/**
 * 确保隔离目录存在。userData 尤其要在 app.setPath 之前建好，
 * Electron 对不存在的 userData 目录容忍度很低（窗口状态、崩溃报告都写在这里）。
 */
export function ensureInstanceDirs(paths: InstancePaths): void {
  if (!paths.isolated) return
  for (const dir of [paths.dataDir, paths.userData].filter(Boolean)) {
    try {
      fs.mkdirSync(dir, { recursive: true })
    } catch {
      // 建不出来时让调用方的日志去说明，这里不抛，避免主进程起不来
    }
  }
}
