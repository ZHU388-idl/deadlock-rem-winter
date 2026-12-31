# Rem · 冬夜送魂人

**The Midwinter Watch** · 《Deadlock》圣诞主题同人模型 V2

离午夜还有五分钟。Rem 一手提着烛台，一手抱着星纹枕头，背上的 Big Ball 透出一点绿光。

[Blender 工程](./Rem_Winter_v2.blend) · [GLB 模型](./Rem_Winter_v2.glb) · [透明背景图](./Rem_Cutout.png) · [作品说明](./作品说明.txt)

![Rem 戴着红色圣诞帽，歪头靠在枕头上，小跟班站在雪地里](./Rem_Hero.png)

## 造型细节

眼窝和嘴缝与面部共用一张连续网格。关掉发光材质后，能看清眼窝向内凹陷的轮廓。烛台的黄铜提环卡在拇指与弯曲的指尖之间，另一只手把枕头压在脸颊旁。

![抱枕、眼窝白模、握烛手势与 Big Ball 球壳](./Rem_Details.png)

| [正面](./Rem_Front.png) | [侧面](./Rem_Profile.png) | [背面](./Rem_Back.png) |
|:---:|:---:|:---:|
| ![正面](./Rem_Front.png) | ![侧面](./Rem_Profile.png) | ![背面](./Rem_Back.png) |

[半身像](./Rem_Portrait.png) · [面部白模](./Rem_Clay.png) · [握烛特写](./Rem_Grip.png) · [枕头特写](./Rem_Pillow.png)

## 查看模型

用 Blender 4.5.3 LTS 打开 `Rem_Winter_v2.blend`。睡衣纹样与夜景均已内嵌。按 `F12` 渲染主视角，集合 09 中另有六台相机。Big Ball 和枕头分别放在集合 06 和 10。

通用版 `Rem_Winter_v2.glb` 包含 17 个网格、41 种材质和 777,046 个三角面。棚灯、夜景和光晕合成保留在 Blender 工程内。

## 从脚本生成

[Source](./Source/) 中包含建模、渲染和检查脚本。生成脚本会重置当前场景，请使用独立的 Blender 后台进程。在项目根目录执行以下命令，输出会写入 `Source/Rebuild/`。

```sh
blender --background --factory-startup --python-exit-code 1 --python Source/core.py -- make
blender --background --factory-startup --python-exit-code 1 --python Source/shots.py -- Hero Back Front Profile Portrait Grip Pillow
blender --background --factory-startup --python-exit-code 1 --python Source/cutout.py
blender --background --factory-startup --python-exit-code 1 --python Source/clay.py
blender --background --factory-startup --python-exit-code 1 --python Source/roundtrip.py
```

角色原型来自 Valve 的《Deadlock》。本项目为非官方同人静态展示作品，未绑定骨骼，也未制作游戏内替换文件。
