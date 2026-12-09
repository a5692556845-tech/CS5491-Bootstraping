CS5491 Final Report：Overleaf 可编辑工程

版本：2026-12-09。三位成员姓名和学号保留；不混用 CS5487 或 CS5489 的要求。
格式按本次附件明确的标准：A4、Times New Roman、12 pt、25 mm 页边距、单倍行距。
正文按 4 页编排，参考文献独立另页。用户已确认按四页正文完成。

上传：Overleaf -> New Project -> Upload Project。选择 XeLaTeX，主文件 main.tex。
fonts/ 提供本工程所用字体；无需本机安装，也无需重新生成 Python 图片。

编辑：sections/01_problem_model.tex 至 04_validation_conclusion.tex 分别是正文四页。
05_references.tex 是参考文献。所有正文从终期视角重写，不是替换 milestone 标题。
tables/ 保存三张可编辑表格；figures/ 是 TikZ/PGFPlots 源码。
figures/full_dags/ 提供完整 MLP/Attention 放置 SVG。正文概览不是完整图的替代品。
data/ 包括逐输入结果、费用分解、运行时间、下界汇总和示例放置；
示例 DAG 沿用已验证的最优放置，重新求解可得到并列最优的不同细节。
evidence/ 保存本次复核的命令和原始日志。

本次重新运行了 45 个 compact MILP 实例和 45 个一热建模交叉检查，
执行 13 项测试，并复核 45 个精确证书。模型和求解代码没有改动。
推理延迟与原结果一致；终期新增本次机器上的运行时间记录。
这些计时是各输入的一次顺序运行，不能作为重复测量的置信区间或普遍性能保证。

此 ZIP 是报告工程，不替代 Python 代码仓库。文中的 Python 命令从原完整代码根目录运行。
公开仓库：https://github.com/a5692556845-tech/CS5491-Bootstraping
最终代码根目录：final_submission/。评分代码版本：a8a4f4b37a114144c9df701377879e3644a961fb。
Canvas 仅上传最终报告 PDF；仓库地址、完整 commit 和代码入口已写入第 5 页参考文献 [4]。
此报告保留参考文献页：正文4页，参考文献另1页。
