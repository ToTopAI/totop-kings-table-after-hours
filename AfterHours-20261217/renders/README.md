# 三维渲染底片

每个镜头单独一个目录，画面为 1440 × 2560、16 位 RGB，帧号从 0001 开始。

为给后续镜头留出 E 盘空间，已经完成交付检查的部分中间帧使用无损 JPEG XL 保存。每一帧的 .jxl 包含完整 RGB 图像，配套的 .pngmap 包含还原原始 PNG 所需的头尾、滤波器、时间戳和校验值。请把这两个文件放在一起。

合成脚本会优先读取 PNG，没有 PNG 时自动读取对应的 JXL。JPEG XL 解码库随工作区保存在 tools/imageio。看片、使用母版和 Blender 剪辑工程都无需解压底片。

如需在其他剪辑软件中导入完整的原始 PNG 序列，请在制作目录内使用 PowerShell。以第 7 条的门锁镜头为例，可执行以下两行。

```powershell
. .\studio.ps1
python src/neg16.py restore suite_rattle
```

也可以把镜头名换成整条片名，如 suite、palace、city、rain 或 jewels。恢复操作保留原有的 JXL，额外占用 E 盘空间。工具会比对原始 PNG 的 SHA-256。若当前仍有同名 PNG，工具会检查其内容，不会覆盖改动。

如需观看带字幕和混音的完整成片，请直接打开上级目录内的 [选片室](../Screening.html)。