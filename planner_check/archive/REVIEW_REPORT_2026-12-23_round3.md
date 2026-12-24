# 第三轮审稿报告：理解一致性检查（2026-12-23）

对象：`reinforcement_learning_foundations_and_evolution.md`，提交 5826fde。行号都指这一版。**状态：D1–D9 已全部应用（2026-12-23），记录见第 7 节。**

## 1. 结论

1. **读者对正文的理解高度一致。** 38 个探针里，读过正文的人只在 1 题上归类不同（P37，"on-policy"的含义）。有确定答案的题，答案都相同，也与主持人事先写下的预期相符。
2. **真正的收获是共同的缺口。** 几位读者各自发现原文没有交代同一件事，或同一句话缺一个条件。对质后裁定 9 条（D1–D9）都要补，其中 D9 是两条 Key takeaways；另外讨论过的两条 takeaway 不改。
3. **严格说，前几轮的"收敛"还没到位。** 按第一轮定的规则（数学陈述照字面为假就算 Major），D6 和 D7 都算 Major，D2 在边界上。每处只需改一两句话，不涉及结构。

## 2. 做法与局限

- **角色：** 博一、senior 博士、教课教授、科研教授、数学审稿人、从业者、只看摘要的读者。每人先盲答，再就分歧对质一轮，对质时立场匿名。
- **裁决：** 只看引文、推导和计算，不按人数。D3、D5、D6、D7 由主持人另行验算，D8 对照了原论文。
- **局限：**
  - 七人都是 Claude 模型（博一和只看摘要的读者用 Sonnet，其余用 Opus），盲点仍然相关。例如 D7，数学审稿人盲答时没有发现，对质时才承认。
  - 材料隔离靠指令约束，没有技术手段强制。
  - Senior 博士盲答时用过 advisor，影响了 P20、P33、P34 和 D7 的措辞；对质时没有用。
  - 博一小测 10 题全对，但模型本来就懂 RL，这只是弱证据。

## 3. 建议修改（按重要性排序）

### D6. 动作块目标缺一个条件（E6，第 6240、6280 行）——Major
- **问题：** 命题 E6.2 说执行的 h 个动作不需要重要性修正。这要求这些动作在 s_t 时就已选定。如果数据里的后续动作是看到中途状态后才选的（遥操作数据、单步策略数据切成块），目标就有偏。
- **证据：** s_{t+1} 是公平硬币，动作与它相同得 1 分，行为策略总能匹配。数据给出 1.0，真实开环价值是 0.5（已模拟）。算法 E6.1 的输入允许 "replay buffer or demonstration dataset"，读者很容易踩到。
- **改法：** 在命题 E6.2 的陈述后加：
  > This assumes that the stored actions \(U_{t,0:h-1}\) were fixed at \(s_t\), as when a chunk policy collects the data, or that transitions are deterministic. Chunks cut from data whose later actions reacted to later states can bias the target.

  E6 takeaway 改为 "because the actions are critic inputs and were fixed at the query state, it needs no importance correction"。

### D7. 定理 E5.5 需要 M≥4（第 5957 行）——Major
- **问题：** 组大小为 2 或 3 时，每个混合组的标准差都相同，所有题目按同一倍数缩放，没有哪类题被加权。
- **证据：** 标准化与中心化的期望步长之比，M=2 时恒为 2，M=3 时恒为 2.12；M=8 时在 p=0.01 处为 2.98，在 p=0.5 处为 2.12。
- **改法：** 在 Claim 末尾加：
  > This needs \(M\ge4\): for \(M=2\) or \(3\) every mixed group has the same \(s_{u,i}\), so all prompts are rescaled alike.

### D2. "不能提出数据外的动作"只对目标成立（第 6463、6458、6487、4160、4280 行）——边界
- **问题：** 理想目标 wμ 不会超出行为支撑集，但训练出来的采样器会。高斯噪声经过光滑速度场后，处处有正密度。AWR 配高斯 actor 也有同样的问题。
- **改法：**
  - E7.3 正文：
    > Weighted regression's target puts no mass outside the behavior support, although a fitted sampler can stray through fitting and integration error. A pathwise actor is driven by the critic, possibly outside it, so it needs a cloning term, as TD3+BC does.
  - E7.3 表 (i)："The target stays inside the behavior support"。
  - E7 takeaway："The weighted target stays inside the behavior support; pathwise routes can leave it."
  - AWR 卡片："the target adds no actions absent from the data"。第 8 章 takeaway："and its target adds no new actions"。
  - C.2 建议改用加权回归的那一行不改，它只是补救办法，没有作保证。

