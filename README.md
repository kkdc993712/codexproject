# 一弧山河 · 泰安

64 秒原创城市意象短片。2.35:1 宽银幕，1920 × 816，24 fps，共 1536 帧，H.264 + AAC 立体声。中文画内字幕，无旁白。

## 圆弧从哪里来

| 时间 | 画面 | 动作与声音 |
| --- | --- | --- |
| 00:00–00:08 | 泰山云海 | 金弧引出朝阳，群鸟掠过。低音、钟声与五声音阶主题进入。 |
| 00:08–00:16 | 十八盘、挑山工 | 镜头从石阶向上，鼓点落在肩头，弧线描过扁担。 |
| 00:16–00:23 | 岱庙、檐铃 | 从殿宇全景切至檐角，金线和钟音呼应。 |
| 00:23–00:31 | 煎饼、祖孙 | 热鏊子转过一道弧，下一镜是孩子的笑。 |
| 00:31–00:38 | 泰山皮影 | 从幕后到幕前，跟着鼓点描过翎羽。 |
| 00:38–00:48 | 东平湖 | 沿船尾水纹穿过芦苇，落日回到水面。 |
| 00:48–01:04 | 泰安入夜、山水落款 | 城市上空的弧线合成圆，收在「登泰山 保平安」。 |

## 本地重制

在 Linux 环境安装 g++（C++17 与 OpenMP）、FFmpeg（含 libx264、AAC）、Python 3.12、FluidSynth 3 号动态库、TimGM6mb 音色库、思源宋体 Noto Serif CJK 和 DejaVu Serif。Debian 对应软件包为 g++、ffmpeg、libfluidsynth3、timgm6mb-soundfont、fonts-noto-cjk 和 fonts-dejavu-core。

在项目目录执行

```bash
python3 -m pip install -r requirements.txt
bash build.sh preview
bash build.sh
```

第一条构建命令生成 build/board.jpg 分镜联览。第二条构建命令会重新生成音乐和全部画面，覆盖同目录下的 Taian.mp4。临时文件都在 build 下。用环境变量 SF2 可指定其他 GM 音色库路径，换库会影响声音。文字与音乐可分别在 type.py 和 score.py 中修改，字体路径见 type.py。

## 源文件与素材

- film.cpp 负责摄影机、粒子、鸟群、光弧、云雾、水光、片尾山脊和字幕合成。使用秒作为时间单位，shots 定义镜头和构图，arc 定义圆弧及二次曲线路径。
- assets 内六张上下双联图是为此片用 OpenAI 图像生成工具创作的十二幅写实风格场景。人物为虚构形象，景观与建筑是艺术化表现，未使用现场拍摄或第三方视频。画面采用静态底图与程序动画合成，人物没有逐帧表演。若用于正式文旅宣传，建议按发布渠道要求标注 AI 生成，并由当地人员校核景观与建筑细节。
- score.py 包含原创旋律、和声、配器、鼓点、铃音、风声与水声合成，无外部录音。使用系统 FluidSynth 和 TimGM6mb.sf2 渲染部分乐器。工程不包含系统音色库。
- 题字字体 [Ma Shan Zheng](https://github.com/google/fonts/tree/main/ofl/mashanzheng) 来自 Google Fonts，随附 SIL OFL 授权文件 assets/OFL.txt。其余字体使用系统安装版本。
