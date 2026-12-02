---
title: LOVE20 协议
layout: protocol
section: home
---

# LOVE20 协议

LOVE20 是一个开源的去中心化社群铸币协议，**让铸币权回归社群。**
{: .lead }

成员通过流动性质押获得治理权，用它来推举提案和投票。协议按每轮投票结果计算各提案的铸币激励。质押份额相同时，承诺的解锁期越长，治理权越大。

[为什么要做这个协议？读《LOVE20 宣言与十大设计原则》](manifesto.md)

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

## 你想查什么？

- [怎样成为成员？](core/index.md#成员身份)
- [怎样获得治理权？](core/index.md#流动性质押与治理权)
- [什么时候可以取回质押？](core/index.md#申请解锁)
- [谁可以推举和投票？](core/index.md#提案)
- [投票后何时能加入行动？](extensions/action/index.md#action-rounds)
- [如何发射子币？](core/index.md#发射社区代币)
- [术语是什么意思？](GLOSSARY.md)
{: .jump-list role="list" }
