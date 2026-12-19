# 五机试飞场 · 02  /  飞行线与展廊

![停机线背后的机库和塔台](preview/01.png)

## 在原型中使用

将本批 `assets/trainer.glb` 和 `assets/airfield.glb` 放到原型副本同名位置。两件配套使用即可，原入口和逻辑保持原样。需要单独组装时，用 `parts` 中 13 个文件共同替代 airfield，保持各根节点变换为单位变换，勿与合包叠放。每件保留场内位置，建筑和展品的子节点有自身枢轴。展品不带动画、脚本或碰撞。

- Godot 取米制，+Y 向上，初教-6 朝 −Z，起点 (0, 1.73, 49)。螺旋桨是直属子节点 `Prop`，轴心 (0, 0, −3.566)，绕局部 Z 旋转。
- 跑道宽 30 m，Z 从 −119 到 73。东侧为机库、塔台、停机坪和静态地勤车。西侧四个展台按运-12、强-5、歼-7、歼-8排列。建筑标号、涂装和布局均为美术设计。
- [全场俯视](preview/02.png) · [西侧展区](preview/03.png) · [塔台和机库](preview/04.png) · [运-12](preview/05.png) · [三架静展](preview/06.png)。六张为 Blender 渲染，使用独立灯光。

## 验收

Godot 4.8 Standard 在隔离的原型副本中导入并实例化 15 个 GLB，检查 322 个表面，错误数 0。逐项核对零件与合包位置、材质名、基色、金属度、粗糙度、发光和根节点。轮底 Y=0.130 m，道面约 0.1303 m。桨叶按每次 5° 转 72 次，转轴固定，抽样最低点高出最高反光标约 0.362 m。原型的加速、过早抬头、通关、档案、问答、重置、超出跑道及按键和指针回归均通过。此批只验证了桌面无窗口运行，未测 Web、手机、GPU 帧率。

[导入日志](qa/godot.txt) · [流程](qa/flight_smoke.txt) · [输入](qa/input_smoke.txt) · [交互](qa/recipient_qa.txt) · [文件校验值](qa/metrics.csv)

## 资料边界

- [辽宁省国防动员办公室](https://rfb.ln.gov.cn/rfb/rfzs/4B1546A1C956408E94A603C5044601BB/index.shtml)的初教-6比例按翼展、机长、停机高度取 10.18、8.46、2.94 m。三视图只辅助辨认轮廓。
- [民航局运-12系列介绍](https://www.caac.gov.cn/GYMH/MHBK/HKQJS/201509/t20150923_1838.html)的比例取 17.24、14.86、5.58 m。运-12展台朝 +X，世界 X 为机长，Z 为翼展。
- [校方报道](https://www.zua.edu.cn/info/1063/6991.htm)用于校园五机背景。强-5、歼-7、歼-8只做系列剪影。三者的几何包围盒只用于场景排布，不能据此推断实机尺寸、校园子型号或涂装。各机均无武装。

## 编辑与复验

用 Blender 4.5.3 打开 Field.blend。按集合编辑零件，保留集合的 origin 和对象的 batch、pivot 属性。以下命令在本批目录执行，新目录用于存放重建结果。生成器会重建网格，已有手工修改时只运行导出命令。

```powershell
blender -b --factory-startup -P src/build.py -- new_field full all
blender -b Field.blend -P src/export.py -- revised
blender -b Field.blend -P src/render.py -- revised/preview 1 2 3 4 5 6
python src/metrics.py revised
```

`src/check.ps1` 参数为 -Out 资产目录、-Proto 原型目录、-Godot 引擎程序、-Lab 独立检查目录，均用绝对路径。它将入口副本和新资产放入独立目录并运行 `inspect.gd`。三个原型回归测试的日志仅作记录，原型代码未随包发布。

## 导出统计

| GLB | 三角面 | 字节 | 节点 | 材质 | 表面 |
|---|---:|---:|---:|---:|---:|
| assets/airfield.glb | 49264 | 2999404 | 14 | 46 | 134 |
| assets/trainer.glb | 13266 | 809828 | 6 | 23 | 54 |
| parts/apron.glb | 2496 | 139064 | 1 | 11 | 11 |
| parts/gallery.glb | 5308 | 264912 | 1 | 12 | 12 |
| parts/ground_service.glb | 1748 | 95932 | 1 | 11 | 11 |
| parts/hangar.glb | 6960 | 412652 | 1 | 19 | 19 |
| parts/j7.glb | 1156 | 79196 | 1 | 9 | 9 |
| parts/j8.glb | 1320 | 90008 | 1 | 8 | 8 |
| parts/lights.glb | 4852 | 266844 | 1 | 7 | 7 |
| parts/q5.glb | 1320 | 89920 | 1 | 8 | 8 |
| parts/runway.glb | 2352 | 134468 | 2 | 10 | 10 |
| parts/signs.glb | 3108 | 159312 | 1 | 7 | 7 |
| parts/tower.glb | 3612 | 196572 | 1 | 13 | 13 |
| parts/trees.glb | 12436 | 914708 | 1 | 9 | 9 |
| parts/y12.glb | 2596 | 172792 | 1 | 10 | 10 |

运行时只算 assets 两件，共 62,530 三角面、3,809,232 字节。parts 与场景合包内容重复，不叠加统计。
