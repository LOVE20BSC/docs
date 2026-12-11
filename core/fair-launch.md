---
title: LOVE20BSC 首币如何公平发射
layout: protocol
---

# LOVE20BSC 首币如何公平发射

**从旧版 LOVE20 在 Thinkium 主网起步，到销毁活动确定 BSC 首币份额，历时约 447 天。** 首币的首批分配沿用社区在旧链按统一规则取得的份额。
{: .lead }

## 旧版 LOVE20 在 Thinkium 起步

**2025 年 9 月 11 日**，旧版 LOVE20 部署到 Thinkium 主网，以去中心化的公平发射起步。持有申购所需代币的人都可以按同一套规则参与，首批代币按各地址的申购额占总申购额的比例分配。[旧版主网部署记录](https://github.com/LOVE20TKM/core/commit/0e3efcc13a7b9e202033f62e4858795bf43b557e) · [旧版公平发射合约](https://github.com/LOVE20TKM/core/blob/0e3efcc13a7b9e202033f62e4858795bf43b557e/src/LOVE20Launch.sol#L239-L289)

## 旧链怎样算出份额

社群在旧链上经历了近一年的治理、行动与验证。**2026 年 8 月 23 日**，销毁活动开始，参与者按规则销毁符合条件的社群代币，或永久锁定质押凭证。

活动开始时定下各社群和资产类别的分配权重。同一社群、同一类资产里，销毁或锁定的数量及参与轮次决定得分。每个地址按自己的得分占这一类总分的比例取得份额。[销毁活动规则](https://github.com/LOVE20TKM/burn/blob/10185d56b2cabd5276e58dea27c5ea272b07a1c2/README.md#空投份额如何计算)

## BSC 怎样沿用这些份额

销毁活动从第 341 轮持续到第 440 轮。Thinkium 第 **79,075,535** 个区块结束了第 440 轮，区块时间为 **2026 年 12 月 2 日 07:18:59（UTC+8）**。从这个区块起，旧链合约返回最终份额。[销毁轮次配置](https://github.com/LOVE20TKM/burn/blob/10185d56b2cabd5276e58dea27c5ea272b07a1c2/script/network/thinkium70001_public/burn.params#L11-L12) · [结束规则](https://github.com/LOVE20TKM/burn/blob/10185d56b2cabd5276e58dea27c5ea272b07a1c2/src/Burn.sol#L717-L720)

BSC 主网的首币分配快照取自 Thinkium 第 **79,145,288** 个区块，包含 **897 个**有正份额的地址。分发合约在部署时固定这份快照的校验值（Merkle Root），领取时按它验证地址和份额。任何人都可以用已归档的旧链原始日志重新计算份额，并核对快照。[公开份额快照](https://raw.githubusercontent.com/LOVE20BSC/core/d34c0e8f730db0bd0b1928fea1d5c965eb9c1ccc/script/network/bsc56_public/airdrop.json) · [旧链证据与复算规则](https://github.com/LOVE20BSC/core/blob/d34c0e8f730db0bd0b1928fea1d5c965eb9c1ccc/script/network/bsc56_public/burn-history/README.md)

## 怎样领到首币

1. 在公开快照中查找你参加销毁活动时使用的地址，确认该地址在名单中且有正份额。
2. BSC 主网的分发合约开放领取后，用同一地址在 BSC 发起空投铸造。合约验证该地址的份额证明，将代币发给该地址。每个地址只能领取一次首币空投，无需先持有身份 NFT。

到账数量按「分发合约剩余的首币 × 你的份额 ÷ 全体剩余份额」向下取整。是否开放领取以分发合约配置的开放轮次为准。[分发合约规则](https://github.com/LOVE20BSC/core/blob/main/docs/specs/10-airdrop-distributor.md)

后续的治理和行动各按自己的条件开放。子币的首批代币由发射时指定的分发方处理。[如何发射子币](index.md#发射社区代币)
