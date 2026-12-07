# pairwise-webview-cache-auth

## 领域

应用开发

## 主题

WebView 缓存与登录态

## 说明

登录按透传、缓存按失效、退出按清理。

## 目录

- `mobile/__init__.py`
- `mobile/webview.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_webview.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
