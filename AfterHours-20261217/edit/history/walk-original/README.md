# 第 19 条早期工作备份

正式交付在主目录下的 masters 和 release。此处留存加入完整片尾之前的版本，原 MP4 可直接播放。

工作母版和当前母版有 5,376 个相同的 ProRes 画面数据包。为节省 E 盘空间，工作备份按文件保留原封装、原始音轨和改动的尾帧。每份 .mov.history.zip 内含 exclusive.bin 和 restore.json。后者按顺序给出独有字节数、当前母版中的起始字节和引用长度，最后附上原文件的 SHA-256。不能单独移动这些存档或改写当前母版。

如需取回早期的 MOV，请在制作目录的 PowerShell 中运行以下命令。可以在命令结尾加上一个不带后缀的英文文件名，仅恢复该版本。恢复时逐字节复核原文件的散列值。正式成片和当前剪辑工程不依赖这些存档。

```powershell
. .\studio.ps1
python src/splices.py --test
python src/splices.py --restore
```
