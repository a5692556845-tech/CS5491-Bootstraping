"""Optional PDF edition: pip install reportlab; python build_pdf_report.py."""
import csv
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.platypus import Paragraph, Table, TableStyle
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader

ROOT = Path(__file__).resolve().parent
FONT = "Chinese"
font_path = Path("C:/Windows/Fonts/simsun.ttc")
if font_path.exists():
    pdfmetrics.registerFont(TTFont(FONT, str(font_path), subfontIndex=0))
else:
    FONT = "STSong-Light"
    pdfmetrics.registerFont(UnicodeCIDFont(FONT))

INK = colors.HexColor("#183044")
TEAL = colors.HexColor("#087F8C")
LIGHT = colors.HexColor("#EEF5F6")
GRAY = colors.HexColor("#536979")
W, H = A4
MARGIN = 45
WIDTH = W - 2 * MARGIN
C = canvas.Canvas(str(ROOT / "REPORT.pdf"), pagesize=A4)
C.setTitle("自动化 Bootstrapping 放置 - 项目报告")
C.setAuthor("Automated Bootstrapping Placement project")
STYLE = ParagraphStyle("body", fontName=FONT, fontSize=10.2, leading=17,
                       textColor=INK, wordWrap="CJK", spaceAfter=8)
y = 0
page_number = 0


def start(title, subtitle="AUTOMATED BOOTSTRAPPING PLACEMENT"):
    global y, page_number
    page_number += 1
    C.setPageSize(A4)
    C.setFillColor(TEAL)
    C.rect(MARGIN, H - 45, 32, 4, fill=1, stroke=0)
    C.setFont("Helvetica", 8)
    C.setFillColor(GRAY)
    C.drawString(MARGIN, H - 65, subtitle)
    C.setFont(FONT, 22)
    C.setFillColor(INK)
    C.drawString(MARGIN, H - 105, title)
    C.setStrokeColor(colors.HexColor("#D9E4E8"))
    C.line(MARGIN, 42, W - MARGIN, 42)
    C.setFont(FONT, 8)
    C.setFillColor(GRAY)
    C.drawString(MARGIN, 28, "拟合代价模型 | L_max=14 | 源评分器保持不变")
    C.setFont("Helvetica", 8)
    C.drawRightString(W - MARGIN, 28, str(page_number))
    y = H - 135


def para(text, size=None):
    global y
    style = STYLE if size is None else ParagraphStyle("small", parent=STYLE, fontSize=size, leading=size * 1.6)
    p = Paragraph(escape(text), style)
    _, height = p.wrap(WIDTH, H)
    if y - height < 57:
        raise ValueError(f"Page overflow: {text[:30]}")
    p.drawOn(C, MARGIN, y - height)
    y -= height + 9


def heading(text):
    global y
    y -= 5
    C.setFont(FONT, 13)
    C.setFillColor(TEAL)
    C.drawString(MARGIN, y - 13, text)
    y -= 29


def code(lines):
    global y
    height = 15 * len(lines) + 20
    C.setFillColor(LIGHT)
    C.roundRect(MARGIN, y - height, WIDTH, height, 5, fill=1, stroke=0)
    C.setFont("Courier", 9)
    C.setFillColor(INK)
    for i, line in enumerate(lines):
        C.drawString(MARGIN + 12, y - 20 - 15 * i, line)
    y -= height + 14


def table(data, widths, font_size=8.6):
    global y
    t = Table(data, colWidths=widths, rowHeights=23)
    t.setStyle(TableStyle([
        ("FONTNAME", (0, 0), (-1, -1), FONT),
        ("FONTSIZE", (0, 0), (-1, -1), font_size),
        ("BACKGROUND", (0, 0), (-1, 0), TEAL),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("TEXTCOLOR", (0, 1), (-1, -1), INK),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("ALIGN", (0, 0), (-1, -1), "RIGHT"),
        ("ALIGN", (0, 0), (0, -1), "LEFT"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ]))
    _, height = t.wrap(WIDTH, H)
    if y - height < 57:
        raise ValueError("Table overflows page")
    t.drawOn(C, MARGIN, y - height)
    y -= height + 12


with (ROOT / "results/summary.csv").open(encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))
with (ROOT / "results/summary_combined.csv").open(encoding="utf-8-sig") as f:
    rows += list(csv.DictReader(f))

