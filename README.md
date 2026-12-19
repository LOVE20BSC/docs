# LOVE20 协议文档

本仓维护面向社群成员的协议说明。开发文档由 [Core](https://love20bsc.github.io/core/)、[Action](https://love20bsc.github.io/action/) 和 [Group Chat](https://love20bsc.github.io/group-chat/) 各自维护和发布。

- [协议首页](https://love20bsc.github.io/docs/) · [认识 LOVE20](https://love20bsc.github.io/docs/about.html) · [术语表](https://love20bsc.github.io/docs/GLOSSARY.html)
- [Core 协议基础](https://love20bsc.github.io/docs/core/) · [Action 社群行动](https://love20bsc.github.io/docs/extensions/action/) · [链上群聊](https://love20bsc.github.io/docs/extensions/group-chat/)
- [开发者与研究者](https://love20bsc.github.io/docs/#开发者与研究者) · [机器可读索引](https://love20bsc.github.io/docs/llms.txt) · [文档维护指引](AGENTS.md)

## 构建与核对

每个仓库独立发布。推送到哪个仓库的 `main`，就自动更新哪个站点。也可手动运行该仓库的 Pages 工作流。首次启用时，在仓库的 Settings → Pages 中选择 GitHub Actions。

本仓的 [Pages 工作流](.github/workflows/pages.yml) 只构建公开说明。安装 GitHub Pages 的 Jekyll 环境和 Python 3 后，在本仓根目录运行以下命令。

```sh
jekyll build --baseurl /docs
python3 _tools/check-links.py _site
```

三个合约仓通过[共用构建流程](_tools/action.yml)将各自的 README、规格和指南生成网页。页面共用[布局](_layouts/protocol.html)和[样式](assets/css/protocol.css)，页脚链接到原文对应的提交。布局变更后，重新运行各合约仓的工作流即可更新页面。

发布时按原路径保留已提交的文件，包括网络参数、地址和空投快照。构建流程排除符号链接，发现 Git 跟踪了 `.account` 就停止发布。

本地核对单个合约仓时，只需并列检出本仓和目标仓，再安装 Node.js 24。以 Action 为例，从本仓根目录运行以下命令。

```sh
npm ci --prefix _tools --ignore-scripts
cd ../action
work=$(mktemp -d)
node ../docs/_tools/build-reference.mjs action "$work/source"
mkdir "$work/site"
git archive HEAD | tar -x -C "$work/site"
find "$work/site" -type l -delete
jekyll build --source "$work/source" --destination "$work/output" --baseurl /action
cp -R "$work/output/." "$work/site/"
python3 ../docs/_tools/check-links.py "$work/site" /action/
```