### D3. 反复迭代式 (8.4) 需要正则化后的 Q（第 3787 行之后）
- **问题：** 命题 8.4 作为单步结果是对的，但式子写的是普通 Q^{π_k}。照此反复迭代，会停在 π ∝ π_ref·exp(Q^π/β)，不是正则化最优。
- **证据：** 例 A，β=1，均匀参考。用普通 Q 得 P(go)=0.642，KL 正则的最优是 0.572。用熵奖励时最优是 0.714，两种正则在每个被访问状态上差常数 β·ln 2，回合长度不同就不能抵消。改写时不要混用这两种形式。
- **改法：** 在 "uses the same \(\beta\)." 之后加：
  > Iterating this step leads to the regularized optimum only with action values that also subtract \(\beta D_{\mathrm{KL}}(\pi_k\,\|\,\pi_{\mathrm{ref}})\) at every later state; with the ordinary \(Q^{\pi_k}\) it generally does not.

### D5. 奖励模型取最小值，保护比 TD3 弱（E4.2，第 5530 行）
- **问题：** 定理 7.2(b) 假设由 critic 1 单独选动作。针对 min(r1,r2) 训练的策略，是用最小值本身来选，误差独立也会被利用。
- **证据：** 16 个候选、真实得分相同、误差独立且为标准正态。单个模型自选自评虚高 1.77，按最小值选虚高 0.85，由模型 1 选、用最小值评为 −0.03。
- **改法：** 在该句后加：
  > Unlike TD3's actor, which climbs one critic, a policy optimized against the minimum selects by the minimum itself, so it can exploit positive errors even when the models' errors are independent.

### D4. AWR 用混合旧数据的情形没有归类（8.5 表 AWR 行，第 4251 行）
- **问题：** 表里只有"数据来自 π_k"和"数据集固定"两格，而算法 8.2 和卡片都包括在线回放。
- **裁定：** 它是滞后的近端锚点。锚点随训练移动，稳定时不会把策略拉向固定参考；但它不是 π_k，所以定理 8.2 的保证不适用。
- **改法：** 近端一格末尾加：
  > ; with a replay buffer of recent policies, the anchor is their mixture \(\mu\), which moves with training but lags \(\pi_k\)

