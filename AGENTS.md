# 协议文档维护指引

- **读者**。正式页面面向社区成员。用术语表中的词，用普通语言说明链上规则，不写界面操作说明或面向开发者的实现步骤。
- **规则**。说明一项规则时，交代谁可以参与、在哪个阶段生效、需要满足什么条件、数量如何计算，以及不满足时会发生什么。需要比例或公式时，同时说明分子、分母、取整方向和参数由网络部署还是提案决定。
- **归属**。`about.md` 是思想、历史和规则的阅读导航，不是规则来源。`manifesto.md` 维护宣言与设计原则，`protocol-philosophy.md` 维护抽象思想阐述，`history/` 维护历史实践及其证据边界；`core/` 维护 Core 公开规则，`extensions/action/` 维护 Action 参与、验证和结算规则，`extensions/group-chat/` 维护群聊参与和管理说明。开发说明和界面规范由各自代码仓维护。[术语表](GLOSSARY.md)
- **历史**。公开页面保留解释协议传承和分配结果所需的背景。代码迁移步骤和版本对账在 Matt-Gov 归档。[首币公平发射](core/fair-launch.md) · [文档地图](https://github.com/LOVE20BSC/matt-gov/blob/main/docs/document-map.md)
- **核对**。写规则前核对当前的 [Core](https://github.com/LOVE20BSC/core/tree/main/docs/specs)、[Action](https://github.com/LOVE20BSC/action/tree/main/docs/specs) 或 [Group Chat](https://github.com/LOVE20BSC/group-chat/tree/main/docs/specs) 开发规格与相关实现和测试。规格、实现或已有正式页面互相冲突时，列出具体差异及证据，在确认规则后再发布，不能悄悄选取其中一份。
- **核对合约接口、命名、事件或错误时**，查阅合约开发规范的相关章节（本地 `../matt-gov/docs/dev-standards.md`），按正文链接查阅对应专项规范。[合约开发规范](https://github.com/LOVE20BSC/matt-gov/blob/main/docs/dev-standards.md)
- **边界**。区分协议固定规则、网络部署参数和提案创建时的参数。没有根据的固定数值、承诺和行为不得补写。
- **发布核对**。修改后检查本地链接、术语一致性和 GitHub Pages 构建结果。
- **引用**。在 PR、审计和验收记录中写明页面、章节和 Git 提交号或发布标签。
