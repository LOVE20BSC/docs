---
title: LOVE20 协议
layout: protocol
section: home
---

# LOVE20 协议

LOVE20 是一个开源的去中心化社群铸币协议，**让铸币权回归社群。**
{: .lead }

成员通过流动性质押获得治理权，用它来推举提案和投票。协议按每轮投票结果计算各提案的铸币激励。质押份额相同时，承诺的解锁期越长，治理权越大。

[为什么要做这个协议？读《LOVE20 宣言与十二项设计原则》](manifesto.md)

从协议思想到历史实践：[LOVE20 协议哲学](protocol-philosophy.md) · [LOVE20 第一次社群实践](history/first-community-practice.md)

## 协议结构
{: id="core-和-action" }

<div class="protocol-map" markdown="1">

**[Core · 公共基础](core/index.md)**
提供成员身份、阶段、质押、治理和代币规则
{: .map-core }

- **[发射](core/index.md#发射社区代币) · 分发方（Distributor）**

  发射者可选用不同的分发方，决定首批代币怎么分。

- **[提案](core/index.md#提案) · 执行器（Proposal Executor）**

  创建提案时，为它指定 Executor。Executor 同时是提案激励的授权铸造地址。

  - {: .map-action } **[Action · 内置行动执行器](extensions/action/index.md)**

    Action 用三个内置 Executor 处理行动的参与、验证和激励。

    - [LP 行动](extensions/action/index.md#lp-行动)
    - [链群行动](extensions/action/index.md#链群行动)
    - [链群服务](extensions/action/index.md#链群服务)
    - {: .map-future } 可新增行动类型
    {: .map-action-types role="list" }

  - {: .map-future } 可接入其他 Proposal Executor
  {: .map-frameworks role="list" }
{: .map-branches role="list" }

</div>

## 从哪里开始？

- **想了解设计。** 从[宣言与十二项设计原则](manifesto.md)开始，再读[协议哲学](protocol-philosophy.md)了解社群、信任与演化的思想脉络。
- **想了解协议如何演化。** 阅读[Thinkium 第一次社群实践](history/first-community-practice.md)，了解历史经验如何推动机制探索与协议重构；当前规则仍以 Core、Action 等规则页为准。
- **想参与治理。** 依次了解[成员身份](core/index.md#成员身份)、[流动性质押与治理权](core/index.md#流动性质押与治理权)、[治理轮次](core/index.md#governance-rounds)、[提案与投票](core/index.md#提案)，再查看[治理激励](core/index.md#治理激励)的计算条件。
- **想参加行动。** 先看[行动轮次](extensions/action/index.md#action-rounds)，再按类型阅读 [LP 行动](extensions/action/index.md#lp-行动)、[链群行动](extensions/action/index.md#链群行动)或[链群服务](extensions/action/index.md#链群服务)的参与、验证和激励规则。
- **想加入社区讨论。** 了解四类托管群的发言资格、自管群的管理权限和治理封禁规则。[链上群聊](extensions/group-chat/index.md)
- **想发起社区代币。** 阅读[发射子币](core/index.md#发射社区代币)；首币的历史分配依据见[公平发射说明](core/fair-launch.md)。
- **遇到不熟悉的词。** 查[正式术语表](GLOSSARY.md)。

以上页面说明协议规则和参与条件。实际资格、时间与金额以对应条款及网络部署参数为准。

## 开发者与研究者

各实现仓库维护对应合约的开发规格、接口与测试。Matt-Gov 维护跨仓领域上下文和工程约定。[机器可读公开文档索引](llms.txt)列出协议说明和开发入口。

- [Core 开发规格](https://github.com/LOVE20BSC/core/blob/main/docs/specs/README.md) · [Action 开发规格](https://github.com/LOVE20BSC/action/blob/main/docs/specs/README.md) · [Group Chat 开发规格](https://github.com/LOVE20BSC/group-chat/blob/main/docs/specs/README.md)
- [Core 设计白皮书](https://github.com/LOVE20BSC/core/blob/main/docs/whitepaper-core.md) · [Action 白皮书](https://github.com/LOVE20BSC/action/blob/main/docs/DESIGN_WHITEPAPER.md)
- [跨仓领域上下文](https://github.com/LOVE20BSC/matt-gov/blob/main/CONTEXT.md) · [文档地图](https://github.com/LOVE20BSC/matt-gov/blob/main/docs/document-map.md)
- 合约源码与接口：[Core](https://github.com/LOVE20BSC/core/tree/main/src) · [Action](https://github.com/LOVE20BSC/action/tree/main/src) · [Group Chat](https://github.com/LOVE20BSC/group-chat/tree/main/src)
