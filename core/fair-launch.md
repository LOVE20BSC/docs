---
title: LOVE20BSC 首币如何公平发射
layout: protocol
---

# LOVE20BSC 首币如何公平发射

从旧版 LOVE20 在 Thinkium 主网启动，到 BSC 首币空投份额最终确定，历时约 **447 天**。谁能参与首币空投铸造、各占多少份额，取决于参与者在旧链上按统一规则销毁或永久锁定的资产，以及参与的轮次。
{: .lead }

首币的公平发射分为两个阶段：

1. **在 Thinkium 上确定空投份额。** 社群成员参与旧版协议试运行，通过公平发射申购、治理和行动铸币获得资产，再在为期约 100 天的销毁活动中，用符合条件的资产取得空投份额。
2. **在 BSC 上由社群启动去中心化发行（IDO）。** 按照治理首日的安排，成员完成空投铸造后，可通过流动性质押获得治理权，同时为首币交易提供流动性。

## 第一阶段：在 Thinkium 上确定空投份额

### 旧版 LOVE20 如何起步？

**2025 年 9 月 11 日**，旧版 LOVE20 部署到 Thinkium 主网。凡是持有该链原生代币 TKM 的人，都可以按同一套规则参与申购。每个地址的申购额占总申购额的比例，决定了该地址在首批代币分配中的占比。

[旧版主网部署记录](https://github.com/LOVE20TKM/core/commit/0e3efcc13a7b9e202033f62e4858795bf43b557e) · [旧版公平发射合约](https://github.com/LOVE20TKM/core/blob/0e3efcc13a7b9e202033f62e4858795bf43b557e/src/LOVE20Launch.sol#L239-L289)

### 销毁或锁定资产后，份额怎么算？

经过近一年的治理、行动与验证，社群于 **2026 年 8 月 23 日** 启动销毁活动。参与者可以销毁符合条件的社群代币，也可以永久锁定质押凭证。

活动开始时，规则先确定各代币社群和各类资产的分配权重。在同一社群的同一类资产中，参与者销毁或锁定的资产数量和参与轮次共同决定得分。每个地址再按自己的得分占该类资产总得分的比例，分得该类资产对应的空投份额。

活动从第 341 轮持续到第 440 轮，共 100 轮。**2026 年 12 月 2 日 07:18:59（UTC+8）**，Thinkium 第 **79,075,535** 个区块标志着第 440 轮结束。从这个区块起，旧链合约返回的就是最终份额。

[销毁活动规则](https://github.com/LOVE20TKM/burn/blob/10185d56b2cabd5276e58dea27c5ea272b07a1c2/README.md#空投份额如何计算) · [销毁轮次配置](https://github.com/LOVE20TKM/burn/blob/10185d56b2cabd5276e58dea27c5ea272b07a1c2/script/network/thinkium70001_public/burn.params#L11-L12) · [结束规则](https://github.com/LOVE20TKM/burn/blob/10185d56b2cabd5276e58dea27c5ea272b07a1c2/src/Burn.sol#L717-L720)

## 第二阶段：在 BSC 上由社群启动 IDO

### BSC 如何沿用旧链份额？

BSC 主网采用的首币空投快照取自 Thinkium 第 **79,145,288** 个区块，记录了 **897 个地址**的正份额。任何人都可以根据已归档的旧链原始日志重新计算份额，核对快照。

分发合约在部署时固定快照的校验值（Merkle Root）。达到部署时设定的开放轮次后，快照中的地址即可发起[空投铸造](../GLOSSARY.md#mint)，每个地址只能铸造一次。合约核验发起地址和空投份额后，按交易执行时的余额计算铸造数量。

> **可铸造的首币数量 = 分发合约的首币余额 × 该地址的空投份额 ÷ 剩余空投份额总和（含该地址的份额）**
{: .rule }

结果按首币的最小单位向下取整。取整留下的零头保留在合约余额中，在下一次铸造时继续分配。

[公开份额快照](https://raw.githubusercontent.com/LOVE20BSC/core/d34c0e8f730db0bd0b1928fea1d5c965eb9c1ccc/script/network/bsc56_public/airdrop.json) · [旧链证据与复算规则](https://github.com/LOVE20BSC/core/blob/d34c0e8f730db0bd0b1928fea1d5c965eb9c1ccc/script/network/bsc56_public/burn-history/README.md) · [分发合约规则](https://love20bsc.github.io/core/specs/09-airdrop-distributor.html)

### 治理首日，社群如何启动 IDO？

协议在部署首币时就会创建或复用首币与父代币的交易对。**交易对已经存在，并不意味着池中已有流动性。**

治理首日，已完成首币空投铸造的成员可以自行决定投入多少首币和父代币，以及承诺多长的解锁期。协议把两种代币存入流动性池，将所得份额记在成员身份名下，并据此计算[治理权](index.md#流动性质押与治理权)。

这就是 LOVE20BSC 由社群主导的 IDO：成员为取得治理权而参与流动性质押，这些质押也为首币交易提供了初始流动性。
