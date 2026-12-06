# pairwise-voice-message-record

## 领域

应用开发

## 主题

语音消息录制与发送

## 说明

起录按即采、时长按截断、取消按阈值。

## 目录

- `mobile/__init__.py`
- `mobile/voicerec.py`：语音消息录制与发送核心，15 个入口
- `tests/test_voicerec.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

## 修复映射

| 故障现象 | 修复纲领 | 入口 | 规则 |
| --- | --- | --- | --- |
| 按住录音松手后只有零点几秒，前面的话没录上 | 起录按即采 | `vor_start_immediate` | 按下即开始采集，`captured_at` == `press_at`，开场白 `missed_ms` 为 0；旧实现等第一次音频回调，丢失约 350ms |
| 录制超过六十秒没有提示，对方只听到前三十秒 | 时长按上限截断 | `vor_duration_cap` | 录满 `MAX_DURATION_MS`（60 秒）自动停止并返回上限提示；超长输入在入口截到 60 秒；30 秒只保留作审计对照 |
| 上滑取消，松手后消息还是发出去了 | 取消按滑动阈值 | `vor_slide_cancel` | 向上位移达到 `DEFAULT_CANCEL_THRESHOLD_PX`（80px）即进入取消态，`send=False`；阈值以下仍可发送 |
| 录音时来电话，中断了但界面还在计时 | 中断按焦点丢失 | `vor_focus_interrupt` | 来电 / 失焦 / 退后台 / 音频打断均判为中断：停止录音、计时冻结在中断时刻 |
| 连续录三条，第二条的波形是第一条的 | 波形按会话隔离 | `vor_waveform_session` | 每条录音按 `session_id` 持有独立波形；新会话清空上一条，复用 `previous_session_id` 的波形会被判为未隔离 |
| 发送后对方只听到前三十秒（文件被裁剪） | 发送按文件完整 | `vor_file_complete` | 附件覆盖时长必须等于整段时长（含文件校验和）；不再按 30 秒裁剪 |

其余九个生命周期入口：`load_voicerec` / `build_voicerec` / `render_voicerec` /
`validate_voicerec` / `metrics_voicerec` / `audit_voicerec` / `fallback_voicerec` /
`determinism_voicerec` / `replay_voicerec`。

所有入口 `fn(1)` 返回带 `ok=True` 的证据字典，对无参 / `None` / 字符串 / 对象 /
列表 / 脏字典输入不抛异常，且可 JSON 序列化。六个 `vor_*` 入口同时给出
`legacy`（旧实现复现）与 `fixed`（修复后）两组证据；`audit_voicerec` 汇总
六组 `fix_groups`，`replay_voicerec` 回放六条故障脚本。

## 状态

```bash
python3 -m pytest -q                      # 15 契约用例全部通过
python3 mobile/voicerec.py check          # 15 入口 + 6 组场景自检，退出码 0
python3 mobile/voicerec.py audit          # 六组修复 all_fixes_verified=true
python3 mobile/voicerec.py replay         # 六条故障脚本 all_checks_met=true
```
