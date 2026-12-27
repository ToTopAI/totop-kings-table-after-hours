# King’s Table · 最后一个街口 / The Last Turn

## 在 Windows 重看完整演出

双击 **Cinema.cmd** 可实时重现第 19 条横版 49 秒的运镜和配乐，从雨街一路走到桌边，留到最后一张牌落下。由 Godot 在现场绘制画面。流畅度取决于显卡，核对最终画质可看 19D 的 4K 60 帧成片。

- 空格暂停和继续，结束时按空格重播。R 从头开始，左右方向键每次跳 3 秒。
- 依次按数字 1 到 5 可直达街口、牌阵、推门、爵士乐和桌上玫瑰。F11 切换全屏，Esc 退出。
- 想自己走和推门，请改用 **Play.cmd** 或 **Lite.cmd**。以下按键用于这两种行走模式。

## 在 Windows 走一遍

将整个文件夹解压到 E 盘，在可写目录内双击 **Play.cmd**。需要支持 Vulkan 的 64 位 Windows 游戏电脑。首次构建着色器时会稍等片刻。如果想降低显卡负担，双击 **Lite.cmd**，以 720p 窗口关闭体积雾并降低镜面分辨率。启动器将临时路径和运行日志指向本文件夹的 runtime 子目录。

这是含有源码和编辑器的版本。另有只含运行时和游戏包的 Windows 轻装版。前台帧率上限为 60 帧，轻量模式为 45 帧。切换到其他窗口会暂停导览，并将后台帧率降到 5 帧。返回窗口即可继续。

开场由镜头带路。红色跑车驶过水洼后，留意倒影，再看看楼顶。最后一个街口向右拐，穿过双开门，走向那张留着位子的绿桌。28.8 秒后在桌边接管视角，随时也可以提前接管。

| 按键 | 动作 |
| --- | --- |
| W A S D 或方向键 | 接管并移动 |
| 鼠标 | 接管后环顾四周 |
| Shift | 加快脚步 |
| 面对两门把手按 E、点鼠标或继续向前 | 推开大门 |
| P | 跟拍时切换自由行走，自由行走时从头跟拍 |
| R | 回到街口，自由行走 |
| Tab | 释放或重新捕获鼠标 |
| F11 / Esc | 切换全屏 / 退出 |

活动范围是酒馆一侧的人行道和酒馆内部。城市天际线与车道构成远景。全程没有任务、人物、指引或战斗。可自由录制自己的镜头。原生工程入口为 `source/project.godot`。本场景使用 Godot 4.7.1 Forward+ 和专为短片制作的 3D 布景。与原游戏存档、登录和联网功能完全独立。对外发布请注明 *Promotional 3D short inspired by King’s Table*。

## The native cinema edition

Run **Cinema.cmd** for the 49-second performance, drawn in real time to the stereo mix of the widescreen film. Use the space bar to pause or replay. R restarts, left and right skip three seconds and keys 1 through 5 jump to the street, the cards, the doors, the music and the tabletop rose. F11 toggles fullscreen. Esc exits.

## Walking the route

Extract the full folder to a writable directory on the E drive. Double-click **Play.cmd** on 64-bit Windows with a Vulkan-capable GPU. **Lite.cmd** runs at 1280 × 720 with simpler reflections and fog. Allow the shaders to warm up on first launch. The standard frame cap is 60 fps and Lite is capped at 45 fps. The player pauses and drops to 5 fps while in the background.

The guided camera follows the wet pavement, looks up at the cards above the rooftops and turns right at the double doors. You can take over with WASD or the arrow keys at any point. Move the mouse to look, hold Shift to move faster and face the handles to press E, click or walk forward through the entrance. P toggles between taking over and playing the guided route from the beginning. R resets to free walk. Tab releases the pointer, F11 toggles fullscreen and Esc exits.

This self-contained promotional set covers the eastern sidewalk and the interior. It has no quests, character models, account access, purchases or game saves. The filmed version uses a deterministic camera, a separate recording for each aspect ratio, a bespoke score and an offline sound mix. Interactive performance and sound vary with your route and hardware.

## Credits

- Built with [Godot Engine 4.7.1](https://godotengine.org/license/). See [license](credits/Godot-LICENSE.txt) and [third-party notices](credits/Godot-COPYRIGHT.txt).
- Surface textures from [Poly Haven](https://polyhaven.com/license), CC0. See [individual assets](credits/surfaces.json).
- Orchestral samples from [Versilian Studios Chamber Orchestra 2 Community Edition](https://versilian-studios.com/vsco-community/), CC0.
- King’s Table identity, card design and game audio are used for this production. The engine and sample licenses cover their respective components only.
