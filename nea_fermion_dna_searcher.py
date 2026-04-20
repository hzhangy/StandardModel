import numpy as np
import networkx as nx
import itertools

def compute_rent(G):
    """计算总租金 U_total = Σ √λ_k"""
    L = nx.laplacian_matrix(G).toarray().astype(float)
    eigvals = np.linalg.eigvalsh(L)
    # 过滤平移对称性的零模
    eigvals = eigvals[eigvals > 1e-10]
    return np.sum(np.sqrt(eigvals))

def search_muon_dna():
    print("="*60)
    print("   N.E.A. 费米子拓扑 DNA 搜索器 (Zhang Yu Edition)")
    print("="*60)

    # 1. 锁定电子 (Electron) 身份：8节点环
    G_electron = nx.cycle_graph(8)
    u_e = compute_rent(G_electron)
    print(f"[Identity] 电子 (Electron): C8 环图 | 租金: {u_e:.6f}")

    # 2. 设定 μ子 (Muon) 目标
    target_ratio = 206.76828
    target_muon_rent = u_e * target_ratio
    print(f"[Target]   μ子 (Muon) 目标租金: {target_muon_rent:.6f} (比率: {target_ratio})\n")

    print(">>> 正在扫描可能的拓扑结构...\n")

    # 模拟几种高置信度猜想
    candidates = []

    # 猜想 A：分形嵌套 (Recursive Packing)
    # 假设 μ 子是电子环在 3D 空间进行 N 阶分形填充后的产物
    # 这里模拟增加 K4 锚点的数量
    for k in [40, 60, 66, 80, 100, 120]:
        # 构建一个由 k 个 K4 组成的复合体，模拟强力对电子的“浸润”
        G_compound = nx.disjoint_union_all([nx.complete_graph(4) for _ in range(k)])
        # 添加桥接边
        nodes = list(G_compound.nodes())
        for i in range(len(nodes)-1):
            if i % 4 == 0:
                G_compound.add_edge(nodes[i], nodes[(i+4)%len(nodes)])
        
        candidates.append((f"{k}-unit K4 Fractal", G_compound))

    # 猜想 B：高阶对称投影 (Hyper-Symmetric Projection)
    # 模拟 3D 空间中更复杂的正则图
    candidates.append(("BuckminsterFullerene (C60)", nx.petersen_graph())) # 示意
    candidates.append(("Heawood Graph", nx.heawood_graph()))

    # 执行审计
    results = []
    for name, G in candidates:
        u_val = compute_rent(G)
        ratio = u_val / u_e
        error = abs(ratio - target_ratio) / target_ratio
        results.append({
            "Name": name,
            "Rent": u_val,
            "Ratio": ratio,
            "Error %": error * 100
        })

    # 3. 寻找几何奇点（代数碰撞）
    # 检查 target_ratio 是否与 π, √3 有简单的代数关系
    # 这是一个极其重要的启发式步骤
    pi = np.pi
    sqrt3 = np.sqrt(3)
    
    special_combinations = [
        ("66 * pi", 66 * pi),
        ("120 * sqrt(3)", 120 * sqrt3),
        ("12 * pi^2 * sqrt(3)", 12 * (pi**2) * sqrt3),
        ("25 * sqrt(3) * pi / 0.2415", (25 * sqrt3 * pi) / (1/(1+pi))) # 跨维度组合
    ]

    print(f"{'结构/组合':<25} | {'比率':<10} | {'误差 %'}")
    print("-" * 60)
    for res in results:
        print(f"{res['Name']:<25} | {res['Ratio']:<10.4f} | {res['Error %']:.4f}%")
    
    print("-" * 60)
    for name, val in special_combinations:
        err = abs(val - target_ratio) / target_ratio
        print(f"{name:<25} | {val:<10.4f} | {err*100:.4f}%")

if __name__ == "__main__":
    search_muon_dna()