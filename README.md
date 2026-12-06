# pairwise-voice-message-record

## 领域

应用开发

## 主题

语音消息录制与发送

## 说明

起录按即采、时长按截断、取消按阈值。

## 目录

- `mobile/__init__.py`
- `mobile/voicerec.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_voicerec.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
