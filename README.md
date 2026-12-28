# 赛博老爸 AI 教具 · 七科 3D 课堂 4.0

**[打开商用版 ↗](https://ziyueco.com/lab/)**　·　**[下载七科教师版](https://github.com/cyberdaddyleo/AI-jiaoju/releases/download/v4.0.0/AI-jiaoju-4.0-Teacher.zip)**　·　[所有版本与素材](https://github.com/cyberdaddyleo/AI-jiaoju/releases/tag/v4.0.0)　·　[使用说明](docs/使用说明.md)

要看清细胞核，直接点画面里的紫色结构。要比较两边的力矩，拖动杠杆上的钩码。七门课共 **550 件互动教具**，左侧按课题选模型和场景，练习跟在每件教具下方。

![七科选课页，右上角可打开商用版，也可为常用学科点亮星标](docs/home.png)

## 先打开一节课

1. **只想上课**　下载[教师版](https://github.com/cyberdaddyleo/AI-jiaoju/releases/download/v4.0.0/AI-jiaoju-4.0-Teacher.zip)，完整解压，用新版 Chrome、Edge 或 Safari 打开「赛博老爸AI教具·七科3D课堂.html」。课堂页本身可以单独拷走。需要按关键词找课时，把同包的「教具总目录.html」放在旁边。
2. **常用一门课**　点学科卡片的星标，下次在同一浏览器打开同一文件就会直接进入。点课堂左上角的学科名切换，点机器人回到选科页。也可下载[七科独立版](https://github.com/cyberdaddyleo/AI-jiaoju/releases/download/v4.0.0/AI-jiaoju-4.0-Subjects.zip)，只带走需要的学科。
3. **使用商用版**　点首页右上角或课堂顶栏的「[商用版 ↗](https://ziyueco.com/lab/)」。窄屏手机请先展开「教具库」。链接在新标签页打开，返回原页可以继续上课。
4. **从 Git 仓库启动**　完整拉取后直接打开根目录的 `index.html`，保留旁边的 `classroom/` 文件夹。也可以先打开「教具总目录.html」。无需安装 Blender 或启动服务器。

## 550 件教具怎么用

下表链接指向分科文件夹。各科的 `index.html` 可以独立运行，配套的「教具目录.html」可按课题、物件和部件检索。

| 学科 | 教具 | 一次课堂操作 |
| --- | ---: | --- |
| [语文](subjects/chinese) | 50 | 《桃花源记》里，点小船和岸边的桃林。听两句原文，再试着去掉“忽”字读一次。 |
| [数学](subjects/math) | 80 | 在「三视图」里藏起积木，先猜形状，再添一块积木，看哪个投影变了。 |
| [英语](subjects/english) | 50 | 在车站听售票员说发车时间。切到「我读 A」，在自己的回合接话。 |
| [物理](subjects/physics) | 110 | 给杠杆左侧挂 2 N、右侧挂 3 N。把左侧放在 39 cm 处，试着拖动右侧让杠杆平衡。 |
| [化学](subjects/chemistry) | 80 | 在水分子模型上点氧原子，再换成二氧化碳，从侧面比较键角。 |
| [生物](subjects/biology) | 100 | 在「水分进出植物细胞」里双击细胞核单独观察，返回原细胞后改变外液浓度，观察液泡。 |
| [地理](subjects/geography) | 80 | 在流域剖面上找到地下径流，沿箭头追踪降水如何汇入河道。 |

![选中细胞核，右侧显示结构和功能，外液条件与实验进度保持不变](docs/cell.png)

| 语文 · 桃花源记 | 英语 · 车站购票 |
| --- | --- |
| ![点桃林定位原文](docs/reading.png) | ![听辨发车时间](docs/station.png) |
| 数学 · 三视图 | 物理 · 杠杆平衡 |
| ![积木和投影](docs/projection.jpg) | ![按刻度拖动钩码](docs/lever.png) |
| 化学 · 蒸馏 | 地理 · 复合火山 |
| ![观察蒸气路径与冷凝](docs/distillation.jpg) | ![观察火山内部通道](docs/volcano.jpg) |

## 从备课到放映

- **课堂演示**　参数、标注和可操作部位随课题变化。可旋转的模型可以换角度查看，量具和正视实验装置以直接调节为主。内置 1,850 组预设、300 句英语配音和 189 句语文朗读。
- **随堂练习**　打开下方「随堂练习」就能用预设题。预设演示、练习与内置朗读支持离线使用。
- **我的课件**　点课题旁的「…」把教具加入课件，调整顺序后导出。换电脑前请备份，浏览器本地记录不会随文件自动迁移。
- **可选 AI 功能**　AI 创作和 AI 出题需联网并自行填写兼容的接口、模型名及 API Key。项目不含密钥。请在展示前核对生成内容，不要在提示词中提交学生隐私或密钥。

## 工程与插图

- [完整工程与 Blender 模型](https://github.com/cyberdaddyleo/AI-jiaoju/releases/download/v4.0.0/AI-jiaoju-4.0-Source-Blender.zip) 内含 46 份 Blender 工程。解压后打开「Blender模型索引.html」，按课题查找文件路径和场景名。仓库的 [source](source) 目录也提供完整工程。
- [透明插图](https://github.com/cyberdaddyleo/AI-jiaoju/releases/download/v4.0.0/AI-jiaoju-4.0-Illustrations.zip) 收录 550 张 PNG，解压后用「插图检索.html」查找。插图适用于备课和打印，需要演示时请打开教师版。
- [工程与构建说明](source/说明.md)　·　[版本核对](source/版本核对.md)　·　[教学参考](docs/教学参考.md)　·　[下载校验值](downloads/SHA256SUMS.txt)

本仓库版本供个人自用和非商业教学免费使用，未经书面授权禁止商用。详见[许可](LICENSE)与[第三方声明](THIRD_PARTY_NOTICES.txt)。商业用途请访问[商用版](https://ziyueco.com/lab/)。

Developed by @赛博老爸
