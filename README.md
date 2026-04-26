# config_generator_for_danbooru_downloader

给ANewPassword制作的danbooru_downloader的配置文件生成器，按作者和标签生成配置文件，以便自动下载

## 注意和免责声明

本工具仅供学习和研究使用。任何后果，作者概不负责，风险由使用者自行承担。

## 用法

在`author.txt`中写入作者的tag，每行一个

按需要创建新的base_tags.json模板，具体内容请参考danbooru_downloader的模板写法

运行`main.py`，会按照author.txt里的作者与base_tags.json模板正交生成runtime模板

## 自动下载

将`start.sh`放在danbooru_downloader的main.py同目录下（不放也行，但是要手动修改脚本里的命令路径了）

编辑`start.sh`里的配置文件路径

执行`start.sh`脚本，脚本会把配置文件传入danbooru_downloader
