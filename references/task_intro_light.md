# 三角补全任务：路径整合、地标校准与导航误差的认知机制

空间导航要求个体在移动过程中更新自身位置，并在目标不再可见时确定返回方向与距离。路径整合（path integration, PI）利用视觉运动、前庭、本体感觉及运动相关信息完成这种更新；地标则提供环境参照，使累积误差获得校准。三角补全任务（triangle completion task, TCT）通过两段外向移动和一段未经直接经历的返回路线，将自运动估计、空间记忆与返回决策联系起来。其方法学价值在于能够分别操控路线几何和外部线索，并以连续误差检验不同计算解释，而非仅统计导航是否成功（[Loomis et al., 1993](https://doi.org/10.1037/0096-3445.122.1.73); [Chen et al., 2017](https://doi.org/10.1016/j.cogpsych.2017.04.003)）。

## 1. 范式提出与理论背景

路径整合作为返巢计算的实验概念，早期在动物导航研究中得到严格操控。Mittelstaedt 和 Mittelstaedt（1980）通过改变沙鼠可获得的旋转与位移信息，表明哺乳动物能够累积自身运动线索以形成返巢估计；这项工作确立的是路径整合的感觉—运动问题，尚未形成后来用于量化人类误差的标准三角补全程序（[Mittelstaedt & Mittelstaedt, 1980](https://doi.org/10.1007/BF00450672)）。

现代人类三角补全研究的重要奠基工作来自 Loomis 等人（1993）的非视觉导航实验。研究者引导蒙眼的明眼者及不同失明经历的参与者经过路线，再要求其直接返回出发位置。路线长度和转角引起系统性反应变化，但不同视觉经历组的差异较小且不一致。这说明短程空间更新可依赖非视觉信息，同时提示终点误差包含对路线的内部表征与推断过程，不能简单归结为视觉地图是否完整。

早期理论争论集中于误差产生在外向路线编码、返航计算还是动作执行阶段。编码误差模型以距离和转角估计向平均值压缩解释三角路线中的系统偏差，但对更复杂路线的解释较弱（[Fujita et al., 1993](https://doi.org/10.1111/j.1538-4632.1993.tb00300.x)）。因此，小角度高估、大角度低估等现象可用于约束模型，却不足以单独确定错误发生的阶段；模型还需对路线变化和不同反应方式作出可区分的预测。

地标操控将范式从无视觉返航扩展为多感觉线索整合实验。Nardini 等人（2008）设置自运动、地标、双线索及冲突条件，利用返回位置分布检验线索加权；其后沉浸式虚拟现实（virtual reality, VR）允许研究者保持真实行走，同时改变地标数量、稳定性和冲突角度（[Nardini et al., 2008](https://doi.org/10.1016/j.cub.2008.04.021); [Zhao & Warren, 2015](https://doi.org/10.1177/0956797615574952)）。这些发展使“能否返回”转化为“哪些信息在何时、以何种权重影响返回”的可检验问题。

## 2. 任务逻辑、流程与核心参数

经典试次将起点记为 A，参与者依次到达 B 和 C，再由 C 直接返回 A。需要整合的是 A—B 与 B—C 的长度、方向及中间转角；C—A 为没有实际走过的返航段。部分实验先引导参与者到达 A，再依次呈现另外两个目标，因此“三个目标”并不意味着需要整合三条三角形边。目标逐个出现并在到达后消失，可以减少同时观看完整布局所产生的直接几何解题。反应可为真实步行终点、指向起点的方向，或虚拟空间中的位置选择；三者对动作执行和距离估计的要求不同（Chen et al., 2017; [Wolbers et al., 2007](https://doi.org/10.1523/JNEUROSCI.2146-07.2007)）。

四条件设计通常在外向路线相近的前提下改变返航可用信息。自运动条件移除地标，地标条件以真实去定向等操作降低既有方向估计的可用性，双线索条件保留一致信息，冲突条件则移动或旋转地标，使两类信息指向不同的返回位置。自运动与双线索的差异检验外部参照的收益；冲突条件相对于两种候选终点的偏移估计线索影响。地标条件能否隔离地标导航，取决于去定向是否有效，不能仅凭条件名称判定（Nardini et al., 2008; Chen et al., 2017）。

时间参数服务于不同测量目标，不存在全范式通用的固定试次时长。真实步行常随移动速度而变化；扫描研究则需要控制视觉输入与阶段时长。Wolbers 等人（2007）的视觉路径整合实验采用 4 秒静态场景、11.9 秒外向运动、5 秒指向窗口及 4—5 秒试次间隔，以匹配不同路线的视觉运动历程。其他版本在外向与返航间插入遮蔽或记忆保持期，此时误差还受到保持过程影响。练习可提供正确位置，但正式试次是否反馈应预先确定；Chen 等人（2017）直接操控反馈后发现，它能够改变特定线索下的表现精度及相对权重。因此，反馈不只是程序辅助，也可能改变待测过程。经典任务通常不以正确率阶梯自适应调节难度。

主要指标包括反应终点至 A 的欧氏距离、返航方向角误差、返航距离误差、反应时间和试次间变异。平均终点误差同时混合系统偏差与离散程度，宜结合二维终点分布和有符号角误差分析。角误差需要使用圆形统计，不能直接对跨越 ±180° 的值作普通平均。相同终点误差也可能分别来自方向偏差和距离偏差，其心理解释并不相同（Fujita et al., 1993; Wolbers et al., 2007）。

## 3. 主要行为与神经科学发现

### 3.1 线索权重与误差来源

成人在不少实验条件下能够利用双线索降低返回位置的变异，并随单线索精度变化调整权重。若两类估计无偏且相互独立，最小方差模型预测权重与方差倒数成正比；双线索方差应低于任一单线索方差。但冲突条件中位于两候选位置之间的平均终点，也可由试次间交替选择线索产生。因此，需要同时检验终点偏移与变异降低，不能仅凭平均权重认定发生最优整合（Nardini et al., 2008; Chen et al., 2017）。

线索整合和线索竞争还可能影响不同反应成分。Zhao 和 Warren（2015）观察到接近整合预测的方向变异降低，同时发现平均返航方向可由单一线索主导；地标偏移超过 90° 时，主导信息转向路径整合。这说明从微小冲突推得的连续权重不宜外推到明显不一致情境。环境复杂度同样影响解释：Scherer 等人（2024）在三角补全中增加树木地标，发现三地标环境的总体表现最佳，继续增加地标后个体差异扩大，部分参与者表现变差。信息数量增加可能伴随识别歧义，并不保证可靠性提高（[Scherer et al., 2024](https://doi.org/10.3389/fnbeh.2024.1399716)）。

近期计算研究进一步把误差解释扩展到整个导航过程。Kessler 等人（2024）的动态贝叶斯行动模型将感知噪声、空间表征不确定性和运动噪声纳入连续状态估计与行动规划，使用共同参数解释三个实验室多项返航实验中的主要终点偏差和变异模式。地标能够同时参与位置学习、当前定位与动作校正，使不同阶段的误差具有依赖关系。该工作是对既有任务数据的计算综合，不能作为三角补全范式的最初提出，也未证明其模型是唯一解释（[Kessler et al., 2024](https://doi.org/10.1038/s41467-024-49722-y)）。

### 3.2 空间更新与地标校准的神经证据

功能磁共振成像（functional magnetic resonance imaging, fMRI）研究支持将运动线索加工与起点更新分开考察。Wolbers 等人（2007）比较返航指向和记忆箭头方向任务，两者接受相同的外向视觉运动。路径整合涉及顶叶及额叶活动；外向阶段右海马活动在试次水平与随后指向准确性相关，海马和内侧前额叶反应还与个体反应一致性有关，人类运动复合区 hMT+ 的反应则与区分路线几何的能力相关。这些结果支持多过程协同，但血氧水平依赖信号的相关性不能证明海马单独执行全部返航计算。

脑电图（electroencephalography, EEG）揭示身体运动信息会改变导航相关活动。Ehinger 等人（2014）在三角补全中正交操控前庭与动觉输入，观察到转弯期间顶、枕及颞部成分的 α 频段抑制，在感觉信息不一致时更强。该效应可涉及视觉注意需求和感觉冲突，不能直接命名为路径整合误差；其五人样本也限制了个体差异推断（[Ehinger et al., 2014](https://doi.org/10.3389/fnhum.2014.00071)）。

在多段路径返航指向的扩展范式中，Naveilhan 等人（2025）用移动 EEG 观察到地标短暂出现后指向误差降低，以及压后复合区（retrosplenial complex, RSC）附近来源的 θ 活动和相位重置。约 300 毫秒出现的活动与细小校准相关，后续身体转动相关 θ 成分则随旋转加速度变化。这一时间分离有助于区分地标校正与动作更新，但该研究采用沿途重复指向，不能直接等同于单次三角返航；头皮信号源定位亦不提供精确细胞机制或因果证明（[Naveilhan et al., 2025](https://doi.org/10.1523/JNEUROSCI.1005-25.2025)）。

## 4. 范式发展与主要应用

发展研究表明，能够分别使用线索与能够联合利用线索是不同能力。Nardini 等人（2008）发现成人在双线索条件降低反应方差，而 4—5 岁和 7—8 岁儿童未表现出同等收益；儿童冲突反应更符合线索交替模型。因此，儿童平均终点更偏向某一来源，不必意味着另一来源完全不能使用。年龄比较应同时考虑单线索精度、冲突偏移和双线索变异，避免把运动控制或记忆保持差异全部归于整合能力。

临床研究主要考察三角补全对早期阿尔茨海默病（Alzheimer’s disease, AD）相关空间困难的敏感性。Howett 等人（2019）采用真实行走的沉浸式 VR，发现返航表现能够区分具有与不具有 AD 脑脊液生物标志物证据的轻度认知障碍（mild cognitive impairment, MCI）患者，并与内嗅皮层体积相关。其结果支持进一步研究导航测量的临床增益，但不能把研究样本中的分类表现直接转化为一般人群诊断阈值（[Howett et al., 2019](https://doi.org/10.1093/brain/awz116)）。

近期工作开始区分风险关联与具体误差成分。Newton 等人（2024）在 100 名无症状中年成人中发现，沉浸式路径整合表现与遗传及生理性 AD 风险有关；该横断面结果尚不能证明表现较差者必然发生疾病（[Newton et al., 2024](https://doi.org/10.1002/alz.13733)）。Castegnaro 等人（2023）建立生成式线性—角度模型，分离编码、返航计算与执行参数，发现 MCI 患者的外向转角高估和返航变异增加，其中转角高估与方向变异有助于区分生物标志物阳性和阴性患者。模型结果提升了行为解释的分辨率，但参数仍依赖模型假设与采样路线，不能直接作为某种神经元损伤的测量值（[Castegnaro et al., 2023](https://doi.org/10.1016/j.cub.2023.09.047)）。

## 5. 测量效度与解释边界

三角补全的信度取决于任务版本、指标和估计方式。McLaren 等人（2022）在 30 名健康成人中比较同日重复的真实环境与 VR 测试，终点距离误差和角偏差的重测相关均低于 .50，实际行进距离的相关相对较高，而两环境间对应较弱（[McLaren et al., 2022](https://doi.org/10.3389/fnhum.2022.945953)）。Sattah 等人（2026）在 20 名 60 岁以上成人中间隔 3 小时重复真实行走版本，终点误差的组内相关系数仅为 .05，角偏差为 .72；前者最小可检测变化达到 144.7 厘米，进一步说明不同终点指标不宜互换，也不宜仅依据一次短间隔重复推定临床变化（[Sattah et al., 2026](https://doi.org/10.3766/jaaa.250055)）。

Fu 等人（2022）在另一种真实行走 VR 版本及 60 名健康成人中，报告距离误差、角偏差和路径偏差的分半信度分别为 .84、.81 和 .72，并发现指标与年龄、数字广度及内侧颞叶结构有关（[Fu et al., 2022](https://doi.org/10.3390/brainsci12121635)）。这些结果支持该版本的内部一致性和关联效度，但分半信度不能替代跨时稳定性检验，也不能消除真实环境与 VR 之间的测量差异。跨研究不一致还可能来自路线数量与几何、运动方式、样本年龄以及相关系数和组内相关系数等估计方法的差别。

构念效度尤其依赖运动方式和参照线索。真实行走、被动视觉移动及俯视位置选择提供的自运动信息不同；场地边界、固定朝向或可记忆的屏幕坐标也可能帮助定位。指向反应减少了返航行走的执行负担，却未充分测量距离生成；位置反应则把两个成分重新合并。由此，研究设计需要明确保留的感觉信息，控制路线几何与保持时间，并报告超时和未完成外向移动的处理规则（Wolbers et al., 2007; Ehinger et al., 2014; McLaren et al., 2022）。

可靠的群体条件差异不保证个体排序可靠，稳定的个体分数也不自动具有病理特异性。适合条件平均值检验的试次数，未必足以稳定估计每人的二维协方差或复杂模型参数。采用线索权重、模型参数或临床关联作为主要终点时，应分别验证估计稳定性和独立样本表现；单一平均位置误差宜保留为复合行为指标，而不称为“内嗅皮层功能评分”（Chen et al., 2017; Fu et al., 2022; Castegnaro et al., 2023）。

## 6. TaskBeacon 中的任务实现

### 6.1 任务资源与访问入口

| 资源 | ID | 用途 | 地址 |
|---|---|---|---|
| 本地任务源码 | T000121 | 中文桌面行为实验 | [完整源码](https://github.com/TaskBeacon/T000121-triangle-completion-path-integration-task) |
| 网页配套源码 | H000121 | 鼠标操作的浏览器行为预览 | [网页源码](https://github.com/TaskBeacon/H000121-triangle-completion-path-integration-task) |
| 公共运行入口 | H000121 | 在线体验任务流程 | [运行预览](https://taskbeacon.github.io/psyflow-web/?task=H000121-triangle-completion-path-integration-task) |

T000121 为 PsychoPy/psyflow 的完整本地桌面实现，H000121 为同一改编的网页配套预览。两者当前均保留 40 试次，网页版本未缩短试次数；二者均为行为任务，不等同于原文真实行走、移动 EEG 或扫描采集。

### 6.2 实现流程与关键参数

TaskBeacon 当前版本采用俯视二维场地和鼠标点击，包含一个区组、四条件各 10 试次。场地按 6.9 × 8.8 米和 70 像素/米映射；四种路线布局按被试种子预先安排，前两个目标坐标各加入 ±0.4 米抖动，最终位置固定。参数组织参考 Chen 等人（2017）及 Kessler 等人（2024）所整理的地标返航方案。

![T000121 三角补全任务流程](../task_flow.png)

图 1. 每试次依次点击三个黄色目标，单目标窗口最长 15 秒，首个目标为待返回位置；橙色圆点为三个地标，蓝色圆环为当前位置。随后隐藏场景 20 秒：地标条件呈现静态方向变化提示，其他条件呈现遮蔽提示。返航时，自运动条件隐藏地标，地标与双线索条件保留原地标，冲突条件使地标绕最终位置旋转 ±15°。参与者在最长 30 秒内点击记忆位置，结果取不可见 14 × 18 网格的格心；选择后显示该终点 250 毫秒，继以 500 毫秒间隔。记录位置及方向误差、反应时间、超时和冲突相对地标接近度；无逐试次正误反馈、积分或难度自适应。图中的连线和并列目标表示顺序关系，实际目标逐个呈现。

该实现不提供真实位移或连续第一人称光流，地标条件的文字提示也未实施身体旋转或坐标去定向；自运动条件仍保留场地边界。因此，这些条件适合描述桌面空间记忆与地标操控，不能直接视为纯自运动和纯地标过程的分离。网格约为 0.49 米见方，误差包含量化影响；冲突接近度是距离比值，不直接等于经方差建模验证的贝叶斯权重。结束页汇总有效反应和平均误差，但不显示逐试次正确位置。

## 参考文献

Castegnaro, A., Ji, Z., Rudzka, K., Chan, D., & Burgess, N. (2023). Overestimation in angular path integration precedes Alzheimer’s dementia. *Current Biology, 33*(21), 4650–4661.e7. [https://doi.org/10.1016/j.cub.2023.09.047](https://doi.org/10.1016/j.cub.2023.09.047)

Chen, X., McNamara, T. P., Kelly, J. W., & Wolbers, T. (2017). Cue combination in human spatial navigation. *Cognitive Psychology, 95*, 105–144. [https://doi.org/10.1016/j.cogpsych.2017.04.003](https://doi.org/10.1016/j.cogpsych.2017.04.003)

Ehinger, B. V., Fischer, P., Gert, A. L., Kaufhold, L., Weber, F., Pipa, G., & König, P. (2014). Kinesthetic and vestibular information modulate alpha activity during spatial navigation: A mobile EEG study. *Frontiers in Human Neuroscience, 8*, Article 71. [https://doi.org/10.3389/fnhum.2014.00071](https://doi.org/10.3389/fnhum.2014.00071)

Fu, X., Zhang, Z., Zhou, Y., Chen, Q., Yang, L.-Z., & Li, H. (2022). The split-half reliability and construct validity of the virtual reality-based path integration task in the healthy population. *Brain Sciences, 12*(12), Article 1635. [https://doi.org/10.3390/brainsci12121635](https://doi.org/10.3390/brainsci12121635)

Fujita, N., Klatzky, R. L., Loomis, J. M., & Golledge, R. G. (1993). The encoding-error model of pathway completion without vision. *Geographical Analysis, 25*(4), 295–314. [https://doi.org/10.1111/j.1538-4632.1993.tb00300.x](https://doi.org/10.1111/j.1538-4632.1993.tb00300.x)

Howett, D., Castegnaro, A., Krzywicka, K., Hagman, J., Marchment, D., Henson, R., Rio, M., King, J. A., Burgess, N., & Chan, D. (2019). Differentiation of mild cognitive impairment using an entorhinal cortex-based test of virtual reality navigation. *Brain, 142*(6), 1751–1766. [https://doi.org/10.1093/brain/awz116](https://doi.org/10.1093/brain/awz116)

Kessler, F., Frankenstein, J., & Rothkopf, C. A. (2024). Human navigation strategies and their errors result from dynamic interactions of spatial uncertainties. *Nature Communications, 15*, Article 5677. [https://doi.org/10.1038/s41467-024-49722-y](https://doi.org/10.1038/s41467-024-49722-y)

Loomis, J. M., Klatzky, R. L., Golledge, R. G., Cicinelli, J. G., Pellegrino, J. W., & Fry, P. A. (1993). Nonvisual navigation by blind and sighted: Assessment of path integration ability. *Journal of Experimental Psychology: General, 122*(1), 73–91. [https://doi.org/10.1037/0096-3445.122.1.73](https://doi.org/10.1037/0096-3445.122.1.73)

McLaren, R., Chaudhary, S., Rashid, U., Ravindran, S., & Taylor, D. (2022). Reliability of the triangle completion test in the real-world and in virtual reality. *Frontiers in Human Neuroscience, 16*, Article 945953. [https://doi.org/10.3389/fnhum.2022.945953](https://doi.org/10.3389/fnhum.2022.945953)

Mittelstaedt, M.-L., & Mittelstaedt, H. (1980). Homing by path integration in a mammal. *Naturwissenschaften, 67*(11), 566–567. [https://doi.org/10.1007/BF00450672](https://doi.org/10.1007/BF00450672)

Nardini, M., Jones, P., Bedford, R., & Braddick, O. (2008). Development of cue integration in human navigation. *Current Biology, 18*(9), 689–693. [https://doi.org/10.1016/j.cub.2008.04.021](https://doi.org/10.1016/j.cub.2008.04.021)

Naveilhan, C., Zory, R., Gramann, K., & Ramanoël, S. (2025). Theta activity supports landmark-based correction of naturalistic human path integration. *The Journal of Neuroscience, 45*(45), Article e1005252025. [https://doi.org/10.1523/JNEUROSCI.1005-25.2025](https://doi.org/10.1523/JNEUROSCI.1005-25.2025)

Newton, C., Pope, M., Rua, C., Henson, R., Ji, Z., Burgess, N., Rodgers, C. T., Stangl, M., Dounavi, M.-E., Castegnaro, A., Koychev, I., Malhotra, P., Wolbers, T., Ritchie, K., Ritchie, C. W., O’Brien, J., Su, L., Chan, D., & PREVENT Dementia Research Programme. (2024). Entorhinal-based path integration selectively predicts midlife risk of Alzheimer’s disease. *Alzheimer’s & Dementia, 20*(4), 2779–2793. [https://doi.org/10.1002/alz.13733](https://doi.org/10.1002/alz.13733)

Scherer, J., Müller, M. M., Unterbrink, P., Meier, S., Egelhaaf, M., Bertrand, O. J. N., & Boeddeker, N. (2024). Not seeing the forest for the trees: Combination of path integration and landmark cues in human virtual navigation. *Frontiers in Behavioral Neuroscience, 18*, Article 1399716. [https://doi.org/10.3389/fnbeh.2024.1399716](https://doi.org/10.3389/fnbeh.2024.1399716)

Sattah, N. G., Hernon, E. E., Hall, C. D., Piker, E. G., & Riska, K. (2026). Test–retest reliability of the triangle completion test. *Journal of the American Academy of Audiology, 37*(2), 108–115. [https://doi.org/10.3766/jaaa.250055](https://doi.org/10.3766/jaaa.250055)

Wolbers, T., Wiener, J. M., Mallot, H. A., & Büchel, C. (2007). Differential recruitment of the hippocampus, medial prefrontal cortex, and the human motion complex during path integration in humans. *The Journal of Neuroscience, 27*(35), 9408–9416. [https://doi.org/10.1523/JNEUROSCI.2146-07.2007](https://doi.org/10.1523/JNEUROSCI.2146-07.2007)

Zhao, M., & Warren, W. H. (2015). How you get there from here: Interaction of visual landmarks and path integration in human navigation. *Psychological Science, 26*(6), 915–924. [https://doi.org/10.1177/0956797615574952](https://doi.org/10.1177/0956797615574952)
