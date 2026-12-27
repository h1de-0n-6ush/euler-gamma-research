# Open Math OS 分轮调度

在仓库根目录运行。使用 Python 3.10+、已配置的 open-math-os-platform 技能和 Windows 凭据管理器。自动模式还需要已登录的 Codex CLI。脚本用现有 Round 35A 标签定位项目，找不到唯一项目就报错。不要把私密标识写进任务单。

## 交互派发

~~~powershell
python scripts/omo_round.py validate 35
python scripts/omo_round.py start 35
~~~

现有 jobs/round_35.json 的 attach=true 只读取同名会话，缺失或未送达时不补发。新轮在 jobs/round_36.json 保存下列格式，检查后运行 start 36。省略 attach 才允许创建全新轨道。标签为 Round 空格加轮次和轨道名。每轨只允许单次交付，不要在同名会话里追加对话。

~~~json
{"jobs":[{"track":"A","model":"kimi","effort":"high","task":"独立审查指定的自足引理，列出适用条件及反例标准。","check":"check35"}]}
~~~

模型别名见脚本 MODELS。check35 只验证第35轮已有有限恒等式，不验证任意新命题。未配置检查显示 SKIP。新增检查时在 CHECKS 注册受信任的固定参数列表，如 ["lake","env","lean","Proof.lean"]，确保非零退出表示失败。禁止执行外部模型返回的代码。验算默认限时180秒，原始输出存于本机 results/round_N/。提醒包括 notice.txt 和 Windows 提示音，静音时查看文件。

## 由用户从独立系统终端启动自动闭环

~~~powershell
python scripts/omo_round.py auto 36 --rounds 2 --workers 3 --timeout 14400
~~~

这里最多处理第36、37轮。已有任务单直接续跑，缺单才启动一次只读、临时的 codex exec 主控，输入黑板和上一轮截断摘要，输出任务单或停止请求。每批外部轨道结束并校验后才进入下一次冷启动。轮数用尽时保留本轮摘要，不再启动额外模型。请勿在当前 Codex 回合里运行 auto 或前台 run。自动模式会按任务单发起真实外部研究。Codex 生成任务单消耗额度，外部等待阶段没有 Codex 调用，平台推理仍按平台自身计费。脚本不会自动将模型结论升级为已证定理。

## 恢复与审查

- 进程锁防止双开。start 启动无窗口 worker，命令返回只确认进程已创建。前台排错可在普通终端执行 python scripts/omo_round.py run 35。日志为 results/round_N.log。
- 外层系统进程通过 chat_changes 和低频历史快照核实状态，读取失败自动重连。默认不限制研究时间。--timeout 单位为秒，是每轮软检查点，允许当前请求或校验结束，不调用 chat_stop。再次执行相同命令可续跑。
- 同轮任务单冻结。每轨写前检查点防止在断网、崩溃后重复派发。UNKNOWN_SEND、UNCONFIRMED、AMBIGUOUS、MISSING 需要核对平台记录，原命令重启只会重新查找，不会自动重发。仅确认失败后用新轮标签续研。错误事件、空答复、INTERRUPTED 均不算成功。自动模式在未决、远端失败或检查失败时暂停。
- 审查只先读 state/board.md 和 results/round_N_summary.md。每轨列出状态、校验、短摘录或错误、本机最终答复路径。未下载推理过程。摘录优先使用结论、条件、缺口行，旧答复回退为首尾片段。只对关键争议局部取证。审定后由主控更新黑板。
- results/ 和后续任务单默认被 Git 忽略。请勿强制提交。离线测试运行 python scripts/test_omo_round.py。

## 自动回收 VM 槽位

首次运行前执行 `python -m pip install --user websocket-client==1.9.2`。运行时接口随 Open Math OS 客户端版本变化。连接失败时保留结果，并在摘要的 VM 行显示错误类别。凭据和平台标识仅在内存中使用。

- start、run 和 auto 在单轨正式结束、正文和校验状态落盘后处理该轨。启动续跑和本轮结束时补查。attach 任务保持只读。仅在同名会话唯一、模型匹配、两次队列读取均为空、实时历史尾部仍为同一序号的 turn_complete 时调用 sessions.stop。它保留聊天记录。请勿在托管会话中追加新消息，平台的检查和停止是分开的操作。
- released 和 inactive 表示确认已释放。pending 表示已请求停止，仍需复核。held 表示条件不满足。retry 和 offline 表示连接或运行时问题。回收结果独立写入 results/round_N/轨道名.slot。未完成、中断、失败、正文缺失的任务不自动停止。验算 FAIL 仍保留供审查。
- 旧版本监听进程在运行时，可以从系统终端运行 `python scripts/omo_round.py handover 36`。它等旧进程释放锁，接管已派发任务并回收，不重发。仅补查已完成轨道使用 `python scripts/omo_round.py cleanup 36`。两者均核对任务单指纹。
- 收到 HTTP 429 时暂停新提交。START_BLOCKED 和 DEFERRED 分别表示发起请求受阻和未提交。已入队的消息不能重新提交。SUBMITTED 仅代表请求已接受。

## ?? Webhook ??

? 36 ??? review36.py ????????????
`python scripts/omo_wake.py watch 36 <??????>`?????????????????????????????? 127.0.0.1 ?? POST???????? T3 CLI ???????????????????????????????????????? T3 ???????????????????????????????????????

`test` ?? `watch` ??????????results/wake_36_???/accepted ?? CLI ???ack ?????????? `python scripts/omo_wake.py ack 36 ???` ????? accepted ??????????????????????uncertain ???????????????????? T3 ??????????????????????????
