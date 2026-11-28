把你自己平台的 4 张操作截图放在这里（建议 webp 格式、宽 800px 左右），文件名：

- 1-xuanze-taocan.webp：选择套餐
- 2-zhanghao-jiancha.webp：提交 Session 与账号检查（打码 Session）
- 3-fukuan.webp：付款页面
- 4-kaitong-chenggong.webp：ChatGPT 设置显示 Plus（打码邮箱）

放好后：
1. 网站：打开 src/index.frag，把每个“截图位置”的注释换成注释里写好的 <img> 标签，然后运行 python3 build.py 重新生成页面；
2. README.md：把对应的注释换成 ![说明](images/文件名.webp)。