start("自动化 Bootstrapping 放置", "FINAL PROJECT REPORT | 2026-11-18")
para("已完成 MLP、Attention 两个必做块的全部输入等级 0..14，并完成 Attention→MLP 联合图扩展。45 个实例均得到求解器报告 gap=0 的最优解，并通过原始评分器重评分。")
heading("结果概览")
table([["图", "最优延迟范围（秒）", "相对基线降低"],
       ["MLP", "21.9116 - 26.0700", "7.32% - 22.11%"],
       ["Attention", "41.5377 - 45.6983", "14.68% - 22.44%"],
       ["联合图（可选）", "67.6076 - 71.7682", "12.14% - 17.24%"]], [140, 190, WIDTH - 330], 10)
image_height = WIDTH * 738 / 2358
C.drawImage(str(ROOT / "figures/latency_comparison.png"), MARGIN, y - image_height,
            width=WIDTH, height=image_height, preserveAspectRatio=True)
y -= image_height + 17
heading("核心问题")
para("每个乘法类算子会消耗密文等级。Bootstrap 代价高，但可恢复等级；Modswitch 可免费降低等级。需同时选择它们的位置和等级，最小化总拟合延迟。fan-out 的共同插入前缀由多个后继共享，只付费一次。")
para("本 PDF 给出模型、全部结果和验证，并在附录保存两块各两个输入等级的完整放置图。完整逐边链、节点等级和数据文件位于同包的 REPORT.md、PLACEMENTS.md、results/ 与 figures/。", 9)
C.showPage()

start("模型与最优性")
para("整数 h_v 为原始算子输入等级，输出 o_v=h_v-d_v，d_v≤h_v≤14。输入 Identity 节点固定为 L_init。生产者级二元 b1_u、b2_u 表示共享 Bootstrap；边级二元 r_uv 表示该后继是否读取刷新结果。")
code(["b1[u] + b2[u] <= 1", "r[u,v] <= b1[u] + b2[u]", "h[v] <= h[u] - d[u] + 14*r[u,v]", "h[v] + b2[u] + r[u,v] <= 15", "b2[u] = 0 when ciphertext count is not 8 or 16"])
para("空路由不能超过原始输出等级；刷新路由不能超过 B1 的 14 或 B2 的 13。低于可用等级的差值由一次免费 Modswitch 实现。目标按普通模块求和，并按生产者对 Bootstrap 计费：")
code(["min sum_v (a[v]*h[v] + c[v])", "  + sum_u n[u]*1040.15*b1[u]", "  + sum_u (n[u]/2)*1293.13*b2[u]"])
heading("无损化简与图重建")
para("同一生产者若同时使用 B1 与 B2，可保留 B1 并免费降到 B2 所需等级，删除 B2 的正成本。因此每个生产者至多选择一种 Bootstrap 不会漏掉最优解。反之，任一可行等级解都可把每条边显式降至后继 h_v，重建为合法的六类插入链。")
para("重建时按“生产者、链前缀”缓存节点。相同 B、相同前缀和目标等级的 M 只创建一次。原始/刷新输出可以同时供不同后继读取。原图节点和密文数保留，用原始 evaluate_dag、depth_of、budget_of 再评分。")
para("采用 SciPy milp / HiGHS 分支定界，mip_rel_gap=0。MLP：84 变量/89 约束；Attention：209/224；联合图：292/313。报告下界包含仿射常数项，和实际评分一致。最优性成立于本题免费 Modswitch、常数 Bootstrap、仿射模块代价和整数等级模型。", 9)
C.showPage()

