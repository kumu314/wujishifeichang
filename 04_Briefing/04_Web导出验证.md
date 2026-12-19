# Web 导出验证

## 结论

Godot 4.8 WebGL 2.0 单线程导出可在本机离线打开并完成五机演示。当前没有公网托管链接，未做手机或另一台设备的实测，也没有外部网络加载数据。

## 产物

- 发布包：`FiveFlight_Web.zip`，13 个文件，11,420,357 字节。
- 内容：`web/` 内的 `index.html`、`index.js`、`index.wasm`、`index.pck`、`index.png`、两个音频 worklet、Godot 许可和字体许可；外层附 `Start.cmd`、`launch.py`、`ReadMe.txt`。
- 导出日志：`work/export3.txt`。逐文件校验值：`03_Demo/qa/web-build.sha256`。
- 备份视频：`FiveFlight.mp4`，60 秒，H.264，1440 帧，22,794,169 字节，无音轨。

## 本地启动步骤

1. 完整解压到 D 盘，不要只双击 `index.html`。
2. 命令行可用 Python 3.9+ 时双击 `Start.cmd`。
3. `launch.py` 只监听 `127.0.0.1`，自动打开浏览器；若未自动打开，复制窗口显示的本机地址到 Chrome 或 Edge。
4. 演示结束保留启动窗口，按 Ctrl+C 停止。

## 实测方法

用本地 Python HTTP 服务加载 `work/web/index.html`，通过 Chrome DevTools Protocol 驱动 Edge 无头浏览器。脚本为 `work/verify_web.py`，浏览器为 Microsoft Edge 159.0.0.0，WebGL 2.0 / SwiftShader 兼容路径。

最终构建的完整自动化日志在 `work/edge.txt`，结果为：

```text
SELECT CJ-6 → ROLL → LIFT WINDOW → AIR → PASS → SOLVED 0 1
SELECT Y-12 → ROLL → LIFT WINDOW → AIR → PASS → SOLVED 1 2
SELECT Q-5  → ROLL → LIFT WINDOW → AIR → PASS → SOLVED 2 3
SELECT J-7  → ROLL → LIFT WINDOW → AIR → PASS → SOLVED 3 4
SELECT J-8  → ROLL → LIFT WINDOW → AIR → PASS → SOLVED 4 5
WEB_OK 5 selections / 5 climbs / 5 correct answers
```

截图在 `03_Demo/qa/`：菜单、滑跑、爬升、五机档案和结果页。桌面 Godot 复验在 `03_Demo/qa/engine.txt`，五架飞机、五次爬升、五次正确答题，`ERRORS=0`。

## 已知边界

- `work/web_all.txt` 记录过一次 Chrome 运行中途 CDP 连接重置；随后改用 Edge 完成上述全量流程。该记录保留，未删改。
- 无公网链接，未做手机、另一台电脑、外部托管、弱网、长时间运行和帧率测量。
- 浏览器截图为 1280×720 视口的 960×540 渲染，导出设置仍见 `export_presets.cfg`。
