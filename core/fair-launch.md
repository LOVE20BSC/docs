---
title: LOVE20BSC 首币如何公平发射
layout: protocol
---

# LOVE20BSC 首币如何公平发射

完整的首币发射包含两个阶段
- TKM公链销毁获空投份额：参与Thinkium链TKM版协议试运行，参与TKM版协议的公平发射申购、治理与行动铸币，并最终通过100天销毁活动，销毁或永久锁定协议试运行中产生的资产，获得空投份额
- BSC公链治理首日IDO：获得空投份额的社群成员，在新版协议部署后的治理首日，完成治理的流动性质押，并同步开启新链由社群主导的去中心化IDO

**从旧版 LOVE20 在 Thinkium 主网起步，到销毁活动确定 BSC 首币空投份额，历时约 447 天。** 首币的首批分配沿用社区在旧链按统一销毁规则取得的份额。
{: .lead }

## 旧版 LOVE20 在 Thinkium 起步

**2025 年 9 月 11 日**，旧版 LOVE20 部署到 Thinkium 主网，以去中心化的公平发射起步。持有公链原生代币TKM的人都可以按同一套规则参与，首批代币按各地址的申购额占总申购额的比例分配。[旧版主网部署记录](https://github.com/LOVE20TKM/core/commit/0e3efcc13a7b9e202033f62e4858795bf43b557e) · [旧版公平发射合约](https://github.com/LOVE20TKM/core/blob/0e3efcc13a7b9e202033f62e4858795bf43b557e/src/LOVE20Launch.sol#L239-L289)

## 旧链怎样算出份额

社群在旧链上经历了近一年的治理、行动与验证。**2026 年 8 月 23 日**，销毁活动开始，参与者按规则销毁符合条件的社群代币，或永久锁定质押凭证。

活动开始时根据销毁活动规则，确定各代币社群和资产类别的分配权重。同一社群、同一类资产里，销毁或锁定的数量及参与轮次决定得分。每个地址按自己的得分占这一类总分的比例取得份额。[销毁活动规则](https://github.com/LOVE20TKM/burn/blob/10185d56b2cabd5276e58dea27c5ea272b07a1c2/README.md#空投份额如何计算)

## BSC 怎样沿用这些份额

销毁活动从第 341 轮持续到第 440 轮。Thinkium 第 **79,075,535** 个区块结束了第 440 轮，区块时间为 **2026 年 12 月 2 日 07:18:59（UTC+8）**。从这个区块起，旧链合约返回最终份额。[销毁轮次配置](https://github.com/LOVE20TKM/burn/blob/10185d56b2cabd5276e58dea27c5ea272b07a1c2/script/network/thinkium70001_public/burn.params#L11-L12) · [结束规则](https://github.com/LOVE20TKM/burn/blob/10185d56b2cabd5276e58dea27c5ea272b07a1c2/src/Burn.sol#L717-L720)

BSC 主网的首币空投分配快照取自 Thinkium 第 **79,145,288** 个区块，包含 **897 个**有正份额的地址。分发合约在部署时固定这份快照的校验值（Merkle Root），领取时按它验证地址和份额。任何人都可以用已归档的旧链原始日志重新计算份额，并核对快照。[公开份额快照](https://raw.githubusercontent.com/LOVE20BSC/core/d34c0e8f730db0bd0b1928fea1d5c965eb9c1ccc/script/network/bsc56_public/airdrop.json) · [旧链证据与复算规则](https://github.com/LOVE20BSC/core/blob/d34c0e8f730db0bd0b1928fea1d5c965eb9c1ccc/script/network/bsc56_public/burn-history/README.md)

空投可铸造首币数量按「分发合约剩余的首币 × 你的份额 ÷ 全体剩余份额」向下取整。是否开放领取以分发合约配置的开放轮次为准。[分发合约规则](https://github.com/LOVE20BSC/core/blob/main/docs/specs/10-airdrop-distributor.md)

## BSC去中心化社群IDO

与传统的基于中心化的组织主导的IDO不同，BSC链的IDO完全由社群主导，通过协议治理机制的引导下，将在首个治理日当天，社群持有空投铸造的首币，参与激烈的首日流动性质押博弈，以获得治理权，并同时完成首币流动性池的建立，开启首币IDO。