for block, title, description in [
    ("mlp", "MLP：全部输入等级", "MLP 原图为 21 节点、23 边，深度固定为 26。L_init=0..13 时在 Conjugate 后刷新 4 个密文；L_init=14 可省去这组 B1。另一组 B2 在 Add_res 后刷新 8 个密文，以 4 次计费。输入可先免费降级，解释了延迟平台。"),
    ("attn", "Attention：全部输入等级", "Attention 原图为 51 节点、58 边，深度固定为 62。L_init≥6 时可省去输入端的 4 次 B1。低输入方案的 Bootstrap 总数可能多于基线，但模块的低等级拟合延迟更小，因此仍然显著加速。"),
    ("combined", "联合图：可选扩展", "联合图为 71 节点、81 边，深度 88；以 Attention 的实际输出等级连接 MLP 两个输入分支，连接密文数均为 8。联合优化不能直接把两个独立最优延迟相加，因为后块读到的输入等级由前块决定。")]:
    start(title)
    para(description)
    data = [["L_init", "最优延迟(ms)", "降低", "#B1", "#B2", "budget", "利用率"]]
    for r in rows:
        if r["block"] == block:
            data.append([r["l_init"], f"{float(r['latency_ms']):,.4f}",
                         f"{float(r['improvement_pct']):.2f}%", r["b1"], r["b2"], r["budget"],
                         f"{float(r['utilization']):.6f}"])
    table(data, [44, 120, 63, 40, 40, 72, WIDTH - 379])
    para("#B1 按密文计，#B2 按密文对计；不是插入节点数。预算 = 14×#B1 + 13×#B2 + L_init；利用率 = depth/budget。每行求解状态均为 optimal，gap=0。", 9)
    if block == "mlp":
        para("基线：28,129.6897+0.16×L_init ms；#B1=5、#B2=4；budget=122+L_init。L_init=6 的 28,130.6497 ms 与题目 28,130.65 ms 一致。", 9)
    elif block == "attn":
        para("基线：53,558.1718 ms；#B1=9、#B2=8；budget=230+L_init。四舍五入到两位小数与题目一致。", 9)
    else:
        para("联合基线 L_init=9：81,688.8215 ms；#B1=14、#B2=12；budget=352+L_init。最优联合方案在 0..5 和 6..14 两个区间分别降低 12.14% 与 17.24%。", 9)
    C.showPage()

start("验证、复现与交付")
heading("已执行的验证")
para("45 个基线实例全部复现，CNN 的 49.4955/79.1979 也复现。十组微型图直接枚举题目六种边链并按不同前缀计费，与 MILP 最优值一致；穷举器还允许同一生产者同时使用 B1、B2，用于独立检验支配化简。")
para("测试覆盖 fan-out 共享、B1 必须满足 14 级、原始与刷新路由同时存在、B2 限制、循环/缺失代价/非仿射代价/密文数不一致的拒绝、全部 45 个保存图的范围与参考评分、严格优于基线、目标与下界一致、最优延迟随输入等级非增。")
heading("复现")
code(["python -m pip install -r requirements.txt", "python solver.py", "python solver.py --block combined", "python -m unittest discover -s tests -v", "python make_report.py"])
para("运行目录为项目根目录。results/summary.csv、summary_combined.csv 保存逐等级指标；*_Lxx.json 保存实际插入图和证书；validation.txt 保存测试记录。全部图、边、算子代价均有 CSV/JSON 附录，源文件 SHA-256 与环境记录在 manifest 中。", 9)
heading("适用边界与课程材料")
para("所有延迟来自题目拟合函数，未运行实际 CKKS 推理。数值最优性来自浮点 MILP 的求解证书。真实部署中的误差、硬件耗时和安全参数需另行实测；若改变 Modswitch 成本或 Bootstrap 模型，须重建优化模型。", 9)
para("同包含提案、阶段报告和最终报告材料。课程网页、日期、团队信息和远端仓库地址未提供，因此没有虚构。原始目录未改动；本地交付可解压运行。附录四张图均显示每条实际边的密文数/等级、所有原始与插入节点及汇总指标；长图采用可缩放页面。", 9)
C.showPage()

for block in ("mlp", "attn"):
    for level in (0, 14):
        file = ROOT / f"figures/{block}_L{level:02}_placed.png"
        img = ImageReader(str(file))
        iw, ih = img.getSize()
        dw = 900
        dh = dw * ih / iw
        pw, ph = dw + 50, dh + 90
        C.setPageSize((pw, ph))
        C.setFillColor(INK)
        C.setFont(FONT, 15)
        C.drawString(25, ph - 28, f"附录：{block.upper()} / L_init={level} 完整放置图")
        C.drawImage(img, 25, 30, width=dw, height=dh)
        C.showPage()
C.save()
print("Wrote REPORT.pdf (6 A4 pages + 4 zoomable graph pages)")
