---
title: LOVE20BSC 首币如何公平发射
layout: protocol
---

# LOVE20BSC 首币如何公平发射

**LOVE20BSC 首币的公平发射预计历时约 447 天。** 这段历程从旧版 LOVE20 在 Thinkium 主网部署开始，经过社群治理、行动与验证，最终由销毁活动按公开规则确定首币份额。
{: .lead }

## 旧版 LOVE20 在 Thinkium 起步

**2025 年 9 月 11 日**，旧版 LOVE20 部署到 Thinkium 主网，以去中心化的公平发射起步。持有申购所需代币的人都可以按同一套规则参与，首批代币按各地址的申购额占总申购额的比例分配。[旧版主网部署记录](https://github.com/LOVE20TKM/core/commit/0e3efcc13a7b9e202033f62e4858795bf43b557e) · [旧版公平发射合约](https://github.com/LOVE20TKM/core/blob/0e3efcc13a7b9e202033f62e4858795bf43b557e/src/LOVE20Launch.sol#L239-L289)

## 旧链怎样算出份额

社群在旧链上经历了近一年的治理、行动与验证。**2026 年 8 月 23 日**，销毁活动开始，参与者按规则销毁符合条件的社群代币，或永久锁定质押凭证。

活动开始时定下各社群和资产类别的分配权重。同一社群、同一类资产里，销毁或锁定的数量及参与轮次决定得分。每个地址按自己的得分占这一类总分的比例取得份额。[销毁活动规则](https://github.com/LOVE20TKM/burn/blob/10185d56b2cabd5276e58dea27c5ea272b07a1c2/README.md#空投份额如何计算)

## BSC 怎样沿用这些份额

销毁活动从第 341 轮持续到第 440 轮。第 440 轮结束后，旧链合约确定每个地址的最终份额。BSC 建网时一次性登记这份结果，用于分配首币的首批代币。任何人都可以根据旧链记录复算。[主网销毁轮次](https://github.com/LOVE20TKM/burn/blob/10185d56b2cabd5276e58dea27c5ea272b07a1c2/script/network/thinkium70001_public/burn.params#L11-L12) · [结束规则](https://github.com/LOVE20TKM/burn/blob/10185d56b2cabd5276e58dea27c5ea272b07a1c2/src/Burn.sol#L717-L720)

按 2026 年 11 月 21 日核对时近七轮的平均出块速度，预计销毁活动在 **2026 年 12 月初**结束。实际结束时间以 Thinkium 第 **79,075,535** 个区块的时间为准。文中日期均按 UTC+8。

后续的治理和行动各按自己的条件开放。子币的首批代币由发射时指定的分发方处理。[如何发射子币](index.md#发射社区代币)
