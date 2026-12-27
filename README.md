# King’s Table · After Hours

一场从纸牌王国走到午夜酒馆的短片放映。19 个创意，26 条可直接播放的剪辑，含总预告、正式版、样片和横竖屏版本。

**快速看片**　[总预告](https://github.com/ToTopAI/totop-kings-table-after-hours/releases/download/v1.0.0/Film-00.mp4)　·　[最后一个街口](https://github.com/ToTopAI/totop-kings-table-after-hours/releases/download/v1.0.0/Film-19.mp4)　·　[4K 竖版](https://github.com/ToTopAI/totop-kings-table-after-hours/releases/download/v1.0.0/Film-19C.mp4)　·　[4K 横版](https://github.com/ToTopAI/totop-kings-table-after-hours/releases/download/v1.0.0/Film-19D.mp4)

[全部影片与版本](archive/films.md)　·　[放映版下载页](https://github.com/ToTopAI/totop-kings-table-after-hours/releases/tag/v1.0.0)　·　[原始项目说明](AfterHours-20261217/README.md)

第 01 至 18 条使用 Blender 制作。第 19 条在一段单独搭建的 Godot 街景里拍摄，包含可自由行走的演出版本。仓库保留短片的制作脚本，不含原游戏源码、账号或后台服务。

## 选片与恢复

直接看一条时，点击影片链接即可。要离线观看全部版本，先下载本仓库的源码包并解压，在根目录用 Python 3.12 或更高版本运行以下命令。

~~~sh
python archive/restore.py --set screen
~~~

完成后打开 [Screening.html](AfterHours-20261217/Screening.html)。19 个创意均可切换版本。［正式版］页面只列人工选定的交付版本。列出附件或只检查已有文件时，分别加上 `--list` 或 `--check`。

[第 19 条 Windows 独立体验包](https://github.com/ToTopAI/totop-kings-table-after-hours/releases/download/project-v1.0.0/19-The-Last-Turn-Player-Win64.zip)　·　[制作工程、声音与街景](https://github.com/ToTopAI/totop-kings-table-after-hours/releases/tag/project-v1.0.0)　·　[可走场景说明](AfterHours-20261217/play/win64/README.md)

恢复单组时使用下表中的名称，例如 `python archive/restore.py --set studio,street`。不指定分组时仅恢复放映版。所有已发布分组均可用 `--set all` 一次还原。

| 分组 | 主要内容 | 原始路径数 |
| --- | --- | ---: |
| screen | 放映页、海报、视频和版本别名 | 146 |
| studio | 三维镜头、Blender 剪辑工程、分轨和美术资源 | 773 |
| street | 第 19 条的独立街景、相机和播放器 | 554 |
| edit | 剪辑、中间层与历史版本 | 577 |
| capture | 实时演出的原始录制 | 1,041 |
| tests | 试片、预览帧与检查记录 | 10,534 |

分组间共用相同文件，恢复程序会自动找到所需附件。母版可按需单独取用，使用 --link-duplicates 可避免为相同的剪辑引用多占约 25.5 GiB。按镜头取用时可以加 `--match "*19-The-Last-Turn*"`。剪辑工程需要关联的母片和分轨，请保留目录相对位置。

已下载附件可集中放在一个目录，再加 `--from-dir 附件目录` 离线还原。默认按原始路径复制文件，现有内容不一致时会停止。加入 `--link-duplicates` 可节省重复存储，硬链接文件会共享后续修改。

[当前附件索引](archive/index.json)　·　[SHA-256](archive/SHA256SUMS.txt)　·　[素材与工具说明](AfterHours-20261217/release/credits/README.md)　·　[发布文案](AfterHours-20261217/Publishing.md)

## 制作环境

三维工程基于 Blender 5.2 LTS 与 Godot 4.7.1。工作台中的外部软件、机器缓存、临时测试安装副本、原游戏内部测试和游戏实现未随项目分发。重新制作需要配置本机 FFmpeg、FFprobe、Python 依赖和相应字体。网页看片无需单独安装这些工具。素材授权和第三方声明见各自目录。
