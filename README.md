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

已下载附件可集中放在一个目录，再加 `--from-dir 附件目录` 离线还原。默认按原始路径复制文件，现有内容不一致时会停止。加入 `--link-duplicates` 可节省重复存储，硬链接文件会共享后续修改。

[当前附件索引](archive/index.json)　·　[SHA-256](archive/SHA256SUMS.txt)　·　[素材与工具说明](AfterHours-20261217/release/credits/README.md)　·　[发布文案](AfterHours-20261217/Publishing.md)

## 制作环境

三维工程基于 Blender 5.2 LTS 与 Godot 4.7.1。工作台中的外部软件、机器缓存、临时测试安装副本、原游戏内部测试和游戏实现未随项目分发。重新制作需要配置本机 FFmpeg、FFprobe、Python 依赖和相应字体。网页看片无需单独安装这些工具。素材授权和第三方声明见各自目录。
