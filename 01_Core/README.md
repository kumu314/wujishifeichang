# 五机试飞场  /  01  起飞线

只把本批 assets 中两件 GLB 放到原型副本同名目录。原型使用米制、Y 向上、机头朝 −Z。飞机放在 (0, 1.73, 49)，Prop 为直属节点，原点 (0, 0, −3.566)，绕局部 Z 转动。无需改脚本。parts/runway.glb 与本批场景相同，供单独组装。

- Blender 4.5.3 打开 Core.blend，切换集合 trainer、runway 单独编辑。预览为 Cycles 渲染。
- 依据用户给出的[初教-6尺寸来源](https://rfb.ln.gov.cn/rfb/rfzs/4B1546A1C956408E94A603C5044601BB/index.shtml)取 10.18 × 2.94 × 8.46 m（翼展 × 停机高度 × 长度）。细部、美术涂装和编号为虚构。调研三视图仅参考轮廓。
- Godot 4.8 在原型副本内无窗口导入并实例化，逐表面比对材质，检查起点、方向、轮底与桨尖轨迹。读数见 qa/godot.txt，文件哈希见 qa/metrics.csv。未做 Web、手机、实机画面与帧率验收。
- 重建用 blender -b --factory-startup -P src/build.py -- 新输出目录 all。编辑后仅重导用 blender -b Core.blend -P src/export.py -- 新输出目录。运行 python src/metrics.py 输出目录 重新统计。check.ps1 在独立目录复制原型入口与字体、导入 GLB 后运行 inspect.gd。

## 导出统计

| GLB | 三角面 | 字节 | 节点 | 材质 | 表面 |
|---|---:|---:|---:|---:|---:|
| assets/airfield.glb | 2352 | 134468 | 2 | 10 | 10 |
| assets/trainer.glb | 13266 | 809828 | 6 | 23 | 54 |
| parts/runway.glb | 2352 | 134468 | 2 | 10 | 10 |

运行时只算 assets 两件，共 15,618 三角面、944,296 字节。parts 与场景合包内容重复，不叠加统计。
