---
title: LOVE20 协议
layout: protocol
section: home
---

# LOVE20 协议

LOVE20 是一套开源的去中心化社群铸币协议，**让铸币权回归社群。**
{: .lead }

社群成员通过提案和投票，共同决定用新增的代币支持哪些事。参与治理和行动的成员可以按规则铸造代币。

**[认识 LOVE20](about.md)**　成员如何从行动者成长为治理者？一项行动如何孵化出拥有自己代币的新社群？

## 从哪里开始？

- **[参加行动](extensions/action/index.md)**　什么时候可以加入？怎样计算自己的份额？
- **[参与治理](core/index.md)**　有了成员身份，怎样通过流动性质押获得治理权？投票后能铸造多少治理激励？
- **[提案与投票](core/proposal.md)**　谁能推举提案？提案的得票比例如何影响激励份额？
- **[加入链上群聊](extensions/group-chat/index.md)**　谁能发言？自治群聊如何通过投票决定禁言？
- **[发射子币](core/index.md#如何发射子币)**　如何获得发射次数，为自己的社群创建代币？

遇到不熟悉的词，可以查阅[术语表](GLOSSARY.md)。

## 设计与实践

- [宣言与十二项设计原则](manifesto.md)阐述为什么铸币权应当属于社群。
- [协议哲学](protocol-philosophy.md)讨论去中心化、信任与权力，以及社群如何自主选择和改变协议。
- [Core 设计白皮书](https://love20bsc.github.io/core/whitepaper-core.html)论证身份、流动性、治理激励与子币发射如何共同支持社群自治。
- [第一次社群实践](history/first-community-practice.md)记录社群在 Thinkium 上的探索。[首币公平发射](core/fair-launch.md)说明如何根据销毁和永久锁定记录确定 BSC 首币的空投份额。

## 开发者与研究者

| 模块 | 开发文档 | GitHub |
| --- | --- | --- |
| Core · 协议基础 | [入门](https://love20bsc.github.io/core/) · [规格](https://love20bsc.github.io/core/specs/) · [部署](https://love20bsc.github.io/core/deploy/) | [源码与接口](https://github.com/LOVE20BSC/core/tree/main/src) · [测试](https://github.com/LOVE20BSC/core/tree/main/test) |
| Action · 社群行动 | [入门](https://love20bsc.github.io/action/) · [规格](https://love20bsc.github.io/action/specs/) · [部署](https://love20bsc.github.io/action/deploy/) | [源码与接口](https://github.com/LOVE20BSC/action/tree/main/src) · [测试](https://github.com/LOVE20BSC/action/tree/main/test) |
| Group Chat · 链上群聊 | [入门](https://love20bsc.github.io/group-chat/) · [规格](https://love20bsc.github.io/group-chat/specs/) · [部署](https://love20bsc.github.io/group-chat/deploy/) | [源码与接口](https://github.com/LOVE20BSC/group-chat/tree/main/src) · [测试](https://github.com/LOVE20BSC/group-chat/tree/main/test) |

### Core 如何支持不同的发射方式和提案？
{: id="core-和-action" }

<div class="protocol-map" markdown="1">

**Core · 协议基础**
成员身份、阶段、质押、治理和代币规则
{: .map-core }

- **发射 · 分发方（Distributor）**

  发射者选择分发方，决定首批代币如何分配。

- **提案 · 执行器（Executor）**

  创建提案时指定执行器，由它按规则铸造提案激励。

  - {: .map-action } **Action · 社群行动框架**

    - [LP 行动](extensions/action/lp-action.md)
    - [链群行动](extensions/action/group-action.md)
    - [链群服务](extensions/action/group-service.md)
    - {: .map-future } [开发新行动](https://love20bsc.github.io/action/developing-an-action.html)
    {: .map-action-types role="list" }

  - {: .map-future } 也可以为其他类型的提案开发执行器
  {: .map-frameworks role="list" }
{: .map-branches role="list" }

</div>
