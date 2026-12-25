# 地理专题的立体地形图

课堂直接读取随包附带的 `reliefs.json`，无需安装 GIS 工具，也不会在线请求底图。25 个区域使用局部等距圆柱投影，取区域中心纬度为标准纬线。地图仅展示地貌、水体与少量定位标记。高度做了非线性增强，洋流、气流、航线和城市联系为课堂示意，均不供测绘、导航或行政区划认定。低分辨率的海岸线和地势数据会略去小岛、部分河段和细小地物。

## 数据来源

- NOAA NGDC [ETOPO1 地形高程网格与说明](https://www.ngdc.noaa.gov/mgg/global/relief/ETOPO1/data/ice_surface/grid_registered/binary/)。使用 `etopo1_ice_g_i2.bin`，小端有符号整数，10801 行 × 21601 列，网格间隔 1 角分。网格用于解释一般空间格局，原始测量年代较早。Amante, C. and B. W. Eakins (2009), [ETOPO1, NOAA Technical Memorandum NESDIS NGDC-24](https://doi.org/10.7289/V5C8276M)，2026 年 12 月 25 日访问。
- [Natural Earth 1∶50m 自然地理矢量](https://www.naturalearthdata.com/downloads/50m-physical-vectors/)。选用 land、lakes、rivers_lake_centerlines 三个图层，版本依次为 4.1.0、5.0.0、5.0.0。[公有领域说明](https://www.naturalearthdata.com/about/terms-of-use/)。
- 课堂内的标志点为近似位置，路线经过简化。投影在图幅边缘可能有变形。气候、人口和地理过程的比较图是教学示例。

## 重制地形数据

常规构建无需此步骤。如要调整图幅，请在单独的 Python 环境安装 NumPy、pyshp 和 Shapely 2。把 `etopo1_ice_g_i2.bin` 和三个图层的原始形状文件及配套文件放在同一个目录。修改 `life/altimetry.py` 的区域参数，在 studio 目录运行 `python3 life/altimetry.py 数据目录`。生成文件仅保留渲染用的局部采样高度、陆海分类和简化河网。
