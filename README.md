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

[ProRes 母版与干净底片](https://github.com/ToTopAI/totop-kings-table-after-hours/releases/tag/masters-v1.0.0)

[渲染序列](https://github.com/ToTopAI/totop-kings-table-after-hours/releases/tag/frames-v1.0.0)　·　[底片说明](AfterHours-20261217/renders/README.md)

恢复单组时使用下表中的名称，例如 `python archive/restore.py --set studio,street`。不指定分组时仅恢复放映版。所有已发布分组均可用 `--set all` 一次还原。

| 分组 | 主要内容 | 文件数 | 首次下载 | 默认还原占用 | 硬链接还原占用 |
| --- | --- | ---: | ---: | ---: | ---: |
| screen | 放映页、海报、视频和版本别名 | 146 | 1.52 GiB | 3.26 GiB | 1.54 GiB |
| studio | 三维镜头、Blender 剪辑工程、分轨和美术资源 | 773 | 1.55 GiB | 3.00 GiB | 2.47 GiB |
| street | 第 19 条的独立街景、相机和播放器 | 554 | 1.51 GiB | 1.96 GiB | 1.67 GiB |
| edit | 剪辑、中间层与历史版本 | 577 | 6.95 GiB | 7.09 GiB | 7.00 GiB |
| capture | 实时演出的原始录制 | 1,041 | 11.38 GiB | 11.39 GiB | 11.38 GiB |
| tests | 试片、预览帧与检查记录 | 10,534 | 4.18 GiB | 3.56 GiB | 3.53 GiB |
| masters | ProRes 母片、干净画面和 edit/coda 同名引用 | 32 | 42.69 GiB | 68.21 GiB | 42.69 GiB |
| frames | 16 位渲染底片及原始 PNG 信息 | 5,335 | 60.96 GiB | 60.96 GiB | 60.96 GiB |
| **all** | 所有已发布分组 | 18,992 | 128.20 GiB | 159.42 GiB | 129.94 GiB |

表中按空目录首次恢复估算。部分附件由多个分组共用，合计已去重。磁盘还需留出临时下载及文件系统所占的空间。剪辑时请保留母片和分轨的相对位置。

**只取一条母片**　例如恢复《最后一个街口》的 60 帧竖版，用以下命令即可。末尾加 `--list` 会先列出分卷，不下载文件。

~~~sh
python archive/restore.py --set masters --match "*/masters/19-The-Last-Turn-Portrait-60p.mov"
~~~

**渲染底片**　原目录中的 JXL 与同名 pngmap 应成对保留。按镜头取用时，可运行 `python archive/restore.py --set frames --match "*/renders/suite_rattle/*"`。仅还原归档不需要额外依赖。若要在 Windows 下按[原始说明](AfterHours-20261217/renders/README.md)重建 PNG，请先在 Python 环境安装 numpy、opencv-python、Pillow 和支持 JPEG XL 的 imagecodecs，原工作区的工具目录未随项目分发。重建时会另占磁盘空间。

已下载附件可集中放在一个目录，再加 `--from-dir 附件目录` 离线还原。默认按原始路径复制文件，现有内容不一致时会停止。加入 `--link-duplicates` 可节省重复存储，硬链接文件会共享后续修改。

[当前附件索引](archive/index.json)　·　[SHA-256](archive/SHA256SUMS.txt)　·　[素材与工具说明](AfterHours-20261217/release/credits/README.md)　·　[发布文案](AfterHours-20261217/Publishing.md)

## 制作环境

三维工程基于 Blender 5.2 LTS 与 Godot 4.7.1。工作台中的外部软件、机器缓存、临时测试安装副本、原游戏内部测试和游戏实现未随项目分发。重新制作需要配置本机 FFmpeg、FFprobe、Python 依赖和相应字体。网页看片无需单独安装这些工具。素材授权和第三方声明见各自目录。
