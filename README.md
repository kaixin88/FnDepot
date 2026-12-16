# 快影自动追剧 · FnDepot 应用源

面向飞牛 fnOS 的第三方应用源（FnDepot V2 协议），提供 **快影自动追剧-影视助手（KuaiyingAuto）** 的安装包。

## 添加源

在 FnDepot 客户端中「添加源」，填写本仓库地址：

```
https://github.com/kaixin88/FnDepot
```

同步成功后即可搜索「快影自动追剧」并安装，安装方式与飞牛应用中心一致，数据与官方整包共用同一个包名 `KuaiyingAuto`，后续可互相覆盖升级。

## 当前版本

- 1.0.62（`KuaiyingAuto-1.0.62.fpk`）
- 更新说明：下载目录权限设置引导：设置页显示下载目录可用/不可用状态，新增「授权命令」一键复制（改第一行路径即可）；开启飞牛「授权目录」；无法写入时给出可操作提示。
- 项目主页：https://github.com/kaixin88/kuaiying
- 安装包直链：https://github.com/kaixin88/kuaiying/releases/download/v1.0.62/KuaiyingAuto-1.0.62.fpk
- SHA256：`ecb97ce7a5a9887d08fb2c211e732824cd490bc6e173aeaeeb326aecdad4a5a1`

## 发布新版本

1. 在主仓库打包并签名新的 fpk（如 `KuaiyingAuto-1.0.63.fpk`）。
2. 在 GitHub 主仓库 `kaixin88/kuaiying` 创建对应 Release 并上传 fpk 附件（文件名与版本号保持一致）。
3. 在本仓库执行：

```bash
python scripts/update_release.py \
  --version 1.0.63 \
  --fpk /path/to/KuaiyingAuto-1.0.63.fpk \
  --url https://github.com/kaixin88/kuaiying/releases/download/v1.0.63/KuaiyingAuto-1.0.63.fpk \
  --changelog "本次更新说明" \
  --os-min-version 1.2.0
```

脚本会计算 SHA256 与文件大小并更新 `fnpack.json`，提交并推送后，客户端下次同步即可看到新版本。

## 目录

```
fnpack.json                 FnDepot V2 索引（唯一入口）
KuaiyingAuto/ICON.PNG       应用图标
KuaiyingAuto/README.md      应用详情页说明
scripts/update_release.py   新版本发布辅助脚本
```