### D1. "on-policy"有两种用法（9.3 表下的说明，第 4546 行附近）
- **问题：** 按定义 3.1 和 6.2，PPO 第一步之后的更新是 off-policy；6.5、卡片和 9.3 却称 PPO 为 on-policy。
- **改法：** 只在 9.3 说明一次（定义 3.1 已链接到这里）：
  > **On-policy.** A regime is called on-policy here when each batch is collected by the current iterate. Later gradient steps on that batch are off-policy in the sense of [Definition 3.1](#def-3-1): PPO corrects them with action ratios, and iterative DPO's preference loss uses none.

### D8. 写明 λ_N 趋于 0（注 E3.2，第 5165 行）
- **依据：** Grill et al. (2020) 式 (4) 及其注：λ_N 随 N 递减，渐近为 Õ(1/√N)。
- **改法：** "shrinks as simulations accumulate" 改为 "tends to zero as simulations accumulate, roughly as \(1/\sqrt N\) in the visit count \(N\)"。

### D9. 两条 takeaway 补条件
- **第 2 章（第 916 行）：** "with evaluation error \(\varepsilon\)" 改为 "with evaluation error at most \(\varepsilon\) in sup-norm"。否则读者会把平均 loss 代进公式。
- **E5（第 6156 行）：** "A tilt reweights within the reference's support, so it predicts" 改为 "A tilt by the verifier's verdict stays within the reference's support and raises each success probability strictly between 0 and 1, so it predicts"。任何同支撑的策略都是某个效用下的 tilt，不写明效用就推不出结论。

## 4. 讨论过，但不改

- **第 8 章 takeaway "limits a step without changing the optimum"：** 说的是最优点不变，这是对的。步长条件在定义 8.5 和定理 8.2 里。
- **第 3 章 takeaway 关于 Retrace 和 V-trace：** 只说控制方差，没有谈不动点。3.4 节两者都写清楚了。
- **9.3 "Updates by route (b)"、8.1 "realizes or approximates one update rule"：** 有读者指出可能误读，但所有人都答对了。

## 5. 仅供参考：博一的其他卡点

这几处不在探针范围内，按规则不列入修改建议，由你决定：
- E5.3 的熵变化公式没有推导，读者不确定 A 是否含状态权重。
- E5.2 没解释 GSPO 为什么裁剪几何平均比率，而不是整段输出的比率。
- E5.1 说 k3 惩罚沿相反的 KL 方向时，没提"仅对每个历史成立"，要读到附录 B.9 才清楚。

## 6. 停止标准

改完上面 9 条后，只需让一人核对改动及其波及的段落，不必再开新一轮全书审稿。之后更值得做的，是找一两名真人学生试读 E5–E7。

## 7. 应用记录（2026-12-23）

D1–D9 已写入正文，措辞与第 3 节基本一致。之后由一位没参与讨论的审稿人（同为 Claude 模型）只核对改动及其波及处，提出 1 个 Major、5 个 Minor，全部采纳：

- **Major：** 命题 E6.2 加了条件，但它的证明和下一段仍写着无条件的理由（"动作是 critic 的输入，所以不需要比率"）。两处都补上了条件。
- E6.2 的条件句改以 "Unbiasedness assumes" 开头，指代更清楚。
- 注 E3.2 写明是节点的总访问次数，不是单条边的次数。
- E5 的 takeaway 中，"标准差按难度重新加权题目"补上 M≥4。
- 8.4 正文删去 "No new actions are proposed"，它保留了 D2 要改的旧说法。
- E7.3 一处代词指代不清，已改写。

另外给命题 8.4 后新加的句子补了指向定义 8.5 的链接，并把 "only with" 改为 "when"。

检查结果：断链 0，标签不符 0，丢失锚点 0，KaTeX 错误 0；PDF 没有新增空白。

**第二轮复查和新增内容：**

- 另一位全新的审稿人复查了全部改动，发现两处，已改：命题 8.4 后的句子缺步长条件（1/η_k 不可和，或 η_k=0）；8.5 和 9 章的表把 λ_N 写成单调下降，实际先升后降。
- 按作者要求，在 6.5、定理 E5.5 和 E6 各加了几句文献结论，并新增 4 条参考文献。第三位审稿人核对后提出 1 个 Major（E6 把偏差上界说得过宽，原定理只管从数据克隆出的动作块策略，不管取最大值的 Q-learning）和 3 个 Minor，全部采纳。这最后一批修改由主持人核对。

**通读式冲突排查（同日）：**

- E8.5 按作者要求加了一段：熵只加在损失里时，终点概率不正比于奖励。
- 之后三位新的审稿人分段通读全书（第 1–9 章、E1–E8、附录 A–C），对照 12 个改动主题查冲突，并给新说法找反例。参考文献只查了新增的 4 条。
- 共改 10 处。1 个 Major：9.1 表把 GRPO 的目标写成"奖励减 β·KL"，而它的 KL 只在损失里。其余是同一根源的旧说法（E5.1、E5 takeaway、8.5 表 PPO 行、9.1 表 Dreamer 行），以及条件不全（E6.2 要求奖励也确定；8.4 要求初始策略与参考同支撑；GRPO 难度偏差要求 M≥4；on-policy 说明）。
- 这 10 处由其中一位再核对，9 处通过，1 处（8.4 的支撑条件）按意见再改。

**文风小修（同日，全书排查之后）：**

- 对照作者的文风规则改了 11 处：1 处正文问句改为陈述句；6 处长句拆开；定理 7.2、E1.2、E2.2、E3.1 的 *Why it matters* 中，应用和旁注移到框后，内容不删。
- 一位没参与修改的审稿人核对了这 11 处，以及之前只由主持人核对的长句拆分和命题 8.4 后的支撑条件。没有 Major；2 个 Minor 已采纳：命题 8.4 后写明 MDP 有限，E3.1 后写明策略固定、模型与真实环境的期望奖励相同。
- 没有对照文风规则通读全书，只查了脚本能列出的问题。
- 图 8.1 移到定义 8.7 之后，消掉第 83 页中间的空白。章末页（第 97 页）留白是正常的（作者决定）。
