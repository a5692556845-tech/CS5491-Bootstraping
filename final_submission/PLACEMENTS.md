# 全部放置方案与节点等级

每个 JSON 同时保存实际插入图、所有边的链、所有节点等级和求解证书。下表按原始边列出插入链；共享前缀使用同一插入节点 ID。

## mlp / L_init=0

延迟 26069.9524 ms；#B1=4；#B2=4；depth=26；budget=108；utilization=0.240741。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_mlp → Conj_X_mlp | 8 | ∅ | - | 0 |
| Conj_X_mlp → Mul_mask_mlp | 4 | B1 | insert_000_Bootstrap1 | 14 |
| Mul_mask_mlp → PCMM3_mlp | 64 | ∅ | - | 13 |
| PCMM3_mlp → Mul_affine_mlp | 16 | ∅ | - | 11 |
| Mul_affine_mlp → GELU_mlp | 16 | ∅ | - | 10 |
| GELU_mlp → PCMM4_mlp | 16 | ∅ | - | 2 |
| PCMM4_mlp → Add_res_mlp | 8 | ∅ | - | 0 |
| X_in_mlp → Add_res_mlp | 8 | ∅ | - | 0 |
| Add_res_mlp → x_mask2_mlp | 8 | B2 → M(12) | insert_001_Bootstrap2, insert_002_Modswitch | 12 |
| x_mask2_mlp → sum_mu_mlp | 8 | ∅ | - | 11 |
| x_mask2_mlp → add_z_mlp | 8 | M(9) | insert_003_Modswitch | 9 |
| sum_mu_mlp → mask_mu_mlp | 1 | ∅ | - | 11 |
| mask_mu_mlp → div_768_mlp | 1 | ∅ | - | 10 |
| div_768_mlp → add_z_mlp | 1 | ∅ | - | 9 |
| add_z_mlp → mul_z_sq_mlp | 8 | ∅ | - | 9 |
| add_z_mlp → mul_z_gamma_mlp | 8 | M(2) | insert_004_Modswitch | 2 |
| mul_z_sq_mlp → sum_y_mlp | 8 | ∅ | - | 8 |
| sum_y_mlp → mul_var_mlp | 1 | ∅ | - | 8 |
| mul_var_mlp → invsqrt_var_mlp | 1 | ∅ | - | 7 |
| invsqrt_var_mlp → mask_lam_mlp | 1 | ∅ | - | 2 |
| mask_lam_mlp → mul_X_out_mlp | 1 | ∅ | - | 1 |
| mul_z_gamma_mlp → mul_X_out_mlp | 8 | ∅ | - | 1 |
| mul_X_out_mlp → X_out_mlp | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_mlp | 0 | 0 |
| Conj_X_mlp | 0 | 0 |
| Mul_mask_mlp | 14 | 13 |
| PCMM3_mlp | 13 | 11 |
| Mul_affine_mlp | 11 | 10 |
| GELU_mlp | 10 | 2 |
| PCMM4_mlp | 2 | 0 |
| Add_res_mlp | 0 | 0 |
| x_mask2_mlp | 12 | 11 |
| sum_mu_mlp | 11 | 11 |
| mask_mu_mlp | 11 | 10 |
| div_768_mlp | 10 | 9 |
| add_z_mlp | 9 | 9 |
| mul_z_sq_mlp | 9 | 8 |
| sum_y_mlp | 8 | 8 |
| mul_var_mlp | 8 | 7 |
| invsqrt_var_mlp | 7 | 2 |
| mask_lam_mlp | 2 | 1 |
| mul_z_gamma_mlp | 2 | 1 |
| mul_X_out_mlp | 1 | 0 |
| X_out_mlp | 0 | 0 |
| insert_000_Bootstrap1 | 0 | 14 |
| insert_001_Bootstrap2 | 0 | 13 |
| insert_002_Modswitch | 13 | 12 |
| insert_003_Modswitch | 11 | 9 |
| insert_004_Modswitch | 9 | 2 |

## mlp / L_init=1

延迟 26069.9524 ms；#B1=4；#B2=4；depth=26；budget=109；utilization=0.238532。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_mlp → Conj_X_mlp | 8 | M(0) | insert_000_Modswitch | 0 |
| Conj_X_mlp → Mul_mask_mlp | 4 | B1 | insert_001_Bootstrap1 | 14 |
| Mul_mask_mlp → PCMM3_mlp | 64 | ∅ | - | 13 |
| PCMM3_mlp → Mul_affine_mlp | 16 | ∅ | - | 11 |
| Mul_affine_mlp → GELU_mlp | 16 | ∅ | - | 10 |
| GELU_mlp → PCMM4_mlp | 16 | ∅ | - | 2 |
| PCMM4_mlp → Add_res_mlp | 8 | ∅ | - | 0 |
| X_in_mlp → Add_res_mlp | 8 | M(0) | insert_000_Modswitch | 0 |
| Add_res_mlp → x_mask2_mlp | 8 | B2 → M(12) | insert_002_Bootstrap2, insert_003_Modswitch | 12 |
| x_mask2_mlp → sum_mu_mlp | 8 | ∅ | - | 11 |
| x_mask2_mlp → add_z_mlp | 8 | M(9) | insert_004_Modswitch | 9 |
| sum_mu_mlp → mask_mu_mlp | 1 | ∅ | - | 11 |
| mask_mu_mlp → div_768_mlp | 1 | ∅ | - | 10 |
| div_768_mlp → add_z_mlp | 1 | ∅ | - | 9 |
| add_z_mlp → mul_z_sq_mlp | 8 | ∅ | - | 9 |
| add_z_mlp → mul_z_gamma_mlp | 8 | M(2) | insert_005_Modswitch | 2 |
| mul_z_sq_mlp → sum_y_mlp | 8 | ∅ | - | 8 |
| sum_y_mlp → mul_var_mlp | 1 | ∅ | - | 8 |
| mul_var_mlp → invsqrt_var_mlp | 1 | ∅ | - | 7 |
| invsqrt_var_mlp → mask_lam_mlp | 1 | ∅ | - | 2 |
| mask_lam_mlp → mul_X_out_mlp | 1 | ∅ | - | 1 |
| mul_z_gamma_mlp → mul_X_out_mlp | 8 | ∅ | - | 1 |
| mul_X_out_mlp → X_out_mlp | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_mlp | 1 | 1 |
| Conj_X_mlp | 0 | 0 |
| Mul_mask_mlp | 14 | 13 |
| PCMM3_mlp | 13 | 11 |
| Mul_affine_mlp | 11 | 10 |
| GELU_mlp | 10 | 2 |
| PCMM4_mlp | 2 | 0 |
| Add_res_mlp | 0 | 0 |
| x_mask2_mlp | 12 | 11 |
| sum_mu_mlp | 11 | 11 |
| mask_mu_mlp | 11 | 10 |
| div_768_mlp | 10 | 9 |
| add_z_mlp | 9 | 9 |
| mul_z_sq_mlp | 9 | 8 |
| sum_y_mlp | 8 | 8 |
| mul_var_mlp | 8 | 7 |
| invsqrt_var_mlp | 7 | 2 |
| mask_lam_mlp | 2 | 1 |
| mul_z_gamma_mlp | 2 | 1 |
| mul_X_out_mlp | 1 | 0 |
| X_out_mlp | 0 | 0 |
| insert_000_Modswitch | 1 | 0 |
| insert_001_Bootstrap1 | 0 | 14 |
| insert_002_Bootstrap2 | 0 | 13 |
| insert_003_Modswitch | 13 | 12 |
| insert_004_Modswitch | 11 | 9 |
| insert_005_Modswitch | 9 | 2 |

## mlp / L_init=2

延迟 26069.9524 ms；#B1=4；#B2=4；depth=26；budget=110；utilization=0.236364。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_mlp → Conj_X_mlp | 8 | M(0) | insert_000_Modswitch | 0 |
| Conj_X_mlp → Mul_mask_mlp | 4 | B1 | insert_001_Bootstrap1 | 14 |
| Mul_mask_mlp → PCMM3_mlp | 64 | ∅ | - | 13 |
| PCMM3_mlp → Mul_affine_mlp | 16 | ∅ | - | 11 |
| Mul_affine_mlp → GELU_mlp | 16 | ∅ | - | 10 |
| GELU_mlp → PCMM4_mlp | 16 | ∅ | - | 2 |
| PCMM4_mlp → Add_res_mlp | 8 | ∅ | - | 0 |
| X_in_mlp → Add_res_mlp | 8 | M(0) | insert_000_Modswitch | 0 |
| Add_res_mlp → x_mask2_mlp | 8 | B2 → M(12) | insert_002_Bootstrap2, insert_003_Modswitch | 12 |
| x_mask2_mlp → sum_mu_mlp | 8 | ∅ | - | 11 |
| x_mask2_mlp → add_z_mlp | 8 | M(9) | insert_004_Modswitch | 9 |
| sum_mu_mlp → mask_mu_mlp | 1 | ∅ | - | 11 |
| mask_mu_mlp → div_768_mlp | 1 | ∅ | - | 10 |
| div_768_mlp → add_z_mlp | 1 | ∅ | - | 9 |
| add_z_mlp → mul_z_sq_mlp | 8 | ∅ | - | 9 |
| add_z_mlp → mul_z_gamma_mlp | 8 | M(2) | insert_005_Modswitch | 2 |
| mul_z_sq_mlp → sum_y_mlp | 8 | ∅ | - | 8 |
| sum_y_mlp → mul_var_mlp | 1 | ∅ | - | 8 |
| mul_var_mlp → invsqrt_var_mlp | 1 | ∅ | - | 7 |
| invsqrt_var_mlp → mask_lam_mlp | 1 | ∅ | - | 2 |
| mask_lam_mlp → mul_X_out_mlp | 1 | ∅ | - | 1 |
| mul_z_gamma_mlp → mul_X_out_mlp | 8 | ∅ | - | 1 |
| mul_X_out_mlp → X_out_mlp | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_mlp | 2 | 2 |
| Conj_X_mlp | 0 | 0 |
| Mul_mask_mlp | 14 | 13 |
| PCMM3_mlp | 13 | 11 |
| Mul_affine_mlp | 11 | 10 |
| GELU_mlp | 10 | 2 |
| PCMM4_mlp | 2 | 0 |
| Add_res_mlp | 0 | 0 |
| x_mask2_mlp | 12 | 11 |
| sum_mu_mlp | 11 | 11 |
| mask_mu_mlp | 11 | 10 |
| div_768_mlp | 10 | 9 |
| add_z_mlp | 9 | 9 |
| mul_z_sq_mlp | 9 | 8 |
| sum_y_mlp | 8 | 8 |
| mul_var_mlp | 8 | 7 |
| invsqrt_var_mlp | 7 | 2 |
| mask_lam_mlp | 2 | 1 |
| mul_z_gamma_mlp | 2 | 1 |
| mul_X_out_mlp | 1 | 0 |
| X_out_mlp | 0 | 0 |
| insert_000_Modswitch | 2 | 0 |
| insert_001_Bootstrap1 | 0 | 14 |
| insert_002_Bootstrap2 | 0 | 13 |
| insert_003_Modswitch | 13 | 12 |
| insert_004_Modswitch | 11 | 9 |
| insert_005_Modswitch | 9 | 2 |

## mlp / L_init=3

延迟 26069.9524 ms；#B1=4；#B2=4；depth=26；budget=111；utilization=0.234234。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_mlp → Conj_X_mlp | 8 | M(0) | insert_000_Modswitch | 0 |
| Conj_X_mlp → Mul_mask_mlp | 4 | B1 | insert_001_Bootstrap1 | 14 |
| Mul_mask_mlp → PCMM3_mlp | 64 | ∅ | - | 13 |
| PCMM3_mlp → Mul_affine_mlp | 16 | ∅ | - | 11 |
| Mul_affine_mlp → GELU_mlp | 16 | ∅ | - | 10 |
| GELU_mlp → PCMM4_mlp | 16 | ∅ | - | 2 |
| PCMM4_mlp → Add_res_mlp | 8 | ∅ | - | 0 |
| X_in_mlp → Add_res_mlp | 8 | M(0) | insert_000_Modswitch | 0 |
| Add_res_mlp → x_mask2_mlp | 8 | B2 → M(12) | insert_002_Bootstrap2, insert_003_Modswitch | 12 |
| x_mask2_mlp → sum_mu_mlp | 8 | ∅ | - | 11 |
| x_mask2_mlp → add_z_mlp | 8 | M(9) | insert_004_Modswitch | 9 |
| sum_mu_mlp → mask_mu_mlp | 1 | ∅ | - | 11 |
| mask_mu_mlp → div_768_mlp | 1 | ∅ | - | 10 |
| div_768_mlp → add_z_mlp | 1 | ∅ | - | 9 |
| add_z_mlp → mul_z_sq_mlp | 8 | ∅ | - | 9 |
| add_z_mlp → mul_z_gamma_mlp | 8 | M(2) | insert_005_Modswitch | 2 |
| mul_z_sq_mlp → sum_y_mlp | 8 | ∅ | - | 8 |
| sum_y_mlp → mul_var_mlp | 1 | ∅ | - | 8 |
| mul_var_mlp → invsqrt_var_mlp | 1 | ∅ | - | 7 |
| invsqrt_var_mlp → mask_lam_mlp | 1 | ∅ | - | 2 |
| mask_lam_mlp → mul_X_out_mlp | 1 | ∅ | - | 1 |
| mul_z_gamma_mlp → mul_X_out_mlp | 8 | ∅ | - | 1 |
| mul_X_out_mlp → X_out_mlp | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_mlp | 3 | 3 |
| Conj_X_mlp | 0 | 0 |
| Mul_mask_mlp | 14 | 13 |
| PCMM3_mlp | 13 | 11 |
| Mul_affine_mlp | 11 | 10 |
| GELU_mlp | 10 | 2 |
| PCMM4_mlp | 2 | 0 |
| Add_res_mlp | 0 | 0 |
| x_mask2_mlp | 12 | 11 |
| sum_mu_mlp | 11 | 11 |
| mask_mu_mlp | 11 | 10 |
| div_768_mlp | 10 | 9 |
| add_z_mlp | 9 | 9 |
| mul_z_sq_mlp | 9 | 8 |
| sum_y_mlp | 8 | 8 |
| mul_var_mlp | 8 | 7 |
| invsqrt_var_mlp | 7 | 2 |
| mask_lam_mlp | 2 | 1 |
| mul_z_gamma_mlp | 2 | 1 |
| mul_X_out_mlp | 1 | 0 |
| X_out_mlp | 0 | 0 |
| insert_000_Modswitch | 3 | 0 |
| insert_001_Bootstrap1 | 0 | 14 |
| insert_002_Bootstrap2 | 0 | 13 |
| insert_003_Modswitch | 13 | 12 |
| insert_004_Modswitch | 11 | 9 |
| insert_005_Modswitch | 9 | 2 |

## mlp / L_init=4

延迟 26069.9524 ms；#B1=4；#B2=4；depth=26；budget=112；utilization=0.232143。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_mlp → Conj_X_mlp | 8 | M(0) | insert_000_Modswitch | 0 |
| Conj_X_mlp → Mul_mask_mlp | 4 | B1 | insert_001_Bootstrap1 | 14 |
| Mul_mask_mlp → PCMM3_mlp | 64 | ∅ | - | 13 |
| PCMM3_mlp → Mul_affine_mlp | 16 | ∅ | - | 11 |
| Mul_affine_mlp → GELU_mlp | 16 | ∅ | - | 10 |
| GELU_mlp → PCMM4_mlp | 16 | ∅ | - | 2 |
| PCMM4_mlp → Add_res_mlp | 8 | ∅ | - | 0 |
| X_in_mlp → Add_res_mlp | 8 | M(0) | insert_000_Modswitch | 0 |
| Add_res_mlp → x_mask2_mlp | 8 | B2 → M(12) | insert_002_Bootstrap2, insert_003_Modswitch | 12 |
| x_mask2_mlp → sum_mu_mlp | 8 | ∅ | - | 11 |
| x_mask2_mlp → add_z_mlp | 8 | M(9) | insert_004_Modswitch | 9 |
| sum_mu_mlp → mask_mu_mlp | 1 | ∅ | - | 11 |
| mask_mu_mlp → div_768_mlp | 1 | ∅ | - | 10 |
| div_768_mlp → add_z_mlp | 1 | ∅ | - | 9 |
| add_z_mlp → mul_z_sq_mlp | 8 | ∅ | - | 9 |
| add_z_mlp → mul_z_gamma_mlp | 8 | M(2) | insert_005_Modswitch | 2 |
| mul_z_sq_mlp → sum_y_mlp | 8 | ∅ | - | 8 |
| sum_y_mlp → mul_var_mlp | 1 | ∅ | - | 8 |
| mul_var_mlp → invsqrt_var_mlp | 1 | ∅ | - | 7 |
| invsqrt_var_mlp → mask_lam_mlp | 1 | ∅ | - | 2 |
| mask_lam_mlp → mul_X_out_mlp | 1 | ∅ | - | 1 |
| mul_z_gamma_mlp → mul_X_out_mlp | 8 | ∅ | - | 1 |
| mul_X_out_mlp → X_out_mlp | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_mlp | 4 | 4 |
| Conj_X_mlp | 0 | 0 |
| Mul_mask_mlp | 14 | 13 |
| PCMM3_mlp | 13 | 11 |
| Mul_affine_mlp | 11 | 10 |
| GELU_mlp | 10 | 2 |
| PCMM4_mlp | 2 | 0 |
| Add_res_mlp | 0 | 0 |
| x_mask2_mlp | 12 | 11 |
| sum_mu_mlp | 11 | 11 |
| mask_mu_mlp | 11 | 10 |
| div_768_mlp | 10 | 9 |
| add_z_mlp | 9 | 9 |
| mul_z_sq_mlp | 9 | 8 |
| sum_y_mlp | 8 | 8 |
| mul_var_mlp | 8 | 7 |
| invsqrt_var_mlp | 7 | 2 |
| mask_lam_mlp | 2 | 1 |
| mul_z_gamma_mlp | 2 | 1 |
| mul_X_out_mlp | 1 | 0 |
| X_out_mlp | 0 | 0 |
| insert_000_Modswitch | 4 | 0 |
| insert_001_Bootstrap1 | 0 | 14 |
| insert_002_Bootstrap2 | 0 | 13 |
| insert_003_Modswitch | 13 | 12 |
| insert_004_Modswitch | 11 | 9 |
| insert_005_Modswitch | 9 | 2 |

## mlp / L_init=5

延迟 26069.9524 ms；#B1=4；#B2=4；depth=26；budget=113；utilization=0.230088。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_mlp → Conj_X_mlp | 8 | M(0) | insert_000_Modswitch | 0 |
| Conj_X_mlp → Mul_mask_mlp | 4 | B1 | insert_001_Bootstrap1 | 14 |
| Mul_mask_mlp → PCMM3_mlp | 64 | ∅ | - | 13 |
| PCMM3_mlp → Mul_affine_mlp | 16 | ∅ | - | 11 |
| Mul_affine_mlp → GELU_mlp | 16 | ∅ | - | 10 |
| GELU_mlp → PCMM4_mlp | 16 | ∅ | - | 2 |
| PCMM4_mlp → Add_res_mlp | 8 | ∅ | - | 0 |
| X_in_mlp → Add_res_mlp | 8 | M(0) | insert_000_Modswitch | 0 |
| Add_res_mlp → x_mask2_mlp | 8 | B2 → M(12) | insert_002_Bootstrap2, insert_003_Modswitch | 12 |
| x_mask2_mlp → sum_mu_mlp | 8 | ∅ | - | 11 |
| x_mask2_mlp → add_z_mlp | 8 | M(9) | insert_004_Modswitch | 9 |
| sum_mu_mlp → mask_mu_mlp | 1 | ∅ | - | 11 |
| mask_mu_mlp → div_768_mlp | 1 | ∅ | - | 10 |
| div_768_mlp → add_z_mlp | 1 | ∅ | - | 9 |
| add_z_mlp → mul_z_sq_mlp | 8 | ∅ | - | 9 |
| add_z_mlp → mul_z_gamma_mlp | 8 | M(2) | insert_005_Modswitch | 2 |
| mul_z_sq_mlp → sum_y_mlp | 8 | ∅ | - | 8 |
| sum_y_mlp → mul_var_mlp | 1 | ∅ | - | 8 |
| mul_var_mlp → invsqrt_var_mlp | 1 | ∅ | - | 7 |
| invsqrt_var_mlp → mask_lam_mlp | 1 | ∅ | - | 2 |
| mask_lam_mlp → mul_X_out_mlp | 1 | ∅ | - | 1 |
| mul_z_gamma_mlp → mul_X_out_mlp | 8 | ∅ | - | 1 |
| mul_X_out_mlp → X_out_mlp | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_mlp | 5 | 5 |
| Conj_X_mlp | 0 | 0 |
| Mul_mask_mlp | 14 | 13 |
| PCMM3_mlp | 13 | 11 |
| Mul_affine_mlp | 11 | 10 |
| GELU_mlp | 10 | 2 |
| PCMM4_mlp | 2 | 0 |
| Add_res_mlp | 0 | 0 |
| x_mask2_mlp | 12 | 11 |
| sum_mu_mlp | 11 | 11 |
| mask_mu_mlp | 11 | 10 |
| div_768_mlp | 10 | 9 |
| add_z_mlp | 9 | 9 |
| mul_z_sq_mlp | 9 | 8 |
| sum_y_mlp | 8 | 8 |
| mul_var_mlp | 8 | 7 |
| invsqrt_var_mlp | 7 | 2 |
| mask_lam_mlp | 2 | 1 |
| mul_z_gamma_mlp | 2 | 1 |
| mul_X_out_mlp | 1 | 0 |
| X_out_mlp | 0 | 0 |
| insert_000_Modswitch | 5 | 0 |
| insert_001_Bootstrap1 | 0 | 14 |
| insert_002_Bootstrap2 | 0 | 13 |
| insert_003_Modswitch | 13 | 12 |
| insert_004_Modswitch | 11 | 9 |
| insert_005_Modswitch | 9 | 2 |

## mlp / L_init=6

延迟 26069.9524 ms；#B1=4；#B2=4；depth=26；budget=114；utilization=0.228070。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_mlp → Conj_X_mlp | 8 | M(0) | insert_000_Modswitch | 0 |
| Conj_X_mlp → Mul_mask_mlp | 4 | B1 | insert_001_Bootstrap1 | 14 |
| Mul_mask_mlp → PCMM3_mlp | 64 | ∅ | - | 13 |
| PCMM3_mlp → Mul_affine_mlp | 16 | ∅ | - | 11 |
| Mul_affine_mlp → GELU_mlp | 16 | ∅ | - | 10 |
| GELU_mlp → PCMM4_mlp | 16 | ∅ | - | 2 |
| PCMM4_mlp → Add_res_mlp | 8 | ∅ | - | 0 |
| X_in_mlp → Add_res_mlp | 8 | M(0) | insert_000_Modswitch | 0 |
| Add_res_mlp → x_mask2_mlp | 8 | B2 → M(12) | insert_002_Bootstrap2, insert_003_Modswitch | 12 |
| x_mask2_mlp → sum_mu_mlp | 8 | ∅ | - | 11 |
| x_mask2_mlp → add_z_mlp | 8 | M(9) | insert_004_Modswitch | 9 |
| sum_mu_mlp → mask_mu_mlp | 1 | ∅ | - | 11 |
| mask_mu_mlp → div_768_mlp | 1 | ∅ | - | 10 |
| div_768_mlp → add_z_mlp | 1 | ∅ | - | 9 |
| add_z_mlp → mul_z_sq_mlp | 8 | ∅ | - | 9 |
| add_z_mlp → mul_z_gamma_mlp | 8 | M(2) | insert_005_Modswitch | 2 |
| mul_z_sq_mlp → sum_y_mlp | 8 | ∅ | - | 8 |
| sum_y_mlp → mul_var_mlp | 1 | ∅ | - | 8 |
| mul_var_mlp → invsqrt_var_mlp | 1 | ∅ | - | 7 |
| invsqrt_var_mlp → mask_lam_mlp | 1 | ∅ | - | 2 |
| mask_lam_mlp → mul_X_out_mlp | 1 | ∅ | - | 1 |
| mul_z_gamma_mlp → mul_X_out_mlp | 8 | ∅ | - | 1 |
| mul_X_out_mlp → X_out_mlp | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_mlp | 6 | 6 |
| Conj_X_mlp | 0 | 0 |
| Mul_mask_mlp | 14 | 13 |
| PCMM3_mlp | 13 | 11 |
| Mul_affine_mlp | 11 | 10 |
| GELU_mlp | 10 | 2 |
| PCMM4_mlp | 2 | 0 |
| Add_res_mlp | 0 | 0 |
| x_mask2_mlp | 12 | 11 |
| sum_mu_mlp | 11 | 11 |
| mask_mu_mlp | 11 | 10 |
| div_768_mlp | 10 | 9 |
| add_z_mlp | 9 | 9 |
| mul_z_sq_mlp | 9 | 8 |
| sum_y_mlp | 8 | 8 |
| mul_var_mlp | 8 | 7 |
| invsqrt_var_mlp | 7 | 2 |
| mask_lam_mlp | 2 | 1 |
| mul_z_gamma_mlp | 2 | 1 |
| mul_X_out_mlp | 1 | 0 |
| X_out_mlp | 0 | 0 |
| insert_000_Modswitch | 6 | 0 |
| insert_001_Bootstrap1 | 0 | 14 |
| insert_002_Bootstrap2 | 0 | 13 |
| insert_003_Modswitch | 13 | 12 |
| insert_004_Modswitch | 11 | 9 |
| insert_005_Modswitch | 9 | 2 |

## mlp / L_init=7

延迟 26069.9524 ms；#B1=4；#B2=4；depth=26；budget=115；utilization=0.226087。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_mlp → Conj_X_mlp | 8 | M(0) | insert_000_Modswitch | 0 |
| Conj_X_mlp → Mul_mask_mlp | 4 | B1 | insert_001_Bootstrap1 | 14 |
| Mul_mask_mlp → PCMM3_mlp | 64 | ∅ | - | 13 |
| PCMM3_mlp → Mul_affine_mlp | 16 | ∅ | - | 11 |
| Mul_affine_mlp → GELU_mlp | 16 | ∅ | - | 10 |
| GELU_mlp → PCMM4_mlp | 16 | ∅ | - | 2 |
| PCMM4_mlp → Add_res_mlp | 8 | ∅ | - | 0 |
| X_in_mlp → Add_res_mlp | 8 | M(0) | insert_000_Modswitch | 0 |
| Add_res_mlp → x_mask2_mlp | 8 | B2 → M(12) | insert_002_Bootstrap2, insert_003_Modswitch | 12 |
| x_mask2_mlp → sum_mu_mlp | 8 | ∅ | - | 11 |
| x_mask2_mlp → add_z_mlp | 8 | M(9) | insert_004_Modswitch | 9 |
| sum_mu_mlp → mask_mu_mlp | 1 | ∅ | - | 11 |
| mask_mu_mlp → div_768_mlp | 1 | ∅ | - | 10 |
| div_768_mlp → add_z_mlp | 1 | ∅ | - | 9 |
| add_z_mlp → mul_z_sq_mlp | 8 | ∅ | - | 9 |
| add_z_mlp → mul_z_gamma_mlp | 8 | M(2) | insert_005_Modswitch | 2 |
| mul_z_sq_mlp → sum_y_mlp | 8 | ∅ | - | 8 |
| sum_y_mlp → mul_var_mlp | 1 | ∅ | - | 8 |
| mul_var_mlp → invsqrt_var_mlp | 1 | ∅ | - | 7 |
| invsqrt_var_mlp → mask_lam_mlp | 1 | ∅ | - | 2 |
| mask_lam_mlp → mul_X_out_mlp | 1 | ∅ | - | 1 |
| mul_z_gamma_mlp → mul_X_out_mlp | 8 | ∅ | - | 1 |
| mul_X_out_mlp → X_out_mlp | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_mlp | 7 | 7 |
| Conj_X_mlp | 0 | 0 |
| Mul_mask_mlp | 14 | 13 |
| PCMM3_mlp | 13 | 11 |
| Mul_affine_mlp | 11 | 10 |
| GELU_mlp | 10 | 2 |
| PCMM4_mlp | 2 | 0 |
| Add_res_mlp | 0 | 0 |
| x_mask2_mlp | 12 | 11 |
| sum_mu_mlp | 11 | 11 |
| mask_mu_mlp | 11 | 10 |
| div_768_mlp | 10 | 9 |
| add_z_mlp | 9 | 9 |
| mul_z_sq_mlp | 9 | 8 |
| sum_y_mlp | 8 | 8 |
| mul_var_mlp | 8 | 7 |
| invsqrt_var_mlp | 7 | 2 |
| mask_lam_mlp | 2 | 1 |
| mul_z_gamma_mlp | 2 | 1 |
| mul_X_out_mlp | 1 | 0 |
| X_out_mlp | 0 | 0 |
| insert_000_Modswitch | 7 | 0 |
| insert_001_Bootstrap1 | 0 | 14 |
| insert_002_Bootstrap2 | 0 | 13 |
| insert_003_Modswitch | 13 | 12 |
| insert_004_Modswitch | 11 | 9 |
| insert_005_Modswitch | 9 | 2 |

## mlp / L_init=8

延迟 26069.9524 ms；#B1=4；#B2=4；depth=26；budget=116；utilization=0.224138。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_mlp → Conj_X_mlp | 8 | M(0) | insert_000_Modswitch | 0 |
| Conj_X_mlp → Mul_mask_mlp | 4 | B1 | insert_001_Bootstrap1 | 14 |
| Mul_mask_mlp → PCMM3_mlp | 64 | ∅ | - | 13 |
| PCMM3_mlp → Mul_affine_mlp | 16 | ∅ | - | 11 |
| Mul_affine_mlp → GELU_mlp | 16 | ∅ | - | 10 |
| GELU_mlp → PCMM4_mlp | 16 | ∅ | - | 2 |
| PCMM4_mlp → Add_res_mlp | 8 | ∅ | - | 0 |
| X_in_mlp → Add_res_mlp | 8 | M(0) | insert_000_Modswitch | 0 |
| Add_res_mlp → x_mask2_mlp | 8 | B2 → M(12) | insert_002_Bootstrap2, insert_003_Modswitch | 12 |
| x_mask2_mlp → sum_mu_mlp | 8 | ∅ | - | 11 |
| x_mask2_mlp → add_z_mlp | 8 | M(9) | insert_004_Modswitch | 9 |
| sum_mu_mlp → mask_mu_mlp | 1 | ∅ | - | 11 |
| mask_mu_mlp → div_768_mlp | 1 | ∅ | - | 10 |
| div_768_mlp → add_z_mlp | 1 | ∅ | - | 9 |
| add_z_mlp → mul_z_sq_mlp | 8 | ∅ | - | 9 |
| add_z_mlp → mul_z_gamma_mlp | 8 | M(2) | insert_005_Modswitch | 2 |
| mul_z_sq_mlp → sum_y_mlp | 8 | ∅ | - | 8 |
| sum_y_mlp → mul_var_mlp | 1 | ∅ | - | 8 |
| mul_var_mlp → invsqrt_var_mlp | 1 | ∅ | - | 7 |
| invsqrt_var_mlp → mask_lam_mlp | 1 | ∅ | - | 2 |
| mask_lam_mlp → mul_X_out_mlp | 1 | ∅ | - | 1 |
| mul_z_gamma_mlp → mul_X_out_mlp | 8 | ∅ | - | 1 |
| mul_X_out_mlp → X_out_mlp | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_mlp | 8 | 8 |
| Conj_X_mlp | 0 | 0 |
| Mul_mask_mlp | 14 | 13 |
| PCMM3_mlp | 13 | 11 |
| Mul_affine_mlp | 11 | 10 |
| GELU_mlp | 10 | 2 |
| PCMM4_mlp | 2 | 0 |
| Add_res_mlp | 0 | 0 |
| x_mask2_mlp | 12 | 11 |
| sum_mu_mlp | 11 | 11 |
| mask_mu_mlp | 11 | 10 |
| div_768_mlp | 10 | 9 |
| add_z_mlp | 9 | 9 |
| mul_z_sq_mlp | 9 | 8 |
| sum_y_mlp | 8 | 8 |
| mul_var_mlp | 8 | 7 |
| invsqrt_var_mlp | 7 | 2 |
| mask_lam_mlp | 2 | 1 |
| mul_z_gamma_mlp | 2 | 1 |
| mul_X_out_mlp | 1 | 0 |
| X_out_mlp | 0 | 0 |
| insert_000_Modswitch | 8 | 0 |
| insert_001_Bootstrap1 | 0 | 14 |
| insert_002_Bootstrap2 | 0 | 13 |
| insert_003_Modswitch | 13 | 12 |
| insert_004_Modswitch | 11 | 9 |
| insert_005_Modswitch | 9 | 2 |

## mlp / L_init=9

延迟 26069.9524 ms；#B1=4；#B2=4；depth=26；budget=117；utilization=0.222222。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_mlp → Conj_X_mlp | 8 | M(0) | insert_000_Modswitch | 0 |
| Conj_X_mlp → Mul_mask_mlp | 4 | B1 | insert_001_Bootstrap1 | 14 |
| Mul_mask_mlp → PCMM3_mlp | 64 | ∅ | - | 13 |
| PCMM3_mlp → Mul_affine_mlp | 16 | ∅ | - | 11 |
| Mul_affine_mlp → GELU_mlp | 16 | ∅ | - | 10 |
| GELU_mlp → PCMM4_mlp | 16 | ∅ | - | 2 |
| PCMM4_mlp → Add_res_mlp | 8 | ∅ | - | 0 |
| X_in_mlp → Add_res_mlp | 8 | M(0) | insert_000_Modswitch | 0 |
| Add_res_mlp → x_mask2_mlp | 8 | B2 → M(12) | insert_002_Bootstrap2, insert_003_Modswitch | 12 |
| x_mask2_mlp → sum_mu_mlp | 8 | ∅ | - | 11 |
| x_mask2_mlp → add_z_mlp | 8 | M(9) | insert_004_Modswitch | 9 |
| sum_mu_mlp → mask_mu_mlp | 1 | ∅ | - | 11 |
| mask_mu_mlp → div_768_mlp | 1 | ∅ | - | 10 |
| div_768_mlp → add_z_mlp | 1 | ∅ | - | 9 |
| add_z_mlp → mul_z_sq_mlp | 8 | ∅ | - | 9 |
| add_z_mlp → mul_z_gamma_mlp | 8 | M(2) | insert_005_Modswitch | 2 |
| mul_z_sq_mlp → sum_y_mlp | 8 | ∅ | - | 8 |
| sum_y_mlp → mul_var_mlp | 1 | ∅ | - | 8 |
| mul_var_mlp → invsqrt_var_mlp | 1 | ∅ | - | 7 |
| invsqrt_var_mlp → mask_lam_mlp | 1 | ∅ | - | 2 |
| mask_lam_mlp → mul_X_out_mlp | 1 | ∅ | - | 1 |
| mul_z_gamma_mlp → mul_X_out_mlp | 8 | ∅ | - | 1 |
| mul_X_out_mlp → X_out_mlp | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_mlp | 9 | 9 |
| Conj_X_mlp | 0 | 0 |
| Mul_mask_mlp | 14 | 13 |
| PCMM3_mlp | 13 | 11 |
| Mul_affine_mlp | 11 | 10 |
| GELU_mlp | 10 | 2 |
| PCMM4_mlp | 2 | 0 |
| Add_res_mlp | 0 | 0 |
| x_mask2_mlp | 12 | 11 |
| sum_mu_mlp | 11 | 11 |
| mask_mu_mlp | 11 | 10 |
| div_768_mlp | 10 | 9 |
| add_z_mlp | 9 | 9 |
| mul_z_sq_mlp | 9 | 8 |
| sum_y_mlp | 8 | 8 |
| mul_var_mlp | 8 | 7 |
| invsqrt_var_mlp | 7 | 2 |
| mask_lam_mlp | 2 | 1 |
| mul_z_gamma_mlp | 2 | 1 |
| mul_X_out_mlp | 1 | 0 |
| X_out_mlp | 0 | 0 |
| insert_000_Modswitch | 9 | 0 |
| insert_001_Bootstrap1 | 0 | 14 |
| insert_002_Bootstrap2 | 0 | 13 |
| insert_003_Modswitch | 13 | 12 |
| insert_004_Modswitch | 11 | 9 |
| insert_005_Modswitch | 9 | 2 |

## mlp / L_init=10

延迟 26069.9524 ms；#B1=4；#B2=4；depth=26；budget=118；utilization=0.220339。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_mlp → Conj_X_mlp | 8 | M(0) | insert_000_Modswitch | 0 |
| Conj_X_mlp → Mul_mask_mlp | 4 | B1 | insert_001_Bootstrap1 | 14 |
| Mul_mask_mlp → PCMM3_mlp | 64 | ∅ | - | 13 |
| PCMM3_mlp → Mul_affine_mlp | 16 | ∅ | - | 11 |
| Mul_affine_mlp → GELU_mlp | 16 | ∅ | - | 10 |
| GELU_mlp → PCMM4_mlp | 16 | ∅ | - | 2 |
| PCMM4_mlp → Add_res_mlp | 8 | ∅ | - | 0 |
| X_in_mlp → Add_res_mlp | 8 | M(0) | insert_000_Modswitch | 0 |
| Add_res_mlp → x_mask2_mlp | 8 | B2 → M(12) | insert_002_Bootstrap2, insert_003_Modswitch | 12 |
| x_mask2_mlp → sum_mu_mlp | 8 | ∅ | - | 11 |
| x_mask2_mlp → add_z_mlp | 8 | M(9) | insert_004_Modswitch | 9 |
| sum_mu_mlp → mask_mu_mlp | 1 | ∅ | - | 11 |
| mask_mu_mlp → div_768_mlp | 1 | ∅ | - | 10 |
| div_768_mlp → add_z_mlp | 1 | ∅ | - | 9 |
| add_z_mlp → mul_z_sq_mlp | 8 | ∅ | - | 9 |
| add_z_mlp → mul_z_gamma_mlp | 8 | M(2) | insert_005_Modswitch | 2 |
| mul_z_sq_mlp → sum_y_mlp | 8 | ∅ | - | 8 |
| sum_y_mlp → mul_var_mlp | 1 | ∅ | - | 8 |
| mul_var_mlp → invsqrt_var_mlp | 1 | ∅ | - | 7 |
| invsqrt_var_mlp → mask_lam_mlp | 1 | ∅ | - | 2 |
| mask_lam_mlp → mul_X_out_mlp | 1 | ∅ | - | 1 |
| mul_z_gamma_mlp → mul_X_out_mlp | 8 | ∅ | - | 1 |
| mul_X_out_mlp → X_out_mlp | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_mlp | 10 | 10 |
| Conj_X_mlp | 0 | 0 |
| Mul_mask_mlp | 14 | 13 |
| PCMM3_mlp | 13 | 11 |
| Mul_affine_mlp | 11 | 10 |
| GELU_mlp | 10 | 2 |
| PCMM4_mlp | 2 | 0 |
| Add_res_mlp | 0 | 0 |
| x_mask2_mlp | 12 | 11 |
| sum_mu_mlp | 11 | 11 |
| mask_mu_mlp | 11 | 10 |
| div_768_mlp | 10 | 9 |
| add_z_mlp | 9 | 9 |
| mul_z_sq_mlp | 9 | 8 |
| sum_y_mlp | 8 | 8 |
| mul_var_mlp | 8 | 7 |
| invsqrt_var_mlp | 7 | 2 |
| mask_lam_mlp | 2 | 1 |
| mul_z_gamma_mlp | 2 | 1 |
| mul_X_out_mlp | 1 | 0 |
| X_out_mlp | 0 | 0 |
| insert_000_Modswitch | 10 | 0 |
| insert_001_Bootstrap1 | 0 | 14 |
| insert_002_Bootstrap2 | 0 | 13 |
| insert_003_Modswitch | 13 | 12 |
| insert_004_Modswitch | 11 | 9 |
| insert_005_Modswitch | 9 | 2 |

## mlp / L_init=11

延迟 26069.9524 ms；#B1=4；#B2=4；depth=26；budget=119；utilization=0.218487。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_mlp → Conj_X_mlp | 8 | M(0) | insert_000_Modswitch | 0 |
| Conj_X_mlp → Mul_mask_mlp | 4 | B1 | insert_001_Bootstrap1 | 14 |
| Mul_mask_mlp → PCMM3_mlp | 64 | ∅ | - | 13 |
| PCMM3_mlp → Mul_affine_mlp | 16 | ∅ | - | 11 |
| Mul_affine_mlp → GELU_mlp | 16 | ∅ | - | 10 |
| GELU_mlp → PCMM4_mlp | 16 | ∅ | - | 2 |
| PCMM4_mlp → Add_res_mlp | 8 | ∅ | - | 0 |
| X_in_mlp → Add_res_mlp | 8 | M(0) | insert_000_Modswitch | 0 |
| Add_res_mlp → x_mask2_mlp | 8 | B2 → M(12) | insert_002_Bootstrap2, insert_003_Modswitch | 12 |
| x_mask2_mlp → sum_mu_mlp | 8 | ∅ | - | 11 |
| x_mask2_mlp → add_z_mlp | 8 | M(9) | insert_004_Modswitch | 9 |
| sum_mu_mlp → mask_mu_mlp | 1 | ∅ | - | 11 |
| mask_mu_mlp → div_768_mlp | 1 | ∅ | - | 10 |
| div_768_mlp → add_z_mlp | 1 | ∅ | - | 9 |
| add_z_mlp → mul_z_sq_mlp | 8 | ∅ | - | 9 |
| add_z_mlp → mul_z_gamma_mlp | 8 | M(2) | insert_005_Modswitch | 2 |
| mul_z_sq_mlp → sum_y_mlp | 8 | ∅ | - | 8 |
| sum_y_mlp → mul_var_mlp | 1 | ∅ | - | 8 |
| mul_var_mlp → invsqrt_var_mlp | 1 | ∅ | - | 7 |
| invsqrt_var_mlp → mask_lam_mlp | 1 | ∅ | - | 2 |
| mask_lam_mlp → mul_X_out_mlp | 1 | ∅ | - | 1 |
| mul_z_gamma_mlp → mul_X_out_mlp | 8 | ∅ | - | 1 |
| mul_X_out_mlp → X_out_mlp | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_mlp | 11 | 11 |
| Conj_X_mlp | 0 | 0 |
| Mul_mask_mlp | 14 | 13 |
| PCMM3_mlp | 13 | 11 |
| Mul_affine_mlp | 11 | 10 |
| GELU_mlp | 10 | 2 |
| PCMM4_mlp | 2 | 0 |
| Add_res_mlp | 0 | 0 |
| x_mask2_mlp | 12 | 11 |
| sum_mu_mlp | 11 | 11 |
| mask_mu_mlp | 11 | 10 |
| div_768_mlp | 10 | 9 |
| add_z_mlp | 9 | 9 |
| mul_z_sq_mlp | 9 | 8 |
| sum_y_mlp | 8 | 8 |
| mul_var_mlp | 8 | 7 |
| invsqrt_var_mlp | 7 | 2 |
| mask_lam_mlp | 2 | 1 |
| mul_z_gamma_mlp | 2 | 1 |
| mul_X_out_mlp | 1 | 0 |
| X_out_mlp | 0 | 0 |
| insert_000_Modswitch | 11 | 0 |
| insert_001_Bootstrap1 | 0 | 14 |
| insert_002_Bootstrap2 | 0 | 13 |
| insert_003_Modswitch | 13 | 12 |
| insert_004_Modswitch | 11 | 9 |
| insert_005_Modswitch | 9 | 2 |

## mlp / L_init=12

延迟 26069.9524 ms；#B1=4；#B2=4；depth=26；budget=120；utilization=0.216667。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_mlp → Conj_X_mlp | 8 | M(0) | insert_000_Modswitch | 0 |
| Conj_X_mlp → Mul_mask_mlp | 4 | B1 | insert_001_Bootstrap1 | 14 |
| Mul_mask_mlp → PCMM3_mlp | 64 | ∅ | - | 13 |
| PCMM3_mlp → Mul_affine_mlp | 16 | ∅ | - | 11 |
| Mul_affine_mlp → GELU_mlp | 16 | ∅ | - | 10 |
| GELU_mlp → PCMM4_mlp | 16 | ∅ | - | 2 |
| PCMM4_mlp → Add_res_mlp | 8 | ∅ | - | 0 |
| X_in_mlp → Add_res_mlp | 8 | M(0) | insert_000_Modswitch | 0 |
| Add_res_mlp → x_mask2_mlp | 8 | B2 → M(12) | insert_002_Bootstrap2, insert_003_Modswitch | 12 |
| x_mask2_mlp → sum_mu_mlp | 8 | ∅ | - | 11 |
| x_mask2_mlp → add_z_mlp | 8 | M(9) | insert_004_Modswitch | 9 |
| sum_mu_mlp → mask_mu_mlp | 1 | ∅ | - | 11 |
| mask_mu_mlp → div_768_mlp | 1 | ∅ | - | 10 |
| div_768_mlp → add_z_mlp | 1 | ∅ | - | 9 |
| add_z_mlp → mul_z_sq_mlp | 8 | ∅ | - | 9 |
| add_z_mlp → mul_z_gamma_mlp | 8 | M(2) | insert_005_Modswitch | 2 |
| mul_z_sq_mlp → sum_y_mlp | 8 | ∅ | - | 8 |
| sum_y_mlp → mul_var_mlp | 1 | ∅ | - | 8 |
| mul_var_mlp → invsqrt_var_mlp | 1 | ∅ | - | 7 |
| invsqrt_var_mlp → mask_lam_mlp | 1 | ∅ | - | 2 |
| mask_lam_mlp → mul_X_out_mlp | 1 | ∅ | - | 1 |
| mul_z_gamma_mlp → mul_X_out_mlp | 8 | ∅ | - | 1 |
| mul_X_out_mlp → X_out_mlp | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_mlp | 12 | 12 |
| Conj_X_mlp | 0 | 0 |
| Mul_mask_mlp | 14 | 13 |
| PCMM3_mlp | 13 | 11 |
| Mul_affine_mlp | 11 | 10 |
| GELU_mlp | 10 | 2 |
| PCMM4_mlp | 2 | 0 |
| Add_res_mlp | 0 | 0 |
| x_mask2_mlp | 12 | 11 |
| sum_mu_mlp | 11 | 11 |
| mask_mu_mlp | 11 | 10 |
| div_768_mlp | 10 | 9 |
| add_z_mlp | 9 | 9 |
| mul_z_sq_mlp | 9 | 8 |
| sum_y_mlp | 8 | 8 |
| mul_var_mlp | 8 | 7 |
| invsqrt_var_mlp | 7 | 2 |
| mask_lam_mlp | 2 | 1 |
| mul_z_gamma_mlp | 2 | 1 |
| mul_X_out_mlp | 1 | 0 |
| X_out_mlp | 0 | 0 |
| insert_000_Modswitch | 12 | 0 |
| insert_001_Bootstrap1 | 0 | 14 |
| insert_002_Bootstrap2 | 0 | 13 |
| insert_003_Modswitch | 13 | 12 |
| insert_004_Modswitch | 11 | 9 |
| insert_005_Modswitch | 9 | 2 |

## mlp / L_init=13

延迟 26069.9524 ms；#B1=4；#B2=4；depth=26；budget=121；utilization=0.214876。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_mlp → Conj_X_mlp | 8 | M(0) | insert_000_Modswitch | 0 |
| Conj_X_mlp → Mul_mask_mlp | 4 | B1 | insert_001_Bootstrap1 | 14 |
| Mul_mask_mlp → PCMM3_mlp | 64 | ∅ | - | 13 |
| PCMM3_mlp → Mul_affine_mlp | 16 | ∅ | - | 11 |
| Mul_affine_mlp → GELU_mlp | 16 | ∅ | - | 10 |
| GELU_mlp → PCMM4_mlp | 16 | ∅ | - | 2 |
| PCMM4_mlp → Add_res_mlp | 8 | ∅ | - | 0 |
| X_in_mlp → Add_res_mlp | 8 | M(0) | insert_000_Modswitch | 0 |
| Add_res_mlp → x_mask2_mlp | 8 | B2 → M(12) | insert_002_Bootstrap2, insert_003_Modswitch | 12 |
| x_mask2_mlp → sum_mu_mlp | 8 | ∅ | - | 11 |
| x_mask2_mlp → add_z_mlp | 8 | M(9) | insert_004_Modswitch | 9 |
| sum_mu_mlp → mask_mu_mlp | 1 | ∅ | - | 11 |
| mask_mu_mlp → div_768_mlp | 1 | ∅ | - | 10 |
| div_768_mlp → add_z_mlp | 1 | ∅ | - | 9 |
| add_z_mlp → mul_z_sq_mlp | 8 | ∅ | - | 9 |
| add_z_mlp → mul_z_gamma_mlp | 8 | M(2) | insert_005_Modswitch | 2 |
| mul_z_sq_mlp → sum_y_mlp | 8 | ∅ | - | 8 |
| sum_y_mlp → mul_var_mlp | 1 | ∅ | - | 8 |
| mul_var_mlp → invsqrt_var_mlp | 1 | ∅ | - | 7 |
| invsqrt_var_mlp → mask_lam_mlp | 1 | ∅ | - | 2 |
| mask_lam_mlp → mul_X_out_mlp | 1 | ∅ | - | 1 |
| mul_z_gamma_mlp → mul_X_out_mlp | 8 | ∅ | - | 1 |
| mul_X_out_mlp → X_out_mlp | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_mlp | 13 | 13 |
| Conj_X_mlp | 0 | 0 |
| Mul_mask_mlp | 14 | 13 |
| PCMM3_mlp | 13 | 11 |
| Mul_affine_mlp | 11 | 10 |
| GELU_mlp | 10 | 2 |
| PCMM4_mlp | 2 | 0 |
| Add_res_mlp | 0 | 0 |
| x_mask2_mlp | 12 | 11 |
| sum_mu_mlp | 11 | 11 |
| mask_mu_mlp | 11 | 10 |
| div_768_mlp | 10 | 9 |
| add_z_mlp | 9 | 9 |
| mul_z_sq_mlp | 9 | 8 |
| sum_y_mlp | 8 | 8 |
| mul_var_mlp | 8 | 7 |
| invsqrt_var_mlp | 7 | 2 |
| mask_lam_mlp | 2 | 1 |
| mul_z_gamma_mlp | 2 | 1 |
| mul_X_out_mlp | 1 | 0 |
| X_out_mlp | 0 | 0 |
| insert_000_Modswitch | 13 | 0 |
| insert_001_Bootstrap1 | 0 | 14 |
| insert_002_Bootstrap2 | 0 | 13 |
| insert_003_Modswitch | 13 | 12 |
| insert_004_Modswitch | 11 | 9 |
| insert_005_Modswitch | 9 | 2 |

## mlp / L_init=14

延迟 21911.5924 ms；#B1=0；#B2=4；depth=26；budget=66；utilization=0.393939。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_mlp → Conj_X_mlp | 8 | ∅ | - | 14 |
| Conj_X_mlp → Mul_mask_mlp | 4 | ∅ | - | 14 |
| Mul_mask_mlp → PCMM3_mlp | 64 | ∅ | - | 13 |
| PCMM3_mlp → Mul_affine_mlp | 16 | ∅ | - | 11 |
| Mul_affine_mlp → GELU_mlp | 16 | ∅ | - | 10 |
| GELU_mlp → PCMM4_mlp | 16 | ∅ | - | 2 |
| PCMM4_mlp → Add_res_mlp | 8 | ∅ | - | 0 |
| X_in_mlp → Add_res_mlp | 8 | M(0) | insert_000_Modswitch | 0 |
| Add_res_mlp → x_mask2_mlp | 8 | B2 → M(12) | insert_001_Bootstrap2, insert_002_Modswitch | 12 |
| x_mask2_mlp → sum_mu_mlp | 8 | ∅ | - | 11 |
| x_mask2_mlp → add_z_mlp | 8 | M(9) | insert_003_Modswitch | 9 |
| sum_mu_mlp → mask_mu_mlp | 1 | ∅ | - | 11 |
| mask_mu_mlp → div_768_mlp | 1 | ∅ | - | 10 |
| div_768_mlp → add_z_mlp | 1 | ∅ | - | 9 |
| add_z_mlp → mul_z_sq_mlp | 8 | ∅ | - | 9 |
| add_z_mlp → mul_z_gamma_mlp | 8 | M(2) | insert_004_Modswitch | 2 |
| mul_z_sq_mlp → sum_y_mlp | 8 | ∅ | - | 8 |
| sum_y_mlp → mul_var_mlp | 1 | ∅ | - | 8 |
| mul_var_mlp → invsqrt_var_mlp | 1 | ∅ | - | 7 |
| invsqrt_var_mlp → mask_lam_mlp | 1 | ∅ | - | 2 |
| mask_lam_mlp → mul_X_out_mlp | 1 | ∅ | - | 1 |
| mul_z_gamma_mlp → mul_X_out_mlp | 8 | ∅ | - | 1 |
| mul_X_out_mlp → X_out_mlp | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_mlp | 14 | 14 |
| Conj_X_mlp | 14 | 14 |
| Mul_mask_mlp | 14 | 13 |
| PCMM3_mlp | 13 | 11 |
| Mul_affine_mlp | 11 | 10 |
| GELU_mlp | 10 | 2 |
| PCMM4_mlp | 2 | 0 |
| Add_res_mlp | 0 | 0 |
| x_mask2_mlp | 12 | 11 |
| sum_mu_mlp | 11 | 11 |
| mask_mu_mlp | 11 | 10 |
| div_768_mlp | 10 | 9 |
| add_z_mlp | 9 | 9 |
| mul_z_sq_mlp | 9 | 8 |
| sum_y_mlp | 8 | 8 |
| mul_var_mlp | 8 | 7 |
| invsqrt_var_mlp | 7 | 2 |
| mask_lam_mlp | 2 | 1 |
| mul_z_gamma_mlp | 2 | 1 |
| mul_X_out_mlp | 1 | 0 |
| X_out_mlp | 0 | 0 |
| insert_000_Modswitch | 14 | 0 |
| insert_001_Bootstrap2 | 0 | 13 |
| insert_002_Modswitch | 13 | 12 |
| insert_003_Modswitch | 11 | 9 |
| insert_004_Modswitch | 9 | 2 |

## attn / L_init=0

延迟 45698.2664 ms；#B1=10；#B2=8；depth=62；budget=244；utilization=0.254098。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_attn → Conj_back_X_attn | 4 | B1 → M(6) | insert_000_Bootstrap1, insert_001_Modswitch | 6 |
| X_in_attn → V_Wv_attn | 4 | B1 → M(4) | insert_000_Bootstrap1, insert_002_Modswitch | 4 |
| X_in_attn → Q_Wq_attn | 4 | B1 → M(6) | insert_000_Bootstrap1, insert_001_Modswitch | 6 |
| X_in_attn → K_Wk_attn | 4 | B1 → M(6) | insert_000_Bootstrap1, insert_001_Modswitch | 6 |
| Conj_back_X_attn → X_div2_attn | 8 | ∅ | - | 6 |
| V_Wv_attn → Conj_V_attn | 4 | ∅ | - | 2 |
| Q_Wq_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| K_Wk_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| Conj_V_attn → SV_mul_attn | 2 | ∅ | - | 2 |
| QK_mul_attn → qk_div2_attn | 8 | B2 → M(7) | insert_003_Bootstrap2, insert_004_Modswitch | 7 |
| qk_div2_attn → qk_affine_attn | 8 | ∅ | - | 6 |
| qk_affine_attn → exp_y_attn | 8 | ∅ | - | 5 |
| exp_y_attn → mask_y_attn | 8 | B2 → M(12) | insert_005_Bootstrap2, insert_006_Modswitch | 12 |
| mask_y_attn → iter1_y_sq_attn | 8 | M(10) | insert_007_Modswitch | 10 |
| mask_y_attn → iter1_ylam_attn | 8 | ∅ | - | 11 |
| iter1_y_sq_attn → iter1_sum_s_attn | 8 | ∅ | - | 9 |
| iter1_sum_s_attn → iter1_affine_s_attn | 1 | ∅ | - | 9 |
| iter1_affine_s_attn → iter1_invsqrt_attn | 1 | ∅ | - | 8 |
| iter1_invsqrt_attn → iter1_ylam_attn | 1 | B1 → M(11) | insert_008_Bootstrap1, insert_009_Modswitch | 11 |
| iter1_ylam_attn → iter1_y_sq2_attn | 8 | ∅ | - | 10 |
| iter1_y_sq2_attn → iter2_y_sq_attn | 8 | M(7) | insert_010_Modswitch | 7 |
| iter1_y_sq2_attn → iter2_ylam_attn | 8 | ∅ | - | 9 |
| iter2_y_sq_attn → iter2_sum_s_attn | 8 | ∅ | - | 6 |
| iter2_sum_s_attn → iter2_affine_s_attn | 1 | ∅ | - | 6 |
| iter2_affine_s_attn → iter2_invsqrt_attn | 1 | ∅ | - | 5 |
| iter2_invsqrt_attn → iter2_ylam_attn | 1 | B1 → M(9) | insert_011_Bootstrap1, insert_012_Modswitch | 9 |
| iter2_ylam_attn → iter2_y_sq2_attn | 8 | ∅ | - | 8 |
| iter2_y_sq2_attn → iter3_y_sq_attn | 8 | ∅ | - | 7 |
| iter2_y_sq2_attn → iter3_ylam_attn | 8 | M(5) | insert_013_Modswitch | 5 |
| iter3_y_sq_attn → iter3_sum_s_attn | 8 | ∅ | - | 6 |
| iter3_sum_s_attn → iter3_affine_s_attn | 1 | ∅ | - | 6 |
| iter3_affine_s_attn → iter3_invsqrt_attn | 1 | ∅ | - | 5 |
| iter3_invsqrt_attn → iter3_ylam_attn | 1 | B1 → M(5) | insert_014_Bootstrap1, insert_015_Modswitch | 5 |
| iter3_ylam_attn → iter3_S_attn | 8 | ∅ | - | 4 |
| iter3_S_attn → conj_S_attn | 8 | ∅ | - | 3 |
| conj_S_attn → S_mask_attn | 4 | ∅ | - | 3 |
| S_mask_attn → conj_back_S_attn | 64 | ∅ | - | 2 |
| conj_back_S_attn → SV_mul_attn | 128 | ∅ | - | 2 |
| SV_mul_attn → rotate_SV_attn | 2 | B1 → M(8) | insert_016_Bootstrap1, insert_017_Modswitch | 8 |
| rotate_SV_attn → x_SV_Wo_attn | 32 | ∅ | - | 8 |
| x_SV_Wo_attn → x_mask_attn | 8 | ∅ | - | 6 |
| x_mask_attn → add_out_attn | 8 | ∅ | - | 5 |
| X_div2_attn → add_out_attn | 8 | ∅ | - | 5 |
| add_out_attn → x_mask2_attn | 8 | ∅ | - | 5 |
| x_mask2_attn → sum_mu_attn | 8 | ∅ | - | 4 |
| x_mask2_attn → add_z_attn | 8 | M(2) | insert_018_Modswitch | 2 |
| sum_mu_attn → mask_mu_attn | 1 | ∅ | - | 4 |
| mask_mu_attn → div_768_attn | 1 | ∅ | - | 3 |
| div_768_attn → add_z_attn | 1 | ∅ | - | 2 |
| add_z_attn → mul_z_sq_attn | 8 | ∅ | - | 2 |
| add_z_attn → mul_z_gamma_attn | 8 | ∅ | - | 2 |
| mul_z_sq_attn → sum_y_attn | 8 | ∅ | - | 1 |
| sum_y_attn → mul_var_attn | 1 | ∅ | - | 1 |
| mul_var_attn → invsqrt_var_attn | 1 | B1 → M(7) | insert_019_Bootstrap1, insert_020_Modswitch | 7 |
| invsqrt_var_attn → mask_lam_attn | 1 | ∅ | - | 2 |
| mask_lam_attn → mul_X_out_attn | 1 | ∅ | - | 1 |
| mul_z_gamma_attn → mul_X_out_attn | 8 | ∅ | - | 1 |
| mul_X_out_attn → X_out_attn | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_attn | 0 | 0 |
| Conj_back_X_attn | 6 | 6 |
| X_div2_attn | 6 | 5 |
| V_Wv_attn | 4 | 2 |
| Conj_V_attn | 2 | 2 |
| Q_Wq_attn | 6 | 4 |
| K_Wk_attn | 6 | 4 |
| QK_mul_attn | 4 | 0 |
| qk_div2_attn | 7 | 6 |
| qk_affine_attn | 6 | 5 |
| exp_y_attn | 5 | 0 |
| mask_y_attn | 12 | 11 |
| iter1_y_sq_attn | 10 | 9 |
| iter1_sum_s_attn | 9 | 9 |
| iter1_affine_s_attn | 9 | 8 |
| iter1_invsqrt_attn | 8 | 0 |
| iter1_ylam_attn | 11 | 10 |
| iter1_y_sq2_attn | 10 | 9 |
| iter2_y_sq_attn | 7 | 6 |
| iter2_sum_s_attn | 6 | 6 |
| iter2_affine_s_attn | 6 | 5 |
| iter2_invsqrt_attn | 5 | 0 |
| iter2_ylam_attn | 9 | 8 |
| iter2_y_sq2_attn | 8 | 7 |
| iter3_y_sq_attn | 7 | 6 |
| iter3_sum_s_attn | 6 | 6 |
| iter3_affine_s_attn | 6 | 5 |
| iter3_invsqrt_attn | 5 | 0 |
| iter3_ylam_attn | 5 | 4 |
| iter3_S_attn | 4 | 3 |
| conj_S_attn | 3 | 3 |
| S_mask_attn | 3 | 2 |
| conj_back_S_attn | 2 | 2 |
| SV_mul_attn | 2 | 0 |
| rotate_SV_attn | 8 | 8 |
| x_SV_Wo_attn | 8 | 6 |
| x_mask_attn | 6 | 5 |
| add_out_attn | 5 | 5 |
| x_mask2_attn | 5 | 4 |
| sum_mu_attn | 4 | 4 |
| mask_mu_attn | 4 | 3 |
| div_768_attn | 3 | 2 |
| add_z_attn | 2 | 2 |
| mul_z_sq_attn | 2 | 1 |
| sum_y_attn | 1 | 1 |
| mul_var_attn | 1 | 0 |
| invsqrt_var_attn | 7 | 2 |
| mask_lam_attn | 2 | 1 |
| mul_z_gamma_attn | 2 | 1 |
| mul_X_out_attn | 1 | 0 |
| X_out_attn | 0 | 0 |
| insert_000_Bootstrap1 | 0 | 14 |
| insert_001_Modswitch | 14 | 6 |
| insert_002_Modswitch | 14 | 4 |
| insert_003_Bootstrap2 | 0 | 13 |
| insert_004_Modswitch | 13 | 7 |
| insert_005_Bootstrap2 | 0 | 13 |
| insert_006_Modswitch | 13 | 12 |
| insert_007_Modswitch | 11 | 10 |
| insert_008_Bootstrap1 | 0 | 14 |
| insert_009_Modswitch | 14 | 11 |
| insert_010_Modswitch | 9 | 7 |
| insert_011_Bootstrap1 | 0 | 14 |
| insert_012_Modswitch | 14 | 9 |
| insert_013_Modswitch | 7 | 5 |
| insert_014_Bootstrap1 | 0 | 14 |
| insert_015_Modswitch | 14 | 5 |
| insert_016_Bootstrap1 | 0 | 14 |
| insert_017_Modswitch | 14 | 8 |
| insert_018_Modswitch | 4 | 2 |
| insert_019_Bootstrap1 | 0 | 14 |
| insert_020_Modswitch | 14 | 7 |

## attn / L_init=1

延迟 45698.2664 ms；#B1=10；#B2=8；depth=62；budget=245；utilization=0.253061。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_attn → Conj_back_X_attn | 4 | B1 → M(6) | insert_000_Bootstrap1, insert_001_Modswitch | 6 |
| X_in_attn → V_Wv_attn | 4 | B1 → M(4) | insert_000_Bootstrap1, insert_002_Modswitch | 4 |
| X_in_attn → Q_Wq_attn | 4 | B1 → M(6) | insert_000_Bootstrap1, insert_001_Modswitch | 6 |
| X_in_attn → K_Wk_attn | 4 | B1 → M(6) | insert_000_Bootstrap1, insert_001_Modswitch | 6 |
| Conj_back_X_attn → X_div2_attn | 8 | ∅ | - | 6 |
| V_Wv_attn → Conj_V_attn | 4 | ∅ | - | 2 |
| Q_Wq_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| K_Wk_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| Conj_V_attn → SV_mul_attn | 2 | ∅ | - | 2 |
| QK_mul_attn → qk_div2_attn | 8 | B2 → M(7) | insert_003_Bootstrap2, insert_004_Modswitch | 7 |
| qk_div2_attn → qk_affine_attn | 8 | ∅ | - | 6 |
| qk_affine_attn → exp_y_attn | 8 | ∅ | - | 5 |
| exp_y_attn → mask_y_attn | 8 | B2 → M(12) | insert_005_Bootstrap2, insert_006_Modswitch | 12 |
| mask_y_attn → iter1_y_sq_attn | 8 | M(10) | insert_007_Modswitch | 10 |
| mask_y_attn → iter1_ylam_attn | 8 | ∅ | - | 11 |
| iter1_y_sq_attn → iter1_sum_s_attn | 8 | ∅ | - | 9 |
| iter1_sum_s_attn → iter1_affine_s_attn | 1 | ∅ | - | 9 |
| iter1_affine_s_attn → iter1_invsqrt_attn | 1 | ∅ | - | 8 |
| iter1_invsqrt_attn → iter1_ylam_attn | 1 | B1 → M(11) | insert_008_Bootstrap1, insert_009_Modswitch | 11 |
| iter1_ylam_attn → iter1_y_sq2_attn | 8 | ∅ | - | 10 |
| iter1_y_sq2_attn → iter2_y_sq_attn | 8 | M(7) | insert_010_Modswitch | 7 |
| iter1_y_sq2_attn → iter2_ylam_attn | 8 | ∅ | - | 9 |
| iter2_y_sq_attn → iter2_sum_s_attn | 8 | ∅ | - | 6 |
| iter2_sum_s_attn → iter2_affine_s_attn | 1 | ∅ | - | 6 |
| iter2_affine_s_attn → iter2_invsqrt_attn | 1 | ∅ | - | 5 |
| iter2_invsqrt_attn → iter2_ylam_attn | 1 | B1 → M(9) | insert_011_Bootstrap1, insert_012_Modswitch | 9 |
| iter2_ylam_attn → iter2_y_sq2_attn | 8 | ∅ | - | 8 |
| iter2_y_sq2_attn → iter3_y_sq_attn | 8 | ∅ | - | 7 |
| iter2_y_sq2_attn → iter3_ylam_attn | 8 | M(5) | insert_013_Modswitch | 5 |
| iter3_y_sq_attn → iter3_sum_s_attn | 8 | ∅ | - | 6 |
| iter3_sum_s_attn → iter3_affine_s_attn | 1 | ∅ | - | 6 |
| iter3_affine_s_attn → iter3_invsqrt_attn | 1 | ∅ | - | 5 |
| iter3_invsqrt_attn → iter3_ylam_attn | 1 | B1 → M(5) | insert_014_Bootstrap1, insert_015_Modswitch | 5 |
| iter3_ylam_attn → iter3_S_attn | 8 | ∅ | - | 4 |
| iter3_S_attn → conj_S_attn | 8 | ∅ | - | 3 |
| conj_S_attn → S_mask_attn | 4 | ∅ | - | 3 |
| S_mask_attn → conj_back_S_attn | 64 | ∅ | - | 2 |
| conj_back_S_attn → SV_mul_attn | 128 | ∅ | - | 2 |
| SV_mul_attn → rotate_SV_attn | 2 | B1 → M(8) | insert_016_Bootstrap1, insert_017_Modswitch | 8 |
| rotate_SV_attn → x_SV_Wo_attn | 32 | ∅ | - | 8 |
| x_SV_Wo_attn → x_mask_attn | 8 | ∅ | - | 6 |
| x_mask_attn → add_out_attn | 8 | ∅ | - | 5 |
| X_div2_attn → add_out_attn | 8 | ∅ | - | 5 |
| add_out_attn → x_mask2_attn | 8 | ∅ | - | 5 |
| x_mask2_attn → sum_mu_attn | 8 | ∅ | - | 4 |
| x_mask2_attn → add_z_attn | 8 | M(2) | insert_018_Modswitch | 2 |
| sum_mu_attn → mask_mu_attn | 1 | ∅ | - | 4 |
| mask_mu_attn → div_768_attn | 1 | ∅ | - | 3 |
| div_768_attn → add_z_attn | 1 | ∅ | - | 2 |
| add_z_attn → mul_z_sq_attn | 8 | ∅ | - | 2 |
| add_z_attn → mul_z_gamma_attn | 8 | ∅ | - | 2 |
| mul_z_sq_attn → sum_y_attn | 8 | ∅ | - | 1 |
| sum_y_attn → mul_var_attn | 1 | ∅ | - | 1 |
| mul_var_attn → invsqrt_var_attn | 1 | B1 → M(7) | insert_019_Bootstrap1, insert_020_Modswitch | 7 |
| invsqrt_var_attn → mask_lam_attn | 1 | ∅ | - | 2 |
| mask_lam_attn → mul_X_out_attn | 1 | ∅ | - | 1 |
| mul_z_gamma_attn → mul_X_out_attn | 8 | ∅ | - | 1 |
| mul_X_out_attn → X_out_attn | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_attn | 1 | 1 |
| Conj_back_X_attn | 6 | 6 |
| X_div2_attn | 6 | 5 |
| V_Wv_attn | 4 | 2 |
| Conj_V_attn | 2 | 2 |
| Q_Wq_attn | 6 | 4 |
| K_Wk_attn | 6 | 4 |
| QK_mul_attn | 4 | 0 |
| qk_div2_attn | 7 | 6 |
| qk_affine_attn | 6 | 5 |
| exp_y_attn | 5 | 0 |
| mask_y_attn | 12 | 11 |
| iter1_y_sq_attn | 10 | 9 |
| iter1_sum_s_attn | 9 | 9 |
| iter1_affine_s_attn | 9 | 8 |
| iter1_invsqrt_attn | 8 | 0 |
| iter1_ylam_attn | 11 | 10 |
| iter1_y_sq2_attn | 10 | 9 |
| iter2_y_sq_attn | 7 | 6 |
| iter2_sum_s_attn | 6 | 6 |
| iter2_affine_s_attn | 6 | 5 |
| iter2_invsqrt_attn | 5 | 0 |
| iter2_ylam_attn | 9 | 8 |
| iter2_y_sq2_attn | 8 | 7 |
| iter3_y_sq_attn | 7 | 6 |
| iter3_sum_s_attn | 6 | 6 |
| iter3_affine_s_attn | 6 | 5 |
| iter3_invsqrt_attn | 5 | 0 |
| iter3_ylam_attn | 5 | 4 |
| iter3_S_attn | 4 | 3 |
| conj_S_attn | 3 | 3 |
| S_mask_attn | 3 | 2 |
| conj_back_S_attn | 2 | 2 |
| SV_mul_attn | 2 | 0 |
| rotate_SV_attn | 8 | 8 |
| x_SV_Wo_attn | 8 | 6 |
| x_mask_attn | 6 | 5 |
| add_out_attn | 5 | 5 |
| x_mask2_attn | 5 | 4 |
| sum_mu_attn | 4 | 4 |
| mask_mu_attn | 4 | 3 |
| div_768_attn | 3 | 2 |
| add_z_attn | 2 | 2 |
| mul_z_sq_attn | 2 | 1 |
| sum_y_attn | 1 | 1 |
| mul_var_attn | 1 | 0 |
| invsqrt_var_attn | 7 | 2 |
| mask_lam_attn | 2 | 1 |
| mul_z_gamma_attn | 2 | 1 |
| mul_X_out_attn | 1 | 0 |
| X_out_attn | 0 | 0 |
| insert_000_Bootstrap1 | 1 | 14 |
| insert_001_Modswitch | 14 | 6 |
| insert_002_Modswitch | 14 | 4 |
| insert_003_Bootstrap2 | 0 | 13 |
| insert_004_Modswitch | 13 | 7 |
| insert_005_Bootstrap2 | 0 | 13 |
| insert_006_Modswitch | 13 | 12 |
| insert_007_Modswitch | 11 | 10 |
| insert_008_Bootstrap1 | 0 | 14 |
| insert_009_Modswitch | 14 | 11 |
| insert_010_Modswitch | 9 | 7 |
| insert_011_Bootstrap1 | 0 | 14 |
| insert_012_Modswitch | 14 | 9 |
| insert_013_Modswitch | 7 | 5 |
| insert_014_Bootstrap1 | 0 | 14 |
| insert_015_Modswitch | 14 | 5 |
| insert_016_Bootstrap1 | 0 | 14 |
| insert_017_Modswitch | 14 | 8 |
| insert_018_Modswitch | 4 | 2 |
| insert_019_Bootstrap1 | 0 | 14 |
| insert_020_Modswitch | 14 | 7 |

## attn / L_init=2

延迟 45698.2664 ms；#B1=10；#B2=8；depth=62；budget=246；utilization=0.252033。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_attn → Conj_back_X_attn | 4 | B1 → M(6) | insert_000_Bootstrap1, insert_001_Modswitch | 6 |
| X_in_attn → V_Wv_attn | 4 | B1 → M(4) | insert_000_Bootstrap1, insert_002_Modswitch | 4 |
| X_in_attn → Q_Wq_attn | 4 | B1 → M(6) | insert_000_Bootstrap1, insert_001_Modswitch | 6 |
| X_in_attn → K_Wk_attn | 4 | B1 → M(6) | insert_000_Bootstrap1, insert_001_Modswitch | 6 |
| Conj_back_X_attn → X_div2_attn | 8 | ∅ | - | 6 |
| V_Wv_attn → Conj_V_attn | 4 | ∅ | - | 2 |
| Q_Wq_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| K_Wk_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| Conj_V_attn → SV_mul_attn | 2 | ∅ | - | 2 |
| QK_mul_attn → qk_div2_attn | 8 | B2 → M(7) | insert_003_Bootstrap2, insert_004_Modswitch | 7 |
| qk_div2_attn → qk_affine_attn | 8 | ∅ | - | 6 |
| qk_affine_attn → exp_y_attn | 8 | ∅ | - | 5 |
| exp_y_attn → mask_y_attn | 8 | B2 → M(12) | insert_005_Bootstrap2, insert_006_Modswitch | 12 |
| mask_y_attn → iter1_y_sq_attn | 8 | M(10) | insert_007_Modswitch | 10 |
| mask_y_attn → iter1_ylam_attn | 8 | ∅ | - | 11 |
| iter1_y_sq_attn → iter1_sum_s_attn | 8 | ∅ | - | 9 |
| iter1_sum_s_attn → iter1_affine_s_attn | 1 | ∅ | - | 9 |
| iter1_affine_s_attn → iter1_invsqrt_attn | 1 | ∅ | - | 8 |
| iter1_invsqrt_attn → iter1_ylam_attn | 1 | B1 → M(11) | insert_008_Bootstrap1, insert_009_Modswitch | 11 |
| iter1_ylam_attn → iter1_y_sq2_attn | 8 | ∅ | - | 10 |
| iter1_y_sq2_attn → iter2_y_sq_attn | 8 | M(7) | insert_010_Modswitch | 7 |
| iter1_y_sq2_attn → iter2_ylam_attn | 8 | ∅ | - | 9 |
| iter2_y_sq_attn → iter2_sum_s_attn | 8 | ∅ | - | 6 |
| iter2_sum_s_attn → iter2_affine_s_attn | 1 | ∅ | - | 6 |
| iter2_affine_s_attn → iter2_invsqrt_attn | 1 | ∅ | - | 5 |
| iter2_invsqrt_attn → iter2_ylam_attn | 1 | B1 → M(9) | insert_011_Bootstrap1, insert_012_Modswitch | 9 |
| iter2_ylam_attn → iter2_y_sq2_attn | 8 | ∅ | - | 8 |
| iter2_y_sq2_attn → iter3_y_sq_attn | 8 | ∅ | - | 7 |
| iter2_y_sq2_attn → iter3_ylam_attn | 8 | M(5) | insert_013_Modswitch | 5 |
| iter3_y_sq_attn → iter3_sum_s_attn | 8 | ∅ | - | 6 |
| iter3_sum_s_attn → iter3_affine_s_attn | 1 | ∅ | - | 6 |
| iter3_affine_s_attn → iter3_invsqrt_attn | 1 | ∅ | - | 5 |
| iter3_invsqrt_attn → iter3_ylam_attn | 1 | B1 → M(5) | insert_014_Bootstrap1, insert_015_Modswitch | 5 |
| iter3_ylam_attn → iter3_S_attn | 8 | ∅ | - | 4 |
| iter3_S_attn → conj_S_attn | 8 | ∅ | - | 3 |
| conj_S_attn → S_mask_attn | 4 | ∅ | - | 3 |
| S_mask_attn → conj_back_S_attn | 64 | ∅ | - | 2 |
| conj_back_S_attn → SV_mul_attn | 128 | ∅ | - | 2 |
| SV_mul_attn → rotate_SV_attn | 2 | B1 → M(8) | insert_016_Bootstrap1, insert_017_Modswitch | 8 |
| rotate_SV_attn → x_SV_Wo_attn | 32 | ∅ | - | 8 |
| x_SV_Wo_attn → x_mask_attn | 8 | ∅ | - | 6 |
| x_mask_attn → add_out_attn | 8 | ∅ | - | 5 |
| X_div2_attn → add_out_attn | 8 | ∅ | - | 5 |
| add_out_attn → x_mask2_attn | 8 | ∅ | - | 5 |
| x_mask2_attn → sum_mu_attn | 8 | ∅ | - | 4 |
| x_mask2_attn → add_z_attn | 8 | M(2) | insert_018_Modswitch | 2 |
| sum_mu_attn → mask_mu_attn | 1 | ∅ | - | 4 |
| mask_mu_attn → div_768_attn | 1 | ∅ | - | 3 |
| div_768_attn → add_z_attn | 1 | ∅ | - | 2 |
| add_z_attn → mul_z_sq_attn | 8 | ∅ | - | 2 |
| add_z_attn → mul_z_gamma_attn | 8 | ∅ | - | 2 |
| mul_z_sq_attn → sum_y_attn | 8 | ∅ | - | 1 |
| sum_y_attn → mul_var_attn | 1 | ∅ | - | 1 |
| mul_var_attn → invsqrt_var_attn | 1 | B1 → M(7) | insert_019_Bootstrap1, insert_020_Modswitch | 7 |
| invsqrt_var_attn → mask_lam_attn | 1 | ∅ | - | 2 |
| mask_lam_attn → mul_X_out_attn | 1 | ∅ | - | 1 |
| mul_z_gamma_attn → mul_X_out_attn | 8 | ∅ | - | 1 |
| mul_X_out_attn → X_out_attn | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_attn | 2 | 2 |
| Conj_back_X_attn | 6 | 6 |
| X_div2_attn | 6 | 5 |
| V_Wv_attn | 4 | 2 |
| Conj_V_attn | 2 | 2 |
| Q_Wq_attn | 6 | 4 |
| K_Wk_attn | 6 | 4 |
| QK_mul_attn | 4 | 0 |
| qk_div2_attn | 7 | 6 |
| qk_affine_attn | 6 | 5 |
| exp_y_attn | 5 | 0 |
| mask_y_attn | 12 | 11 |
| iter1_y_sq_attn | 10 | 9 |
| iter1_sum_s_attn | 9 | 9 |
| iter1_affine_s_attn | 9 | 8 |
| iter1_invsqrt_attn | 8 | 0 |
| iter1_ylam_attn | 11 | 10 |
| iter1_y_sq2_attn | 10 | 9 |
| iter2_y_sq_attn | 7 | 6 |
| iter2_sum_s_attn | 6 | 6 |
| iter2_affine_s_attn | 6 | 5 |
| iter2_invsqrt_attn | 5 | 0 |
| iter2_ylam_attn | 9 | 8 |
| iter2_y_sq2_attn | 8 | 7 |
| iter3_y_sq_attn | 7 | 6 |
| iter3_sum_s_attn | 6 | 6 |
| iter3_affine_s_attn | 6 | 5 |
| iter3_invsqrt_attn | 5 | 0 |
| iter3_ylam_attn | 5 | 4 |
| iter3_S_attn | 4 | 3 |
| conj_S_attn | 3 | 3 |
| S_mask_attn | 3 | 2 |
| conj_back_S_attn | 2 | 2 |
| SV_mul_attn | 2 | 0 |
| rotate_SV_attn | 8 | 8 |
| x_SV_Wo_attn | 8 | 6 |
| x_mask_attn | 6 | 5 |
| add_out_attn | 5 | 5 |
| x_mask2_attn | 5 | 4 |
| sum_mu_attn | 4 | 4 |
| mask_mu_attn | 4 | 3 |
| div_768_attn | 3 | 2 |
| add_z_attn | 2 | 2 |
| mul_z_sq_attn | 2 | 1 |
| sum_y_attn | 1 | 1 |
| mul_var_attn | 1 | 0 |
| invsqrt_var_attn | 7 | 2 |
| mask_lam_attn | 2 | 1 |
| mul_z_gamma_attn | 2 | 1 |
| mul_X_out_attn | 1 | 0 |
| X_out_attn | 0 | 0 |
| insert_000_Bootstrap1 | 2 | 14 |
| insert_001_Modswitch | 14 | 6 |
| insert_002_Modswitch | 14 | 4 |
| insert_003_Bootstrap2 | 0 | 13 |
| insert_004_Modswitch | 13 | 7 |
| insert_005_Bootstrap2 | 0 | 13 |
| insert_006_Modswitch | 13 | 12 |
| insert_007_Modswitch | 11 | 10 |
| insert_008_Bootstrap1 | 0 | 14 |
| insert_009_Modswitch | 14 | 11 |
| insert_010_Modswitch | 9 | 7 |
| insert_011_Bootstrap1 | 0 | 14 |
| insert_012_Modswitch | 14 | 9 |
| insert_013_Modswitch | 7 | 5 |
| insert_014_Bootstrap1 | 0 | 14 |
| insert_015_Modswitch | 14 | 5 |
| insert_016_Bootstrap1 | 0 | 14 |
| insert_017_Modswitch | 14 | 8 |
| insert_018_Modswitch | 4 | 2 |
| insert_019_Bootstrap1 | 0 | 14 |
| insert_020_Modswitch | 14 | 7 |

## attn / L_init=3

延迟 45698.2664 ms；#B1=10；#B2=8；depth=62；budget=247；utilization=0.251012。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_attn → Conj_back_X_attn | 4 | B1 → M(6) | insert_000_Bootstrap1, insert_001_Modswitch | 6 |
| X_in_attn → V_Wv_attn | 4 | B1 → M(4) | insert_000_Bootstrap1, insert_002_Modswitch | 4 |
| X_in_attn → Q_Wq_attn | 4 | B1 → M(6) | insert_000_Bootstrap1, insert_001_Modswitch | 6 |
| X_in_attn → K_Wk_attn | 4 | B1 → M(6) | insert_000_Bootstrap1, insert_001_Modswitch | 6 |
| Conj_back_X_attn → X_div2_attn | 8 | ∅ | - | 6 |
| V_Wv_attn → Conj_V_attn | 4 | ∅ | - | 2 |
| Q_Wq_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| K_Wk_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| Conj_V_attn → SV_mul_attn | 2 | ∅ | - | 2 |
| QK_mul_attn → qk_div2_attn | 8 | B2 → M(7) | insert_003_Bootstrap2, insert_004_Modswitch | 7 |
| qk_div2_attn → qk_affine_attn | 8 | ∅ | - | 6 |
| qk_affine_attn → exp_y_attn | 8 | ∅ | - | 5 |
| exp_y_attn → mask_y_attn | 8 | B2 → M(12) | insert_005_Bootstrap2, insert_006_Modswitch | 12 |
| mask_y_attn → iter1_y_sq_attn | 8 | M(10) | insert_007_Modswitch | 10 |
| mask_y_attn → iter1_ylam_attn | 8 | ∅ | - | 11 |
| iter1_y_sq_attn → iter1_sum_s_attn | 8 | ∅ | - | 9 |
| iter1_sum_s_attn → iter1_affine_s_attn | 1 | ∅ | - | 9 |
| iter1_affine_s_attn → iter1_invsqrt_attn | 1 | ∅ | - | 8 |
| iter1_invsqrt_attn → iter1_ylam_attn | 1 | B1 → M(11) | insert_008_Bootstrap1, insert_009_Modswitch | 11 |
| iter1_ylam_attn → iter1_y_sq2_attn | 8 | ∅ | - | 10 |
| iter1_y_sq2_attn → iter2_y_sq_attn | 8 | M(7) | insert_010_Modswitch | 7 |
| iter1_y_sq2_attn → iter2_ylam_attn | 8 | ∅ | - | 9 |
| iter2_y_sq_attn → iter2_sum_s_attn | 8 | ∅ | - | 6 |
| iter2_sum_s_attn → iter2_affine_s_attn | 1 | ∅ | - | 6 |
| iter2_affine_s_attn → iter2_invsqrt_attn | 1 | ∅ | - | 5 |
| iter2_invsqrt_attn → iter2_ylam_attn | 1 | B1 → M(9) | insert_011_Bootstrap1, insert_012_Modswitch | 9 |
| iter2_ylam_attn → iter2_y_sq2_attn | 8 | ∅ | - | 8 |
| iter2_y_sq2_attn → iter3_y_sq_attn | 8 | ∅ | - | 7 |
| iter2_y_sq2_attn → iter3_ylam_attn | 8 | M(5) | insert_013_Modswitch | 5 |
| iter3_y_sq_attn → iter3_sum_s_attn | 8 | ∅ | - | 6 |
| iter3_sum_s_attn → iter3_affine_s_attn | 1 | ∅ | - | 6 |
| iter3_affine_s_attn → iter3_invsqrt_attn | 1 | ∅ | - | 5 |
| iter3_invsqrt_attn → iter3_ylam_attn | 1 | B1 → M(5) | insert_014_Bootstrap1, insert_015_Modswitch | 5 |
| iter3_ylam_attn → iter3_S_attn | 8 | ∅ | - | 4 |
| iter3_S_attn → conj_S_attn | 8 | ∅ | - | 3 |
| conj_S_attn → S_mask_attn | 4 | ∅ | - | 3 |
| S_mask_attn → conj_back_S_attn | 64 | ∅ | - | 2 |
| conj_back_S_attn → SV_mul_attn | 128 | ∅ | - | 2 |
| SV_mul_attn → rotate_SV_attn | 2 | B1 → M(8) | insert_016_Bootstrap1, insert_017_Modswitch | 8 |
| rotate_SV_attn → x_SV_Wo_attn | 32 | ∅ | - | 8 |
| x_SV_Wo_attn → x_mask_attn | 8 | ∅ | - | 6 |
| x_mask_attn → add_out_attn | 8 | ∅ | - | 5 |
| X_div2_attn → add_out_attn | 8 | ∅ | - | 5 |
| add_out_attn → x_mask2_attn | 8 | ∅ | - | 5 |
| x_mask2_attn → sum_mu_attn | 8 | ∅ | - | 4 |
| x_mask2_attn → add_z_attn | 8 | M(2) | insert_018_Modswitch | 2 |
| sum_mu_attn → mask_mu_attn | 1 | ∅ | - | 4 |
| mask_mu_attn → div_768_attn | 1 | ∅ | - | 3 |
| div_768_attn → add_z_attn | 1 | ∅ | - | 2 |
| add_z_attn → mul_z_sq_attn | 8 | ∅ | - | 2 |
| add_z_attn → mul_z_gamma_attn | 8 | ∅ | - | 2 |
| mul_z_sq_attn → sum_y_attn | 8 | ∅ | - | 1 |
| sum_y_attn → mul_var_attn | 1 | ∅ | - | 1 |
| mul_var_attn → invsqrt_var_attn | 1 | B1 → M(7) | insert_019_Bootstrap1, insert_020_Modswitch | 7 |
| invsqrt_var_attn → mask_lam_attn | 1 | ∅ | - | 2 |
| mask_lam_attn → mul_X_out_attn | 1 | ∅ | - | 1 |
| mul_z_gamma_attn → mul_X_out_attn | 8 | ∅ | - | 1 |
| mul_X_out_attn → X_out_attn | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_attn | 3 | 3 |
| Conj_back_X_attn | 6 | 6 |
| X_div2_attn | 6 | 5 |
| V_Wv_attn | 4 | 2 |
| Conj_V_attn | 2 | 2 |
| Q_Wq_attn | 6 | 4 |
| K_Wk_attn | 6 | 4 |
| QK_mul_attn | 4 | 0 |
| qk_div2_attn | 7 | 6 |
| qk_affine_attn | 6 | 5 |
| exp_y_attn | 5 | 0 |
| mask_y_attn | 12 | 11 |
| iter1_y_sq_attn | 10 | 9 |
| iter1_sum_s_attn | 9 | 9 |
| iter1_affine_s_attn | 9 | 8 |
| iter1_invsqrt_attn | 8 | 0 |
| iter1_ylam_attn | 11 | 10 |
| iter1_y_sq2_attn | 10 | 9 |
| iter2_y_sq_attn | 7 | 6 |
| iter2_sum_s_attn | 6 | 6 |
| iter2_affine_s_attn | 6 | 5 |
| iter2_invsqrt_attn | 5 | 0 |
| iter2_ylam_attn | 9 | 8 |
| iter2_y_sq2_attn | 8 | 7 |
| iter3_y_sq_attn | 7 | 6 |
| iter3_sum_s_attn | 6 | 6 |
| iter3_affine_s_attn | 6 | 5 |
| iter3_invsqrt_attn | 5 | 0 |
| iter3_ylam_attn | 5 | 4 |
| iter3_S_attn | 4 | 3 |
| conj_S_attn | 3 | 3 |
| S_mask_attn | 3 | 2 |
| conj_back_S_attn | 2 | 2 |
| SV_mul_attn | 2 | 0 |
| rotate_SV_attn | 8 | 8 |
| x_SV_Wo_attn | 8 | 6 |
| x_mask_attn | 6 | 5 |
| add_out_attn | 5 | 5 |
| x_mask2_attn | 5 | 4 |
| sum_mu_attn | 4 | 4 |
| mask_mu_attn | 4 | 3 |
| div_768_attn | 3 | 2 |
| add_z_attn | 2 | 2 |
| mul_z_sq_attn | 2 | 1 |
| sum_y_attn | 1 | 1 |
| mul_var_attn | 1 | 0 |
| invsqrt_var_attn | 7 | 2 |
| mask_lam_attn | 2 | 1 |
| mul_z_gamma_attn | 2 | 1 |
| mul_X_out_attn | 1 | 0 |
| X_out_attn | 0 | 0 |
| insert_000_Bootstrap1 | 3 | 14 |
| insert_001_Modswitch | 14 | 6 |
| insert_002_Modswitch | 14 | 4 |
| insert_003_Bootstrap2 | 0 | 13 |
| insert_004_Modswitch | 13 | 7 |
| insert_005_Bootstrap2 | 0 | 13 |
| insert_006_Modswitch | 13 | 12 |
| insert_007_Modswitch | 11 | 10 |
| insert_008_Bootstrap1 | 0 | 14 |
| insert_009_Modswitch | 14 | 11 |
| insert_010_Modswitch | 9 | 7 |
| insert_011_Bootstrap1 | 0 | 14 |
| insert_012_Modswitch | 14 | 9 |
| insert_013_Modswitch | 7 | 5 |
| insert_014_Bootstrap1 | 0 | 14 |
| insert_015_Modswitch | 14 | 5 |
| insert_016_Bootstrap1 | 0 | 14 |
| insert_017_Modswitch | 14 | 8 |
| insert_018_Modswitch | 4 | 2 |
| insert_019_Bootstrap1 | 0 | 14 |
| insert_020_Modswitch | 14 | 7 |

## attn / L_init=4

延迟 45698.2664 ms；#B1=10；#B2=8；depth=62；budget=248；utilization=0.250000。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_attn → Conj_back_X_attn | 4 | B1 → M(6) | insert_000_Bootstrap1, insert_001_Modswitch | 6 |
| X_in_attn → V_Wv_attn | 4 | ∅ | - | 4 |
| X_in_attn → Q_Wq_attn | 4 | B1 → M(6) | insert_000_Bootstrap1, insert_001_Modswitch | 6 |
| X_in_attn → K_Wk_attn | 4 | B1 → M(6) | insert_000_Bootstrap1, insert_001_Modswitch | 6 |
| Conj_back_X_attn → X_div2_attn | 8 | ∅ | - | 6 |
| V_Wv_attn → Conj_V_attn | 4 | ∅ | - | 2 |
| Q_Wq_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| K_Wk_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| Conj_V_attn → SV_mul_attn | 2 | ∅ | - | 2 |
| QK_mul_attn → qk_div2_attn | 8 | B2 → M(7) | insert_002_Bootstrap2, insert_003_Modswitch | 7 |
| qk_div2_attn → qk_affine_attn | 8 | ∅ | - | 6 |
| qk_affine_attn → exp_y_attn | 8 | ∅ | - | 5 |
| exp_y_attn → mask_y_attn | 8 | B2 → M(12) | insert_004_Bootstrap2, insert_005_Modswitch | 12 |
| mask_y_attn → iter1_y_sq_attn | 8 | M(10) | insert_006_Modswitch | 10 |
| mask_y_attn → iter1_ylam_attn | 8 | ∅ | - | 11 |
| iter1_y_sq_attn → iter1_sum_s_attn | 8 | ∅ | - | 9 |
| iter1_sum_s_attn → iter1_affine_s_attn | 1 | ∅ | - | 9 |
| iter1_affine_s_attn → iter1_invsqrt_attn | 1 | ∅ | - | 8 |
| iter1_invsqrt_attn → iter1_ylam_attn | 1 | B1 → M(11) | insert_007_Bootstrap1, insert_008_Modswitch | 11 |
| iter1_ylam_attn → iter1_y_sq2_attn | 8 | ∅ | - | 10 |
| iter1_y_sq2_attn → iter2_y_sq_attn | 8 | M(7) | insert_009_Modswitch | 7 |
| iter1_y_sq2_attn → iter2_ylam_attn | 8 | ∅ | - | 9 |
| iter2_y_sq_attn → iter2_sum_s_attn | 8 | ∅ | - | 6 |
| iter2_sum_s_attn → iter2_affine_s_attn | 1 | ∅ | - | 6 |
| iter2_affine_s_attn → iter2_invsqrt_attn | 1 | ∅ | - | 5 |
| iter2_invsqrt_attn → iter2_ylam_attn | 1 | B1 → M(9) | insert_010_Bootstrap1, insert_011_Modswitch | 9 |
| iter2_ylam_attn → iter2_y_sq2_attn | 8 | ∅ | - | 8 |
| iter2_y_sq2_attn → iter3_y_sq_attn | 8 | ∅ | - | 7 |
| iter2_y_sq2_attn → iter3_ylam_attn | 8 | M(5) | insert_012_Modswitch | 5 |
| iter3_y_sq_attn → iter3_sum_s_attn | 8 | ∅ | - | 6 |
| iter3_sum_s_attn → iter3_affine_s_attn | 1 | ∅ | - | 6 |
| iter3_affine_s_attn → iter3_invsqrt_attn | 1 | ∅ | - | 5 |
| iter3_invsqrt_attn → iter3_ylam_attn | 1 | B1 → M(5) | insert_013_Bootstrap1, insert_014_Modswitch | 5 |
| iter3_ylam_attn → iter3_S_attn | 8 | ∅ | - | 4 |
| iter3_S_attn → conj_S_attn | 8 | ∅ | - | 3 |
| conj_S_attn → S_mask_attn | 4 | ∅ | - | 3 |
| S_mask_attn → conj_back_S_attn | 64 | ∅ | - | 2 |
| conj_back_S_attn → SV_mul_attn | 128 | ∅ | - | 2 |
| SV_mul_attn → rotate_SV_attn | 2 | B1 → M(8) | insert_015_Bootstrap1, insert_016_Modswitch | 8 |
| rotate_SV_attn → x_SV_Wo_attn | 32 | ∅ | - | 8 |
| x_SV_Wo_attn → x_mask_attn | 8 | ∅ | - | 6 |
| x_mask_attn → add_out_attn | 8 | ∅ | - | 5 |
| X_div2_attn → add_out_attn | 8 | ∅ | - | 5 |
| add_out_attn → x_mask2_attn | 8 | ∅ | - | 5 |
| x_mask2_attn → sum_mu_attn | 8 | ∅ | - | 4 |
| x_mask2_attn → add_z_attn | 8 | M(2) | insert_017_Modswitch | 2 |
| sum_mu_attn → mask_mu_attn | 1 | ∅ | - | 4 |
| mask_mu_attn → div_768_attn | 1 | ∅ | - | 3 |
| div_768_attn → add_z_attn | 1 | ∅ | - | 2 |
| add_z_attn → mul_z_sq_attn | 8 | ∅ | - | 2 |
| add_z_attn → mul_z_gamma_attn | 8 | ∅ | - | 2 |
| mul_z_sq_attn → sum_y_attn | 8 | ∅ | - | 1 |
| sum_y_attn → mul_var_attn | 1 | ∅ | - | 1 |
| mul_var_attn → invsqrt_var_attn | 1 | B1 → M(7) | insert_018_Bootstrap1, insert_019_Modswitch | 7 |
| invsqrt_var_attn → mask_lam_attn | 1 | ∅ | - | 2 |
| mask_lam_attn → mul_X_out_attn | 1 | ∅ | - | 1 |
| mul_z_gamma_attn → mul_X_out_attn | 8 | ∅ | - | 1 |
| mul_X_out_attn → X_out_attn | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_attn | 4 | 4 |
| Conj_back_X_attn | 6 | 6 |
| X_div2_attn | 6 | 5 |
| V_Wv_attn | 4 | 2 |
| Conj_V_attn | 2 | 2 |
| Q_Wq_attn | 6 | 4 |
| K_Wk_attn | 6 | 4 |
| QK_mul_attn | 4 | 0 |
| qk_div2_attn | 7 | 6 |
| qk_affine_attn | 6 | 5 |
| exp_y_attn | 5 | 0 |
| mask_y_attn | 12 | 11 |
| iter1_y_sq_attn | 10 | 9 |
| iter1_sum_s_attn | 9 | 9 |
| iter1_affine_s_attn | 9 | 8 |
| iter1_invsqrt_attn | 8 | 0 |
| iter1_ylam_attn | 11 | 10 |
| iter1_y_sq2_attn | 10 | 9 |
| iter2_y_sq_attn | 7 | 6 |
| iter2_sum_s_attn | 6 | 6 |
| iter2_affine_s_attn | 6 | 5 |
| iter2_invsqrt_attn | 5 | 0 |
| iter2_ylam_attn | 9 | 8 |
| iter2_y_sq2_attn | 8 | 7 |
| iter3_y_sq_attn | 7 | 6 |
| iter3_sum_s_attn | 6 | 6 |
| iter3_affine_s_attn | 6 | 5 |
| iter3_invsqrt_attn | 5 | 0 |
| iter3_ylam_attn | 5 | 4 |
| iter3_S_attn | 4 | 3 |
| conj_S_attn | 3 | 3 |
| S_mask_attn | 3 | 2 |
| conj_back_S_attn | 2 | 2 |
| SV_mul_attn | 2 | 0 |
| rotate_SV_attn | 8 | 8 |
| x_SV_Wo_attn | 8 | 6 |
| x_mask_attn | 6 | 5 |
| add_out_attn | 5 | 5 |
| x_mask2_attn | 5 | 4 |
| sum_mu_attn | 4 | 4 |
| mask_mu_attn | 4 | 3 |
| div_768_attn | 3 | 2 |
| add_z_attn | 2 | 2 |
| mul_z_sq_attn | 2 | 1 |
| sum_y_attn | 1 | 1 |
| mul_var_attn | 1 | 0 |
| invsqrt_var_attn | 7 | 2 |
| mask_lam_attn | 2 | 1 |
| mul_z_gamma_attn | 2 | 1 |
| mul_X_out_attn | 1 | 0 |
| X_out_attn | 0 | 0 |
| insert_000_Bootstrap1 | 4 | 14 |
| insert_001_Modswitch | 14 | 6 |
| insert_002_Bootstrap2 | 0 | 13 |
| insert_003_Modswitch | 13 | 7 |
| insert_004_Bootstrap2 | 0 | 13 |
| insert_005_Modswitch | 13 | 12 |
| insert_006_Modswitch | 11 | 10 |
| insert_007_Bootstrap1 | 0 | 14 |
| insert_008_Modswitch | 14 | 11 |
| insert_009_Modswitch | 9 | 7 |
| insert_010_Bootstrap1 | 0 | 14 |
| insert_011_Modswitch | 14 | 9 |
| insert_012_Modswitch | 7 | 5 |
| insert_013_Bootstrap1 | 0 | 14 |
| insert_014_Modswitch | 14 | 5 |
| insert_015_Bootstrap1 | 0 | 14 |
| insert_016_Modswitch | 14 | 8 |
| insert_017_Modswitch | 4 | 2 |
| insert_018_Bootstrap1 | 0 | 14 |
| insert_019_Modswitch | 14 | 7 |

## attn / L_init=5

延迟 45698.2664 ms；#B1=10；#B2=8；depth=62；budget=249；utilization=0.248996。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_attn → Conj_back_X_attn | 4 | B1 → M(6) | insert_000_Bootstrap1, insert_001_Modswitch | 6 |
| X_in_attn → V_Wv_attn | 4 | M(4) | insert_002_Modswitch | 4 |
| X_in_attn → Q_Wq_attn | 4 | B1 → M(6) | insert_000_Bootstrap1, insert_001_Modswitch | 6 |
| X_in_attn → K_Wk_attn | 4 | B1 → M(6) | insert_000_Bootstrap1, insert_001_Modswitch | 6 |
| Conj_back_X_attn → X_div2_attn | 8 | ∅ | - | 6 |
| V_Wv_attn → Conj_V_attn | 4 | ∅ | - | 2 |
| Q_Wq_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| K_Wk_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| Conj_V_attn → SV_mul_attn | 2 | ∅ | - | 2 |
| QK_mul_attn → qk_div2_attn | 8 | B2 → M(7) | insert_003_Bootstrap2, insert_004_Modswitch | 7 |
| qk_div2_attn → qk_affine_attn | 8 | ∅ | - | 6 |
| qk_affine_attn → exp_y_attn | 8 | ∅ | - | 5 |
| exp_y_attn → mask_y_attn | 8 | B2 → M(12) | insert_005_Bootstrap2, insert_006_Modswitch | 12 |
| mask_y_attn → iter1_y_sq_attn | 8 | M(10) | insert_007_Modswitch | 10 |
| mask_y_attn → iter1_ylam_attn | 8 | ∅ | - | 11 |
| iter1_y_sq_attn → iter1_sum_s_attn | 8 | ∅ | - | 9 |
| iter1_sum_s_attn → iter1_affine_s_attn | 1 | ∅ | - | 9 |
| iter1_affine_s_attn → iter1_invsqrt_attn | 1 | ∅ | - | 8 |
| iter1_invsqrt_attn → iter1_ylam_attn | 1 | B1 → M(11) | insert_008_Bootstrap1, insert_009_Modswitch | 11 |
| iter1_ylam_attn → iter1_y_sq2_attn | 8 | ∅ | - | 10 |
| iter1_y_sq2_attn → iter2_y_sq_attn | 8 | M(7) | insert_010_Modswitch | 7 |
| iter1_y_sq2_attn → iter2_ylam_attn | 8 | ∅ | - | 9 |
| iter2_y_sq_attn → iter2_sum_s_attn | 8 | ∅ | - | 6 |
| iter2_sum_s_attn → iter2_affine_s_attn | 1 | ∅ | - | 6 |
| iter2_affine_s_attn → iter2_invsqrt_attn | 1 | ∅ | - | 5 |
| iter2_invsqrt_attn → iter2_ylam_attn | 1 | B1 → M(9) | insert_011_Bootstrap1, insert_012_Modswitch | 9 |
| iter2_ylam_attn → iter2_y_sq2_attn | 8 | ∅ | - | 8 |
| iter2_y_sq2_attn → iter3_y_sq_attn | 8 | ∅ | - | 7 |
| iter2_y_sq2_attn → iter3_ylam_attn | 8 | M(5) | insert_013_Modswitch | 5 |
| iter3_y_sq_attn → iter3_sum_s_attn | 8 | ∅ | - | 6 |
| iter3_sum_s_attn → iter3_affine_s_attn | 1 | ∅ | - | 6 |
| iter3_affine_s_attn → iter3_invsqrt_attn | 1 | ∅ | - | 5 |
| iter3_invsqrt_attn → iter3_ylam_attn | 1 | B1 → M(5) | insert_014_Bootstrap1, insert_015_Modswitch | 5 |
| iter3_ylam_attn → iter3_S_attn | 8 | ∅ | - | 4 |
| iter3_S_attn → conj_S_attn | 8 | ∅ | - | 3 |
| conj_S_attn → S_mask_attn | 4 | ∅ | - | 3 |
| S_mask_attn → conj_back_S_attn | 64 | ∅ | - | 2 |
| conj_back_S_attn → SV_mul_attn | 128 | ∅ | - | 2 |
| SV_mul_attn → rotate_SV_attn | 2 | B1 → M(8) | insert_016_Bootstrap1, insert_017_Modswitch | 8 |
| rotate_SV_attn → x_SV_Wo_attn | 32 | ∅ | - | 8 |
| x_SV_Wo_attn → x_mask_attn | 8 | ∅ | - | 6 |
| x_mask_attn → add_out_attn | 8 | ∅ | - | 5 |
| X_div2_attn → add_out_attn | 8 | ∅ | - | 5 |
| add_out_attn → x_mask2_attn | 8 | ∅ | - | 5 |
| x_mask2_attn → sum_mu_attn | 8 | ∅ | - | 4 |
| x_mask2_attn → add_z_attn | 8 | M(2) | insert_018_Modswitch | 2 |
| sum_mu_attn → mask_mu_attn | 1 | ∅ | - | 4 |
| mask_mu_attn → div_768_attn | 1 | ∅ | - | 3 |
| div_768_attn → add_z_attn | 1 | ∅ | - | 2 |
| add_z_attn → mul_z_sq_attn | 8 | ∅ | - | 2 |
| add_z_attn → mul_z_gamma_attn | 8 | ∅ | - | 2 |
| mul_z_sq_attn → sum_y_attn | 8 | ∅ | - | 1 |
| sum_y_attn → mul_var_attn | 1 | ∅ | - | 1 |
| mul_var_attn → invsqrt_var_attn | 1 | B1 → M(7) | insert_019_Bootstrap1, insert_020_Modswitch | 7 |
| invsqrt_var_attn → mask_lam_attn | 1 | ∅ | - | 2 |
| mask_lam_attn → mul_X_out_attn | 1 | ∅ | - | 1 |
| mul_z_gamma_attn → mul_X_out_attn | 8 | ∅ | - | 1 |
| mul_X_out_attn → X_out_attn | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_attn | 5 | 5 |
| Conj_back_X_attn | 6 | 6 |
| X_div2_attn | 6 | 5 |
| V_Wv_attn | 4 | 2 |
| Conj_V_attn | 2 | 2 |
| Q_Wq_attn | 6 | 4 |
| K_Wk_attn | 6 | 4 |
| QK_mul_attn | 4 | 0 |
| qk_div2_attn | 7 | 6 |
| qk_affine_attn | 6 | 5 |
| exp_y_attn | 5 | 0 |
| mask_y_attn | 12 | 11 |
| iter1_y_sq_attn | 10 | 9 |
| iter1_sum_s_attn | 9 | 9 |
| iter1_affine_s_attn | 9 | 8 |
| iter1_invsqrt_attn | 8 | 0 |
| iter1_ylam_attn | 11 | 10 |
| iter1_y_sq2_attn | 10 | 9 |
| iter2_y_sq_attn | 7 | 6 |
| iter2_sum_s_attn | 6 | 6 |
| iter2_affine_s_attn | 6 | 5 |
| iter2_invsqrt_attn | 5 | 0 |
| iter2_ylam_attn | 9 | 8 |
| iter2_y_sq2_attn | 8 | 7 |
| iter3_y_sq_attn | 7 | 6 |
| iter3_sum_s_attn | 6 | 6 |
| iter3_affine_s_attn | 6 | 5 |
| iter3_invsqrt_attn | 5 | 0 |
| iter3_ylam_attn | 5 | 4 |
| iter3_S_attn | 4 | 3 |
| conj_S_attn | 3 | 3 |
| S_mask_attn | 3 | 2 |
| conj_back_S_attn | 2 | 2 |
| SV_mul_attn | 2 | 0 |
| rotate_SV_attn | 8 | 8 |
| x_SV_Wo_attn | 8 | 6 |
| x_mask_attn | 6 | 5 |
| add_out_attn | 5 | 5 |
| x_mask2_attn | 5 | 4 |
| sum_mu_attn | 4 | 4 |
| mask_mu_attn | 4 | 3 |
| div_768_attn | 3 | 2 |
| add_z_attn | 2 | 2 |
| mul_z_sq_attn | 2 | 1 |
| sum_y_attn | 1 | 1 |
| mul_var_attn | 1 | 0 |
| invsqrt_var_attn | 7 | 2 |
| mask_lam_attn | 2 | 1 |
| mul_z_gamma_attn | 2 | 1 |
| mul_X_out_attn | 1 | 0 |
| X_out_attn | 0 | 0 |
| insert_000_Bootstrap1 | 5 | 14 |
| insert_001_Modswitch | 14 | 6 |
| insert_002_Modswitch | 5 | 4 |
| insert_003_Bootstrap2 | 0 | 13 |
| insert_004_Modswitch | 13 | 7 |
| insert_005_Bootstrap2 | 0 | 13 |
| insert_006_Modswitch | 13 | 12 |
| insert_007_Modswitch | 11 | 10 |
| insert_008_Bootstrap1 | 0 | 14 |
| insert_009_Modswitch | 14 | 11 |
| insert_010_Modswitch | 9 | 7 |
| insert_011_Bootstrap1 | 0 | 14 |
| insert_012_Modswitch | 14 | 9 |
| insert_013_Modswitch | 7 | 5 |
| insert_014_Bootstrap1 | 0 | 14 |
| insert_015_Modswitch | 14 | 5 |
| insert_016_Bootstrap1 | 0 | 14 |
| insert_017_Modswitch | 14 | 8 |
| insert_018_Modswitch | 4 | 2 |
| insert_019_Bootstrap1 | 0 | 14 |
| insert_020_Modswitch | 14 | 7 |

## attn / L_init=6

延迟 41537.6664 ms；#B1=6；#B2=8；depth=62；budget=194；utilization=0.319588。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_attn → Conj_back_X_attn | 4 | ∅ | - | 6 |
| X_in_attn → V_Wv_attn | 4 | M(4) | insert_000_Modswitch | 4 |
| X_in_attn → Q_Wq_attn | 4 | ∅ | - | 6 |
| X_in_attn → K_Wk_attn | 4 | ∅ | - | 6 |
| Conj_back_X_attn → X_div2_attn | 8 | ∅ | - | 6 |
| V_Wv_attn → Conj_V_attn | 4 | ∅ | - | 2 |
| Q_Wq_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| K_Wk_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| Conj_V_attn → SV_mul_attn | 2 | ∅ | - | 2 |
| QK_mul_attn → qk_div2_attn | 8 | B2 → M(7) | insert_001_Bootstrap2, insert_002_Modswitch | 7 |
| qk_div2_attn → qk_affine_attn | 8 | ∅ | - | 6 |
| qk_affine_attn → exp_y_attn | 8 | ∅ | - | 5 |
| exp_y_attn → mask_y_attn | 8 | B2 → M(12) | insert_003_Bootstrap2, insert_004_Modswitch | 12 |
| mask_y_attn → iter1_y_sq_attn | 8 | M(10) | insert_005_Modswitch | 10 |
| mask_y_attn → iter1_ylam_attn | 8 | ∅ | - | 11 |
| iter1_y_sq_attn → iter1_sum_s_attn | 8 | ∅ | - | 9 |
| iter1_sum_s_attn → iter1_affine_s_attn | 1 | ∅ | - | 9 |
| iter1_affine_s_attn → iter1_invsqrt_attn | 1 | ∅ | - | 8 |
| iter1_invsqrt_attn → iter1_ylam_attn | 1 | B1 → M(11) | insert_006_Bootstrap1, insert_007_Modswitch | 11 |
| iter1_ylam_attn → iter1_y_sq2_attn | 8 | ∅ | - | 10 |
| iter1_y_sq2_attn → iter2_y_sq_attn | 8 | M(7) | insert_008_Modswitch | 7 |
| iter1_y_sq2_attn → iter2_ylam_attn | 8 | ∅ | - | 9 |
| iter2_y_sq_attn → iter2_sum_s_attn | 8 | ∅ | - | 6 |
| iter2_sum_s_attn → iter2_affine_s_attn | 1 | ∅ | - | 6 |
| iter2_affine_s_attn → iter2_invsqrt_attn | 1 | ∅ | - | 5 |
| iter2_invsqrt_attn → iter2_ylam_attn | 1 | B1 → M(9) | insert_009_Bootstrap1, insert_010_Modswitch | 9 |
| iter2_ylam_attn → iter2_y_sq2_attn | 8 | ∅ | - | 8 |
| iter2_y_sq2_attn → iter3_y_sq_attn | 8 | ∅ | - | 7 |
| iter2_y_sq2_attn → iter3_ylam_attn | 8 | M(5) | insert_011_Modswitch | 5 |
| iter3_y_sq_attn → iter3_sum_s_attn | 8 | ∅ | - | 6 |
| iter3_sum_s_attn → iter3_affine_s_attn | 1 | ∅ | - | 6 |
| iter3_affine_s_attn → iter3_invsqrt_attn | 1 | ∅ | - | 5 |
| iter3_invsqrt_attn → iter3_ylam_attn | 1 | B1 → M(5) | insert_012_Bootstrap1, insert_013_Modswitch | 5 |
| iter3_ylam_attn → iter3_S_attn | 8 | ∅ | - | 4 |
| iter3_S_attn → conj_S_attn | 8 | ∅ | - | 3 |
| conj_S_attn → S_mask_attn | 4 | ∅ | - | 3 |
| S_mask_attn → conj_back_S_attn | 64 | ∅ | - | 2 |
| conj_back_S_attn → SV_mul_attn | 128 | ∅ | - | 2 |
| SV_mul_attn → rotate_SV_attn | 2 | B1 → M(8) | insert_014_Bootstrap1, insert_015_Modswitch | 8 |
| rotate_SV_attn → x_SV_Wo_attn | 32 | ∅ | - | 8 |
| x_SV_Wo_attn → x_mask_attn | 8 | ∅ | - | 6 |
| x_mask_attn → add_out_attn | 8 | ∅ | - | 5 |
| X_div2_attn → add_out_attn | 8 | ∅ | - | 5 |
| add_out_attn → x_mask2_attn | 8 | ∅ | - | 5 |
| x_mask2_attn → sum_mu_attn | 8 | ∅ | - | 4 |
| x_mask2_attn → add_z_attn | 8 | M(2) | insert_016_Modswitch | 2 |
| sum_mu_attn → mask_mu_attn | 1 | ∅ | - | 4 |
| mask_mu_attn → div_768_attn | 1 | ∅ | - | 3 |
| div_768_attn → add_z_attn | 1 | ∅ | - | 2 |
| add_z_attn → mul_z_sq_attn | 8 | ∅ | - | 2 |
| add_z_attn → mul_z_gamma_attn | 8 | ∅ | - | 2 |
| mul_z_sq_attn → sum_y_attn | 8 | ∅ | - | 1 |
| sum_y_attn → mul_var_attn | 1 | ∅ | - | 1 |
| mul_var_attn → invsqrt_var_attn | 1 | B1 → M(7) | insert_017_Bootstrap1, insert_018_Modswitch | 7 |
| invsqrt_var_attn → mask_lam_attn | 1 | ∅ | - | 2 |
| mask_lam_attn → mul_X_out_attn | 1 | ∅ | - | 1 |
| mul_z_gamma_attn → mul_X_out_attn | 8 | ∅ | - | 1 |
| mul_X_out_attn → X_out_attn | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_attn | 6 | 6 |
| Conj_back_X_attn | 6 | 6 |
| X_div2_attn | 6 | 5 |
| V_Wv_attn | 4 | 2 |
| Conj_V_attn | 2 | 2 |
| Q_Wq_attn | 6 | 4 |
| K_Wk_attn | 6 | 4 |
| QK_mul_attn | 4 | 0 |
| qk_div2_attn | 7 | 6 |
| qk_affine_attn | 6 | 5 |
| exp_y_attn | 5 | 0 |
| mask_y_attn | 12 | 11 |
| iter1_y_sq_attn | 10 | 9 |
| iter1_sum_s_attn | 9 | 9 |
| iter1_affine_s_attn | 9 | 8 |
| iter1_invsqrt_attn | 8 | 0 |
| iter1_ylam_attn | 11 | 10 |
| iter1_y_sq2_attn | 10 | 9 |
| iter2_y_sq_attn | 7 | 6 |
| iter2_sum_s_attn | 6 | 6 |
| iter2_affine_s_attn | 6 | 5 |
| iter2_invsqrt_attn | 5 | 0 |
| iter2_ylam_attn | 9 | 8 |
| iter2_y_sq2_attn | 8 | 7 |
| iter3_y_sq_attn | 7 | 6 |
| iter3_sum_s_attn | 6 | 6 |
| iter3_affine_s_attn | 6 | 5 |
| iter3_invsqrt_attn | 5 | 0 |
| iter3_ylam_attn | 5 | 4 |
| iter3_S_attn | 4 | 3 |
| conj_S_attn | 3 | 3 |
| S_mask_attn | 3 | 2 |
| conj_back_S_attn | 2 | 2 |
| SV_mul_attn | 2 | 0 |
| rotate_SV_attn | 8 | 8 |
| x_SV_Wo_attn | 8 | 6 |
| x_mask_attn | 6 | 5 |
| add_out_attn | 5 | 5 |
| x_mask2_attn | 5 | 4 |
| sum_mu_attn | 4 | 4 |
| mask_mu_attn | 4 | 3 |
| div_768_attn | 3 | 2 |
| add_z_attn | 2 | 2 |
| mul_z_sq_attn | 2 | 1 |
| sum_y_attn | 1 | 1 |
| mul_var_attn | 1 | 0 |
| invsqrt_var_attn | 7 | 2 |
| mask_lam_attn | 2 | 1 |
| mul_z_gamma_attn | 2 | 1 |
| mul_X_out_attn | 1 | 0 |
| X_out_attn | 0 | 0 |
| insert_000_Modswitch | 6 | 4 |
| insert_001_Bootstrap2 | 0 | 13 |
| insert_002_Modswitch | 13 | 7 |
| insert_003_Bootstrap2 | 0 | 13 |
| insert_004_Modswitch | 13 | 12 |
| insert_005_Modswitch | 11 | 10 |
| insert_006_Bootstrap1 | 0 | 14 |
| insert_007_Modswitch | 14 | 11 |
| insert_008_Modswitch | 9 | 7 |
| insert_009_Bootstrap1 | 0 | 14 |
| insert_010_Modswitch | 14 | 9 |
| insert_011_Modswitch | 7 | 5 |
| insert_012_Bootstrap1 | 0 | 14 |
| insert_013_Modswitch | 14 | 5 |
| insert_014_Bootstrap1 | 0 | 14 |
| insert_015_Modswitch | 14 | 8 |
| insert_016_Modswitch | 4 | 2 |
| insert_017_Bootstrap1 | 0 | 14 |
| insert_018_Modswitch | 14 | 7 |

## attn / L_init=7

延迟 41537.6664 ms；#B1=6；#B2=8；depth=62；budget=195；utilization=0.317949。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_attn → Conj_back_X_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| X_in_attn → V_Wv_attn | 4 | M(4) | insert_001_Modswitch | 4 |
| X_in_attn → Q_Wq_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| X_in_attn → K_Wk_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| Conj_back_X_attn → X_div2_attn | 8 | ∅ | - | 6 |
| V_Wv_attn → Conj_V_attn | 4 | ∅ | - | 2 |
| Q_Wq_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| K_Wk_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| Conj_V_attn → SV_mul_attn | 2 | ∅ | - | 2 |
| QK_mul_attn → qk_div2_attn | 8 | B2 → M(7) | insert_002_Bootstrap2, insert_003_Modswitch | 7 |
| qk_div2_attn → qk_affine_attn | 8 | ∅ | - | 6 |
| qk_affine_attn → exp_y_attn | 8 | ∅ | - | 5 |
| exp_y_attn → mask_y_attn | 8 | B2 → M(12) | insert_004_Bootstrap2, insert_005_Modswitch | 12 |
| mask_y_attn → iter1_y_sq_attn | 8 | M(10) | insert_006_Modswitch | 10 |
| mask_y_attn → iter1_ylam_attn | 8 | ∅ | - | 11 |
| iter1_y_sq_attn → iter1_sum_s_attn | 8 | ∅ | - | 9 |
| iter1_sum_s_attn → iter1_affine_s_attn | 1 | ∅ | - | 9 |
| iter1_affine_s_attn → iter1_invsqrt_attn | 1 | ∅ | - | 8 |
| iter1_invsqrt_attn → iter1_ylam_attn | 1 | B1 → M(11) | insert_007_Bootstrap1, insert_008_Modswitch | 11 |
| iter1_ylam_attn → iter1_y_sq2_attn | 8 | ∅ | - | 10 |
| iter1_y_sq2_attn → iter2_y_sq_attn | 8 | M(7) | insert_009_Modswitch | 7 |
| iter1_y_sq2_attn → iter2_ylam_attn | 8 | ∅ | - | 9 |
| iter2_y_sq_attn → iter2_sum_s_attn | 8 | ∅ | - | 6 |
| iter2_sum_s_attn → iter2_affine_s_attn | 1 | ∅ | - | 6 |
| iter2_affine_s_attn → iter2_invsqrt_attn | 1 | ∅ | - | 5 |
| iter2_invsqrt_attn → iter2_ylam_attn | 1 | B1 → M(9) | insert_010_Bootstrap1, insert_011_Modswitch | 9 |
| iter2_ylam_attn → iter2_y_sq2_attn | 8 | ∅ | - | 8 |
| iter2_y_sq2_attn → iter3_y_sq_attn | 8 | ∅ | - | 7 |
| iter2_y_sq2_attn → iter3_ylam_attn | 8 | M(5) | insert_012_Modswitch | 5 |
| iter3_y_sq_attn → iter3_sum_s_attn | 8 | ∅ | - | 6 |
| iter3_sum_s_attn → iter3_affine_s_attn | 1 | ∅ | - | 6 |
| iter3_affine_s_attn → iter3_invsqrt_attn | 1 | ∅ | - | 5 |
| iter3_invsqrt_attn → iter3_ylam_attn | 1 | B1 → M(5) | insert_013_Bootstrap1, insert_014_Modswitch | 5 |
| iter3_ylam_attn → iter3_S_attn | 8 | ∅ | - | 4 |
| iter3_S_attn → conj_S_attn | 8 | ∅ | - | 3 |
| conj_S_attn → S_mask_attn | 4 | ∅ | - | 3 |
| S_mask_attn → conj_back_S_attn | 64 | ∅ | - | 2 |
| conj_back_S_attn → SV_mul_attn | 128 | ∅ | - | 2 |
| SV_mul_attn → rotate_SV_attn | 2 | B1 → M(8) | insert_015_Bootstrap1, insert_016_Modswitch | 8 |
| rotate_SV_attn → x_SV_Wo_attn | 32 | ∅ | - | 8 |
| x_SV_Wo_attn → x_mask_attn | 8 | ∅ | - | 6 |
| x_mask_attn → add_out_attn | 8 | ∅ | - | 5 |
| X_div2_attn → add_out_attn | 8 | ∅ | - | 5 |
| add_out_attn → x_mask2_attn | 8 | ∅ | - | 5 |
| x_mask2_attn → sum_mu_attn | 8 | ∅ | - | 4 |
| x_mask2_attn → add_z_attn | 8 | M(2) | insert_017_Modswitch | 2 |
| sum_mu_attn → mask_mu_attn | 1 | ∅ | - | 4 |
| mask_mu_attn → div_768_attn | 1 | ∅ | - | 3 |
| div_768_attn → add_z_attn | 1 | ∅ | - | 2 |
| add_z_attn → mul_z_sq_attn | 8 | ∅ | - | 2 |
| add_z_attn → mul_z_gamma_attn | 8 | ∅ | - | 2 |
| mul_z_sq_attn → sum_y_attn | 8 | ∅ | - | 1 |
| sum_y_attn → mul_var_attn | 1 | ∅ | - | 1 |
| mul_var_attn → invsqrt_var_attn | 1 | B1 → M(7) | insert_018_Bootstrap1, insert_019_Modswitch | 7 |
| invsqrt_var_attn → mask_lam_attn | 1 | ∅ | - | 2 |
| mask_lam_attn → mul_X_out_attn | 1 | ∅ | - | 1 |
| mul_z_gamma_attn → mul_X_out_attn | 8 | ∅ | - | 1 |
| mul_X_out_attn → X_out_attn | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_attn | 7 | 7 |
| Conj_back_X_attn | 6 | 6 |
| X_div2_attn | 6 | 5 |
| V_Wv_attn | 4 | 2 |
| Conj_V_attn | 2 | 2 |
| Q_Wq_attn | 6 | 4 |
| K_Wk_attn | 6 | 4 |
| QK_mul_attn | 4 | 0 |
| qk_div2_attn | 7 | 6 |
| qk_affine_attn | 6 | 5 |
| exp_y_attn | 5 | 0 |
| mask_y_attn | 12 | 11 |
| iter1_y_sq_attn | 10 | 9 |
| iter1_sum_s_attn | 9 | 9 |
| iter1_affine_s_attn | 9 | 8 |
| iter1_invsqrt_attn | 8 | 0 |
| iter1_ylam_attn | 11 | 10 |
| iter1_y_sq2_attn | 10 | 9 |
| iter2_y_sq_attn | 7 | 6 |
| iter2_sum_s_attn | 6 | 6 |
| iter2_affine_s_attn | 6 | 5 |
| iter2_invsqrt_attn | 5 | 0 |
| iter2_ylam_attn | 9 | 8 |
| iter2_y_sq2_attn | 8 | 7 |
| iter3_y_sq_attn | 7 | 6 |
| iter3_sum_s_attn | 6 | 6 |
| iter3_affine_s_attn | 6 | 5 |
| iter3_invsqrt_attn | 5 | 0 |
| iter3_ylam_attn | 5 | 4 |
| iter3_S_attn | 4 | 3 |
| conj_S_attn | 3 | 3 |
| S_mask_attn | 3 | 2 |
| conj_back_S_attn | 2 | 2 |
| SV_mul_attn | 2 | 0 |
| rotate_SV_attn | 8 | 8 |
| x_SV_Wo_attn | 8 | 6 |
| x_mask_attn | 6 | 5 |
| add_out_attn | 5 | 5 |
| x_mask2_attn | 5 | 4 |
| sum_mu_attn | 4 | 4 |
| mask_mu_attn | 4 | 3 |
| div_768_attn | 3 | 2 |
| add_z_attn | 2 | 2 |
| mul_z_sq_attn | 2 | 1 |
| sum_y_attn | 1 | 1 |
| mul_var_attn | 1 | 0 |
| invsqrt_var_attn | 7 | 2 |
| mask_lam_attn | 2 | 1 |
| mul_z_gamma_attn | 2 | 1 |
| mul_X_out_attn | 1 | 0 |
| X_out_attn | 0 | 0 |
| insert_000_Modswitch | 7 | 6 |
| insert_001_Modswitch | 7 | 4 |
| insert_002_Bootstrap2 | 0 | 13 |
| insert_003_Modswitch | 13 | 7 |
| insert_004_Bootstrap2 | 0 | 13 |
| insert_005_Modswitch | 13 | 12 |
| insert_006_Modswitch | 11 | 10 |
| insert_007_Bootstrap1 | 0 | 14 |
| insert_008_Modswitch | 14 | 11 |
| insert_009_Modswitch | 9 | 7 |
| insert_010_Bootstrap1 | 0 | 14 |
| insert_011_Modswitch | 14 | 9 |
| insert_012_Modswitch | 7 | 5 |
| insert_013_Bootstrap1 | 0 | 14 |
| insert_014_Modswitch | 14 | 5 |
| insert_015_Bootstrap1 | 0 | 14 |
| insert_016_Modswitch | 14 | 8 |
| insert_017_Modswitch | 4 | 2 |
| insert_018_Bootstrap1 | 0 | 14 |
| insert_019_Modswitch | 14 | 7 |

## attn / L_init=8

延迟 41537.6664 ms；#B1=6；#B2=8；depth=62；budget=196；utilization=0.316327。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_attn → Conj_back_X_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| X_in_attn → V_Wv_attn | 4 | M(4) | insert_001_Modswitch | 4 |
| X_in_attn → Q_Wq_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| X_in_attn → K_Wk_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| Conj_back_X_attn → X_div2_attn | 8 | ∅ | - | 6 |
| V_Wv_attn → Conj_V_attn | 4 | ∅ | - | 2 |
| Q_Wq_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| K_Wk_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| Conj_V_attn → SV_mul_attn | 2 | ∅ | - | 2 |
| QK_mul_attn → qk_div2_attn | 8 | B2 → M(7) | insert_002_Bootstrap2, insert_003_Modswitch | 7 |
| qk_div2_attn → qk_affine_attn | 8 | ∅ | - | 6 |
| qk_affine_attn → exp_y_attn | 8 | ∅ | - | 5 |
| exp_y_attn → mask_y_attn | 8 | B2 → M(12) | insert_004_Bootstrap2, insert_005_Modswitch | 12 |
| mask_y_attn → iter1_y_sq_attn | 8 | M(10) | insert_006_Modswitch | 10 |
| mask_y_attn → iter1_ylam_attn | 8 | ∅ | - | 11 |
| iter1_y_sq_attn → iter1_sum_s_attn | 8 | ∅ | - | 9 |
| iter1_sum_s_attn → iter1_affine_s_attn | 1 | ∅ | - | 9 |
| iter1_affine_s_attn → iter1_invsqrt_attn | 1 | ∅ | - | 8 |
| iter1_invsqrt_attn → iter1_ylam_attn | 1 | B1 → M(11) | insert_007_Bootstrap1, insert_008_Modswitch | 11 |
| iter1_ylam_attn → iter1_y_sq2_attn | 8 | ∅ | - | 10 |
| iter1_y_sq2_attn → iter2_y_sq_attn | 8 | M(7) | insert_009_Modswitch | 7 |
| iter1_y_sq2_attn → iter2_ylam_attn | 8 | ∅ | - | 9 |
| iter2_y_sq_attn → iter2_sum_s_attn | 8 | ∅ | - | 6 |
| iter2_sum_s_attn → iter2_affine_s_attn | 1 | ∅ | - | 6 |
| iter2_affine_s_attn → iter2_invsqrt_attn | 1 | ∅ | - | 5 |
| iter2_invsqrt_attn → iter2_ylam_attn | 1 | B1 → M(9) | insert_010_Bootstrap1, insert_011_Modswitch | 9 |
| iter2_ylam_attn → iter2_y_sq2_attn | 8 | ∅ | - | 8 |
| iter2_y_sq2_attn → iter3_y_sq_attn | 8 | ∅ | - | 7 |
| iter2_y_sq2_attn → iter3_ylam_attn | 8 | M(5) | insert_012_Modswitch | 5 |
| iter3_y_sq_attn → iter3_sum_s_attn | 8 | ∅ | - | 6 |
| iter3_sum_s_attn → iter3_affine_s_attn | 1 | ∅ | - | 6 |
| iter3_affine_s_attn → iter3_invsqrt_attn | 1 | ∅ | - | 5 |
| iter3_invsqrt_attn → iter3_ylam_attn | 1 | B1 → M(5) | insert_013_Bootstrap1, insert_014_Modswitch | 5 |
| iter3_ylam_attn → iter3_S_attn | 8 | ∅ | - | 4 |
| iter3_S_attn → conj_S_attn | 8 | ∅ | - | 3 |
| conj_S_attn → S_mask_attn | 4 | ∅ | - | 3 |
| S_mask_attn → conj_back_S_attn | 64 | ∅ | - | 2 |
| conj_back_S_attn → SV_mul_attn | 128 | ∅ | - | 2 |
| SV_mul_attn → rotate_SV_attn | 2 | B1 | insert_015_Bootstrap1 | 14 |
| rotate_SV_attn → x_SV_Wo_attn | 32 | M(8) | insert_016_Modswitch | 8 |
| x_SV_Wo_attn → x_mask_attn | 8 | ∅ | - | 6 |
| x_mask_attn → add_out_attn | 8 | ∅ | - | 5 |
| X_div2_attn → add_out_attn | 8 | ∅ | - | 5 |
| add_out_attn → x_mask2_attn | 8 | ∅ | - | 5 |
| x_mask2_attn → sum_mu_attn | 8 | ∅ | - | 4 |
| x_mask2_attn → add_z_attn | 8 | M(2) | insert_017_Modswitch | 2 |
| sum_mu_attn → mask_mu_attn | 1 | ∅ | - | 4 |
| mask_mu_attn → div_768_attn | 1 | ∅ | - | 3 |
| div_768_attn → add_z_attn | 1 | ∅ | - | 2 |
| add_z_attn → mul_z_sq_attn | 8 | ∅ | - | 2 |
| add_z_attn → mul_z_gamma_attn | 8 | ∅ | - | 2 |
| mul_z_sq_attn → sum_y_attn | 8 | ∅ | - | 1 |
| sum_y_attn → mul_var_attn | 1 | ∅ | - | 1 |
| mul_var_attn → invsqrt_var_attn | 1 | B1 → M(7) | insert_018_Bootstrap1, insert_019_Modswitch | 7 |
| invsqrt_var_attn → mask_lam_attn | 1 | ∅ | - | 2 |
| mask_lam_attn → mul_X_out_attn | 1 | ∅ | - | 1 |
| mul_z_gamma_attn → mul_X_out_attn | 8 | ∅ | - | 1 |
| mul_X_out_attn → X_out_attn | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_attn | 8 | 8 |
| Conj_back_X_attn | 6 | 6 |
| X_div2_attn | 6 | 5 |
| V_Wv_attn | 4 | 2 |
| Conj_V_attn | 2 | 2 |
| Q_Wq_attn | 6 | 4 |
| K_Wk_attn | 6 | 4 |
| QK_mul_attn | 4 | 0 |
| qk_div2_attn | 7 | 6 |
| qk_affine_attn | 6 | 5 |
| exp_y_attn | 5 | 0 |
| mask_y_attn | 12 | 11 |
| iter1_y_sq_attn | 10 | 9 |
| iter1_sum_s_attn | 9 | 9 |
| iter1_affine_s_attn | 9 | 8 |
| iter1_invsqrt_attn | 8 | 0 |
| iter1_ylam_attn | 11 | 10 |
| iter1_y_sq2_attn | 10 | 9 |
| iter2_y_sq_attn | 7 | 6 |
| iter2_sum_s_attn | 6 | 6 |
| iter2_affine_s_attn | 6 | 5 |
| iter2_invsqrt_attn | 5 | 0 |
| iter2_ylam_attn | 9 | 8 |
| iter2_y_sq2_attn | 8 | 7 |
| iter3_y_sq_attn | 7 | 6 |
| iter3_sum_s_attn | 6 | 6 |
| iter3_affine_s_attn | 6 | 5 |
| iter3_invsqrt_attn | 5 | 0 |
| iter3_ylam_attn | 5 | 4 |
| iter3_S_attn | 4 | 3 |
| conj_S_attn | 3 | 3 |
| S_mask_attn | 3 | 2 |
| conj_back_S_attn | 2 | 2 |
| SV_mul_attn | 2 | 0 |
| rotate_SV_attn | 14 | 14 |
| x_SV_Wo_attn | 8 | 6 |
| x_mask_attn | 6 | 5 |
| add_out_attn | 5 | 5 |
| x_mask2_attn | 5 | 4 |
| sum_mu_attn | 4 | 4 |
| mask_mu_attn | 4 | 3 |
| div_768_attn | 3 | 2 |
| add_z_attn | 2 | 2 |
| mul_z_sq_attn | 2 | 1 |
| sum_y_attn | 1 | 1 |
| mul_var_attn | 1 | 0 |
| invsqrt_var_attn | 7 | 2 |
| mask_lam_attn | 2 | 1 |
| mul_z_gamma_attn | 2 | 1 |
| mul_X_out_attn | 1 | 0 |
| X_out_attn | 0 | 0 |
| insert_000_Modswitch | 8 | 6 |
| insert_001_Modswitch | 8 | 4 |
| insert_002_Bootstrap2 | 0 | 13 |
| insert_003_Modswitch | 13 | 7 |
| insert_004_Bootstrap2 | 0 | 13 |
| insert_005_Modswitch | 13 | 12 |
| insert_006_Modswitch | 11 | 10 |
| insert_007_Bootstrap1 | 0 | 14 |
| insert_008_Modswitch | 14 | 11 |
| insert_009_Modswitch | 9 | 7 |
| insert_010_Bootstrap1 | 0 | 14 |
| insert_011_Modswitch | 14 | 9 |
| insert_012_Modswitch | 7 | 5 |
| insert_013_Bootstrap1 | 0 | 14 |
| insert_014_Modswitch | 14 | 5 |
| insert_015_Bootstrap1 | 0 | 14 |
| insert_016_Modswitch | 14 | 8 |
| insert_017_Modswitch | 4 | 2 |
| insert_018_Bootstrap1 | 0 | 14 |
| insert_019_Modswitch | 14 | 7 |

## attn / L_init=9

延迟 41537.6664 ms；#B1=6；#B2=8；depth=62；budget=197；utilization=0.314721。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_attn → Conj_back_X_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| X_in_attn → V_Wv_attn | 4 | M(4) | insert_001_Modswitch | 4 |
| X_in_attn → Q_Wq_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| X_in_attn → K_Wk_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| Conj_back_X_attn → X_div2_attn | 8 | ∅ | - | 6 |
| V_Wv_attn → Conj_V_attn | 4 | ∅ | - | 2 |
| Q_Wq_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| K_Wk_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| Conj_V_attn → SV_mul_attn | 2 | ∅ | - | 2 |
| QK_mul_attn → qk_div2_attn | 8 | B2 → M(7) | insert_002_Bootstrap2, insert_003_Modswitch | 7 |
| qk_div2_attn → qk_affine_attn | 8 | ∅ | - | 6 |
| qk_affine_attn → exp_y_attn | 8 | ∅ | - | 5 |
| exp_y_attn → mask_y_attn | 8 | B2 → M(12) | insert_004_Bootstrap2, insert_005_Modswitch | 12 |
| mask_y_attn → iter1_y_sq_attn | 8 | M(10) | insert_006_Modswitch | 10 |
| mask_y_attn → iter1_ylam_attn | 8 | ∅ | - | 11 |
| iter1_y_sq_attn → iter1_sum_s_attn | 8 | ∅ | - | 9 |
| iter1_sum_s_attn → iter1_affine_s_attn | 1 | ∅ | - | 9 |
| iter1_affine_s_attn → iter1_invsqrt_attn | 1 | ∅ | - | 8 |
| iter1_invsqrt_attn → iter1_ylam_attn | 1 | B1 → M(11) | insert_007_Bootstrap1, insert_008_Modswitch | 11 |
| iter1_ylam_attn → iter1_y_sq2_attn | 8 | ∅ | - | 10 |
| iter1_y_sq2_attn → iter2_y_sq_attn | 8 | M(7) | insert_009_Modswitch | 7 |
| iter1_y_sq2_attn → iter2_ylam_attn | 8 | ∅ | - | 9 |
| iter2_y_sq_attn → iter2_sum_s_attn | 8 | ∅ | - | 6 |
| iter2_sum_s_attn → iter2_affine_s_attn | 1 | ∅ | - | 6 |
| iter2_affine_s_attn → iter2_invsqrt_attn | 1 | ∅ | - | 5 |
| iter2_invsqrt_attn → iter2_ylam_attn | 1 | B1 → M(9) | insert_010_Bootstrap1, insert_011_Modswitch | 9 |
| iter2_ylam_attn → iter2_y_sq2_attn | 8 | ∅ | - | 8 |
| iter2_y_sq2_attn → iter3_y_sq_attn | 8 | ∅ | - | 7 |
| iter2_y_sq2_attn → iter3_ylam_attn | 8 | M(5) | insert_012_Modswitch | 5 |
| iter3_y_sq_attn → iter3_sum_s_attn | 8 | ∅ | - | 6 |
| iter3_sum_s_attn → iter3_affine_s_attn | 1 | ∅ | - | 6 |
| iter3_affine_s_attn → iter3_invsqrt_attn | 1 | ∅ | - | 5 |
| iter3_invsqrt_attn → iter3_ylam_attn | 1 | B1 → M(5) | insert_013_Bootstrap1, insert_014_Modswitch | 5 |
| iter3_ylam_attn → iter3_S_attn | 8 | ∅ | - | 4 |
| iter3_S_attn → conj_S_attn | 8 | ∅ | - | 3 |
| conj_S_attn → S_mask_attn | 4 | ∅ | - | 3 |
| S_mask_attn → conj_back_S_attn | 64 | ∅ | - | 2 |
| conj_back_S_attn → SV_mul_attn | 128 | ∅ | - | 2 |
| SV_mul_attn → rotate_SV_attn | 2 | B1 | insert_015_Bootstrap1 | 14 |
| rotate_SV_attn → x_SV_Wo_attn | 32 | M(8) | insert_016_Modswitch | 8 |
| x_SV_Wo_attn → x_mask_attn | 8 | ∅ | - | 6 |
| x_mask_attn → add_out_attn | 8 | ∅ | - | 5 |
| X_div2_attn → add_out_attn | 8 | ∅ | - | 5 |
| add_out_attn → x_mask2_attn | 8 | ∅ | - | 5 |
| x_mask2_attn → sum_mu_attn | 8 | ∅ | - | 4 |
| x_mask2_attn → add_z_attn | 8 | M(2) | insert_017_Modswitch | 2 |
| sum_mu_attn → mask_mu_attn | 1 | ∅ | - | 4 |
| mask_mu_attn → div_768_attn | 1 | ∅ | - | 3 |
| div_768_attn → add_z_attn | 1 | ∅ | - | 2 |
| add_z_attn → mul_z_sq_attn | 8 | ∅ | - | 2 |
| add_z_attn → mul_z_gamma_attn | 8 | ∅ | - | 2 |
| mul_z_sq_attn → sum_y_attn | 8 | ∅ | - | 1 |
| sum_y_attn → mul_var_attn | 1 | ∅ | - | 1 |
| mul_var_attn → invsqrt_var_attn | 1 | B1 → M(7) | insert_018_Bootstrap1, insert_019_Modswitch | 7 |
| invsqrt_var_attn → mask_lam_attn | 1 | ∅ | - | 2 |
| mask_lam_attn → mul_X_out_attn | 1 | ∅ | - | 1 |
| mul_z_gamma_attn → mul_X_out_attn | 8 | ∅ | - | 1 |
| mul_X_out_attn → X_out_attn | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_attn | 9 | 9 |
| Conj_back_X_attn | 6 | 6 |
| X_div2_attn | 6 | 5 |
| V_Wv_attn | 4 | 2 |
| Conj_V_attn | 2 | 2 |
| Q_Wq_attn | 6 | 4 |
| K_Wk_attn | 6 | 4 |
| QK_mul_attn | 4 | 0 |
| qk_div2_attn | 7 | 6 |
| qk_affine_attn | 6 | 5 |
| exp_y_attn | 5 | 0 |
| mask_y_attn | 12 | 11 |
| iter1_y_sq_attn | 10 | 9 |
| iter1_sum_s_attn | 9 | 9 |
| iter1_affine_s_attn | 9 | 8 |
| iter1_invsqrt_attn | 8 | 0 |
| iter1_ylam_attn | 11 | 10 |
| iter1_y_sq2_attn | 10 | 9 |
| iter2_y_sq_attn | 7 | 6 |
| iter2_sum_s_attn | 6 | 6 |
| iter2_affine_s_attn | 6 | 5 |
| iter2_invsqrt_attn | 5 | 0 |
| iter2_ylam_attn | 9 | 8 |
| iter2_y_sq2_attn | 8 | 7 |
| iter3_y_sq_attn | 7 | 6 |
| iter3_sum_s_attn | 6 | 6 |
| iter3_affine_s_attn | 6 | 5 |
| iter3_invsqrt_attn | 5 | 0 |
| iter3_ylam_attn | 5 | 4 |
| iter3_S_attn | 4 | 3 |
| conj_S_attn | 3 | 3 |
| S_mask_attn | 3 | 2 |
| conj_back_S_attn | 2 | 2 |
| SV_mul_attn | 2 | 0 |
| rotate_SV_attn | 14 | 14 |
| x_SV_Wo_attn | 8 | 6 |
| x_mask_attn | 6 | 5 |
| add_out_attn | 5 | 5 |
| x_mask2_attn | 5 | 4 |
| sum_mu_attn | 4 | 4 |
| mask_mu_attn | 4 | 3 |
| div_768_attn | 3 | 2 |
| add_z_attn | 2 | 2 |
| mul_z_sq_attn | 2 | 1 |
| sum_y_attn | 1 | 1 |
| mul_var_attn | 1 | 0 |
| invsqrt_var_attn | 7 | 2 |
| mask_lam_attn | 2 | 1 |
| mul_z_gamma_attn | 2 | 1 |
| mul_X_out_attn | 1 | 0 |
| X_out_attn | 0 | 0 |
| insert_000_Modswitch | 9 | 6 |
| insert_001_Modswitch | 9 | 4 |
| insert_002_Bootstrap2 | 0 | 13 |
| insert_003_Modswitch | 13 | 7 |
| insert_004_Bootstrap2 | 0 | 13 |
| insert_005_Modswitch | 13 | 12 |
| insert_006_Modswitch | 11 | 10 |
| insert_007_Bootstrap1 | 0 | 14 |
| insert_008_Modswitch | 14 | 11 |
| insert_009_Modswitch | 9 | 7 |
| insert_010_Bootstrap1 | 0 | 14 |
| insert_011_Modswitch | 14 | 9 |
| insert_012_Modswitch | 7 | 5 |
| insert_013_Bootstrap1 | 0 | 14 |
| insert_014_Modswitch | 14 | 5 |
| insert_015_Bootstrap1 | 0 | 14 |
| insert_016_Modswitch | 14 | 8 |
| insert_017_Modswitch | 4 | 2 |
| insert_018_Bootstrap1 | 0 | 14 |
| insert_019_Modswitch | 14 | 7 |

## attn / L_init=10

延迟 41537.6664 ms；#B1=6；#B2=8；depth=62；budget=198；utilization=0.313131。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_attn → Conj_back_X_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| X_in_attn → V_Wv_attn | 4 | M(4) | insert_001_Modswitch | 4 |
| X_in_attn → Q_Wq_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| X_in_attn → K_Wk_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| Conj_back_X_attn → X_div2_attn | 8 | ∅ | - | 6 |
| V_Wv_attn → Conj_V_attn | 4 | ∅ | - | 2 |
| Q_Wq_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| K_Wk_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| Conj_V_attn → SV_mul_attn | 2 | ∅ | - | 2 |
| QK_mul_attn → qk_div2_attn | 8 | B2 → M(7) | insert_002_Bootstrap2, insert_003_Modswitch | 7 |
| qk_div2_attn → qk_affine_attn | 8 | ∅ | - | 6 |
| qk_affine_attn → exp_y_attn | 8 | ∅ | - | 5 |
| exp_y_attn → mask_y_attn | 8 | B2 → M(12) | insert_004_Bootstrap2, insert_005_Modswitch | 12 |
| mask_y_attn → iter1_y_sq_attn | 8 | M(10) | insert_006_Modswitch | 10 |
| mask_y_attn → iter1_ylam_attn | 8 | ∅ | - | 11 |
| iter1_y_sq_attn → iter1_sum_s_attn | 8 | ∅ | - | 9 |
| iter1_sum_s_attn → iter1_affine_s_attn | 1 | ∅ | - | 9 |
| iter1_affine_s_attn → iter1_invsqrt_attn | 1 | ∅ | - | 8 |
| iter1_invsqrt_attn → iter1_ylam_attn | 1 | B1 → M(11) | insert_007_Bootstrap1, insert_008_Modswitch | 11 |
| iter1_ylam_attn → iter1_y_sq2_attn | 8 | ∅ | - | 10 |
| iter1_y_sq2_attn → iter2_y_sq_attn | 8 | M(7) | insert_009_Modswitch | 7 |
| iter1_y_sq2_attn → iter2_ylam_attn | 8 | ∅ | - | 9 |
| iter2_y_sq_attn → iter2_sum_s_attn | 8 | ∅ | - | 6 |
| iter2_sum_s_attn → iter2_affine_s_attn | 1 | ∅ | - | 6 |
| iter2_affine_s_attn → iter2_invsqrt_attn | 1 | ∅ | - | 5 |
| iter2_invsqrt_attn → iter2_ylam_attn | 1 | B1 → M(9) | insert_010_Bootstrap1, insert_011_Modswitch | 9 |
| iter2_ylam_attn → iter2_y_sq2_attn | 8 | ∅ | - | 8 |
| iter2_y_sq2_attn → iter3_y_sq_attn | 8 | ∅ | - | 7 |
| iter2_y_sq2_attn → iter3_ylam_attn | 8 | M(5) | insert_012_Modswitch | 5 |
| iter3_y_sq_attn → iter3_sum_s_attn | 8 | ∅ | - | 6 |
| iter3_sum_s_attn → iter3_affine_s_attn | 1 | ∅ | - | 6 |
| iter3_affine_s_attn → iter3_invsqrt_attn | 1 | ∅ | - | 5 |
| iter3_invsqrt_attn → iter3_ylam_attn | 1 | B1 → M(5) | insert_013_Bootstrap1, insert_014_Modswitch | 5 |
| iter3_ylam_attn → iter3_S_attn | 8 | ∅ | - | 4 |
| iter3_S_attn → conj_S_attn | 8 | ∅ | - | 3 |
| conj_S_attn → S_mask_attn | 4 | ∅ | - | 3 |
| S_mask_attn → conj_back_S_attn | 64 | ∅ | - | 2 |
| conj_back_S_attn → SV_mul_attn | 128 | ∅ | - | 2 |
| SV_mul_attn → rotate_SV_attn | 2 | B1 → M(8) | insert_015_Bootstrap1, insert_016_Modswitch | 8 |
| rotate_SV_attn → x_SV_Wo_attn | 32 | ∅ | - | 8 |
| x_SV_Wo_attn → x_mask_attn | 8 | ∅ | - | 6 |
| x_mask_attn → add_out_attn | 8 | ∅ | - | 5 |
| X_div2_attn → add_out_attn | 8 | ∅ | - | 5 |
| add_out_attn → x_mask2_attn | 8 | ∅ | - | 5 |
| x_mask2_attn → sum_mu_attn | 8 | ∅ | - | 4 |
| x_mask2_attn → add_z_attn | 8 | M(2) | insert_017_Modswitch | 2 |
| sum_mu_attn → mask_mu_attn | 1 | ∅ | - | 4 |
| mask_mu_attn → div_768_attn | 1 | ∅ | - | 3 |
| div_768_attn → add_z_attn | 1 | ∅ | - | 2 |
| add_z_attn → mul_z_sq_attn | 8 | ∅ | - | 2 |
| add_z_attn → mul_z_gamma_attn | 8 | ∅ | - | 2 |
| mul_z_sq_attn → sum_y_attn | 8 | ∅ | - | 1 |
| sum_y_attn → mul_var_attn | 1 | ∅ | - | 1 |
| mul_var_attn → invsqrt_var_attn | 1 | B1 → M(7) | insert_018_Bootstrap1, insert_019_Modswitch | 7 |
| invsqrt_var_attn → mask_lam_attn | 1 | ∅ | - | 2 |
| mask_lam_attn → mul_X_out_attn | 1 | ∅ | - | 1 |
| mul_z_gamma_attn → mul_X_out_attn | 8 | ∅ | - | 1 |
| mul_X_out_attn → X_out_attn | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_attn | 10 | 10 |
| Conj_back_X_attn | 6 | 6 |
| X_div2_attn | 6 | 5 |
| V_Wv_attn | 4 | 2 |
| Conj_V_attn | 2 | 2 |
| Q_Wq_attn | 6 | 4 |
| K_Wk_attn | 6 | 4 |
| QK_mul_attn | 4 | 0 |
| qk_div2_attn | 7 | 6 |
| qk_affine_attn | 6 | 5 |
| exp_y_attn | 5 | 0 |
| mask_y_attn | 12 | 11 |
| iter1_y_sq_attn | 10 | 9 |
| iter1_sum_s_attn | 9 | 9 |
| iter1_affine_s_attn | 9 | 8 |
| iter1_invsqrt_attn | 8 | 0 |
| iter1_ylam_attn | 11 | 10 |
| iter1_y_sq2_attn | 10 | 9 |
| iter2_y_sq_attn | 7 | 6 |
| iter2_sum_s_attn | 6 | 6 |
| iter2_affine_s_attn | 6 | 5 |
| iter2_invsqrt_attn | 5 | 0 |
| iter2_ylam_attn | 9 | 8 |
| iter2_y_sq2_attn | 8 | 7 |
| iter3_y_sq_attn | 7 | 6 |
| iter3_sum_s_attn | 6 | 6 |
| iter3_affine_s_attn | 6 | 5 |
| iter3_invsqrt_attn | 5 | 0 |
| iter3_ylam_attn | 5 | 4 |
| iter3_S_attn | 4 | 3 |
| conj_S_attn | 3 | 3 |
| S_mask_attn | 3 | 2 |
| conj_back_S_attn | 2 | 2 |
| SV_mul_attn | 2 | 0 |
| rotate_SV_attn | 8 | 8 |
| x_SV_Wo_attn | 8 | 6 |
| x_mask_attn | 6 | 5 |
| add_out_attn | 5 | 5 |
| x_mask2_attn | 5 | 4 |
| sum_mu_attn | 4 | 4 |
| mask_mu_attn | 4 | 3 |
| div_768_attn | 3 | 2 |
| add_z_attn | 2 | 2 |
| mul_z_sq_attn | 2 | 1 |
| sum_y_attn | 1 | 1 |
| mul_var_attn | 1 | 0 |
| invsqrt_var_attn | 7 | 2 |
| mask_lam_attn | 2 | 1 |
| mul_z_gamma_attn | 2 | 1 |
| mul_X_out_attn | 1 | 0 |
| X_out_attn | 0 | 0 |
| insert_000_Modswitch | 10 | 6 |
| insert_001_Modswitch | 10 | 4 |
| insert_002_Bootstrap2 | 0 | 13 |
| insert_003_Modswitch | 13 | 7 |
| insert_004_Bootstrap2 | 0 | 13 |
| insert_005_Modswitch | 13 | 12 |
| insert_006_Modswitch | 11 | 10 |
| insert_007_Bootstrap1 | 0 | 14 |
| insert_008_Modswitch | 14 | 11 |
| insert_009_Modswitch | 9 | 7 |
| insert_010_Bootstrap1 | 0 | 14 |
| insert_011_Modswitch | 14 | 9 |
| insert_012_Modswitch | 7 | 5 |
| insert_013_Bootstrap1 | 0 | 14 |
| insert_014_Modswitch | 14 | 5 |
| insert_015_Bootstrap1 | 0 | 14 |
| insert_016_Modswitch | 14 | 8 |
| insert_017_Modswitch | 4 | 2 |
| insert_018_Bootstrap1 | 0 | 14 |
| insert_019_Modswitch | 14 | 7 |

## attn / L_init=11

延迟 41537.6664 ms；#B1=6；#B2=8；depth=62；budget=199；utilization=0.311558。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_attn → Conj_back_X_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| X_in_attn → V_Wv_attn | 4 | M(4) | insert_001_Modswitch | 4 |
| X_in_attn → Q_Wq_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| X_in_attn → K_Wk_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| Conj_back_X_attn → X_div2_attn | 8 | ∅ | - | 6 |
| V_Wv_attn → Conj_V_attn | 4 | ∅ | - | 2 |
| Q_Wq_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| K_Wk_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| Conj_V_attn → SV_mul_attn | 2 | ∅ | - | 2 |
| QK_mul_attn → qk_div2_attn | 8 | B2 → M(7) | insert_002_Bootstrap2, insert_003_Modswitch | 7 |
| qk_div2_attn → qk_affine_attn | 8 | ∅ | - | 6 |
| qk_affine_attn → exp_y_attn | 8 | ∅ | - | 5 |
| exp_y_attn → mask_y_attn | 8 | B2 → M(12) | insert_004_Bootstrap2, insert_005_Modswitch | 12 |
| mask_y_attn → iter1_y_sq_attn | 8 | M(10) | insert_006_Modswitch | 10 |
| mask_y_attn → iter1_ylam_attn | 8 | ∅ | - | 11 |
| iter1_y_sq_attn → iter1_sum_s_attn | 8 | ∅ | - | 9 |
| iter1_sum_s_attn → iter1_affine_s_attn | 1 | ∅ | - | 9 |
| iter1_affine_s_attn → iter1_invsqrt_attn | 1 | ∅ | - | 8 |
| iter1_invsqrt_attn → iter1_ylam_attn | 1 | B1 → M(11) | insert_007_Bootstrap1, insert_008_Modswitch | 11 |
| iter1_ylam_attn → iter1_y_sq2_attn | 8 | ∅ | - | 10 |
| iter1_y_sq2_attn → iter2_y_sq_attn | 8 | M(7) | insert_009_Modswitch | 7 |
| iter1_y_sq2_attn → iter2_ylam_attn | 8 | ∅ | - | 9 |
| iter2_y_sq_attn → iter2_sum_s_attn | 8 | ∅ | - | 6 |
| iter2_sum_s_attn → iter2_affine_s_attn | 1 | ∅ | - | 6 |
| iter2_affine_s_attn → iter2_invsqrt_attn | 1 | ∅ | - | 5 |
| iter2_invsqrt_attn → iter2_ylam_attn | 1 | B1 → M(9) | insert_010_Bootstrap1, insert_011_Modswitch | 9 |
| iter2_ylam_attn → iter2_y_sq2_attn | 8 | ∅ | - | 8 |
| iter2_y_sq2_attn → iter3_y_sq_attn | 8 | ∅ | - | 7 |
| iter2_y_sq2_attn → iter3_ylam_attn | 8 | M(5) | insert_012_Modswitch | 5 |
| iter3_y_sq_attn → iter3_sum_s_attn | 8 | ∅ | - | 6 |
| iter3_sum_s_attn → iter3_affine_s_attn | 1 | ∅ | - | 6 |
| iter3_affine_s_attn → iter3_invsqrt_attn | 1 | ∅ | - | 5 |
| iter3_invsqrt_attn → iter3_ylam_attn | 1 | B1 → M(5) | insert_013_Bootstrap1, insert_014_Modswitch | 5 |
| iter3_ylam_attn → iter3_S_attn | 8 | ∅ | - | 4 |
| iter3_S_attn → conj_S_attn | 8 | ∅ | - | 3 |
| conj_S_attn → S_mask_attn | 4 | ∅ | - | 3 |
| S_mask_attn → conj_back_S_attn | 64 | ∅ | - | 2 |
| conj_back_S_attn → SV_mul_attn | 128 | ∅ | - | 2 |
| SV_mul_attn → rotate_SV_attn | 2 | B1 → M(8) | insert_015_Bootstrap1, insert_016_Modswitch | 8 |
| rotate_SV_attn → x_SV_Wo_attn | 32 | ∅ | - | 8 |
| x_SV_Wo_attn → x_mask_attn | 8 | ∅ | - | 6 |
| x_mask_attn → add_out_attn | 8 | ∅ | - | 5 |
| X_div2_attn → add_out_attn | 8 | ∅ | - | 5 |
| add_out_attn → x_mask2_attn | 8 | ∅ | - | 5 |
| x_mask2_attn → sum_mu_attn | 8 | ∅ | - | 4 |
| x_mask2_attn → add_z_attn | 8 | M(2) | insert_017_Modswitch | 2 |
| sum_mu_attn → mask_mu_attn | 1 | ∅ | - | 4 |
| mask_mu_attn → div_768_attn | 1 | ∅ | - | 3 |
| div_768_attn → add_z_attn | 1 | ∅ | - | 2 |
| add_z_attn → mul_z_sq_attn | 8 | ∅ | - | 2 |
| add_z_attn → mul_z_gamma_attn | 8 | ∅ | - | 2 |
| mul_z_sq_attn → sum_y_attn | 8 | ∅ | - | 1 |
| sum_y_attn → mul_var_attn | 1 | ∅ | - | 1 |
| mul_var_attn → invsqrt_var_attn | 1 | B1 → M(7) | insert_018_Bootstrap1, insert_019_Modswitch | 7 |
| invsqrt_var_attn → mask_lam_attn | 1 | ∅ | - | 2 |
| mask_lam_attn → mul_X_out_attn | 1 | ∅ | - | 1 |
| mul_z_gamma_attn → mul_X_out_attn | 8 | ∅ | - | 1 |
| mul_X_out_attn → X_out_attn | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_attn | 11 | 11 |
| Conj_back_X_attn | 6 | 6 |
| X_div2_attn | 6 | 5 |
| V_Wv_attn | 4 | 2 |
| Conj_V_attn | 2 | 2 |
| Q_Wq_attn | 6 | 4 |
| K_Wk_attn | 6 | 4 |
| QK_mul_attn | 4 | 0 |
| qk_div2_attn | 7 | 6 |
| qk_affine_attn | 6 | 5 |
| exp_y_attn | 5 | 0 |
| mask_y_attn | 12 | 11 |
| iter1_y_sq_attn | 10 | 9 |
| iter1_sum_s_attn | 9 | 9 |
| iter1_affine_s_attn | 9 | 8 |
| iter1_invsqrt_attn | 8 | 0 |
| iter1_ylam_attn | 11 | 10 |
| iter1_y_sq2_attn | 10 | 9 |
| iter2_y_sq_attn | 7 | 6 |
| iter2_sum_s_attn | 6 | 6 |
| iter2_affine_s_attn | 6 | 5 |
| iter2_invsqrt_attn | 5 | 0 |
| iter2_ylam_attn | 9 | 8 |
| iter2_y_sq2_attn | 8 | 7 |
| iter3_y_sq_attn | 7 | 6 |
| iter3_sum_s_attn | 6 | 6 |
| iter3_affine_s_attn | 6 | 5 |
| iter3_invsqrt_attn | 5 | 0 |
| iter3_ylam_attn | 5 | 4 |
| iter3_S_attn | 4 | 3 |
| conj_S_attn | 3 | 3 |
| S_mask_attn | 3 | 2 |
| conj_back_S_attn | 2 | 2 |
| SV_mul_attn | 2 | 0 |
| rotate_SV_attn | 8 | 8 |
| x_SV_Wo_attn | 8 | 6 |
| x_mask_attn | 6 | 5 |
| add_out_attn | 5 | 5 |
| x_mask2_attn | 5 | 4 |
| sum_mu_attn | 4 | 4 |
| mask_mu_attn | 4 | 3 |
| div_768_attn | 3 | 2 |
| add_z_attn | 2 | 2 |
| mul_z_sq_attn | 2 | 1 |
| sum_y_attn | 1 | 1 |
| mul_var_attn | 1 | 0 |
| invsqrt_var_attn | 7 | 2 |
| mask_lam_attn | 2 | 1 |
| mul_z_gamma_attn | 2 | 1 |
| mul_X_out_attn | 1 | 0 |
| X_out_attn | 0 | 0 |
| insert_000_Modswitch | 11 | 6 |
| insert_001_Modswitch | 11 | 4 |
| insert_002_Bootstrap2 | 0 | 13 |
| insert_003_Modswitch | 13 | 7 |
| insert_004_Bootstrap2 | 0 | 13 |
| insert_005_Modswitch | 13 | 12 |
| insert_006_Modswitch | 11 | 10 |
| insert_007_Bootstrap1 | 0 | 14 |
| insert_008_Modswitch | 14 | 11 |
| insert_009_Modswitch | 9 | 7 |
| insert_010_Bootstrap1 | 0 | 14 |
| insert_011_Modswitch | 14 | 9 |
| insert_012_Modswitch | 7 | 5 |
| insert_013_Bootstrap1 | 0 | 14 |
| insert_014_Modswitch | 14 | 5 |
| insert_015_Bootstrap1 | 0 | 14 |
| insert_016_Modswitch | 14 | 8 |
| insert_017_Modswitch | 4 | 2 |
| insert_018_Bootstrap1 | 0 | 14 |
| insert_019_Modswitch | 14 | 7 |

## attn / L_init=12

延迟 41537.6664 ms；#B1=6；#B2=8；depth=62；budget=200；utilization=0.310000。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_attn → Conj_back_X_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| X_in_attn → V_Wv_attn | 4 | M(4) | insert_001_Modswitch | 4 |
| X_in_attn → Q_Wq_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| X_in_attn → K_Wk_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| Conj_back_X_attn → X_div2_attn | 8 | ∅ | - | 6 |
| V_Wv_attn → Conj_V_attn | 4 | ∅ | - | 2 |
| Q_Wq_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| K_Wk_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| Conj_V_attn → SV_mul_attn | 2 | ∅ | - | 2 |
| QK_mul_attn → qk_div2_attn | 8 | B2 → M(7) | insert_002_Bootstrap2, insert_003_Modswitch | 7 |
| qk_div2_attn → qk_affine_attn | 8 | ∅ | - | 6 |
| qk_affine_attn → exp_y_attn | 8 | ∅ | - | 5 |
| exp_y_attn → mask_y_attn | 8 | B2 → M(12) | insert_004_Bootstrap2, insert_005_Modswitch | 12 |
| mask_y_attn → iter1_y_sq_attn | 8 | M(10) | insert_006_Modswitch | 10 |
| mask_y_attn → iter1_ylam_attn | 8 | ∅ | - | 11 |
| iter1_y_sq_attn → iter1_sum_s_attn | 8 | ∅ | - | 9 |
| iter1_sum_s_attn → iter1_affine_s_attn | 1 | ∅ | - | 9 |
| iter1_affine_s_attn → iter1_invsqrt_attn | 1 | ∅ | - | 8 |
| iter1_invsqrt_attn → iter1_ylam_attn | 1 | B1 → M(11) | insert_007_Bootstrap1, insert_008_Modswitch | 11 |
| iter1_ylam_attn → iter1_y_sq2_attn | 8 | ∅ | - | 10 |
| iter1_y_sq2_attn → iter2_y_sq_attn | 8 | M(7) | insert_009_Modswitch | 7 |
| iter1_y_sq2_attn → iter2_ylam_attn | 8 | ∅ | - | 9 |
| iter2_y_sq_attn → iter2_sum_s_attn | 8 | ∅ | - | 6 |
| iter2_sum_s_attn → iter2_affine_s_attn | 1 | ∅ | - | 6 |
| iter2_affine_s_attn → iter2_invsqrt_attn | 1 | ∅ | - | 5 |
| iter2_invsqrt_attn → iter2_ylam_attn | 1 | B1 → M(9) | insert_010_Bootstrap1, insert_011_Modswitch | 9 |
| iter2_ylam_attn → iter2_y_sq2_attn | 8 | ∅ | - | 8 |
| iter2_y_sq2_attn → iter3_y_sq_attn | 8 | ∅ | - | 7 |
| iter2_y_sq2_attn → iter3_ylam_attn | 8 | M(5) | insert_012_Modswitch | 5 |
| iter3_y_sq_attn → iter3_sum_s_attn | 8 | ∅ | - | 6 |
| iter3_sum_s_attn → iter3_affine_s_attn | 1 | ∅ | - | 6 |
| iter3_affine_s_attn → iter3_invsqrt_attn | 1 | ∅ | - | 5 |
| iter3_invsqrt_attn → iter3_ylam_attn | 1 | B1 → M(5) | insert_013_Bootstrap1, insert_014_Modswitch | 5 |
| iter3_ylam_attn → iter3_S_attn | 8 | ∅ | - | 4 |
| iter3_S_attn → conj_S_attn | 8 | ∅ | - | 3 |
| conj_S_attn → S_mask_attn | 4 | ∅ | - | 3 |
| S_mask_attn → conj_back_S_attn | 64 | ∅ | - | 2 |
| conj_back_S_attn → SV_mul_attn | 128 | ∅ | - | 2 |
| SV_mul_attn → rotate_SV_attn | 2 | B1 → M(8) | insert_015_Bootstrap1, insert_016_Modswitch | 8 |
| rotate_SV_attn → x_SV_Wo_attn | 32 | ∅ | - | 8 |
| x_SV_Wo_attn → x_mask_attn | 8 | ∅ | - | 6 |
| x_mask_attn → add_out_attn | 8 | ∅ | - | 5 |
| X_div2_attn → add_out_attn | 8 | ∅ | - | 5 |
| add_out_attn → x_mask2_attn | 8 | ∅ | - | 5 |
| x_mask2_attn → sum_mu_attn | 8 | ∅ | - | 4 |
| x_mask2_attn → add_z_attn | 8 | M(2) | insert_017_Modswitch | 2 |
| sum_mu_attn → mask_mu_attn | 1 | ∅ | - | 4 |
| mask_mu_attn → div_768_attn | 1 | ∅ | - | 3 |
| div_768_attn → add_z_attn | 1 | ∅ | - | 2 |
| add_z_attn → mul_z_sq_attn | 8 | ∅ | - | 2 |
| add_z_attn → mul_z_gamma_attn | 8 | ∅ | - | 2 |
| mul_z_sq_attn → sum_y_attn | 8 | ∅ | - | 1 |
| sum_y_attn → mul_var_attn | 1 | ∅ | - | 1 |
| mul_var_attn → invsqrt_var_attn | 1 | B1 → M(7) | insert_018_Bootstrap1, insert_019_Modswitch | 7 |
| invsqrt_var_attn → mask_lam_attn | 1 | ∅ | - | 2 |
| mask_lam_attn → mul_X_out_attn | 1 | ∅ | - | 1 |
| mul_z_gamma_attn → mul_X_out_attn | 8 | ∅ | - | 1 |
| mul_X_out_attn → X_out_attn | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_attn | 12 | 12 |
| Conj_back_X_attn | 6 | 6 |
| X_div2_attn | 6 | 5 |
| V_Wv_attn | 4 | 2 |
| Conj_V_attn | 2 | 2 |
| Q_Wq_attn | 6 | 4 |
| K_Wk_attn | 6 | 4 |
| QK_mul_attn | 4 | 0 |
| qk_div2_attn | 7 | 6 |
| qk_affine_attn | 6 | 5 |
| exp_y_attn | 5 | 0 |
| mask_y_attn | 12 | 11 |
| iter1_y_sq_attn | 10 | 9 |
| iter1_sum_s_attn | 9 | 9 |
| iter1_affine_s_attn | 9 | 8 |
| iter1_invsqrt_attn | 8 | 0 |
| iter1_ylam_attn | 11 | 10 |
| iter1_y_sq2_attn | 10 | 9 |
| iter2_y_sq_attn | 7 | 6 |
| iter2_sum_s_attn | 6 | 6 |
| iter2_affine_s_attn | 6 | 5 |
| iter2_invsqrt_attn | 5 | 0 |
| iter2_ylam_attn | 9 | 8 |
| iter2_y_sq2_attn | 8 | 7 |
| iter3_y_sq_attn | 7 | 6 |
| iter3_sum_s_attn | 6 | 6 |
| iter3_affine_s_attn | 6 | 5 |
| iter3_invsqrt_attn | 5 | 0 |
| iter3_ylam_attn | 5 | 4 |
| iter3_S_attn | 4 | 3 |
| conj_S_attn | 3 | 3 |
| S_mask_attn | 3 | 2 |
| conj_back_S_attn | 2 | 2 |
| SV_mul_attn | 2 | 0 |
| rotate_SV_attn | 8 | 8 |
| x_SV_Wo_attn | 8 | 6 |
| x_mask_attn | 6 | 5 |
| add_out_attn | 5 | 5 |
| x_mask2_attn | 5 | 4 |
| sum_mu_attn | 4 | 4 |
| mask_mu_attn | 4 | 3 |
| div_768_attn | 3 | 2 |
| add_z_attn | 2 | 2 |
| mul_z_sq_attn | 2 | 1 |
| sum_y_attn | 1 | 1 |
| mul_var_attn | 1 | 0 |
| invsqrt_var_attn | 7 | 2 |
| mask_lam_attn | 2 | 1 |
| mul_z_gamma_attn | 2 | 1 |
| mul_X_out_attn | 1 | 0 |
| X_out_attn | 0 | 0 |
| insert_000_Modswitch | 12 | 6 |
| insert_001_Modswitch | 12 | 4 |
| insert_002_Bootstrap2 | 0 | 13 |
| insert_003_Modswitch | 13 | 7 |
| insert_004_Bootstrap2 | 0 | 13 |
| insert_005_Modswitch | 13 | 12 |
| insert_006_Modswitch | 11 | 10 |
| insert_007_Bootstrap1 | 0 | 14 |
| insert_008_Modswitch | 14 | 11 |
| insert_009_Modswitch | 9 | 7 |
| insert_010_Bootstrap1 | 0 | 14 |
| insert_011_Modswitch | 14 | 9 |
| insert_012_Modswitch | 7 | 5 |
| insert_013_Bootstrap1 | 0 | 14 |
| insert_014_Modswitch | 14 | 5 |
| insert_015_Bootstrap1 | 0 | 14 |
| insert_016_Modswitch | 14 | 8 |
| insert_017_Modswitch | 4 | 2 |
| insert_018_Bootstrap1 | 0 | 14 |
| insert_019_Modswitch | 14 | 7 |

## attn / L_init=13

延迟 41537.6664 ms；#B1=6；#B2=8；depth=62；budget=201；utilization=0.308458。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_attn → Conj_back_X_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| X_in_attn → V_Wv_attn | 4 | M(4) | insert_001_Modswitch | 4 |
| X_in_attn → Q_Wq_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| X_in_attn → K_Wk_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| Conj_back_X_attn → X_div2_attn | 8 | ∅ | - | 6 |
| V_Wv_attn → Conj_V_attn | 4 | ∅ | - | 2 |
| Q_Wq_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| K_Wk_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| Conj_V_attn → SV_mul_attn | 2 | ∅ | - | 2 |
| QK_mul_attn → qk_div2_attn | 8 | B2 → M(7) | insert_002_Bootstrap2, insert_003_Modswitch | 7 |
| qk_div2_attn → qk_affine_attn | 8 | ∅ | - | 6 |
| qk_affine_attn → exp_y_attn | 8 | ∅ | - | 5 |
| exp_y_attn → mask_y_attn | 8 | B2 → M(12) | insert_004_Bootstrap2, insert_005_Modswitch | 12 |
| mask_y_attn → iter1_y_sq_attn | 8 | M(10) | insert_006_Modswitch | 10 |
| mask_y_attn → iter1_ylam_attn | 8 | ∅ | - | 11 |
| iter1_y_sq_attn → iter1_sum_s_attn | 8 | ∅ | - | 9 |
| iter1_sum_s_attn → iter1_affine_s_attn | 1 | ∅ | - | 9 |
| iter1_affine_s_attn → iter1_invsqrt_attn | 1 | ∅ | - | 8 |
| iter1_invsqrt_attn → iter1_ylam_attn | 1 | B1 → M(11) | insert_007_Bootstrap1, insert_008_Modswitch | 11 |
| iter1_ylam_attn → iter1_y_sq2_attn | 8 | ∅ | - | 10 |
| iter1_y_sq2_attn → iter2_y_sq_attn | 8 | M(7) | insert_009_Modswitch | 7 |
| iter1_y_sq2_attn → iter2_ylam_attn | 8 | ∅ | - | 9 |
| iter2_y_sq_attn → iter2_sum_s_attn | 8 | ∅ | - | 6 |
| iter2_sum_s_attn → iter2_affine_s_attn | 1 | ∅ | - | 6 |
| iter2_affine_s_attn → iter2_invsqrt_attn | 1 | ∅ | - | 5 |
| iter2_invsqrt_attn → iter2_ylam_attn | 1 | B1 → M(9) | insert_010_Bootstrap1, insert_011_Modswitch | 9 |
| iter2_ylam_attn → iter2_y_sq2_attn | 8 | ∅ | - | 8 |
| iter2_y_sq2_attn → iter3_y_sq_attn | 8 | ∅ | - | 7 |
| iter2_y_sq2_attn → iter3_ylam_attn | 8 | M(5) | insert_012_Modswitch | 5 |
| iter3_y_sq_attn → iter3_sum_s_attn | 8 | ∅ | - | 6 |
| iter3_sum_s_attn → iter3_affine_s_attn | 1 | ∅ | - | 6 |
| iter3_affine_s_attn → iter3_invsqrt_attn | 1 | ∅ | - | 5 |
| iter3_invsqrt_attn → iter3_ylam_attn | 1 | B1 → M(5) | insert_013_Bootstrap1, insert_014_Modswitch | 5 |
| iter3_ylam_attn → iter3_S_attn | 8 | ∅ | - | 4 |
| iter3_S_attn → conj_S_attn | 8 | ∅ | - | 3 |
| conj_S_attn → S_mask_attn | 4 | ∅ | - | 3 |
| S_mask_attn → conj_back_S_attn | 64 | ∅ | - | 2 |
| conj_back_S_attn → SV_mul_attn | 128 | ∅ | - | 2 |
| SV_mul_attn → rotate_SV_attn | 2 | B1 → M(8) | insert_015_Bootstrap1, insert_016_Modswitch | 8 |
| rotate_SV_attn → x_SV_Wo_attn | 32 | ∅ | - | 8 |
| x_SV_Wo_attn → x_mask_attn | 8 | ∅ | - | 6 |
| x_mask_attn → add_out_attn | 8 | ∅ | - | 5 |
| X_div2_attn → add_out_attn | 8 | ∅ | - | 5 |
| add_out_attn → x_mask2_attn | 8 | ∅ | - | 5 |
| x_mask2_attn → sum_mu_attn | 8 | ∅ | - | 4 |
| x_mask2_attn → add_z_attn | 8 | M(2) | insert_017_Modswitch | 2 |
| sum_mu_attn → mask_mu_attn | 1 | ∅ | - | 4 |
| mask_mu_attn → div_768_attn | 1 | ∅ | - | 3 |
| div_768_attn → add_z_attn | 1 | ∅ | - | 2 |
| add_z_attn → mul_z_sq_attn | 8 | ∅ | - | 2 |
| add_z_attn → mul_z_gamma_attn | 8 | ∅ | - | 2 |
| mul_z_sq_attn → sum_y_attn | 8 | ∅ | - | 1 |
| sum_y_attn → mul_var_attn | 1 | ∅ | - | 1 |
| mul_var_attn → invsqrt_var_attn | 1 | B1 → M(7) | insert_018_Bootstrap1, insert_019_Modswitch | 7 |
| invsqrt_var_attn → mask_lam_attn | 1 | ∅ | - | 2 |
| mask_lam_attn → mul_X_out_attn | 1 | ∅ | - | 1 |
| mul_z_gamma_attn → mul_X_out_attn | 8 | ∅ | - | 1 |
| mul_X_out_attn → X_out_attn | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_attn | 13 | 13 |
| Conj_back_X_attn | 6 | 6 |
| X_div2_attn | 6 | 5 |
| V_Wv_attn | 4 | 2 |
| Conj_V_attn | 2 | 2 |
| Q_Wq_attn | 6 | 4 |
| K_Wk_attn | 6 | 4 |
| QK_mul_attn | 4 | 0 |
| qk_div2_attn | 7 | 6 |
| qk_affine_attn | 6 | 5 |
| exp_y_attn | 5 | 0 |
| mask_y_attn | 12 | 11 |
| iter1_y_sq_attn | 10 | 9 |
| iter1_sum_s_attn | 9 | 9 |
| iter1_affine_s_attn | 9 | 8 |
| iter1_invsqrt_attn | 8 | 0 |
| iter1_ylam_attn | 11 | 10 |
| iter1_y_sq2_attn | 10 | 9 |
| iter2_y_sq_attn | 7 | 6 |
| iter2_sum_s_attn | 6 | 6 |
| iter2_affine_s_attn | 6 | 5 |
| iter2_invsqrt_attn | 5 | 0 |
| iter2_ylam_attn | 9 | 8 |
| iter2_y_sq2_attn | 8 | 7 |
| iter3_y_sq_attn | 7 | 6 |
| iter3_sum_s_attn | 6 | 6 |
| iter3_affine_s_attn | 6 | 5 |
| iter3_invsqrt_attn | 5 | 0 |
| iter3_ylam_attn | 5 | 4 |
| iter3_S_attn | 4 | 3 |
| conj_S_attn | 3 | 3 |
| S_mask_attn | 3 | 2 |
| conj_back_S_attn | 2 | 2 |
| SV_mul_attn | 2 | 0 |
| rotate_SV_attn | 8 | 8 |
| x_SV_Wo_attn | 8 | 6 |
| x_mask_attn | 6 | 5 |
| add_out_attn | 5 | 5 |
| x_mask2_attn | 5 | 4 |
| sum_mu_attn | 4 | 4 |
| mask_mu_attn | 4 | 3 |
| div_768_attn | 3 | 2 |
| add_z_attn | 2 | 2 |
| mul_z_sq_attn | 2 | 1 |
| sum_y_attn | 1 | 1 |
| mul_var_attn | 1 | 0 |
| invsqrt_var_attn | 7 | 2 |
| mask_lam_attn | 2 | 1 |
| mul_z_gamma_attn | 2 | 1 |
| mul_X_out_attn | 1 | 0 |
| X_out_attn | 0 | 0 |
| insert_000_Modswitch | 13 | 6 |
| insert_001_Modswitch | 13 | 4 |
| insert_002_Bootstrap2 | 0 | 13 |
| insert_003_Modswitch | 13 | 7 |
| insert_004_Bootstrap2 | 0 | 13 |
| insert_005_Modswitch | 13 | 12 |
| insert_006_Modswitch | 11 | 10 |
| insert_007_Bootstrap1 | 0 | 14 |
| insert_008_Modswitch | 14 | 11 |
| insert_009_Modswitch | 9 | 7 |
| insert_010_Bootstrap1 | 0 | 14 |
| insert_011_Modswitch | 14 | 9 |
| insert_012_Modswitch | 7 | 5 |
| insert_013_Bootstrap1 | 0 | 14 |
| insert_014_Modswitch | 14 | 5 |
| insert_015_Bootstrap1 | 0 | 14 |
| insert_016_Modswitch | 14 | 8 |
| insert_017_Modswitch | 4 | 2 |
| insert_018_Bootstrap1 | 0 | 14 |
| insert_019_Modswitch | 14 | 7 |

## attn / L_init=14

延迟 41537.6664 ms；#B1=6；#B2=8；depth=62；budget=202；utilization=0.306931。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_attn → Conj_back_X_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| X_in_attn → V_Wv_attn | 4 | M(4) | insert_001_Modswitch | 4 |
| X_in_attn → Q_Wq_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| X_in_attn → K_Wk_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| Conj_back_X_attn → X_div2_attn | 8 | ∅ | - | 6 |
| V_Wv_attn → Conj_V_attn | 4 | ∅ | - | 2 |
| Q_Wq_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| K_Wk_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| Conj_V_attn → SV_mul_attn | 2 | ∅ | - | 2 |
| QK_mul_attn → qk_div2_attn | 8 | B2 → M(7) | insert_002_Bootstrap2, insert_003_Modswitch | 7 |
| qk_div2_attn → qk_affine_attn | 8 | ∅ | - | 6 |
| qk_affine_attn → exp_y_attn | 8 | ∅ | - | 5 |
| exp_y_attn → mask_y_attn | 8 | B2 → M(12) | insert_004_Bootstrap2, insert_005_Modswitch | 12 |
| mask_y_attn → iter1_y_sq_attn | 8 | M(10) | insert_006_Modswitch | 10 |
| mask_y_attn → iter1_ylam_attn | 8 | ∅ | - | 11 |
| iter1_y_sq_attn → iter1_sum_s_attn | 8 | ∅ | - | 9 |
| iter1_sum_s_attn → iter1_affine_s_attn | 1 | ∅ | - | 9 |
| iter1_affine_s_attn → iter1_invsqrt_attn | 1 | ∅ | - | 8 |
| iter1_invsqrt_attn → iter1_ylam_attn | 1 | B1 → M(11) | insert_007_Bootstrap1, insert_008_Modswitch | 11 |
| iter1_ylam_attn → iter1_y_sq2_attn | 8 | ∅ | - | 10 |
| iter1_y_sq2_attn → iter2_y_sq_attn | 8 | M(7) | insert_009_Modswitch | 7 |
| iter1_y_sq2_attn → iter2_ylam_attn | 8 | ∅ | - | 9 |
| iter2_y_sq_attn → iter2_sum_s_attn | 8 | ∅ | - | 6 |
| iter2_sum_s_attn → iter2_affine_s_attn | 1 | ∅ | - | 6 |
| iter2_affine_s_attn → iter2_invsqrt_attn | 1 | ∅ | - | 5 |
| iter2_invsqrt_attn → iter2_ylam_attn | 1 | B1 → M(9) | insert_010_Bootstrap1, insert_011_Modswitch | 9 |
| iter2_ylam_attn → iter2_y_sq2_attn | 8 | ∅ | - | 8 |
| iter2_y_sq2_attn → iter3_y_sq_attn | 8 | ∅ | - | 7 |
| iter2_y_sq2_attn → iter3_ylam_attn | 8 | M(5) | insert_012_Modswitch | 5 |
| iter3_y_sq_attn → iter3_sum_s_attn | 8 | ∅ | - | 6 |
| iter3_sum_s_attn → iter3_affine_s_attn | 1 | ∅ | - | 6 |
| iter3_affine_s_attn → iter3_invsqrt_attn | 1 | ∅ | - | 5 |
| iter3_invsqrt_attn → iter3_ylam_attn | 1 | B1 → M(5) | insert_013_Bootstrap1, insert_014_Modswitch | 5 |
| iter3_ylam_attn → iter3_S_attn | 8 | ∅ | - | 4 |
| iter3_S_attn → conj_S_attn | 8 | ∅ | - | 3 |
| conj_S_attn → S_mask_attn | 4 | ∅ | - | 3 |
| S_mask_attn → conj_back_S_attn | 64 | ∅ | - | 2 |
| conj_back_S_attn → SV_mul_attn | 128 | ∅ | - | 2 |
| SV_mul_attn → rotate_SV_attn | 2 | B1 → M(8) | insert_015_Bootstrap1, insert_016_Modswitch | 8 |
| rotate_SV_attn → x_SV_Wo_attn | 32 | ∅ | - | 8 |
| x_SV_Wo_attn → x_mask_attn | 8 | ∅ | - | 6 |
| x_mask_attn → add_out_attn | 8 | ∅ | - | 5 |
| X_div2_attn → add_out_attn | 8 | ∅ | - | 5 |
| add_out_attn → x_mask2_attn | 8 | ∅ | - | 5 |
| x_mask2_attn → sum_mu_attn | 8 | ∅ | - | 4 |
| x_mask2_attn → add_z_attn | 8 | M(2) | insert_017_Modswitch | 2 |
| sum_mu_attn → mask_mu_attn | 1 | ∅ | - | 4 |
| mask_mu_attn → div_768_attn | 1 | ∅ | - | 3 |
| div_768_attn → add_z_attn | 1 | ∅ | - | 2 |
| add_z_attn → mul_z_sq_attn | 8 | ∅ | - | 2 |
| add_z_attn → mul_z_gamma_attn | 8 | ∅ | - | 2 |
| mul_z_sq_attn → sum_y_attn | 8 | ∅ | - | 1 |
| sum_y_attn → mul_var_attn | 1 | ∅ | - | 1 |
| mul_var_attn → invsqrt_var_attn | 1 | B1 → M(7) | insert_018_Bootstrap1, insert_019_Modswitch | 7 |
| invsqrt_var_attn → mask_lam_attn | 1 | ∅ | - | 2 |
| mask_lam_attn → mul_X_out_attn | 1 | ∅ | - | 1 |
| mul_z_gamma_attn → mul_X_out_attn | 8 | ∅ | - | 1 |
| mul_X_out_attn → X_out_attn | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_attn | 14 | 14 |
| Conj_back_X_attn | 6 | 6 |
| X_div2_attn | 6 | 5 |
| V_Wv_attn | 4 | 2 |
| Conj_V_attn | 2 | 2 |
| Q_Wq_attn | 6 | 4 |
| K_Wk_attn | 6 | 4 |
| QK_mul_attn | 4 | 0 |
| qk_div2_attn | 7 | 6 |
| qk_affine_attn | 6 | 5 |
| exp_y_attn | 5 | 0 |
| mask_y_attn | 12 | 11 |
| iter1_y_sq_attn | 10 | 9 |
| iter1_sum_s_attn | 9 | 9 |
| iter1_affine_s_attn | 9 | 8 |
| iter1_invsqrt_attn | 8 | 0 |
| iter1_ylam_attn | 11 | 10 |
| iter1_y_sq2_attn | 10 | 9 |
| iter2_y_sq_attn | 7 | 6 |
| iter2_sum_s_attn | 6 | 6 |
| iter2_affine_s_attn | 6 | 5 |
| iter2_invsqrt_attn | 5 | 0 |
| iter2_ylam_attn | 9 | 8 |
| iter2_y_sq2_attn | 8 | 7 |
| iter3_y_sq_attn | 7 | 6 |
| iter3_sum_s_attn | 6 | 6 |
| iter3_affine_s_attn | 6 | 5 |
| iter3_invsqrt_attn | 5 | 0 |
| iter3_ylam_attn | 5 | 4 |
| iter3_S_attn | 4 | 3 |
| conj_S_attn | 3 | 3 |
| S_mask_attn | 3 | 2 |
| conj_back_S_attn | 2 | 2 |
| SV_mul_attn | 2 | 0 |
| rotate_SV_attn | 8 | 8 |
| x_SV_Wo_attn | 8 | 6 |
| x_mask_attn | 6 | 5 |
| add_out_attn | 5 | 5 |
| x_mask2_attn | 5 | 4 |
| sum_mu_attn | 4 | 4 |
| mask_mu_attn | 4 | 3 |
| div_768_attn | 3 | 2 |
| add_z_attn | 2 | 2 |
| mul_z_sq_attn | 2 | 1 |
| sum_y_attn | 1 | 1 |
| mul_var_attn | 1 | 0 |
| invsqrt_var_attn | 7 | 2 |
| mask_lam_attn | 2 | 1 |
| mul_z_gamma_attn | 2 | 1 |
| mul_X_out_attn | 1 | 0 |
| X_out_attn | 0 | 0 |
| insert_000_Modswitch | 14 | 6 |
| insert_001_Modswitch | 14 | 4 |
| insert_002_Bootstrap2 | 0 | 13 |
| insert_003_Modswitch | 13 | 7 |
| insert_004_Bootstrap2 | 0 | 13 |
| insert_005_Modswitch | 13 | 12 |
| insert_006_Modswitch | 11 | 10 |
| insert_007_Bootstrap1 | 0 | 14 |
| insert_008_Modswitch | 14 | 11 |
| insert_009_Modswitch | 9 | 7 |
| insert_010_Bootstrap1 | 0 | 14 |
| insert_011_Modswitch | 14 | 9 |
| insert_012_Modswitch | 7 | 5 |
| insert_013_Bootstrap1 | 0 | 14 |
| insert_014_Modswitch | 14 | 5 |
| insert_015_Bootstrap1 | 0 | 14 |
| insert_016_Modswitch | 14 | 8 |
| insert_017_Modswitch | 4 | 2 |
| insert_018_Bootstrap1 | 0 | 14 |
| insert_019_Modswitch | 14 | 7 |

## combined / L_init=0

延迟 71768.2188 ms；#B1=14；#B2=12；depth=88；budget=352；utilization=0.250000。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_attn → Conj_back_X_attn | 4 | B1 → M(6) | insert_000_Bootstrap1, insert_001_Modswitch | 6 |
| X_in_attn → V_Wv_attn | 4 | B1 → M(4) | insert_000_Bootstrap1, insert_002_Modswitch | 4 |
| X_in_attn → Q_Wq_attn | 4 | B1 → M(6) | insert_000_Bootstrap1, insert_001_Modswitch | 6 |
| X_in_attn → K_Wk_attn | 4 | B1 → M(6) | insert_000_Bootstrap1, insert_001_Modswitch | 6 |
| Conj_back_X_attn → X_div2_attn | 8 | ∅ | - | 6 |
| V_Wv_attn → Conj_V_attn | 4 | ∅ | - | 2 |
| Q_Wq_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| K_Wk_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| Conj_V_attn → SV_mul_attn | 2 | ∅ | - | 2 |
| QK_mul_attn → qk_div2_attn | 8 | B2 → M(7) | insert_003_Bootstrap2, insert_004_Modswitch | 7 |
| qk_div2_attn → qk_affine_attn | 8 | ∅ | - | 6 |
| qk_affine_attn → exp_y_attn | 8 | ∅ | - | 5 |
| exp_y_attn → mask_y_attn | 8 | B2 → M(12) | insert_005_Bootstrap2, insert_006_Modswitch | 12 |
| mask_y_attn → iter1_y_sq_attn | 8 | M(10) | insert_007_Modswitch | 10 |
| mask_y_attn → iter1_ylam_attn | 8 | ∅ | - | 11 |
| iter1_y_sq_attn → iter1_sum_s_attn | 8 | ∅ | - | 9 |
| iter1_sum_s_attn → iter1_affine_s_attn | 1 | ∅ | - | 9 |
| iter1_affine_s_attn → iter1_invsqrt_attn | 1 | ∅ | - | 8 |
| iter1_invsqrt_attn → iter1_ylam_attn | 1 | B1 → M(11) | insert_008_Bootstrap1, insert_009_Modswitch | 11 |
| iter1_ylam_attn → iter1_y_sq2_attn | 8 | ∅ | - | 10 |
| iter1_y_sq2_attn → iter2_y_sq_attn | 8 | M(7) | insert_010_Modswitch | 7 |
| iter1_y_sq2_attn → iter2_ylam_attn | 8 | ∅ | - | 9 |
| iter2_y_sq_attn → iter2_sum_s_attn | 8 | ∅ | - | 6 |
| iter2_sum_s_attn → iter2_affine_s_attn | 1 | ∅ | - | 6 |
| iter2_affine_s_attn → iter2_invsqrt_attn | 1 | ∅ | - | 5 |
| iter2_invsqrt_attn → iter2_ylam_attn | 1 | B1 → M(9) | insert_011_Bootstrap1, insert_012_Modswitch | 9 |
| iter2_ylam_attn → iter2_y_sq2_attn | 8 | ∅ | - | 8 |
| iter2_y_sq2_attn → iter3_y_sq_attn | 8 | ∅ | - | 7 |
| iter2_y_sq2_attn → iter3_ylam_attn | 8 | M(5) | insert_013_Modswitch | 5 |
| iter3_y_sq_attn → iter3_sum_s_attn | 8 | ∅ | - | 6 |
| iter3_sum_s_attn → iter3_affine_s_attn | 1 | ∅ | - | 6 |
| iter3_affine_s_attn → iter3_invsqrt_attn | 1 | ∅ | - | 5 |
| iter3_invsqrt_attn → iter3_ylam_attn | 1 | B1 → M(5) | insert_014_Bootstrap1, insert_015_Modswitch | 5 |
| iter3_ylam_attn → iter3_S_attn | 8 | ∅ | - | 4 |
| iter3_S_attn → conj_S_attn | 8 | ∅ | - | 3 |
| conj_S_attn → S_mask_attn | 4 | ∅ | - | 3 |
| S_mask_attn → conj_back_S_attn | 64 | ∅ | - | 2 |
| conj_back_S_attn → SV_mul_attn | 128 | ∅ | - | 2 |
| SV_mul_attn → rotate_SV_attn | 2 | B1 → M(8) | insert_016_Bootstrap1, insert_017_Modswitch | 8 |
| rotate_SV_attn → x_SV_Wo_attn | 32 | ∅ | - | 8 |
| x_SV_Wo_attn → x_mask_attn | 8 | ∅ | - | 6 |
| x_mask_attn → add_out_attn | 8 | ∅ | - | 5 |
| X_div2_attn → add_out_attn | 8 | ∅ | - | 5 |
| add_out_attn → x_mask2_attn | 8 | ∅ | - | 5 |
| x_mask2_attn → sum_mu_attn | 8 | ∅ | - | 4 |
| x_mask2_attn → add_z_attn | 8 | M(2) | insert_018_Modswitch | 2 |
| sum_mu_attn → mask_mu_attn | 1 | ∅ | - | 4 |
| mask_mu_attn → div_768_attn | 1 | ∅ | - | 3 |
| div_768_attn → add_z_attn | 1 | ∅ | - | 2 |
| add_z_attn → mul_z_sq_attn | 8 | ∅ | - | 2 |
| add_z_attn → mul_z_gamma_attn | 8 | ∅ | - | 2 |
| mul_z_sq_attn → sum_y_attn | 8 | ∅ | - | 1 |
| sum_y_attn → mul_var_attn | 1 | ∅ | - | 1 |
| mul_var_attn → invsqrt_var_attn | 1 | B1 → M(7) | insert_019_Bootstrap1, insert_020_Modswitch | 7 |
| invsqrt_var_attn → mask_lam_attn | 1 | ∅ | - | 2 |
| mask_lam_attn → mul_X_out_attn | 1 | ∅ | - | 1 |
| mul_z_gamma_attn → mul_X_out_attn | 8 | ∅ | - | 1 |
| mul_X_out_attn → X_out_attn | 8 | ∅ | - | 0 |
| X_out_attn → Conj_X_mlp | 8 | ∅ | - | 0 |
| Conj_X_mlp → Mul_mask_mlp | 4 | B1 | insert_021_Bootstrap1 | 14 |
| Mul_mask_mlp → PCMM3_mlp | 64 | ∅ | - | 13 |
| PCMM3_mlp → Mul_affine_mlp | 16 | ∅ | - | 11 |
| Mul_affine_mlp → GELU_mlp | 16 | ∅ | - | 10 |
| GELU_mlp → PCMM4_mlp | 16 | ∅ | - | 2 |
| PCMM4_mlp → Add_res_mlp | 8 | ∅ | - | 0 |
| X_out_attn → Add_res_mlp | 8 | ∅ | - | 0 |
| Add_res_mlp → x_mask2_mlp | 8 | B2 → M(12) | insert_022_Bootstrap2, insert_023_Modswitch | 12 |
| x_mask2_mlp → sum_mu_mlp | 8 | ∅ | - | 11 |
| x_mask2_mlp → add_z_mlp | 8 | M(9) | insert_024_Modswitch | 9 |
| sum_mu_mlp → mask_mu_mlp | 1 | ∅ | - | 11 |
| mask_mu_mlp → div_768_mlp | 1 | ∅ | - | 10 |
| div_768_mlp → add_z_mlp | 1 | ∅ | - | 9 |
| add_z_mlp → mul_z_sq_mlp | 8 | ∅ | - | 9 |
| add_z_mlp → mul_z_gamma_mlp | 8 | M(2) | insert_025_Modswitch | 2 |
| mul_z_sq_mlp → sum_y_mlp | 8 | ∅ | - | 8 |
| sum_y_mlp → mul_var_mlp | 1 | ∅ | - | 8 |
| mul_var_mlp → invsqrt_var_mlp | 1 | ∅ | - | 7 |
| invsqrt_var_mlp → mask_lam_mlp | 1 | ∅ | - | 2 |
| mask_lam_mlp → mul_X_out_mlp | 1 | ∅ | - | 1 |
| mul_z_gamma_mlp → mul_X_out_mlp | 8 | ∅ | - | 1 |
| mul_X_out_mlp → X_out_mlp | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_attn | 0 | 0 |
| Conj_back_X_attn | 6 | 6 |
| X_div2_attn | 6 | 5 |
| V_Wv_attn | 4 | 2 |
| Conj_V_attn | 2 | 2 |
| Q_Wq_attn | 6 | 4 |
| K_Wk_attn | 6 | 4 |
| QK_mul_attn | 4 | 0 |
| qk_div2_attn | 7 | 6 |
| qk_affine_attn | 6 | 5 |
| exp_y_attn | 5 | 0 |
| mask_y_attn | 12 | 11 |
| iter1_y_sq_attn | 10 | 9 |
| iter1_sum_s_attn | 9 | 9 |
| iter1_affine_s_attn | 9 | 8 |
| iter1_invsqrt_attn | 8 | 0 |
| iter1_ylam_attn | 11 | 10 |
| iter1_y_sq2_attn | 10 | 9 |
| iter2_y_sq_attn | 7 | 6 |
| iter2_sum_s_attn | 6 | 6 |
| iter2_affine_s_attn | 6 | 5 |
| iter2_invsqrt_attn | 5 | 0 |
| iter2_ylam_attn | 9 | 8 |
| iter2_y_sq2_attn | 8 | 7 |
| iter3_y_sq_attn | 7 | 6 |
| iter3_sum_s_attn | 6 | 6 |
| iter3_affine_s_attn | 6 | 5 |
| iter3_invsqrt_attn | 5 | 0 |
| iter3_ylam_attn | 5 | 4 |
| iter3_S_attn | 4 | 3 |
| conj_S_attn | 3 | 3 |
| S_mask_attn | 3 | 2 |
| conj_back_S_attn | 2 | 2 |
| SV_mul_attn | 2 | 0 |
| rotate_SV_attn | 8 | 8 |
| x_SV_Wo_attn | 8 | 6 |
| x_mask_attn | 6 | 5 |
| add_out_attn | 5 | 5 |
| x_mask2_attn | 5 | 4 |
| sum_mu_attn | 4 | 4 |
| mask_mu_attn | 4 | 3 |
| div_768_attn | 3 | 2 |
| add_z_attn | 2 | 2 |
| mul_z_sq_attn | 2 | 1 |
| sum_y_attn | 1 | 1 |
| mul_var_attn | 1 | 0 |
| invsqrt_var_attn | 7 | 2 |
| mask_lam_attn | 2 | 1 |
| mul_z_gamma_attn | 2 | 1 |
| mul_X_out_attn | 1 | 0 |
| X_out_attn | 0 | 0 |
| Conj_X_mlp | 0 | 0 |
| Mul_mask_mlp | 14 | 13 |
| PCMM3_mlp | 13 | 11 |
| Mul_affine_mlp | 11 | 10 |
| GELU_mlp | 10 | 2 |
| PCMM4_mlp | 2 | 0 |
| Add_res_mlp | 0 | 0 |
| x_mask2_mlp | 12 | 11 |
| sum_mu_mlp | 11 | 11 |
| mask_mu_mlp | 11 | 10 |
| div_768_mlp | 10 | 9 |
| add_z_mlp | 9 | 9 |
| mul_z_sq_mlp | 9 | 8 |
| sum_y_mlp | 8 | 8 |
| mul_var_mlp | 8 | 7 |
| invsqrt_var_mlp | 7 | 2 |
| mask_lam_mlp | 2 | 1 |
| mul_z_gamma_mlp | 2 | 1 |
| mul_X_out_mlp | 1 | 0 |
| X_out_mlp | 0 | 0 |
| insert_000_Bootstrap1 | 0 | 14 |
| insert_001_Modswitch | 14 | 6 |
| insert_002_Modswitch | 14 | 4 |
| insert_003_Bootstrap2 | 0 | 13 |
| insert_004_Modswitch | 13 | 7 |
| insert_005_Bootstrap2 | 0 | 13 |
| insert_006_Modswitch | 13 | 12 |
| insert_007_Modswitch | 11 | 10 |
| insert_008_Bootstrap1 | 0 | 14 |
| insert_009_Modswitch | 14 | 11 |
| insert_010_Modswitch | 9 | 7 |
| insert_011_Bootstrap1 | 0 | 14 |
| insert_012_Modswitch | 14 | 9 |
| insert_013_Modswitch | 7 | 5 |
| insert_014_Bootstrap1 | 0 | 14 |
| insert_015_Modswitch | 14 | 5 |
| insert_016_Bootstrap1 | 0 | 14 |
| insert_017_Modswitch | 14 | 8 |
| insert_018_Modswitch | 4 | 2 |
| insert_019_Bootstrap1 | 0 | 14 |
| insert_020_Modswitch | 14 | 7 |
| insert_021_Bootstrap1 | 0 | 14 |
| insert_022_Bootstrap2 | 0 | 13 |
| insert_023_Modswitch | 13 | 12 |
| insert_024_Modswitch | 11 | 9 |
| insert_025_Modswitch | 9 | 2 |

## combined / L_init=1

延迟 71768.2188 ms；#B1=14；#B2=12；depth=88；budget=353；utilization=0.249292。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_attn → Conj_back_X_attn | 4 | B1 → M(6) | insert_000_Bootstrap1, insert_001_Modswitch | 6 |
| X_in_attn → V_Wv_attn | 4 | B1 → M(4) | insert_000_Bootstrap1, insert_002_Modswitch | 4 |
| X_in_attn → Q_Wq_attn | 4 | B1 → M(6) | insert_000_Bootstrap1, insert_001_Modswitch | 6 |
| X_in_attn → K_Wk_attn | 4 | B1 → M(6) | insert_000_Bootstrap1, insert_001_Modswitch | 6 |
| Conj_back_X_attn → X_div2_attn | 8 | ∅ | - | 6 |
| V_Wv_attn → Conj_V_attn | 4 | ∅ | - | 2 |
| Q_Wq_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| K_Wk_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| Conj_V_attn → SV_mul_attn | 2 | ∅ | - | 2 |
| QK_mul_attn → qk_div2_attn | 8 | B2 → M(7) | insert_003_Bootstrap2, insert_004_Modswitch | 7 |
| qk_div2_attn → qk_affine_attn | 8 | ∅ | - | 6 |
| qk_affine_attn → exp_y_attn | 8 | ∅ | - | 5 |
| exp_y_attn → mask_y_attn | 8 | B2 → M(12) | insert_005_Bootstrap2, insert_006_Modswitch | 12 |
| mask_y_attn → iter1_y_sq_attn | 8 | M(10) | insert_007_Modswitch | 10 |
| mask_y_attn → iter1_ylam_attn | 8 | ∅ | - | 11 |
| iter1_y_sq_attn → iter1_sum_s_attn | 8 | ∅ | - | 9 |
| iter1_sum_s_attn → iter1_affine_s_attn | 1 | ∅ | - | 9 |
| iter1_affine_s_attn → iter1_invsqrt_attn | 1 | ∅ | - | 8 |
| iter1_invsqrt_attn → iter1_ylam_attn | 1 | B1 → M(11) | insert_008_Bootstrap1, insert_009_Modswitch | 11 |
| iter1_ylam_attn → iter1_y_sq2_attn | 8 | ∅ | - | 10 |
| iter1_y_sq2_attn → iter2_y_sq_attn | 8 | M(7) | insert_010_Modswitch | 7 |
| iter1_y_sq2_attn → iter2_ylam_attn | 8 | ∅ | - | 9 |
| iter2_y_sq_attn → iter2_sum_s_attn | 8 | ∅ | - | 6 |
| iter2_sum_s_attn → iter2_affine_s_attn | 1 | ∅ | - | 6 |
| iter2_affine_s_attn → iter2_invsqrt_attn | 1 | ∅ | - | 5 |
| iter2_invsqrt_attn → iter2_ylam_attn | 1 | B1 → M(9) | insert_011_Bootstrap1, insert_012_Modswitch | 9 |
| iter2_ylam_attn → iter2_y_sq2_attn | 8 | ∅ | - | 8 |
| iter2_y_sq2_attn → iter3_y_sq_attn | 8 | ∅ | - | 7 |
| iter2_y_sq2_attn → iter3_ylam_attn | 8 | M(5) | insert_013_Modswitch | 5 |
| iter3_y_sq_attn → iter3_sum_s_attn | 8 | ∅ | - | 6 |
| iter3_sum_s_attn → iter3_affine_s_attn | 1 | ∅ | - | 6 |
| iter3_affine_s_attn → iter3_invsqrt_attn | 1 | ∅ | - | 5 |
| iter3_invsqrt_attn → iter3_ylam_attn | 1 | B1 → M(5) | insert_014_Bootstrap1, insert_015_Modswitch | 5 |
| iter3_ylam_attn → iter3_S_attn | 8 | ∅ | - | 4 |
| iter3_S_attn → conj_S_attn | 8 | ∅ | - | 3 |
| conj_S_attn → S_mask_attn | 4 | ∅ | - | 3 |
| S_mask_attn → conj_back_S_attn | 64 | ∅ | - | 2 |
| conj_back_S_attn → SV_mul_attn | 128 | ∅ | - | 2 |
| SV_mul_attn → rotate_SV_attn | 2 | B1 → M(8) | insert_016_Bootstrap1, insert_017_Modswitch | 8 |
| rotate_SV_attn → x_SV_Wo_attn | 32 | ∅ | - | 8 |
| x_SV_Wo_attn → x_mask_attn | 8 | ∅ | - | 6 |
| x_mask_attn → add_out_attn | 8 | ∅ | - | 5 |
| X_div2_attn → add_out_attn | 8 | ∅ | - | 5 |
| add_out_attn → x_mask2_attn | 8 | ∅ | - | 5 |
| x_mask2_attn → sum_mu_attn | 8 | ∅ | - | 4 |
| x_mask2_attn → add_z_attn | 8 | M(2) | insert_018_Modswitch | 2 |
| sum_mu_attn → mask_mu_attn | 1 | ∅ | - | 4 |
| mask_mu_attn → div_768_attn | 1 | ∅ | - | 3 |
| div_768_attn → add_z_attn | 1 | ∅ | - | 2 |
| add_z_attn → mul_z_sq_attn | 8 | ∅ | - | 2 |
| add_z_attn → mul_z_gamma_attn | 8 | ∅ | - | 2 |
| mul_z_sq_attn → sum_y_attn | 8 | ∅ | - | 1 |
| sum_y_attn → mul_var_attn | 1 | ∅ | - | 1 |
| mul_var_attn → invsqrt_var_attn | 1 | B1 → M(7) | insert_019_Bootstrap1, insert_020_Modswitch | 7 |
| invsqrt_var_attn → mask_lam_attn | 1 | ∅ | - | 2 |
| mask_lam_attn → mul_X_out_attn | 1 | ∅ | - | 1 |
| mul_z_gamma_attn → mul_X_out_attn | 8 | ∅ | - | 1 |
| mul_X_out_attn → X_out_attn | 8 | ∅ | - | 0 |
| X_out_attn → Conj_X_mlp | 8 | ∅ | - | 0 |
| Conj_X_mlp → Mul_mask_mlp | 4 | B1 | insert_021_Bootstrap1 | 14 |
| Mul_mask_mlp → PCMM3_mlp | 64 | ∅ | - | 13 |
| PCMM3_mlp → Mul_affine_mlp | 16 | ∅ | - | 11 |
| Mul_affine_mlp → GELU_mlp | 16 | ∅ | - | 10 |
| GELU_mlp → PCMM4_mlp | 16 | ∅ | - | 2 |
| PCMM4_mlp → Add_res_mlp | 8 | ∅ | - | 0 |
| X_out_attn → Add_res_mlp | 8 | ∅ | - | 0 |
| Add_res_mlp → x_mask2_mlp | 8 | B2 → M(12) | insert_022_Bootstrap2, insert_023_Modswitch | 12 |
| x_mask2_mlp → sum_mu_mlp | 8 | ∅ | - | 11 |
| x_mask2_mlp → add_z_mlp | 8 | M(9) | insert_024_Modswitch | 9 |
| sum_mu_mlp → mask_mu_mlp | 1 | ∅ | - | 11 |
| mask_mu_mlp → div_768_mlp | 1 | ∅ | - | 10 |
| div_768_mlp → add_z_mlp | 1 | ∅ | - | 9 |
| add_z_mlp → mul_z_sq_mlp | 8 | ∅ | - | 9 |
| add_z_mlp → mul_z_gamma_mlp | 8 | M(2) | insert_025_Modswitch | 2 |
| mul_z_sq_mlp → sum_y_mlp | 8 | ∅ | - | 8 |
| sum_y_mlp → mul_var_mlp | 1 | ∅ | - | 8 |
| mul_var_mlp → invsqrt_var_mlp | 1 | ∅ | - | 7 |
| invsqrt_var_mlp → mask_lam_mlp | 1 | ∅ | - | 2 |
| mask_lam_mlp → mul_X_out_mlp | 1 | ∅ | - | 1 |
| mul_z_gamma_mlp → mul_X_out_mlp | 8 | ∅ | - | 1 |
| mul_X_out_mlp → X_out_mlp | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_attn | 1 | 1 |
| Conj_back_X_attn | 6 | 6 |
| X_div2_attn | 6 | 5 |
| V_Wv_attn | 4 | 2 |
| Conj_V_attn | 2 | 2 |
| Q_Wq_attn | 6 | 4 |
| K_Wk_attn | 6 | 4 |
| QK_mul_attn | 4 | 0 |
| qk_div2_attn | 7 | 6 |
| qk_affine_attn | 6 | 5 |
| exp_y_attn | 5 | 0 |
| mask_y_attn | 12 | 11 |
| iter1_y_sq_attn | 10 | 9 |
| iter1_sum_s_attn | 9 | 9 |
| iter1_affine_s_attn | 9 | 8 |
| iter1_invsqrt_attn | 8 | 0 |
| iter1_ylam_attn | 11 | 10 |
| iter1_y_sq2_attn | 10 | 9 |
| iter2_y_sq_attn | 7 | 6 |
| iter2_sum_s_attn | 6 | 6 |
| iter2_affine_s_attn | 6 | 5 |
| iter2_invsqrt_attn | 5 | 0 |
| iter2_ylam_attn | 9 | 8 |
| iter2_y_sq2_attn | 8 | 7 |
| iter3_y_sq_attn | 7 | 6 |
| iter3_sum_s_attn | 6 | 6 |
| iter3_affine_s_attn | 6 | 5 |
| iter3_invsqrt_attn | 5 | 0 |
| iter3_ylam_attn | 5 | 4 |
| iter3_S_attn | 4 | 3 |
| conj_S_attn | 3 | 3 |
| S_mask_attn | 3 | 2 |
| conj_back_S_attn | 2 | 2 |
| SV_mul_attn | 2 | 0 |
| rotate_SV_attn | 8 | 8 |
| x_SV_Wo_attn | 8 | 6 |
| x_mask_attn | 6 | 5 |
| add_out_attn | 5 | 5 |
| x_mask2_attn | 5 | 4 |
| sum_mu_attn | 4 | 4 |
| mask_mu_attn | 4 | 3 |
| div_768_attn | 3 | 2 |
| add_z_attn | 2 | 2 |
| mul_z_sq_attn | 2 | 1 |
| sum_y_attn | 1 | 1 |
| mul_var_attn | 1 | 0 |
| invsqrt_var_attn | 7 | 2 |
| mask_lam_attn | 2 | 1 |
| mul_z_gamma_attn | 2 | 1 |
| mul_X_out_attn | 1 | 0 |
| X_out_attn | 0 | 0 |
| Conj_X_mlp | 0 | 0 |
| Mul_mask_mlp | 14 | 13 |
| PCMM3_mlp | 13 | 11 |
| Mul_affine_mlp | 11 | 10 |
| GELU_mlp | 10 | 2 |
| PCMM4_mlp | 2 | 0 |
| Add_res_mlp | 0 | 0 |
| x_mask2_mlp | 12 | 11 |
| sum_mu_mlp | 11 | 11 |
| mask_mu_mlp | 11 | 10 |
| div_768_mlp | 10 | 9 |
| add_z_mlp | 9 | 9 |
| mul_z_sq_mlp | 9 | 8 |
| sum_y_mlp | 8 | 8 |
| mul_var_mlp | 8 | 7 |
| invsqrt_var_mlp | 7 | 2 |
| mask_lam_mlp | 2 | 1 |
| mul_z_gamma_mlp | 2 | 1 |
| mul_X_out_mlp | 1 | 0 |
| X_out_mlp | 0 | 0 |
| insert_000_Bootstrap1 | 1 | 14 |
| insert_001_Modswitch | 14 | 6 |
| insert_002_Modswitch | 14 | 4 |
| insert_003_Bootstrap2 | 0 | 13 |
| insert_004_Modswitch | 13 | 7 |
| insert_005_Bootstrap2 | 0 | 13 |
| insert_006_Modswitch | 13 | 12 |
| insert_007_Modswitch | 11 | 10 |
| insert_008_Bootstrap1 | 0 | 14 |
| insert_009_Modswitch | 14 | 11 |
| insert_010_Modswitch | 9 | 7 |
| insert_011_Bootstrap1 | 0 | 14 |
| insert_012_Modswitch | 14 | 9 |
| insert_013_Modswitch | 7 | 5 |
| insert_014_Bootstrap1 | 0 | 14 |
| insert_015_Modswitch | 14 | 5 |
| insert_016_Bootstrap1 | 0 | 14 |
| insert_017_Modswitch | 14 | 8 |
| insert_018_Modswitch | 4 | 2 |
| insert_019_Bootstrap1 | 0 | 14 |
| insert_020_Modswitch | 14 | 7 |
| insert_021_Bootstrap1 | 0 | 14 |
| insert_022_Bootstrap2 | 0 | 13 |
| insert_023_Modswitch | 13 | 12 |
| insert_024_Modswitch | 11 | 9 |
| insert_025_Modswitch | 9 | 2 |

## combined / L_init=2

延迟 71768.2188 ms；#B1=14；#B2=12；depth=88；budget=354；utilization=0.248588。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_attn → Conj_back_X_attn | 4 | B1 → M(6) | insert_000_Bootstrap1, insert_001_Modswitch | 6 |
| X_in_attn → V_Wv_attn | 4 | B1 → M(4) | insert_000_Bootstrap1, insert_002_Modswitch | 4 |
| X_in_attn → Q_Wq_attn | 4 | B1 → M(6) | insert_000_Bootstrap1, insert_001_Modswitch | 6 |
| X_in_attn → K_Wk_attn | 4 | B1 → M(6) | insert_000_Bootstrap1, insert_001_Modswitch | 6 |
| Conj_back_X_attn → X_div2_attn | 8 | ∅ | - | 6 |
| V_Wv_attn → Conj_V_attn | 4 | ∅ | - | 2 |
| Q_Wq_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| K_Wk_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| Conj_V_attn → SV_mul_attn | 2 | ∅ | - | 2 |
| QK_mul_attn → qk_div2_attn | 8 | B2 → M(7) | insert_003_Bootstrap2, insert_004_Modswitch | 7 |
| qk_div2_attn → qk_affine_attn | 8 | ∅ | - | 6 |
| qk_affine_attn → exp_y_attn | 8 | ∅ | - | 5 |
| exp_y_attn → mask_y_attn | 8 | B2 → M(12) | insert_005_Bootstrap2, insert_006_Modswitch | 12 |
| mask_y_attn → iter1_y_sq_attn | 8 | M(10) | insert_007_Modswitch | 10 |
| mask_y_attn → iter1_ylam_attn | 8 | ∅ | - | 11 |
| iter1_y_sq_attn → iter1_sum_s_attn | 8 | ∅ | - | 9 |
| iter1_sum_s_attn → iter1_affine_s_attn | 1 | ∅ | - | 9 |
| iter1_affine_s_attn → iter1_invsqrt_attn | 1 | ∅ | - | 8 |
| iter1_invsqrt_attn → iter1_ylam_attn | 1 | B1 → M(11) | insert_008_Bootstrap1, insert_009_Modswitch | 11 |
| iter1_ylam_attn → iter1_y_sq2_attn | 8 | ∅ | - | 10 |
| iter1_y_sq2_attn → iter2_y_sq_attn | 8 | M(7) | insert_010_Modswitch | 7 |
| iter1_y_sq2_attn → iter2_ylam_attn | 8 | ∅ | - | 9 |
| iter2_y_sq_attn → iter2_sum_s_attn | 8 | ∅ | - | 6 |
| iter2_sum_s_attn → iter2_affine_s_attn | 1 | ∅ | - | 6 |
| iter2_affine_s_attn → iter2_invsqrt_attn | 1 | ∅ | - | 5 |
| iter2_invsqrt_attn → iter2_ylam_attn | 1 | B1 → M(9) | insert_011_Bootstrap1, insert_012_Modswitch | 9 |
| iter2_ylam_attn → iter2_y_sq2_attn | 8 | ∅ | - | 8 |
| iter2_y_sq2_attn → iter3_y_sq_attn | 8 | ∅ | - | 7 |
| iter2_y_sq2_attn → iter3_ylam_attn | 8 | M(5) | insert_013_Modswitch | 5 |
| iter3_y_sq_attn → iter3_sum_s_attn | 8 | ∅ | - | 6 |
| iter3_sum_s_attn → iter3_affine_s_attn | 1 | ∅ | - | 6 |
| iter3_affine_s_attn → iter3_invsqrt_attn | 1 | ∅ | - | 5 |
| iter3_invsqrt_attn → iter3_ylam_attn | 1 | B1 → M(5) | insert_014_Bootstrap1, insert_015_Modswitch | 5 |
| iter3_ylam_attn → iter3_S_attn | 8 | ∅ | - | 4 |
| iter3_S_attn → conj_S_attn | 8 | ∅ | - | 3 |
| conj_S_attn → S_mask_attn | 4 | ∅ | - | 3 |
| S_mask_attn → conj_back_S_attn | 64 | ∅ | - | 2 |
| conj_back_S_attn → SV_mul_attn | 128 | ∅ | - | 2 |
| SV_mul_attn → rotate_SV_attn | 2 | B1 → M(8) | insert_016_Bootstrap1, insert_017_Modswitch | 8 |
| rotate_SV_attn → x_SV_Wo_attn | 32 | ∅ | - | 8 |
| x_SV_Wo_attn → x_mask_attn | 8 | ∅ | - | 6 |
| x_mask_attn → add_out_attn | 8 | ∅ | - | 5 |
| X_div2_attn → add_out_attn | 8 | ∅ | - | 5 |
| add_out_attn → x_mask2_attn | 8 | ∅ | - | 5 |
| x_mask2_attn → sum_mu_attn | 8 | ∅ | - | 4 |
| x_mask2_attn → add_z_attn | 8 | M(2) | insert_018_Modswitch | 2 |
| sum_mu_attn → mask_mu_attn | 1 | ∅ | - | 4 |
| mask_mu_attn → div_768_attn | 1 | ∅ | - | 3 |
| div_768_attn → add_z_attn | 1 | ∅ | - | 2 |
| add_z_attn → mul_z_sq_attn | 8 | ∅ | - | 2 |
| add_z_attn → mul_z_gamma_attn | 8 | ∅ | - | 2 |
| mul_z_sq_attn → sum_y_attn | 8 | ∅ | - | 1 |
| sum_y_attn → mul_var_attn | 1 | ∅ | - | 1 |
| mul_var_attn → invsqrt_var_attn | 1 | B1 → M(7) | insert_019_Bootstrap1, insert_020_Modswitch | 7 |
| invsqrt_var_attn → mask_lam_attn | 1 | ∅ | - | 2 |
| mask_lam_attn → mul_X_out_attn | 1 | ∅ | - | 1 |
| mul_z_gamma_attn → mul_X_out_attn | 8 | ∅ | - | 1 |
| mul_X_out_attn → X_out_attn | 8 | ∅ | - | 0 |
| X_out_attn → Conj_X_mlp | 8 | ∅ | - | 0 |
| Conj_X_mlp → Mul_mask_mlp | 4 | B1 | insert_021_Bootstrap1 | 14 |
| Mul_mask_mlp → PCMM3_mlp | 64 | ∅ | - | 13 |
| PCMM3_mlp → Mul_affine_mlp | 16 | ∅ | - | 11 |
| Mul_affine_mlp → GELU_mlp | 16 | ∅ | - | 10 |
| GELU_mlp → PCMM4_mlp | 16 | ∅ | - | 2 |
| PCMM4_mlp → Add_res_mlp | 8 | ∅ | - | 0 |
| X_out_attn → Add_res_mlp | 8 | ∅ | - | 0 |
| Add_res_mlp → x_mask2_mlp | 8 | B2 → M(12) | insert_022_Bootstrap2, insert_023_Modswitch | 12 |
| x_mask2_mlp → sum_mu_mlp | 8 | ∅ | - | 11 |
| x_mask2_mlp → add_z_mlp | 8 | M(9) | insert_024_Modswitch | 9 |
| sum_mu_mlp → mask_mu_mlp | 1 | ∅ | - | 11 |
| mask_mu_mlp → div_768_mlp | 1 | ∅ | - | 10 |
| div_768_mlp → add_z_mlp | 1 | ∅ | - | 9 |
| add_z_mlp → mul_z_sq_mlp | 8 | ∅ | - | 9 |
| add_z_mlp → mul_z_gamma_mlp | 8 | M(2) | insert_025_Modswitch | 2 |
| mul_z_sq_mlp → sum_y_mlp | 8 | ∅ | - | 8 |
| sum_y_mlp → mul_var_mlp | 1 | ∅ | - | 8 |
| mul_var_mlp → invsqrt_var_mlp | 1 | ∅ | - | 7 |
| invsqrt_var_mlp → mask_lam_mlp | 1 | ∅ | - | 2 |
| mask_lam_mlp → mul_X_out_mlp | 1 | ∅ | - | 1 |
| mul_z_gamma_mlp → mul_X_out_mlp | 8 | ∅ | - | 1 |
| mul_X_out_mlp → X_out_mlp | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_attn | 2 | 2 |
| Conj_back_X_attn | 6 | 6 |
| X_div2_attn | 6 | 5 |
| V_Wv_attn | 4 | 2 |
| Conj_V_attn | 2 | 2 |
| Q_Wq_attn | 6 | 4 |
| K_Wk_attn | 6 | 4 |
| QK_mul_attn | 4 | 0 |
| qk_div2_attn | 7 | 6 |
| qk_affine_attn | 6 | 5 |
| exp_y_attn | 5 | 0 |
| mask_y_attn | 12 | 11 |
| iter1_y_sq_attn | 10 | 9 |
| iter1_sum_s_attn | 9 | 9 |
| iter1_affine_s_attn | 9 | 8 |
| iter1_invsqrt_attn | 8 | 0 |
| iter1_ylam_attn | 11 | 10 |
| iter1_y_sq2_attn | 10 | 9 |
| iter2_y_sq_attn | 7 | 6 |
| iter2_sum_s_attn | 6 | 6 |
| iter2_affine_s_attn | 6 | 5 |
| iter2_invsqrt_attn | 5 | 0 |
| iter2_ylam_attn | 9 | 8 |
| iter2_y_sq2_attn | 8 | 7 |
| iter3_y_sq_attn | 7 | 6 |
| iter3_sum_s_attn | 6 | 6 |
| iter3_affine_s_attn | 6 | 5 |
| iter3_invsqrt_attn | 5 | 0 |
| iter3_ylam_attn | 5 | 4 |
| iter3_S_attn | 4 | 3 |
| conj_S_attn | 3 | 3 |
| S_mask_attn | 3 | 2 |
| conj_back_S_attn | 2 | 2 |
| SV_mul_attn | 2 | 0 |
| rotate_SV_attn | 8 | 8 |
| x_SV_Wo_attn | 8 | 6 |
| x_mask_attn | 6 | 5 |
| add_out_attn | 5 | 5 |
| x_mask2_attn | 5 | 4 |
| sum_mu_attn | 4 | 4 |
| mask_mu_attn | 4 | 3 |
| div_768_attn | 3 | 2 |
| add_z_attn | 2 | 2 |
| mul_z_sq_attn | 2 | 1 |
| sum_y_attn | 1 | 1 |
| mul_var_attn | 1 | 0 |
| invsqrt_var_attn | 7 | 2 |
| mask_lam_attn | 2 | 1 |
| mul_z_gamma_attn | 2 | 1 |
| mul_X_out_attn | 1 | 0 |
| X_out_attn | 0 | 0 |
| Conj_X_mlp | 0 | 0 |
| Mul_mask_mlp | 14 | 13 |
| PCMM3_mlp | 13 | 11 |
| Mul_affine_mlp | 11 | 10 |
| GELU_mlp | 10 | 2 |
| PCMM4_mlp | 2 | 0 |
| Add_res_mlp | 0 | 0 |
| x_mask2_mlp | 12 | 11 |
| sum_mu_mlp | 11 | 11 |
| mask_mu_mlp | 11 | 10 |
| div_768_mlp | 10 | 9 |
| add_z_mlp | 9 | 9 |
| mul_z_sq_mlp | 9 | 8 |
| sum_y_mlp | 8 | 8 |
| mul_var_mlp | 8 | 7 |
| invsqrt_var_mlp | 7 | 2 |
| mask_lam_mlp | 2 | 1 |
| mul_z_gamma_mlp | 2 | 1 |
| mul_X_out_mlp | 1 | 0 |
| X_out_mlp | 0 | 0 |
| insert_000_Bootstrap1 | 2 | 14 |
| insert_001_Modswitch | 14 | 6 |
| insert_002_Modswitch | 14 | 4 |
| insert_003_Bootstrap2 | 0 | 13 |
| insert_004_Modswitch | 13 | 7 |
| insert_005_Bootstrap2 | 0 | 13 |
| insert_006_Modswitch | 13 | 12 |
| insert_007_Modswitch | 11 | 10 |
| insert_008_Bootstrap1 | 0 | 14 |
| insert_009_Modswitch | 14 | 11 |
| insert_010_Modswitch | 9 | 7 |
| insert_011_Bootstrap1 | 0 | 14 |
| insert_012_Modswitch | 14 | 9 |
| insert_013_Modswitch | 7 | 5 |
| insert_014_Bootstrap1 | 0 | 14 |
| insert_015_Modswitch | 14 | 5 |
| insert_016_Bootstrap1 | 0 | 14 |
| insert_017_Modswitch | 14 | 8 |
| insert_018_Modswitch | 4 | 2 |
| insert_019_Bootstrap1 | 0 | 14 |
| insert_020_Modswitch | 14 | 7 |
| insert_021_Bootstrap1 | 0 | 14 |
| insert_022_Bootstrap2 | 0 | 13 |
| insert_023_Modswitch | 13 | 12 |
| insert_024_Modswitch | 11 | 9 |
| insert_025_Modswitch | 9 | 2 |

## combined / L_init=3

延迟 71768.2188 ms；#B1=14；#B2=12；depth=88；budget=355；utilization=0.247887。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_attn → Conj_back_X_attn | 4 | B1 → M(6) | insert_000_Bootstrap1, insert_001_Modswitch | 6 |
| X_in_attn → V_Wv_attn | 4 | B1 → M(4) | insert_000_Bootstrap1, insert_002_Modswitch | 4 |
| X_in_attn → Q_Wq_attn | 4 | B1 → M(6) | insert_000_Bootstrap1, insert_001_Modswitch | 6 |
| X_in_attn → K_Wk_attn | 4 | B1 → M(6) | insert_000_Bootstrap1, insert_001_Modswitch | 6 |
| Conj_back_X_attn → X_div2_attn | 8 | ∅ | - | 6 |
| V_Wv_attn → Conj_V_attn | 4 | ∅ | - | 2 |
| Q_Wq_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| K_Wk_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| Conj_V_attn → SV_mul_attn | 2 | ∅ | - | 2 |
| QK_mul_attn → qk_div2_attn | 8 | B2 → M(7) | insert_003_Bootstrap2, insert_004_Modswitch | 7 |
| qk_div2_attn → qk_affine_attn | 8 | ∅ | - | 6 |
| qk_affine_attn → exp_y_attn | 8 | ∅ | - | 5 |
| exp_y_attn → mask_y_attn | 8 | B2 → M(12) | insert_005_Bootstrap2, insert_006_Modswitch | 12 |
| mask_y_attn → iter1_y_sq_attn | 8 | M(10) | insert_007_Modswitch | 10 |
| mask_y_attn → iter1_ylam_attn | 8 | ∅ | - | 11 |
| iter1_y_sq_attn → iter1_sum_s_attn | 8 | ∅ | - | 9 |
| iter1_sum_s_attn → iter1_affine_s_attn | 1 | ∅ | - | 9 |
| iter1_affine_s_attn → iter1_invsqrt_attn | 1 | ∅ | - | 8 |
| iter1_invsqrt_attn → iter1_ylam_attn | 1 | B1 → M(11) | insert_008_Bootstrap1, insert_009_Modswitch | 11 |
| iter1_ylam_attn → iter1_y_sq2_attn | 8 | ∅ | - | 10 |
| iter1_y_sq2_attn → iter2_y_sq_attn | 8 | M(7) | insert_010_Modswitch | 7 |
| iter1_y_sq2_attn → iter2_ylam_attn | 8 | ∅ | - | 9 |
| iter2_y_sq_attn → iter2_sum_s_attn | 8 | ∅ | - | 6 |
| iter2_sum_s_attn → iter2_affine_s_attn | 1 | ∅ | - | 6 |
| iter2_affine_s_attn → iter2_invsqrt_attn | 1 | ∅ | - | 5 |
| iter2_invsqrt_attn → iter2_ylam_attn | 1 | B1 → M(9) | insert_011_Bootstrap1, insert_012_Modswitch | 9 |
| iter2_ylam_attn → iter2_y_sq2_attn | 8 | ∅ | - | 8 |
| iter2_y_sq2_attn → iter3_y_sq_attn | 8 | ∅ | - | 7 |
| iter2_y_sq2_attn → iter3_ylam_attn | 8 | M(5) | insert_013_Modswitch | 5 |
| iter3_y_sq_attn → iter3_sum_s_attn | 8 | ∅ | - | 6 |
| iter3_sum_s_attn → iter3_affine_s_attn | 1 | ∅ | - | 6 |
| iter3_affine_s_attn → iter3_invsqrt_attn | 1 | ∅ | - | 5 |
| iter3_invsqrt_attn → iter3_ylam_attn | 1 | B1 → M(5) | insert_014_Bootstrap1, insert_015_Modswitch | 5 |
| iter3_ylam_attn → iter3_S_attn | 8 | ∅ | - | 4 |
| iter3_S_attn → conj_S_attn | 8 | ∅ | - | 3 |
| conj_S_attn → S_mask_attn | 4 | ∅ | - | 3 |
| S_mask_attn → conj_back_S_attn | 64 | ∅ | - | 2 |
| conj_back_S_attn → SV_mul_attn | 128 | ∅ | - | 2 |
| SV_mul_attn → rotate_SV_attn | 2 | B1 → M(8) | insert_016_Bootstrap1, insert_017_Modswitch | 8 |
| rotate_SV_attn → x_SV_Wo_attn | 32 | ∅ | - | 8 |
| x_SV_Wo_attn → x_mask_attn | 8 | ∅ | - | 6 |
| x_mask_attn → add_out_attn | 8 | ∅ | - | 5 |
| X_div2_attn → add_out_attn | 8 | ∅ | - | 5 |
| add_out_attn → x_mask2_attn | 8 | ∅ | - | 5 |
| x_mask2_attn → sum_mu_attn | 8 | ∅ | - | 4 |
| x_mask2_attn → add_z_attn | 8 | M(2) | insert_018_Modswitch | 2 |
| sum_mu_attn → mask_mu_attn | 1 | ∅ | - | 4 |
| mask_mu_attn → div_768_attn | 1 | ∅ | - | 3 |
| div_768_attn → add_z_attn | 1 | ∅ | - | 2 |
| add_z_attn → mul_z_sq_attn | 8 | ∅ | - | 2 |
| add_z_attn → mul_z_gamma_attn | 8 | ∅ | - | 2 |
| mul_z_sq_attn → sum_y_attn | 8 | ∅ | - | 1 |
| sum_y_attn → mul_var_attn | 1 | ∅ | - | 1 |
| mul_var_attn → invsqrt_var_attn | 1 | B1 → M(7) | insert_019_Bootstrap1, insert_020_Modswitch | 7 |
| invsqrt_var_attn → mask_lam_attn | 1 | ∅ | - | 2 |
| mask_lam_attn → mul_X_out_attn | 1 | ∅ | - | 1 |
| mul_z_gamma_attn → mul_X_out_attn | 8 | ∅ | - | 1 |
| mul_X_out_attn → X_out_attn | 8 | ∅ | - | 0 |
| X_out_attn → Conj_X_mlp | 8 | ∅ | - | 0 |
| Conj_X_mlp → Mul_mask_mlp | 4 | B1 | insert_021_Bootstrap1 | 14 |
| Mul_mask_mlp → PCMM3_mlp | 64 | ∅ | - | 13 |
| PCMM3_mlp → Mul_affine_mlp | 16 | ∅ | - | 11 |
| Mul_affine_mlp → GELU_mlp | 16 | ∅ | - | 10 |
| GELU_mlp → PCMM4_mlp | 16 | ∅ | - | 2 |
| PCMM4_mlp → Add_res_mlp | 8 | ∅ | - | 0 |
| X_out_attn → Add_res_mlp | 8 | ∅ | - | 0 |
| Add_res_mlp → x_mask2_mlp | 8 | B2 → M(12) | insert_022_Bootstrap2, insert_023_Modswitch | 12 |
| x_mask2_mlp → sum_mu_mlp | 8 | ∅ | - | 11 |
| x_mask2_mlp → add_z_mlp | 8 | M(9) | insert_024_Modswitch | 9 |
| sum_mu_mlp → mask_mu_mlp | 1 | ∅ | - | 11 |
| mask_mu_mlp → div_768_mlp | 1 | ∅ | - | 10 |
| div_768_mlp → add_z_mlp | 1 | ∅ | - | 9 |
| add_z_mlp → mul_z_sq_mlp | 8 | ∅ | - | 9 |
| add_z_mlp → mul_z_gamma_mlp | 8 | M(2) | insert_025_Modswitch | 2 |
| mul_z_sq_mlp → sum_y_mlp | 8 | ∅ | - | 8 |
| sum_y_mlp → mul_var_mlp | 1 | ∅ | - | 8 |
| mul_var_mlp → invsqrt_var_mlp | 1 | ∅ | - | 7 |
| invsqrt_var_mlp → mask_lam_mlp | 1 | ∅ | - | 2 |
| mask_lam_mlp → mul_X_out_mlp | 1 | ∅ | - | 1 |
| mul_z_gamma_mlp → mul_X_out_mlp | 8 | ∅ | - | 1 |
| mul_X_out_mlp → X_out_mlp | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_attn | 3 | 3 |
| Conj_back_X_attn | 6 | 6 |
| X_div2_attn | 6 | 5 |
| V_Wv_attn | 4 | 2 |
| Conj_V_attn | 2 | 2 |
| Q_Wq_attn | 6 | 4 |
| K_Wk_attn | 6 | 4 |
| QK_mul_attn | 4 | 0 |
| qk_div2_attn | 7 | 6 |
| qk_affine_attn | 6 | 5 |
| exp_y_attn | 5 | 0 |
| mask_y_attn | 12 | 11 |
| iter1_y_sq_attn | 10 | 9 |
| iter1_sum_s_attn | 9 | 9 |
| iter1_affine_s_attn | 9 | 8 |
| iter1_invsqrt_attn | 8 | 0 |
| iter1_ylam_attn | 11 | 10 |
| iter1_y_sq2_attn | 10 | 9 |
| iter2_y_sq_attn | 7 | 6 |
| iter2_sum_s_attn | 6 | 6 |
| iter2_affine_s_attn | 6 | 5 |
| iter2_invsqrt_attn | 5 | 0 |
| iter2_ylam_attn | 9 | 8 |
| iter2_y_sq2_attn | 8 | 7 |
| iter3_y_sq_attn | 7 | 6 |
| iter3_sum_s_attn | 6 | 6 |
| iter3_affine_s_attn | 6 | 5 |
| iter3_invsqrt_attn | 5 | 0 |
| iter3_ylam_attn | 5 | 4 |
| iter3_S_attn | 4 | 3 |
| conj_S_attn | 3 | 3 |
| S_mask_attn | 3 | 2 |
| conj_back_S_attn | 2 | 2 |
| SV_mul_attn | 2 | 0 |
| rotate_SV_attn | 8 | 8 |
| x_SV_Wo_attn | 8 | 6 |
| x_mask_attn | 6 | 5 |
| add_out_attn | 5 | 5 |
| x_mask2_attn | 5 | 4 |
| sum_mu_attn | 4 | 4 |
| mask_mu_attn | 4 | 3 |
| div_768_attn | 3 | 2 |
| add_z_attn | 2 | 2 |
| mul_z_sq_attn | 2 | 1 |
| sum_y_attn | 1 | 1 |
| mul_var_attn | 1 | 0 |
| invsqrt_var_attn | 7 | 2 |
| mask_lam_attn | 2 | 1 |
| mul_z_gamma_attn | 2 | 1 |
| mul_X_out_attn | 1 | 0 |
| X_out_attn | 0 | 0 |
| Conj_X_mlp | 0 | 0 |
| Mul_mask_mlp | 14 | 13 |
| PCMM3_mlp | 13 | 11 |
| Mul_affine_mlp | 11 | 10 |
| GELU_mlp | 10 | 2 |
| PCMM4_mlp | 2 | 0 |
| Add_res_mlp | 0 | 0 |
| x_mask2_mlp | 12 | 11 |
| sum_mu_mlp | 11 | 11 |
| mask_mu_mlp | 11 | 10 |
| div_768_mlp | 10 | 9 |
| add_z_mlp | 9 | 9 |
| mul_z_sq_mlp | 9 | 8 |
| sum_y_mlp | 8 | 8 |
| mul_var_mlp | 8 | 7 |
| invsqrt_var_mlp | 7 | 2 |
| mask_lam_mlp | 2 | 1 |
| mul_z_gamma_mlp | 2 | 1 |
| mul_X_out_mlp | 1 | 0 |
| X_out_mlp | 0 | 0 |
| insert_000_Bootstrap1 | 3 | 14 |
| insert_001_Modswitch | 14 | 6 |
| insert_002_Modswitch | 14 | 4 |
| insert_003_Bootstrap2 | 0 | 13 |
| insert_004_Modswitch | 13 | 7 |
| insert_005_Bootstrap2 | 0 | 13 |
| insert_006_Modswitch | 13 | 12 |
| insert_007_Modswitch | 11 | 10 |
| insert_008_Bootstrap1 | 0 | 14 |
| insert_009_Modswitch | 14 | 11 |
| insert_010_Modswitch | 9 | 7 |
| insert_011_Bootstrap1 | 0 | 14 |
| insert_012_Modswitch | 14 | 9 |
| insert_013_Modswitch | 7 | 5 |
| insert_014_Bootstrap1 | 0 | 14 |
| insert_015_Modswitch | 14 | 5 |
| insert_016_Bootstrap1 | 0 | 14 |
| insert_017_Modswitch | 14 | 8 |
| insert_018_Modswitch | 4 | 2 |
| insert_019_Bootstrap1 | 0 | 14 |
| insert_020_Modswitch | 14 | 7 |
| insert_021_Bootstrap1 | 0 | 14 |
| insert_022_Bootstrap2 | 0 | 13 |
| insert_023_Modswitch | 13 | 12 |
| insert_024_Modswitch | 11 | 9 |
| insert_025_Modswitch | 9 | 2 |

## combined / L_init=4

延迟 71768.2188 ms；#B1=14；#B2=12；depth=88；budget=356；utilization=0.247191。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_attn → Conj_back_X_attn | 4 | B1 → M(6) | insert_000_Bootstrap1, insert_001_Modswitch | 6 |
| X_in_attn → V_Wv_attn | 4 | B1 → M(4) | insert_000_Bootstrap1, insert_002_Modswitch | 4 |
| X_in_attn → Q_Wq_attn | 4 | B1 → M(6) | insert_000_Bootstrap1, insert_001_Modswitch | 6 |
| X_in_attn → K_Wk_attn | 4 | B1 → M(6) | insert_000_Bootstrap1, insert_001_Modswitch | 6 |
| Conj_back_X_attn → X_div2_attn | 8 | ∅ | - | 6 |
| V_Wv_attn → Conj_V_attn | 4 | ∅ | - | 2 |
| Q_Wq_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| K_Wk_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| Conj_V_attn → SV_mul_attn | 2 | ∅ | - | 2 |
| QK_mul_attn → qk_div2_attn | 8 | B2 → M(7) | insert_003_Bootstrap2, insert_004_Modswitch | 7 |
| qk_div2_attn → qk_affine_attn | 8 | ∅ | - | 6 |
| qk_affine_attn → exp_y_attn | 8 | ∅ | - | 5 |
| exp_y_attn → mask_y_attn | 8 | B2 → M(12) | insert_005_Bootstrap2, insert_006_Modswitch | 12 |
| mask_y_attn → iter1_y_sq_attn | 8 | M(10) | insert_007_Modswitch | 10 |
| mask_y_attn → iter1_ylam_attn | 8 | ∅ | - | 11 |
| iter1_y_sq_attn → iter1_sum_s_attn | 8 | ∅ | - | 9 |
| iter1_sum_s_attn → iter1_affine_s_attn | 1 | ∅ | - | 9 |
| iter1_affine_s_attn → iter1_invsqrt_attn | 1 | ∅ | - | 8 |
| iter1_invsqrt_attn → iter1_ylam_attn | 1 | B1 → M(11) | insert_008_Bootstrap1, insert_009_Modswitch | 11 |
| iter1_ylam_attn → iter1_y_sq2_attn | 8 | ∅ | - | 10 |
| iter1_y_sq2_attn → iter2_y_sq_attn | 8 | M(7) | insert_010_Modswitch | 7 |
| iter1_y_sq2_attn → iter2_ylam_attn | 8 | ∅ | - | 9 |
| iter2_y_sq_attn → iter2_sum_s_attn | 8 | ∅ | - | 6 |
| iter2_sum_s_attn → iter2_affine_s_attn | 1 | ∅ | - | 6 |
| iter2_affine_s_attn → iter2_invsqrt_attn | 1 | ∅ | - | 5 |
| iter2_invsqrt_attn → iter2_ylam_attn | 1 | B1 → M(9) | insert_011_Bootstrap1, insert_012_Modswitch | 9 |
| iter2_ylam_attn → iter2_y_sq2_attn | 8 | ∅ | - | 8 |
| iter2_y_sq2_attn → iter3_y_sq_attn | 8 | ∅ | - | 7 |
| iter2_y_sq2_attn → iter3_ylam_attn | 8 | M(5) | insert_013_Modswitch | 5 |
| iter3_y_sq_attn → iter3_sum_s_attn | 8 | ∅ | - | 6 |
| iter3_sum_s_attn → iter3_affine_s_attn | 1 | ∅ | - | 6 |
| iter3_affine_s_attn → iter3_invsqrt_attn | 1 | ∅ | - | 5 |
| iter3_invsqrt_attn → iter3_ylam_attn | 1 | B1 → M(5) | insert_014_Bootstrap1, insert_015_Modswitch | 5 |
| iter3_ylam_attn → iter3_S_attn | 8 | ∅ | - | 4 |
| iter3_S_attn → conj_S_attn | 8 | ∅ | - | 3 |
| conj_S_attn → S_mask_attn | 4 | ∅ | - | 3 |
| S_mask_attn → conj_back_S_attn | 64 | ∅ | - | 2 |
| conj_back_S_attn → SV_mul_attn | 128 | ∅ | - | 2 |
| SV_mul_attn → rotate_SV_attn | 2 | B1 → M(8) | insert_016_Bootstrap1, insert_017_Modswitch | 8 |
| rotate_SV_attn → x_SV_Wo_attn | 32 | ∅ | - | 8 |
| x_SV_Wo_attn → x_mask_attn | 8 | ∅ | - | 6 |
| x_mask_attn → add_out_attn | 8 | ∅ | - | 5 |
| X_div2_attn → add_out_attn | 8 | ∅ | - | 5 |
| add_out_attn → x_mask2_attn | 8 | ∅ | - | 5 |
| x_mask2_attn → sum_mu_attn | 8 | ∅ | - | 4 |
| x_mask2_attn → add_z_attn | 8 | M(2) | insert_018_Modswitch | 2 |
| sum_mu_attn → mask_mu_attn | 1 | ∅ | - | 4 |
| mask_mu_attn → div_768_attn | 1 | ∅ | - | 3 |
| div_768_attn → add_z_attn | 1 | ∅ | - | 2 |
| add_z_attn → mul_z_sq_attn | 8 | ∅ | - | 2 |
| add_z_attn → mul_z_gamma_attn | 8 | ∅ | - | 2 |
| mul_z_sq_attn → sum_y_attn | 8 | ∅ | - | 1 |
| sum_y_attn → mul_var_attn | 1 | ∅ | - | 1 |
| mul_var_attn → invsqrt_var_attn | 1 | B1 → M(7) | insert_019_Bootstrap1, insert_020_Modswitch | 7 |
| invsqrt_var_attn → mask_lam_attn | 1 | ∅ | - | 2 |
| mask_lam_attn → mul_X_out_attn | 1 | ∅ | - | 1 |
| mul_z_gamma_attn → mul_X_out_attn | 8 | ∅ | - | 1 |
| mul_X_out_attn → X_out_attn | 8 | ∅ | - | 0 |
| X_out_attn → Conj_X_mlp | 8 | ∅ | - | 0 |
| Conj_X_mlp → Mul_mask_mlp | 4 | B1 | insert_021_Bootstrap1 | 14 |
| Mul_mask_mlp → PCMM3_mlp | 64 | ∅ | - | 13 |
| PCMM3_mlp → Mul_affine_mlp | 16 | ∅ | - | 11 |
| Mul_affine_mlp → GELU_mlp | 16 | ∅ | - | 10 |
| GELU_mlp → PCMM4_mlp | 16 | ∅ | - | 2 |
| PCMM4_mlp → Add_res_mlp | 8 | ∅ | - | 0 |
| X_out_attn → Add_res_mlp | 8 | ∅ | - | 0 |
| Add_res_mlp → x_mask2_mlp | 8 | B2 → M(12) | insert_022_Bootstrap2, insert_023_Modswitch | 12 |
| x_mask2_mlp → sum_mu_mlp | 8 | ∅ | - | 11 |
| x_mask2_mlp → add_z_mlp | 8 | M(9) | insert_024_Modswitch | 9 |
| sum_mu_mlp → mask_mu_mlp | 1 | ∅ | - | 11 |
| mask_mu_mlp → div_768_mlp | 1 | ∅ | - | 10 |
| div_768_mlp → add_z_mlp | 1 | ∅ | - | 9 |
| add_z_mlp → mul_z_sq_mlp | 8 | ∅ | - | 9 |
| add_z_mlp → mul_z_gamma_mlp | 8 | M(2) | insert_025_Modswitch | 2 |
| mul_z_sq_mlp → sum_y_mlp | 8 | ∅ | - | 8 |
| sum_y_mlp → mul_var_mlp | 1 | ∅ | - | 8 |
| mul_var_mlp → invsqrt_var_mlp | 1 | ∅ | - | 7 |
| invsqrt_var_mlp → mask_lam_mlp | 1 | ∅ | - | 2 |
| mask_lam_mlp → mul_X_out_mlp | 1 | ∅ | - | 1 |
| mul_z_gamma_mlp → mul_X_out_mlp | 8 | ∅ | - | 1 |
| mul_X_out_mlp → X_out_mlp | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_attn | 4 | 4 |
| Conj_back_X_attn | 6 | 6 |
| X_div2_attn | 6 | 5 |
| V_Wv_attn | 4 | 2 |
| Conj_V_attn | 2 | 2 |
| Q_Wq_attn | 6 | 4 |
| K_Wk_attn | 6 | 4 |
| QK_mul_attn | 4 | 0 |
| qk_div2_attn | 7 | 6 |
| qk_affine_attn | 6 | 5 |
| exp_y_attn | 5 | 0 |
| mask_y_attn | 12 | 11 |
| iter1_y_sq_attn | 10 | 9 |
| iter1_sum_s_attn | 9 | 9 |
| iter1_affine_s_attn | 9 | 8 |
| iter1_invsqrt_attn | 8 | 0 |
| iter1_ylam_attn | 11 | 10 |
| iter1_y_sq2_attn | 10 | 9 |
| iter2_y_sq_attn | 7 | 6 |
| iter2_sum_s_attn | 6 | 6 |
| iter2_affine_s_attn | 6 | 5 |
| iter2_invsqrt_attn | 5 | 0 |
| iter2_ylam_attn | 9 | 8 |
| iter2_y_sq2_attn | 8 | 7 |
| iter3_y_sq_attn | 7 | 6 |
| iter3_sum_s_attn | 6 | 6 |
| iter3_affine_s_attn | 6 | 5 |
| iter3_invsqrt_attn | 5 | 0 |
| iter3_ylam_attn | 5 | 4 |
| iter3_S_attn | 4 | 3 |
| conj_S_attn | 3 | 3 |
| S_mask_attn | 3 | 2 |
| conj_back_S_attn | 2 | 2 |
| SV_mul_attn | 2 | 0 |
| rotate_SV_attn | 8 | 8 |
| x_SV_Wo_attn | 8 | 6 |
| x_mask_attn | 6 | 5 |
| add_out_attn | 5 | 5 |
| x_mask2_attn | 5 | 4 |
| sum_mu_attn | 4 | 4 |
| mask_mu_attn | 4 | 3 |
| div_768_attn | 3 | 2 |
| add_z_attn | 2 | 2 |
| mul_z_sq_attn | 2 | 1 |
| sum_y_attn | 1 | 1 |
| mul_var_attn | 1 | 0 |
| invsqrt_var_attn | 7 | 2 |
| mask_lam_attn | 2 | 1 |
| mul_z_gamma_attn | 2 | 1 |
| mul_X_out_attn | 1 | 0 |
| X_out_attn | 0 | 0 |
| Conj_X_mlp | 0 | 0 |
| Mul_mask_mlp | 14 | 13 |
| PCMM3_mlp | 13 | 11 |
| Mul_affine_mlp | 11 | 10 |
| GELU_mlp | 10 | 2 |
| PCMM4_mlp | 2 | 0 |
| Add_res_mlp | 0 | 0 |
| x_mask2_mlp | 12 | 11 |
| sum_mu_mlp | 11 | 11 |
| mask_mu_mlp | 11 | 10 |
| div_768_mlp | 10 | 9 |
| add_z_mlp | 9 | 9 |
| mul_z_sq_mlp | 9 | 8 |
| sum_y_mlp | 8 | 8 |
| mul_var_mlp | 8 | 7 |
| invsqrt_var_mlp | 7 | 2 |
| mask_lam_mlp | 2 | 1 |
| mul_z_gamma_mlp | 2 | 1 |
| mul_X_out_mlp | 1 | 0 |
| X_out_mlp | 0 | 0 |
| insert_000_Bootstrap1 | 4 | 14 |
| insert_001_Modswitch | 14 | 6 |
| insert_002_Modswitch | 14 | 4 |
| insert_003_Bootstrap2 | 0 | 13 |
| insert_004_Modswitch | 13 | 7 |
| insert_005_Bootstrap2 | 0 | 13 |
| insert_006_Modswitch | 13 | 12 |
| insert_007_Modswitch | 11 | 10 |
| insert_008_Bootstrap1 | 0 | 14 |
| insert_009_Modswitch | 14 | 11 |
| insert_010_Modswitch | 9 | 7 |
| insert_011_Bootstrap1 | 0 | 14 |
| insert_012_Modswitch | 14 | 9 |
| insert_013_Modswitch | 7 | 5 |
| insert_014_Bootstrap1 | 0 | 14 |
| insert_015_Modswitch | 14 | 5 |
| insert_016_Bootstrap1 | 0 | 14 |
| insert_017_Modswitch | 14 | 8 |
| insert_018_Modswitch | 4 | 2 |
| insert_019_Bootstrap1 | 0 | 14 |
| insert_020_Modswitch | 14 | 7 |
| insert_021_Bootstrap1 | 0 | 14 |
| insert_022_Bootstrap2 | 0 | 13 |
| insert_023_Modswitch | 13 | 12 |
| insert_024_Modswitch | 11 | 9 |
| insert_025_Modswitch | 9 | 2 |

## combined / L_init=5

延迟 71768.2188 ms；#B1=14；#B2=12；depth=88；budget=357；utilization=0.246499。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_attn → Conj_back_X_attn | 4 | B1 → M(6) | insert_000_Bootstrap1, insert_001_Modswitch | 6 |
| X_in_attn → V_Wv_attn | 4 | M(4) | insert_002_Modswitch | 4 |
| X_in_attn → Q_Wq_attn | 4 | B1 → M(6) | insert_000_Bootstrap1, insert_001_Modswitch | 6 |
| X_in_attn → K_Wk_attn | 4 | B1 → M(6) | insert_000_Bootstrap1, insert_001_Modswitch | 6 |
| Conj_back_X_attn → X_div2_attn | 8 | ∅ | - | 6 |
| V_Wv_attn → Conj_V_attn | 4 | ∅ | - | 2 |
| Q_Wq_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| K_Wk_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| Conj_V_attn → SV_mul_attn | 2 | ∅ | - | 2 |
| QK_mul_attn → qk_div2_attn | 8 | B2 → M(7) | insert_003_Bootstrap2, insert_004_Modswitch | 7 |
| qk_div2_attn → qk_affine_attn | 8 | ∅ | - | 6 |
| qk_affine_attn → exp_y_attn | 8 | ∅ | - | 5 |
| exp_y_attn → mask_y_attn | 8 | B2 → M(12) | insert_005_Bootstrap2, insert_006_Modswitch | 12 |
| mask_y_attn → iter1_y_sq_attn | 8 | M(10) | insert_007_Modswitch | 10 |
| mask_y_attn → iter1_ylam_attn | 8 | ∅ | - | 11 |
| iter1_y_sq_attn → iter1_sum_s_attn | 8 | ∅ | - | 9 |
| iter1_sum_s_attn → iter1_affine_s_attn | 1 | ∅ | - | 9 |
| iter1_affine_s_attn → iter1_invsqrt_attn | 1 | ∅ | - | 8 |
| iter1_invsqrt_attn → iter1_ylam_attn | 1 | B1 → M(11) | insert_008_Bootstrap1, insert_009_Modswitch | 11 |
| iter1_ylam_attn → iter1_y_sq2_attn | 8 | ∅ | - | 10 |
| iter1_y_sq2_attn → iter2_y_sq_attn | 8 | M(7) | insert_010_Modswitch | 7 |
| iter1_y_sq2_attn → iter2_ylam_attn | 8 | ∅ | - | 9 |
| iter2_y_sq_attn → iter2_sum_s_attn | 8 | ∅ | - | 6 |
| iter2_sum_s_attn → iter2_affine_s_attn | 1 | ∅ | - | 6 |
| iter2_affine_s_attn → iter2_invsqrt_attn | 1 | ∅ | - | 5 |
| iter2_invsqrt_attn → iter2_ylam_attn | 1 | B1 → M(9) | insert_011_Bootstrap1, insert_012_Modswitch | 9 |
| iter2_ylam_attn → iter2_y_sq2_attn | 8 | ∅ | - | 8 |
| iter2_y_sq2_attn → iter3_y_sq_attn | 8 | ∅ | - | 7 |
| iter2_y_sq2_attn → iter3_ylam_attn | 8 | M(5) | insert_013_Modswitch | 5 |
| iter3_y_sq_attn → iter3_sum_s_attn | 8 | ∅ | - | 6 |
| iter3_sum_s_attn → iter3_affine_s_attn | 1 | ∅ | - | 6 |
| iter3_affine_s_attn → iter3_invsqrt_attn | 1 | ∅ | - | 5 |
| iter3_invsqrt_attn → iter3_ylam_attn | 1 | B1 → M(5) | insert_014_Bootstrap1, insert_015_Modswitch | 5 |
| iter3_ylam_attn → iter3_S_attn | 8 | ∅ | - | 4 |
| iter3_S_attn → conj_S_attn | 8 | ∅ | - | 3 |
| conj_S_attn → S_mask_attn | 4 | ∅ | - | 3 |
| S_mask_attn → conj_back_S_attn | 64 | ∅ | - | 2 |
| conj_back_S_attn → SV_mul_attn | 128 | ∅ | - | 2 |
| SV_mul_attn → rotate_SV_attn | 2 | B1 → M(8) | insert_016_Bootstrap1, insert_017_Modswitch | 8 |
| rotate_SV_attn → x_SV_Wo_attn | 32 | ∅ | - | 8 |
| x_SV_Wo_attn → x_mask_attn | 8 | ∅ | - | 6 |
| x_mask_attn → add_out_attn | 8 | ∅ | - | 5 |
| X_div2_attn → add_out_attn | 8 | ∅ | - | 5 |
| add_out_attn → x_mask2_attn | 8 | ∅ | - | 5 |
| x_mask2_attn → sum_mu_attn | 8 | ∅ | - | 4 |
| x_mask2_attn → add_z_attn | 8 | M(2) | insert_018_Modswitch | 2 |
| sum_mu_attn → mask_mu_attn | 1 | ∅ | - | 4 |
| mask_mu_attn → div_768_attn | 1 | ∅ | - | 3 |
| div_768_attn → add_z_attn | 1 | ∅ | - | 2 |
| add_z_attn → mul_z_sq_attn | 8 | ∅ | - | 2 |
| add_z_attn → mul_z_gamma_attn | 8 | ∅ | - | 2 |
| mul_z_sq_attn → sum_y_attn | 8 | ∅ | - | 1 |
| sum_y_attn → mul_var_attn | 1 | ∅ | - | 1 |
| mul_var_attn → invsqrt_var_attn | 1 | B1 → M(7) | insert_019_Bootstrap1, insert_020_Modswitch | 7 |
| invsqrt_var_attn → mask_lam_attn | 1 | ∅ | - | 2 |
| mask_lam_attn → mul_X_out_attn | 1 | ∅ | - | 1 |
| mul_z_gamma_attn → mul_X_out_attn | 8 | ∅ | - | 1 |
| mul_X_out_attn → X_out_attn | 8 | ∅ | - | 0 |
| X_out_attn → Conj_X_mlp | 8 | ∅ | - | 0 |
| Conj_X_mlp → Mul_mask_mlp | 4 | B1 | insert_021_Bootstrap1 | 14 |
| Mul_mask_mlp → PCMM3_mlp | 64 | ∅ | - | 13 |
| PCMM3_mlp → Mul_affine_mlp | 16 | ∅ | - | 11 |
| Mul_affine_mlp → GELU_mlp | 16 | ∅ | - | 10 |
| GELU_mlp → PCMM4_mlp | 16 | ∅ | - | 2 |
| PCMM4_mlp → Add_res_mlp | 8 | ∅ | - | 0 |
| X_out_attn → Add_res_mlp | 8 | ∅ | - | 0 |
| Add_res_mlp → x_mask2_mlp | 8 | B2 → M(12) | insert_022_Bootstrap2, insert_023_Modswitch | 12 |
| x_mask2_mlp → sum_mu_mlp | 8 | ∅ | - | 11 |
| x_mask2_mlp → add_z_mlp | 8 | M(9) | insert_024_Modswitch | 9 |
| sum_mu_mlp → mask_mu_mlp | 1 | ∅ | - | 11 |
| mask_mu_mlp → div_768_mlp | 1 | ∅ | - | 10 |
| div_768_mlp → add_z_mlp | 1 | ∅ | - | 9 |
| add_z_mlp → mul_z_sq_mlp | 8 | ∅ | - | 9 |
| add_z_mlp → mul_z_gamma_mlp | 8 | M(2) | insert_025_Modswitch | 2 |
| mul_z_sq_mlp → sum_y_mlp | 8 | ∅ | - | 8 |
| sum_y_mlp → mul_var_mlp | 1 | ∅ | - | 8 |
| mul_var_mlp → invsqrt_var_mlp | 1 | ∅ | - | 7 |
| invsqrt_var_mlp → mask_lam_mlp | 1 | ∅ | - | 2 |
| mask_lam_mlp → mul_X_out_mlp | 1 | ∅ | - | 1 |
| mul_z_gamma_mlp → mul_X_out_mlp | 8 | ∅ | - | 1 |
| mul_X_out_mlp → X_out_mlp | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_attn | 5 | 5 |
| Conj_back_X_attn | 6 | 6 |
| X_div2_attn | 6 | 5 |
| V_Wv_attn | 4 | 2 |
| Conj_V_attn | 2 | 2 |
| Q_Wq_attn | 6 | 4 |
| K_Wk_attn | 6 | 4 |
| QK_mul_attn | 4 | 0 |
| qk_div2_attn | 7 | 6 |
| qk_affine_attn | 6 | 5 |
| exp_y_attn | 5 | 0 |
| mask_y_attn | 12 | 11 |
| iter1_y_sq_attn | 10 | 9 |
| iter1_sum_s_attn | 9 | 9 |
| iter1_affine_s_attn | 9 | 8 |
| iter1_invsqrt_attn | 8 | 0 |
| iter1_ylam_attn | 11 | 10 |
| iter1_y_sq2_attn | 10 | 9 |
| iter2_y_sq_attn | 7 | 6 |
| iter2_sum_s_attn | 6 | 6 |
| iter2_affine_s_attn | 6 | 5 |
| iter2_invsqrt_attn | 5 | 0 |
| iter2_ylam_attn | 9 | 8 |
| iter2_y_sq2_attn | 8 | 7 |
| iter3_y_sq_attn | 7 | 6 |
| iter3_sum_s_attn | 6 | 6 |
| iter3_affine_s_attn | 6 | 5 |
| iter3_invsqrt_attn | 5 | 0 |
| iter3_ylam_attn | 5 | 4 |
| iter3_S_attn | 4 | 3 |
| conj_S_attn | 3 | 3 |
| S_mask_attn | 3 | 2 |
| conj_back_S_attn | 2 | 2 |
| SV_mul_attn | 2 | 0 |
| rotate_SV_attn | 8 | 8 |
| x_SV_Wo_attn | 8 | 6 |
| x_mask_attn | 6 | 5 |
| add_out_attn | 5 | 5 |
| x_mask2_attn | 5 | 4 |
| sum_mu_attn | 4 | 4 |
| mask_mu_attn | 4 | 3 |
| div_768_attn | 3 | 2 |
| add_z_attn | 2 | 2 |
| mul_z_sq_attn | 2 | 1 |
| sum_y_attn | 1 | 1 |
| mul_var_attn | 1 | 0 |
| invsqrt_var_attn | 7 | 2 |
| mask_lam_attn | 2 | 1 |
| mul_z_gamma_attn | 2 | 1 |
| mul_X_out_attn | 1 | 0 |
| X_out_attn | 0 | 0 |
| Conj_X_mlp | 0 | 0 |
| Mul_mask_mlp | 14 | 13 |
| PCMM3_mlp | 13 | 11 |
| Mul_affine_mlp | 11 | 10 |
| GELU_mlp | 10 | 2 |
| PCMM4_mlp | 2 | 0 |
| Add_res_mlp | 0 | 0 |
| x_mask2_mlp | 12 | 11 |
| sum_mu_mlp | 11 | 11 |
| mask_mu_mlp | 11 | 10 |
| div_768_mlp | 10 | 9 |
| add_z_mlp | 9 | 9 |
| mul_z_sq_mlp | 9 | 8 |
| sum_y_mlp | 8 | 8 |
| mul_var_mlp | 8 | 7 |
| invsqrt_var_mlp | 7 | 2 |
| mask_lam_mlp | 2 | 1 |
| mul_z_gamma_mlp | 2 | 1 |
| mul_X_out_mlp | 1 | 0 |
| X_out_mlp | 0 | 0 |
| insert_000_Bootstrap1 | 5 | 14 |
| insert_001_Modswitch | 14 | 6 |
| insert_002_Modswitch | 5 | 4 |
| insert_003_Bootstrap2 | 0 | 13 |
| insert_004_Modswitch | 13 | 7 |
| insert_005_Bootstrap2 | 0 | 13 |
| insert_006_Modswitch | 13 | 12 |
| insert_007_Modswitch | 11 | 10 |
| insert_008_Bootstrap1 | 0 | 14 |
| insert_009_Modswitch | 14 | 11 |
| insert_010_Modswitch | 9 | 7 |
| insert_011_Bootstrap1 | 0 | 14 |
| insert_012_Modswitch | 14 | 9 |
| insert_013_Modswitch | 7 | 5 |
| insert_014_Bootstrap1 | 0 | 14 |
| insert_015_Modswitch | 14 | 5 |
| insert_016_Bootstrap1 | 0 | 14 |
| insert_017_Modswitch | 14 | 8 |
| insert_018_Modswitch | 4 | 2 |
| insert_019_Bootstrap1 | 0 | 14 |
| insert_020_Modswitch | 14 | 7 |
| insert_021_Bootstrap1 | 0 | 14 |
| insert_022_Bootstrap2 | 0 | 13 |
| insert_023_Modswitch | 13 | 12 |
| insert_024_Modswitch | 11 | 9 |
| insert_025_Modswitch | 9 | 2 |

## combined / L_init=6

延迟 67607.6188 ms；#B1=10；#B2=12；depth=88；budget=302；utilization=0.291391。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_attn → Conj_back_X_attn | 4 | ∅ | - | 6 |
| X_in_attn → V_Wv_attn | 4 | M(4) | insert_000_Modswitch | 4 |
| X_in_attn → Q_Wq_attn | 4 | ∅ | - | 6 |
| X_in_attn → K_Wk_attn | 4 | ∅ | - | 6 |
| Conj_back_X_attn → X_div2_attn | 8 | ∅ | - | 6 |
| V_Wv_attn → Conj_V_attn | 4 | ∅ | - | 2 |
| Q_Wq_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| K_Wk_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| Conj_V_attn → SV_mul_attn | 2 | ∅ | - | 2 |
| QK_mul_attn → qk_div2_attn | 8 | B2 → M(7) | insert_001_Bootstrap2, insert_002_Modswitch | 7 |
| qk_div2_attn → qk_affine_attn | 8 | ∅ | - | 6 |
| qk_affine_attn → exp_y_attn | 8 | ∅ | - | 5 |
| exp_y_attn → mask_y_attn | 8 | B2 → M(12) | insert_003_Bootstrap2, insert_004_Modswitch | 12 |
| mask_y_attn → iter1_y_sq_attn | 8 | M(10) | insert_005_Modswitch | 10 |
| mask_y_attn → iter1_ylam_attn | 8 | ∅ | - | 11 |
| iter1_y_sq_attn → iter1_sum_s_attn | 8 | ∅ | - | 9 |
| iter1_sum_s_attn → iter1_affine_s_attn | 1 | ∅ | - | 9 |
| iter1_affine_s_attn → iter1_invsqrt_attn | 1 | ∅ | - | 8 |
| iter1_invsqrt_attn → iter1_ylam_attn | 1 | B1 → M(11) | insert_006_Bootstrap1, insert_007_Modswitch | 11 |
| iter1_ylam_attn → iter1_y_sq2_attn | 8 | ∅ | - | 10 |
| iter1_y_sq2_attn → iter2_y_sq_attn | 8 | M(7) | insert_008_Modswitch | 7 |
| iter1_y_sq2_attn → iter2_ylam_attn | 8 | ∅ | - | 9 |
| iter2_y_sq_attn → iter2_sum_s_attn | 8 | ∅ | - | 6 |
| iter2_sum_s_attn → iter2_affine_s_attn | 1 | ∅ | - | 6 |
| iter2_affine_s_attn → iter2_invsqrt_attn | 1 | ∅ | - | 5 |
| iter2_invsqrt_attn → iter2_ylam_attn | 1 | B1 → M(9) | insert_009_Bootstrap1, insert_010_Modswitch | 9 |
| iter2_ylam_attn → iter2_y_sq2_attn | 8 | ∅ | - | 8 |
| iter2_y_sq2_attn → iter3_y_sq_attn | 8 | ∅ | - | 7 |
| iter2_y_sq2_attn → iter3_ylam_attn | 8 | M(5) | insert_011_Modswitch | 5 |
| iter3_y_sq_attn → iter3_sum_s_attn | 8 | ∅ | - | 6 |
| iter3_sum_s_attn → iter3_affine_s_attn | 1 | ∅ | - | 6 |
| iter3_affine_s_attn → iter3_invsqrt_attn | 1 | ∅ | - | 5 |
| iter3_invsqrt_attn → iter3_ylam_attn | 1 | B1 → M(5) | insert_012_Bootstrap1, insert_013_Modswitch | 5 |
| iter3_ylam_attn → iter3_S_attn | 8 | ∅ | - | 4 |
| iter3_S_attn → conj_S_attn | 8 | ∅ | - | 3 |
| conj_S_attn → S_mask_attn | 4 | ∅ | - | 3 |
| S_mask_attn → conj_back_S_attn | 64 | ∅ | - | 2 |
| conj_back_S_attn → SV_mul_attn | 128 | ∅ | - | 2 |
| SV_mul_attn → rotate_SV_attn | 2 | B1 → M(8) | insert_014_Bootstrap1, insert_015_Modswitch | 8 |
| rotate_SV_attn → x_SV_Wo_attn | 32 | ∅ | - | 8 |
| x_SV_Wo_attn → x_mask_attn | 8 | ∅ | - | 6 |
| x_mask_attn → add_out_attn | 8 | ∅ | - | 5 |
| X_div2_attn → add_out_attn | 8 | ∅ | - | 5 |
| add_out_attn → x_mask2_attn | 8 | ∅ | - | 5 |
| x_mask2_attn → sum_mu_attn | 8 | ∅ | - | 4 |
| x_mask2_attn → add_z_attn | 8 | M(2) | insert_016_Modswitch | 2 |
| sum_mu_attn → mask_mu_attn | 1 | ∅ | - | 4 |
| mask_mu_attn → div_768_attn | 1 | ∅ | - | 3 |
| div_768_attn → add_z_attn | 1 | ∅ | - | 2 |
| add_z_attn → mul_z_sq_attn | 8 | ∅ | - | 2 |
| add_z_attn → mul_z_gamma_attn | 8 | ∅ | - | 2 |
| mul_z_sq_attn → sum_y_attn | 8 | ∅ | - | 1 |
| sum_y_attn → mul_var_attn | 1 | ∅ | - | 1 |
| mul_var_attn → invsqrt_var_attn | 1 | B1 → M(7) | insert_017_Bootstrap1, insert_018_Modswitch | 7 |
| invsqrt_var_attn → mask_lam_attn | 1 | ∅ | - | 2 |
| mask_lam_attn → mul_X_out_attn | 1 | ∅ | - | 1 |
| mul_z_gamma_attn → mul_X_out_attn | 8 | ∅ | - | 1 |
| mul_X_out_attn → X_out_attn | 8 | ∅ | - | 0 |
| X_out_attn → Conj_X_mlp | 8 | ∅ | - | 0 |
| Conj_X_mlp → Mul_mask_mlp | 4 | B1 | insert_019_Bootstrap1 | 14 |
| Mul_mask_mlp → PCMM3_mlp | 64 | ∅ | - | 13 |
| PCMM3_mlp → Mul_affine_mlp | 16 | ∅ | - | 11 |
| Mul_affine_mlp → GELU_mlp | 16 | ∅ | - | 10 |
| GELU_mlp → PCMM4_mlp | 16 | ∅ | - | 2 |
| PCMM4_mlp → Add_res_mlp | 8 | ∅ | - | 0 |
| X_out_attn → Add_res_mlp | 8 | ∅ | - | 0 |
| Add_res_mlp → x_mask2_mlp | 8 | B2 → M(12) | insert_020_Bootstrap2, insert_021_Modswitch | 12 |
| x_mask2_mlp → sum_mu_mlp | 8 | ∅ | - | 11 |
| x_mask2_mlp → add_z_mlp | 8 | M(9) | insert_022_Modswitch | 9 |
| sum_mu_mlp → mask_mu_mlp | 1 | ∅ | - | 11 |
| mask_mu_mlp → div_768_mlp | 1 | ∅ | - | 10 |
| div_768_mlp → add_z_mlp | 1 | ∅ | - | 9 |
| add_z_mlp → mul_z_sq_mlp | 8 | ∅ | - | 9 |
| add_z_mlp → mul_z_gamma_mlp | 8 | M(2) | insert_023_Modswitch | 2 |
| mul_z_sq_mlp → sum_y_mlp | 8 | ∅ | - | 8 |
| sum_y_mlp → mul_var_mlp | 1 | ∅ | - | 8 |
| mul_var_mlp → invsqrt_var_mlp | 1 | ∅ | - | 7 |
| invsqrt_var_mlp → mask_lam_mlp | 1 | ∅ | - | 2 |
| mask_lam_mlp → mul_X_out_mlp | 1 | ∅ | - | 1 |
| mul_z_gamma_mlp → mul_X_out_mlp | 8 | ∅ | - | 1 |
| mul_X_out_mlp → X_out_mlp | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_attn | 6 | 6 |
| Conj_back_X_attn | 6 | 6 |
| X_div2_attn | 6 | 5 |
| V_Wv_attn | 4 | 2 |
| Conj_V_attn | 2 | 2 |
| Q_Wq_attn | 6 | 4 |
| K_Wk_attn | 6 | 4 |
| QK_mul_attn | 4 | 0 |
| qk_div2_attn | 7 | 6 |
| qk_affine_attn | 6 | 5 |
| exp_y_attn | 5 | 0 |
| mask_y_attn | 12 | 11 |
| iter1_y_sq_attn | 10 | 9 |
| iter1_sum_s_attn | 9 | 9 |
| iter1_affine_s_attn | 9 | 8 |
| iter1_invsqrt_attn | 8 | 0 |
| iter1_ylam_attn | 11 | 10 |
| iter1_y_sq2_attn | 10 | 9 |
| iter2_y_sq_attn | 7 | 6 |
| iter2_sum_s_attn | 6 | 6 |
| iter2_affine_s_attn | 6 | 5 |
| iter2_invsqrt_attn | 5 | 0 |
| iter2_ylam_attn | 9 | 8 |
| iter2_y_sq2_attn | 8 | 7 |
| iter3_y_sq_attn | 7 | 6 |
| iter3_sum_s_attn | 6 | 6 |
| iter3_affine_s_attn | 6 | 5 |
| iter3_invsqrt_attn | 5 | 0 |
| iter3_ylam_attn | 5 | 4 |
| iter3_S_attn | 4 | 3 |
| conj_S_attn | 3 | 3 |
| S_mask_attn | 3 | 2 |
| conj_back_S_attn | 2 | 2 |
| SV_mul_attn | 2 | 0 |
| rotate_SV_attn | 8 | 8 |
| x_SV_Wo_attn | 8 | 6 |
| x_mask_attn | 6 | 5 |
| add_out_attn | 5 | 5 |
| x_mask2_attn | 5 | 4 |
| sum_mu_attn | 4 | 4 |
| mask_mu_attn | 4 | 3 |
| div_768_attn | 3 | 2 |
| add_z_attn | 2 | 2 |
| mul_z_sq_attn | 2 | 1 |
| sum_y_attn | 1 | 1 |
| mul_var_attn | 1 | 0 |
| invsqrt_var_attn | 7 | 2 |
| mask_lam_attn | 2 | 1 |
| mul_z_gamma_attn | 2 | 1 |
| mul_X_out_attn | 1 | 0 |
| X_out_attn | 0 | 0 |
| Conj_X_mlp | 0 | 0 |
| Mul_mask_mlp | 14 | 13 |
| PCMM3_mlp | 13 | 11 |
| Mul_affine_mlp | 11 | 10 |
| GELU_mlp | 10 | 2 |
| PCMM4_mlp | 2 | 0 |
| Add_res_mlp | 0 | 0 |
| x_mask2_mlp | 12 | 11 |
| sum_mu_mlp | 11 | 11 |
| mask_mu_mlp | 11 | 10 |
| div_768_mlp | 10 | 9 |
| add_z_mlp | 9 | 9 |
| mul_z_sq_mlp | 9 | 8 |
| sum_y_mlp | 8 | 8 |
| mul_var_mlp | 8 | 7 |
| invsqrt_var_mlp | 7 | 2 |
| mask_lam_mlp | 2 | 1 |
| mul_z_gamma_mlp | 2 | 1 |
| mul_X_out_mlp | 1 | 0 |
| X_out_mlp | 0 | 0 |
| insert_000_Modswitch | 6 | 4 |
| insert_001_Bootstrap2 | 0 | 13 |
| insert_002_Modswitch | 13 | 7 |
| insert_003_Bootstrap2 | 0 | 13 |
| insert_004_Modswitch | 13 | 12 |
| insert_005_Modswitch | 11 | 10 |
| insert_006_Bootstrap1 | 0 | 14 |
| insert_007_Modswitch | 14 | 11 |
| insert_008_Modswitch | 9 | 7 |
| insert_009_Bootstrap1 | 0 | 14 |
| insert_010_Modswitch | 14 | 9 |
| insert_011_Modswitch | 7 | 5 |
| insert_012_Bootstrap1 | 0 | 14 |
| insert_013_Modswitch | 14 | 5 |
| insert_014_Bootstrap1 | 0 | 14 |
| insert_015_Modswitch | 14 | 8 |
| insert_016_Modswitch | 4 | 2 |
| insert_017_Bootstrap1 | 0 | 14 |
| insert_018_Modswitch | 14 | 7 |
| insert_019_Bootstrap1 | 0 | 14 |
| insert_020_Bootstrap2 | 0 | 13 |
| insert_021_Modswitch | 13 | 12 |
| insert_022_Modswitch | 11 | 9 |
| insert_023_Modswitch | 9 | 2 |

## combined / L_init=7

延迟 67607.6188 ms；#B1=10；#B2=12；depth=88；budget=303；utilization=0.290429。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_attn → Conj_back_X_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| X_in_attn → V_Wv_attn | 4 | M(4) | insert_001_Modswitch | 4 |
| X_in_attn → Q_Wq_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| X_in_attn → K_Wk_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| Conj_back_X_attn → X_div2_attn | 8 | ∅ | - | 6 |
| V_Wv_attn → Conj_V_attn | 4 | ∅ | - | 2 |
| Q_Wq_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| K_Wk_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| Conj_V_attn → SV_mul_attn | 2 | ∅ | - | 2 |
| QK_mul_attn → qk_div2_attn | 8 | B2 → M(7) | insert_002_Bootstrap2, insert_003_Modswitch | 7 |
| qk_div2_attn → qk_affine_attn | 8 | ∅ | - | 6 |
| qk_affine_attn → exp_y_attn | 8 | ∅ | - | 5 |
| exp_y_attn → mask_y_attn | 8 | B2 → M(12) | insert_004_Bootstrap2, insert_005_Modswitch | 12 |
| mask_y_attn → iter1_y_sq_attn | 8 | M(10) | insert_006_Modswitch | 10 |
| mask_y_attn → iter1_ylam_attn | 8 | ∅ | - | 11 |
| iter1_y_sq_attn → iter1_sum_s_attn | 8 | ∅ | - | 9 |
| iter1_sum_s_attn → iter1_affine_s_attn | 1 | ∅ | - | 9 |
| iter1_affine_s_attn → iter1_invsqrt_attn | 1 | ∅ | - | 8 |
| iter1_invsqrt_attn → iter1_ylam_attn | 1 | B1 → M(11) | insert_007_Bootstrap1, insert_008_Modswitch | 11 |
| iter1_ylam_attn → iter1_y_sq2_attn | 8 | ∅ | - | 10 |
| iter1_y_sq2_attn → iter2_y_sq_attn | 8 | M(7) | insert_009_Modswitch | 7 |
| iter1_y_sq2_attn → iter2_ylam_attn | 8 | ∅ | - | 9 |
| iter2_y_sq_attn → iter2_sum_s_attn | 8 | ∅ | - | 6 |
| iter2_sum_s_attn → iter2_affine_s_attn | 1 | ∅ | - | 6 |
| iter2_affine_s_attn → iter2_invsqrt_attn | 1 | ∅ | - | 5 |
| iter2_invsqrt_attn → iter2_ylam_attn | 1 | B1 → M(9) | insert_010_Bootstrap1, insert_011_Modswitch | 9 |
| iter2_ylam_attn → iter2_y_sq2_attn | 8 | ∅ | - | 8 |
| iter2_y_sq2_attn → iter3_y_sq_attn | 8 | ∅ | - | 7 |
| iter2_y_sq2_attn → iter3_ylam_attn | 8 | M(5) | insert_012_Modswitch | 5 |
| iter3_y_sq_attn → iter3_sum_s_attn | 8 | ∅ | - | 6 |
| iter3_sum_s_attn → iter3_affine_s_attn | 1 | ∅ | - | 6 |
| iter3_affine_s_attn → iter3_invsqrt_attn | 1 | ∅ | - | 5 |
| iter3_invsqrt_attn → iter3_ylam_attn | 1 | B1 → M(5) | insert_013_Bootstrap1, insert_014_Modswitch | 5 |
| iter3_ylam_attn → iter3_S_attn | 8 | ∅ | - | 4 |
| iter3_S_attn → conj_S_attn | 8 | ∅ | - | 3 |
| conj_S_attn → S_mask_attn | 4 | ∅ | - | 3 |
| S_mask_attn → conj_back_S_attn | 64 | ∅ | - | 2 |
| conj_back_S_attn → SV_mul_attn | 128 | ∅ | - | 2 |
| SV_mul_attn → rotate_SV_attn | 2 | B1 → M(8) | insert_015_Bootstrap1, insert_016_Modswitch | 8 |
| rotate_SV_attn → x_SV_Wo_attn | 32 | ∅ | - | 8 |
| x_SV_Wo_attn → x_mask_attn | 8 | ∅ | - | 6 |
| x_mask_attn → add_out_attn | 8 | ∅ | - | 5 |
| X_div2_attn → add_out_attn | 8 | ∅ | - | 5 |
| add_out_attn → x_mask2_attn | 8 | ∅ | - | 5 |
| x_mask2_attn → sum_mu_attn | 8 | ∅ | - | 4 |
| x_mask2_attn → add_z_attn | 8 | M(2) | insert_017_Modswitch | 2 |
| sum_mu_attn → mask_mu_attn | 1 | ∅ | - | 4 |
| mask_mu_attn → div_768_attn | 1 | ∅ | - | 3 |
| div_768_attn → add_z_attn | 1 | ∅ | - | 2 |
| add_z_attn → mul_z_sq_attn | 8 | ∅ | - | 2 |
| add_z_attn → mul_z_gamma_attn | 8 | ∅ | - | 2 |
| mul_z_sq_attn → sum_y_attn | 8 | ∅ | - | 1 |
| sum_y_attn → mul_var_attn | 1 | ∅ | - | 1 |
| mul_var_attn → invsqrt_var_attn | 1 | B1 → M(7) | insert_018_Bootstrap1, insert_019_Modswitch | 7 |
| invsqrt_var_attn → mask_lam_attn | 1 | ∅ | - | 2 |
| mask_lam_attn → mul_X_out_attn | 1 | ∅ | - | 1 |
| mul_z_gamma_attn → mul_X_out_attn | 8 | ∅ | - | 1 |
| mul_X_out_attn → X_out_attn | 8 | ∅ | - | 0 |
| X_out_attn → Conj_X_mlp | 8 | ∅ | - | 0 |
| Conj_X_mlp → Mul_mask_mlp | 4 | B1 | insert_020_Bootstrap1 | 14 |
| Mul_mask_mlp → PCMM3_mlp | 64 | ∅ | - | 13 |
| PCMM3_mlp → Mul_affine_mlp | 16 | ∅ | - | 11 |
| Mul_affine_mlp → GELU_mlp | 16 | ∅ | - | 10 |
| GELU_mlp → PCMM4_mlp | 16 | ∅ | - | 2 |
| PCMM4_mlp → Add_res_mlp | 8 | ∅ | - | 0 |
| X_out_attn → Add_res_mlp | 8 | ∅ | - | 0 |
| Add_res_mlp → x_mask2_mlp | 8 | B2 → M(12) | insert_021_Bootstrap2, insert_022_Modswitch | 12 |
| x_mask2_mlp → sum_mu_mlp | 8 | ∅ | - | 11 |
| x_mask2_mlp → add_z_mlp | 8 | M(9) | insert_023_Modswitch | 9 |
| sum_mu_mlp → mask_mu_mlp | 1 | ∅ | - | 11 |
| mask_mu_mlp → div_768_mlp | 1 | ∅ | - | 10 |
| div_768_mlp → add_z_mlp | 1 | ∅ | - | 9 |
| add_z_mlp → mul_z_sq_mlp | 8 | ∅ | - | 9 |
| add_z_mlp → mul_z_gamma_mlp | 8 | M(2) | insert_024_Modswitch | 2 |
| mul_z_sq_mlp → sum_y_mlp | 8 | ∅ | - | 8 |
| sum_y_mlp → mul_var_mlp | 1 | ∅ | - | 8 |
| mul_var_mlp → invsqrt_var_mlp | 1 | ∅ | - | 7 |
| invsqrt_var_mlp → mask_lam_mlp | 1 | ∅ | - | 2 |
| mask_lam_mlp → mul_X_out_mlp | 1 | ∅ | - | 1 |
| mul_z_gamma_mlp → mul_X_out_mlp | 8 | ∅ | - | 1 |
| mul_X_out_mlp → X_out_mlp | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_attn | 7 | 7 |
| Conj_back_X_attn | 6 | 6 |
| X_div2_attn | 6 | 5 |
| V_Wv_attn | 4 | 2 |
| Conj_V_attn | 2 | 2 |
| Q_Wq_attn | 6 | 4 |
| K_Wk_attn | 6 | 4 |
| QK_mul_attn | 4 | 0 |
| qk_div2_attn | 7 | 6 |
| qk_affine_attn | 6 | 5 |
| exp_y_attn | 5 | 0 |
| mask_y_attn | 12 | 11 |
| iter1_y_sq_attn | 10 | 9 |
| iter1_sum_s_attn | 9 | 9 |
| iter1_affine_s_attn | 9 | 8 |
| iter1_invsqrt_attn | 8 | 0 |
| iter1_ylam_attn | 11 | 10 |
| iter1_y_sq2_attn | 10 | 9 |
| iter2_y_sq_attn | 7 | 6 |
| iter2_sum_s_attn | 6 | 6 |
| iter2_affine_s_attn | 6 | 5 |
| iter2_invsqrt_attn | 5 | 0 |
| iter2_ylam_attn | 9 | 8 |
| iter2_y_sq2_attn | 8 | 7 |
| iter3_y_sq_attn | 7 | 6 |
| iter3_sum_s_attn | 6 | 6 |
| iter3_affine_s_attn | 6 | 5 |
| iter3_invsqrt_attn | 5 | 0 |
| iter3_ylam_attn | 5 | 4 |
| iter3_S_attn | 4 | 3 |
| conj_S_attn | 3 | 3 |
| S_mask_attn | 3 | 2 |
| conj_back_S_attn | 2 | 2 |
| SV_mul_attn | 2 | 0 |
| rotate_SV_attn | 8 | 8 |
| x_SV_Wo_attn | 8 | 6 |
| x_mask_attn | 6 | 5 |
| add_out_attn | 5 | 5 |
| x_mask2_attn | 5 | 4 |
| sum_mu_attn | 4 | 4 |
| mask_mu_attn | 4 | 3 |
| div_768_attn | 3 | 2 |
| add_z_attn | 2 | 2 |
| mul_z_sq_attn | 2 | 1 |
| sum_y_attn | 1 | 1 |
| mul_var_attn | 1 | 0 |
| invsqrt_var_attn | 7 | 2 |
| mask_lam_attn | 2 | 1 |
| mul_z_gamma_attn | 2 | 1 |
| mul_X_out_attn | 1 | 0 |
| X_out_attn | 0 | 0 |
| Conj_X_mlp | 0 | 0 |
| Mul_mask_mlp | 14 | 13 |
| PCMM3_mlp | 13 | 11 |
| Mul_affine_mlp | 11 | 10 |
| GELU_mlp | 10 | 2 |
| PCMM4_mlp | 2 | 0 |
| Add_res_mlp | 0 | 0 |
| x_mask2_mlp | 12 | 11 |
| sum_mu_mlp | 11 | 11 |
| mask_mu_mlp | 11 | 10 |
| div_768_mlp | 10 | 9 |
| add_z_mlp | 9 | 9 |
| mul_z_sq_mlp | 9 | 8 |
| sum_y_mlp | 8 | 8 |
| mul_var_mlp | 8 | 7 |
| invsqrt_var_mlp | 7 | 2 |
| mask_lam_mlp | 2 | 1 |
| mul_z_gamma_mlp | 2 | 1 |
| mul_X_out_mlp | 1 | 0 |
| X_out_mlp | 0 | 0 |
| insert_000_Modswitch | 7 | 6 |
| insert_001_Modswitch | 7 | 4 |
| insert_002_Bootstrap2 | 0 | 13 |
| insert_003_Modswitch | 13 | 7 |
| insert_004_Bootstrap2 | 0 | 13 |
| insert_005_Modswitch | 13 | 12 |
| insert_006_Modswitch | 11 | 10 |
| insert_007_Bootstrap1 | 0 | 14 |
| insert_008_Modswitch | 14 | 11 |
| insert_009_Modswitch | 9 | 7 |
| insert_010_Bootstrap1 | 0 | 14 |
| insert_011_Modswitch | 14 | 9 |
| insert_012_Modswitch | 7 | 5 |
| insert_013_Bootstrap1 | 0 | 14 |
| insert_014_Modswitch | 14 | 5 |
| insert_015_Bootstrap1 | 0 | 14 |
| insert_016_Modswitch | 14 | 8 |
| insert_017_Modswitch | 4 | 2 |
| insert_018_Bootstrap1 | 0 | 14 |
| insert_019_Modswitch | 14 | 7 |
| insert_020_Bootstrap1 | 0 | 14 |
| insert_021_Bootstrap2 | 0 | 13 |
| insert_022_Modswitch | 13 | 12 |
| insert_023_Modswitch | 11 | 9 |
| insert_024_Modswitch | 9 | 2 |

## combined / L_init=8

延迟 67607.6188 ms；#B1=10；#B2=12；depth=88；budget=304；utilization=0.289474。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_attn → Conj_back_X_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| X_in_attn → V_Wv_attn | 4 | M(4) | insert_001_Modswitch | 4 |
| X_in_attn → Q_Wq_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| X_in_attn → K_Wk_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| Conj_back_X_attn → X_div2_attn | 8 | ∅ | - | 6 |
| V_Wv_attn → Conj_V_attn | 4 | ∅ | - | 2 |
| Q_Wq_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| K_Wk_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| Conj_V_attn → SV_mul_attn | 2 | ∅ | - | 2 |
| QK_mul_attn → qk_div2_attn | 8 | B2 → M(7) | insert_002_Bootstrap2, insert_003_Modswitch | 7 |
| qk_div2_attn → qk_affine_attn | 8 | ∅ | - | 6 |
| qk_affine_attn → exp_y_attn | 8 | ∅ | - | 5 |
| exp_y_attn → mask_y_attn | 8 | B2 → M(12) | insert_004_Bootstrap2, insert_005_Modswitch | 12 |
| mask_y_attn → iter1_y_sq_attn | 8 | M(10) | insert_006_Modswitch | 10 |
| mask_y_attn → iter1_ylam_attn | 8 | ∅ | - | 11 |
| iter1_y_sq_attn → iter1_sum_s_attn | 8 | ∅ | - | 9 |
| iter1_sum_s_attn → iter1_affine_s_attn | 1 | ∅ | - | 9 |
| iter1_affine_s_attn → iter1_invsqrt_attn | 1 | ∅ | - | 8 |
| iter1_invsqrt_attn → iter1_ylam_attn | 1 | B1 → M(11) | insert_007_Bootstrap1, insert_008_Modswitch | 11 |
| iter1_ylam_attn → iter1_y_sq2_attn | 8 | ∅ | - | 10 |
| iter1_y_sq2_attn → iter2_y_sq_attn | 8 | M(7) | insert_009_Modswitch | 7 |
| iter1_y_sq2_attn → iter2_ylam_attn | 8 | ∅ | - | 9 |
| iter2_y_sq_attn → iter2_sum_s_attn | 8 | ∅ | - | 6 |
| iter2_sum_s_attn → iter2_affine_s_attn | 1 | ∅ | - | 6 |
| iter2_affine_s_attn → iter2_invsqrt_attn | 1 | ∅ | - | 5 |
| iter2_invsqrt_attn → iter2_ylam_attn | 1 | B1 → M(9) | insert_010_Bootstrap1, insert_011_Modswitch | 9 |
| iter2_ylam_attn → iter2_y_sq2_attn | 8 | ∅ | - | 8 |
| iter2_y_sq2_attn → iter3_y_sq_attn | 8 | ∅ | - | 7 |
| iter2_y_sq2_attn → iter3_ylam_attn | 8 | M(5) | insert_012_Modswitch | 5 |
| iter3_y_sq_attn → iter3_sum_s_attn | 8 | ∅ | - | 6 |
| iter3_sum_s_attn → iter3_affine_s_attn | 1 | ∅ | - | 6 |
| iter3_affine_s_attn → iter3_invsqrt_attn | 1 | ∅ | - | 5 |
| iter3_invsqrt_attn → iter3_ylam_attn | 1 | B1 → M(5) | insert_013_Bootstrap1, insert_014_Modswitch | 5 |
| iter3_ylam_attn → iter3_S_attn | 8 | ∅ | - | 4 |
| iter3_S_attn → conj_S_attn | 8 | ∅ | - | 3 |
| conj_S_attn → S_mask_attn | 4 | ∅ | - | 3 |
| S_mask_attn → conj_back_S_attn | 64 | ∅ | - | 2 |
| conj_back_S_attn → SV_mul_attn | 128 | ∅ | - | 2 |
| SV_mul_attn → rotate_SV_attn | 2 | B1 → M(8) | insert_015_Bootstrap1, insert_016_Modswitch | 8 |
| rotate_SV_attn → x_SV_Wo_attn | 32 | ∅ | - | 8 |
| x_SV_Wo_attn → x_mask_attn | 8 | ∅ | - | 6 |
| x_mask_attn → add_out_attn | 8 | ∅ | - | 5 |
| X_div2_attn → add_out_attn | 8 | ∅ | - | 5 |
| add_out_attn → x_mask2_attn | 8 | ∅ | - | 5 |
| x_mask2_attn → sum_mu_attn | 8 | ∅ | - | 4 |
| x_mask2_attn → add_z_attn | 8 | M(2) | insert_017_Modswitch | 2 |
| sum_mu_attn → mask_mu_attn | 1 | ∅ | - | 4 |
| mask_mu_attn → div_768_attn | 1 | ∅ | - | 3 |
| div_768_attn → add_z_attn | 1 | ∅ | - | 2 |
| add_z_attn → mul_z_sq_attn | 8 | ∅ | - | 2 |
| add_z_attn → mul_z_gamma_attn | 8 | ∅ | - | 2 |
| mul_z_sq_attn → sum_y_attn | 8 | ∅ | - | 1 |
| sum_y_attn → mul_var_attn | 1 | ∅ | - | 1 |
| mul_var_attn → invsqrt_var_attn | 1 | B1 → M(7) | insert_018_Bootstrap1, insert_019_Modswitch | 7 |
| invsqrt_var_attn → mask_lam_attn | 1 | ∅ | - | 2 |
| mask_lam_attn → mul_X_out_attn | 1 | ∅ | - | 1 |
| mul_z_gamma_attn → mul_X_out_attn | 8 | ∅ | - | 1 |
| mul_X_out_attn → X_out_attn | 8 | ∅ | - | 0 |
| X_out_attn → Conj_X_mlp | 8 | ∅ | - | 0 |
| Conj_X_mlp → Mul_mask_mlp | 4 | B1 | insert_020_Bootstrap1 | 14 |
| Mul_mask_mlp → PCMM3_mlp | 64 | ∅ | - | 13 |
| PCMM3_mlp → Mul_affine_mlp | 16 | ∅ | - | 11 |
| Mul_affine_mlp → GELU_mlp | 16 | ∅ | - | 10 |
| GELU_mlp → PCMM4_mlp | 16 | ∅ | - | 2 |
| PCMM4_mlp → Add_res_mlp | 8 | ∅ | - | 0 |
| X_out_attn → Add_res_mlp | 8 | ∅ | - | 0 |
| Add_res_mlp → x_mask2_mlp | 8 | B2 → M(12) | insert_021_Bootstrap2, insert_022_Modswitch | 12 |
| x_mask2_mlp → sum_mu_mlp | 8 | ∅ | - | 11 |
| x_mask2_mlp → add_z_mlp | 8 | M(9) | insert_023_Modswitch | 9 |
| sum_mu_mlp → mask_mu_mlp | 1 | ∅ | - | 11 |
| mask_mu_mlp → div_768_mlp | 1 | ∅ | - | 10 |
| div_768_mlp → add_z_mlp | 1 | ∅ | - | 9 |
| add_z_mlp → mul_z_sq_mlp | 8 | ∅ | - | 9 |
| add_z_mlp → mul_z_gamma_mlp | 8 | M(2) | insert_024_Modswitch | 2 |
| mul_z_sq_mlp → sum_y_mlp | 8 | ∅ | - | 8 |
| sum_y_mlp → mul_var_mlp | 1 | ∅ | - | 8 |
| mul_var_mlp → invsqrt_var_mlp | 1 | ∅ | - | 7 |
| invsqrt_var_mlp → mask_lam_mlp | 1 | ∅ | - | 2 |
| mask_lam_mlp → mul_X_out_mlp | 1 | ∅ | - | 1 |
| mul_z_gamma_mlp → mul_X_out_mlp | 8 | ∅ | - | 1 |
| mul_X_out_mlp → X_out_mlp | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_attn | 8 | 8 |
| Conj_back_X_attn | 6 | 6 |
| X_div2_attn | 6 | 5 |
| V_Wv_attn | 4 | 2 |
| Conj_V_attn | 2 | 2 |
| Q_Wq_attn | 6 | 4 |
| K_Wk_attn | 6 | 4 |
| QK_mul_attn | 4 | 0 |
| qk_div2_attn | 7 | 6 |
| qk_affine_attn | 6 | 5 |
| exp_y_attn | 5 | 0 |
| mask_y_attn | 12 | 11 |
| iter1_y_sq_attn | 10 | 9 |
| iter1_sum_s_attn | 9 | 9 |
| iter1_affine_s_attn | 9 | 8 |
| iter1_invsqrt_attn | 8 | 0 |
| iter1_ylam_attn | 11 | 10 |
| iter1_y_sq2_attn | 10 | 9 |
| iter2_y_sq_attn | 7 | 6 |
| iter2_sum_s_attn | 6 | 6 |
| iter2_affine_s_attn | 6 | 5 |
| iter2_invsqrt_attn | 5 | 0 |
| iter2_ylam_attn | 9 | 8 |
| iter2_y_sq2_attn | 8 | 7 |
| iter3_y_sq_attn | 7 | 6 |
| iter3_sum_s_attn | 6 | 6 |
| iter3_affine_s_attn | 6 | 5 |
| iter3_invsqrt_attn | 5 | 0 |
| iter3_ylam_attn | 5 | 4 |
| iter3_S_attn | 4 | 3 |
| conj_S_attn | 3 | 3 |
| S_mask_attn | 3 | 2 |
| conj_back_S_attn | 2 | 2 |
| SV_mul_attn | 2 | 0 |
| rotate_SV_attn | 8 | 8 |
| x_SV_Wo_attn | 8 | 6 |
| x_mask_attn | 6 | 5 |
| add_out_attn | 5 | 5 |
| x_mask2_attn | 5 | 4 |
| sum_mu_attn | 4 | 4 |
| mask_mu_attn | 4 | 3 |
| div_768_attn | 3 | 2 |
| add_z_attn | 2 | 2 |
| mul_z_sq_attn | 2 | 1 |
| sum_y_attn | 1 | 1 |
| mul_var_attn | 1 | 0 |
| invsqrt_var_attn | 7 | 2 |
| mask_lam_attn | 2 | 1 |
| mul_z_gamma_attn | 2 | 1 |
| mul_X_out_attn | 1 | 0 |
| X_out_attn | 0 | 0 |
| Conj_X_mlp | 0 | 0 |
| Mul_mask_mlp | 14 | 13 |
| PCMM3_mlp | 13 | 11 |
| Mul_affine_mlp | 11 | 10 |
| GELU_mlp | 10 | 2 |
| PCMM4_mlp | 2 | 0 |
| Add_res_mlp | 0 | 0 |
| x_mask2_mlp | 12 | 11 |
| sum_mu_mlp | 11 | 11 |
| mask_mu_mlp | 11 | 10 |
| div_768_mlp | 10 | 9 |
| add_z_mlp | 9 | 9 |
| mul_z_sq_mlp | 9 | 8 |
| sum_y_mlp | 8 | 8 |
| mul_var_mlp | 8 | 7 |
| invsqrt_var_mlp | 7 | 2 |
| mask_lam_mlp | 2 | 1 |
| mul_z_gamma_mlp | 2 | 1 |
| mul_X_out_mlp | 1 | 0 |
| X_out_mlp | 0 | 0 |
| insert_000_Modswitch | 8 | 6 |
| insert_001_Modswitch | 8 | 4 |
| insert_002_Bootstrap2 | 0 | 13 |
| insert_003_Modswitch | 13 | 7 |
| insert_004_Bootstrap2 | 0 | 13 |
| insert_005_Modswitch | 13 | 12 |
| insert_006_Modswitch | 11 | 10 |
| insert_007_Bootstrap1 | 0 | 14 |
| insert_008_Modswitch | 14 | 11 |
| insert_009_Modswitch | 9 | 7 |
| insert_010_Bootstrap1 | 0 | 14 |
| insert_011_Modswitch | 14 | 9 |
| insert_012_Modswitch | 7 | 5 |
| insert_013_Bootstrap1 | 0 | 14 |
| insert_014_Modswitch | 14 | 5 |
| insert_015_Bootstrap1 | 0 | 14 |
| insert_016_Modswitch | 14 | 8 |
| insert_017_Modswitch | 4 | 2 |
| insert_018_Bootstrap1 | 0 | 14 |
| insert_019_Modswitch | 14 | 7 |
| insert_020_Bootstrap1 | 0 | 14 |
| insert_021_Bootstrap2 | 0 | 13 |
| insert_022_Modswitch | 13 | 12 |
| insert_023_Modswitch | 11 | 9 |
| insert_024_Modswitch | 9 | 2 |

## combined / L_init=9

延迟 67607.6188 ms；#B1=10；#B2=12；depth=88；budget=305；utilization=0.288525。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_attn → Conj_back_X_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| X_in_attn → V_Wv_attn | 4 | M(4) | insert_001_Modswitch | 4 |
| X_in_attn → Q_Wq_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| X_in_attn → K_Wk_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| Conj_back_X_attn → X_div2_attn | 8 | ∅ | - | 6 |
| V_Wv_attn → Conj_V_attn | 4 | ∅ | - | 2 |
| Q_Wq_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| K_Wk_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| Conj_V_attn → SV_mul_attn | 2 | ∅ | - | 2 |
| QK_mul_attn → qk_div2_attn | 8 | B2 → M(7) | insert_002_Bootstrap2, insert_003_Modswitch | 7 |
| qk_div2_attn → qk_affine_attn | 8 | ∅ | - | 6 |
| qk_affine_attn → exp_y_attn | 8 | ∅ | - | 5 |
| exp_y_attn → mask_y_attn | 8 | B2 → M(12) | insert_004_Bootstrap2, insert_005_Modswitch | 12 |
| mask_y_attn → iter1_y_sq_attn | 8 | M(10) | insert_006_Modswitch | 10 |
| mask_y_attn → iter1_ylam_attn | 8 | ∅ | - | 11 |
| iter1_y_sq_attn → iter1_sum_s_attn | 8 | ∅ | - | 9 |
| iter1_sum_s_attn → iter1_affine_s_attn | 1 | ∅ | - | 9 |
| iter1_affine_s_attn → iter1_invsqrt_attn | 1 | ∅ | - | 8 |
| iter1_invsqrt_attn → iter1_ylam_attn | 1 | B1 → M(11) | insert_007_Bootstrap1, insert_008_Modswitch | 11 |
| iter1_ylam_attn → iter1_y_sq2_attn | 8 | ∅ | - | 10 |
| iter1_y_sq2_attn → iter2_y_sq_attn | 8 | M(7) | insert_009_Modswitch | 7 |
| iter1_y_sq2_attn → iter2_ylam_attn | 8 | ∅ | - | 9 |
| iter2_y_sq_attn → iter2_sum_s_attn | 8 | ∅ | - | 6 |
| iter2_sum_s_attn → iter2_affine_s_attn | 1 | ∅ | - | 6 |
| iter2_affine_s_attn → iter2_invsqrt_attn | 1 | ∅ | - | 5 |
| iter2_invsqrt_attn → iter2_ylam_attn | 1 | B1 → M(9) | insert_010_Bootstrap1, insert_011_Modswitch | 9 |
| iter2_ylam_attn → iter2_y_sq2_attn | 8 | ∅ | - | 8 |
| iter2_y_sq2_attn → iter3_y_sq_attn | 8 | ∅ | - | 7 |
| iter2_y_sq2_attn → iter3_ylam_attn | 8 | M(5) | insert_012_Modswitch | 5 |
| iter3_y_sq_attn → iter3_sum_s_attn | 8 | ∅ | - | 6 |
| iter3_sum_s_attn → iter3_affine_s_attn | 1 | ∅ | - | 6 |
| iter3_affine_s_attn → iter3_invsqrt_attn | 1 | ∅ | - | 5 |
| iter3_invsqrt_attn → iter3_ylam_attn | 1 | B1 → M(5) | insert_013_Bootstrap1, insert_014_Modswitch | 5 |
| iter3_ylam_attn → iter3_S_attn | 8 | ∅ | - | 4 |
| iter3_S_attn → conj_S_attn | 8 | ∅ | - | 3 |
| conj_S_attn → S_mask_attn | 4 | ∅ | - | 3 |
| S_mask_attn → conj_back_S_attn | 64 | ∅ | - | 2 |
| conj_back_S_attn → SV_mul_attn | 128 | ∅ | - | 2 |
| SV_mul_attn → rotate_SV_attn | 2 | B1 → M(8) | insert_015_Bootstrap1, insert_016_Modswitch | 8 |
| rotate_SV_attn → x_SV_Wo_attn | 32 | ∅ | - | 8 |
| x_SV_Wo_attn → x_mask_attn | 8 | ∅ | - | 6 |
| x_mask_attn → add_out_attn | 8 | ∅ | - | 5 |
| X_div2_attn → add_out_attn | 8 | ∅ | - | 5 |
| add_out_attn → x_mask2_attn | 8 | ∅ | - | 5 |
| x_mask2_attn → sum_mu_attn | 8 | ∅ | - | 4 |
| x_mask2_attn → add_z_attn | 8 | M(2) | insert_017_Modswitch | 2 |
| sum_mu_attn → mask_mu_attn | 1 | ∅ | - | 4 |
| mask_mu_attn → div_768_attn | 1 | ∅ | - | 3 |
| div_768_attn → add_z_attn | 1 | ∅ | - | 2 |
| add_z_attn → mul_z_sq_attn | 8 | ∅ | - | 2 |
| add_z_attn → mul_z_gamma_attn | 8 | ∅ | - | 2 |
| mul_z_sq_attn → sum_y_attn | 8 | ∅ | - | 1 |
| sum_y_attn → mul_var_attn | 1 | ∅ | - | 1 |
| mul_var_attn → invsqrt_var_attn | 1 | B1 → M(7) | insert_018_Bootstrap1, insert_019_Modswitch | 7 |
| invsqrt_var_attn → mask_lam_attn | 1 | ∅ | - | 2 |
| mask_lam_attn → mul_X_out_attn | 1 | ∅ | - | 1 |
| mul_z_gamma_attn → mul_X_out_attn | 8 | ∅ | - | 1 |
| mul_X_out_attn → X_out_attn | 8 | ∅ | - | 0 |
| X_out_attn → Conj_X_mlp | 8 | ∅ | - | 0 |
| Conj_X_mlp → Mul_mask_mlp | 4 | B1 | insert_020_Bootstrap1 | 14 |
| Mul_mask_mlp → PCMM3_mlp | 64 | ∅ | - | 13 |
| PCMM3_mlp → Mul_affine_mlp | 16 | ∅ | - | 11 |
| Mul_affine_mlp → GELU_mlp | 16 | ∅ | - | 10 |
| GELU_mlp → PCMM4_mlp | 16 | ∅ | - | 2 |
| PCMM4_mlp → Add_res_mlp | 8 | ∅ | - | 0 |
| X_out_attn → Add_res_mlp | 8 | ∅ | - | 0 |
| Add_res_mlp → x_mask2_mlp | 8 | B2 → M(12) | insert_021_Bootstrap2, insert_022_Modswitch | 12 |
| x_mask2_mlp → sum_mu_mlp | 8 | ∅ | - | 11 |
| x_mask2_mlp → add_z_mlp | 8 | M(9) | insert_023_Modswitch | 9 |
| sum_mu_mlp → mask_mu_mlp | 1 | ∅ | - | 11 |
| mask_mu_mlp → div_768_mlp | 1 | ∅ | - | 10 |
| div_768_mlp → add_z_mlp | 1 | ∅ | - | 9 |
| add_z_mlp → mul_z_sq_mlp | 8 | ∅ | - | 9 |
| add_z_mlp → mul_z_gamma_mlp | 8 | M(2) | insert_024_Modswitch | 2 |
| mul_z_sq_mlp → sum_y_mlp | 8 | ∅ | - | 8 |
| sum_y_mlp → mul_var_mlp | 1 | ∅ | - | 8 |
| mul_var_mlp → invsqrt_var_mlp | 1 | ∅ | - | 7 |
| invsqrt_var_mlp → mask_lam_mlp | 1 | ∅ | - | 2 |
| mask_lam_mlp → mul_X_out_mlp | 1 | ∅ | - | 1 |
| mul_z_gamma_mlp → mul_X_out_mlp | 8 | ∅ | - | 1 |
| mul_X_out_mlp → X_out_mlp | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_attn | 9 | 9 |
| Conj_back_X_attn | 6 | 6 |
| X_div2_attn | 6 | 5 |
| V_Wv_attn | 4 | 2 |
| Conj_V_attn | 2 | 2 |
| Q_Wq_attn | 6 | 4 |
| K_Wk_attn | 6 | 4 |
| QK_mul_attn | 4 | 0 |
| qk_div2_attn | 7 | 6 |
| qk_affine_attn | 6 | 5 |
| exp_y_attn | 5 | 0 |
| mask_y_attn | 12 | 11 |
| iter1_y_sq_attn | 10 | 9 |
| iter1_sum_s_attn | 9 | 9 |
| iter1_affine_s_attn | 9 | 8 |
| iter1_invsqrt_attn | 8 | 0 |
| iter1_ylam_attn | 11 | 10 |
| iter1_y_sq2_attn | 10 | 9 |
| iter2_y_sq_attn | 7 | 6 |
| iter2_sum_s_attn | 6 | 6 |
| iter2_affine_s_attn | 6 | 5 |
| iter2_invsqrt_attn | 5 | 0 |
| iter2_ylam_attn | 9 | 8 |
| iter2_y_sq2_attn | 8 | 7 |
| iter3_y_sq_attn | 7 | 6 |
| iter3_sum_s_attn | 6 | 6 |
| iter3_affine_s_attn | 6 | 5 |
| iter3_invsqrt_attn | 5 | 0 |
| iter3_ylam_attn | 5 | 4 |
| iter3_S_attn | 4 | 3 |
| conj_S_attn | 3 | 3 |
| S_mask_attn | 3 | 2 |
| conj_back_S_attn | 2 | 2 |
| SV_mul_attn | 2 | 0 |
| rotate_SV_attn | 8 | 8 |
| x_SV_Wo_attn | 8 | 6 |
| x_mask_attn | 6 | 5 |
| add_out_attn | 5 | 5 |
| x_mask2_attn | 5 | 4 |
| sum_mu_attn | 4 | 4 |
| mask_mu_attn | 4 | 3 |
| div_768_attn | 3 | 2 |
| add_z_attn | 2 | 2 |
| mul_z_sq_attn | 2 | 1 |
| sum_y_attn | 1 | 1 |
| mul_var_attn | 1 | 0 |
| invsqrt_var_attn | 7 | 2 |
| mask_lam_attn | 2 | 1 |
| mul_z_gamma_attn | 2 | 1 |
| mul_X_out_attn | 1 | 0 |
| X_out_attn | 0 | 0 |
| Conj_X_mlp | 0 | 0 |
| Mul_mask_mlp | 14 | 13 |
| PCMM3_mlp | 13 | 11 |
| Mul_affine_mlp | 11 | 10 |
| GELU_mlp | 10 | 2 |
| PCMM4_mlp | 2 | 0 |
| Add_res_mlp | 0 | 0 |
| x_mask2_mlp | 12 | 11 |
| sum_mu_mlp | 11 | 11 |
| mask_mu_mlp | 11 | 10 |
| div_768_mlp | 10 | 9 |
| add_z_mlp | 9 | 9 |
| mul_z_sq_mlp | 9 | 8 |
| sum_y_mlp | 8 | 8 |
| mul_var_mlp | 8 | 7 |
| invsqrt_var_mlp | 7 | 2 |
| mask_lam_mlp | 2 | 1 |
| mul_z_gamma_mlp | 2 | 1 |
| mul_X_out_mlp | 1 | 0 |
| X_out_mlp | 0 | 0 |
| insert_000_Modswitch | 9 | 6 |
| insert_001_Modswitch | 9 | 4 |
| insert_002_Bootstrap2 | 0 | 13 |
| insert_003_Modswitch | 13 | 7 |
| insert_004_Bootstrap2 | 0 | 13 |
| insert_005_Modswitch | 13 | 12 |
| insert_006_Modswitch | 11 | 10 |
| insert_007_Bootstrap1 | 0 | 14 |
| insert_008_Modswitch | 14 | 11 |
| insert_009_Modswitch | 9 | 7 |
| insert_010_Bootstrap1 | 0 | 14 |
| insert_011_Modswitch | 14 | 9 |
| insert_012_Modswitch | 7 | 5 |
| insert_013_Bootstrap1 | 0 | 14 |
| insert_014_Modswitch | 14 | 5 |
| insert_015_Bootstrap1 | 0 | 14 |
| insert_016_Modswitch | 14 | 8 |
| insert_017_Modswitch | 4 | 2 |
| insert_018_Bootstrap1 | 0 | 14 |
| insert_019_Modswitch | 14 | 7 |
| insert_020_Bootstrap1 | 0 | 14 |
| insert_021_Bootstrap2 | 0 | 13 |
| insert_022_Modswitch | 13 | 12 |
| insert_023_Modswitch | 11 | 9 |
| insert_024_Modswitch | 9 | 2 |

## combined / L_init=10

延迟 67607.6188 ms；#B1=10；#B2=12；depth=88；budget=306；utilization=0.287582。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_attn → Conj_back_X_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| X_in_attn → V_Wv_attn | 4 | M(4) | insert_001_Modswitch | 4 |
| X_in_attn → Q_Wq_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| X_in_attn → K_Wk_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| Conj_back_X_attn → X_div2_attn | 8 | ∅ | - | 6 |
| V_Wv_attn → Conj_V_attn | 4 | ∅ | - | 2 |
| Q_Wq_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| K_Wk_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| Conj_V_attn → SV_mul_attn | 2 | ∅ | - | 2 |
| QK_mul_attn → qk_div2_attn | 8 | B2 → M(7) | insert_002_Bootstrap2, insert_003_Modswitch | 7 |
| qk_div2_attn → qk_affine_attn | 8 | ∅ | - | 6 |
| qk_affine_attn → exp_y_attn | 8 | ∅ | - | 5 |
| exp_y_attn → mask_y_attn | 8 | B2 → M(12) | insert_004_Bootstrap2, insert_005_Modswitch | 12 |
| mask_y_attn → iter1_y_sq_attn | 8 | M(10) | insert_006_Modswitch | 10 |
| mask_y_attn → iter1_ylam_attn | 8 | ∅ | - | 11 |
| iter1_y_sq_attn → iter1_sum_s_attn | 8 | ∅ | - | 9 |
| iter1_sum_s_attn → iter1_affine_s_attn | 1 | ∅ | - | 9 |
| iter1_affine_s_attn → iter1_invsqrt_attn | 1 | ∅ | - | 8 |
| iter1_invsqrt_attn → iter1_ylam_attn | 1 | B1 → M(11) | insert_007_Bootstrap1, insert_008_Modswitch | 11 |
| iter1_ylam_attn → iter1_y_sq2_attn | 8 | ∅ | - | 10 |
| iter1_y_sq2_attn → iter2_y_sq_attn | 8 | M(7) | insert_009_Modswitch | 7 |
| iter1_y_sq2_attn → iter2_ylam_attn | 8 | ∅ | - | 9 |
| iter2_y_sq_attn → iter2_sum_s_attn | 8 | ∅ | - | 6 |
| iter2_sum_s_attn → iter2_affine_s_attn | 1 | ∅ | - | 6 |
| iter2_affine_s_attn → iter2_invsqrt_attn | 1 | ∅ | - | 5 |
| iter2_invsqrt_attn → iter2_ylam_attn | 1 | B1 → M(9) | insert_010_Bootstrap1, insert_011_Modswitch | 9 |
| iter2_ylam_attn → iter2_y_sq2_attn | 8 | ∅ | - | 8 |
| iter2_y_sq2_attn → iter3_y_sq_attn | 8 | ∅ | - | 7 |
| iter2_y_sq2_attn → iter3_ylam_attn | 8 | M(5) | insert_012_Modswitch | 5 |
| iter3_y_sq_attn → iter3_sum_s_attn | 8 | ∅ | - | 6 |
| iter3_sum_s_attn → iter3_affine_s_attn | 1 | ∅ | - | 6 |
| iter3_affine_s_attn → iter3_invsqrt_attn | 1 | ∅ | - | 5 |
| iter3_invsqrt_attn → iter3_ylam_attn | 1 | B1 → M(5) | insert_013_Bootstrap1, insert_014_Modswitch | 5 |
| iter3_ylam_attn → iter3_S_attn | 8 | ∅ | - | 4 |
| iter3_S_attn → conj_S_attn | 8 | ∅ | - | 3 |
| conj_S_attn → S_mask_attn | 4 | ∅ | - | 3 |
| S_mask_attn → conj_back_S_attn | 64 | ∅ | - | 2 |
| conj_back_S_attn → SV_mul_attn | 128 | ∅ | - | 2 |
| SV_mul_attn → rotate_SV_attn | 2 | B1 → M(8) | insert_015_Bootstrap1, insert_016_Modswitch | 8 |
| rotate_SV_attn → x_SV_Wo_attn | 32 | ∅ | - | 8 |
| x_SV_Wo_attn → x_mask_attn | 8 | ∅ | - | 6 |
| x_mask_attn → add_out_attn | 8 | ∅ | - | 5 |
| X_div2_attn → add_out_attn | 8 | ∅ | - | 5 |
| add_out_attn → x_mask2_attn | 8 | ∅ | - | 5 |
| x_mask2_attn → sum_mu_attn | 8 | ∅ | - | 4 |
| x_mask2_attn → add_z_attn | 8 | M(2) | insert_017_Modswitch | 2 |
| sum_mu_attn → mask_mu_attn | 1 | ∅ | - | 4 |
| mask_mu_attn → div_768_attn | 1 | ∅ | - | 3 |
| div_768_attn → add_z_attn | 1 | ∅ | - | 2 |
| add_z_attn → mul_z_sq_attn | 8 | ∅ | - | 2 |
| add_z_attn → mul_z_gamma_attn | 8 | ∅ | - | 2 |
| mul_z_sq_attn → sum_y_attn | 8 | ∅ | - | 1 |
| sum_y_attn → mul_var_attn | 1 | ∅ | - | 1 |
| mul_var_attn → invsqrt_var_attn | 1 | B1 → M(7) | insert_018_Bootstrap1, insert_019_Modswitch | 7 |
| invsqrt_var_attn → mask_lam_attn | 1 | ∅ | - | 2 |
| mask_lam_attn → mul_X_out_attn | 1 | ∅ | - | 1 |
| mul_z_gamma_attn → mul_X_out_attn | 8 | ∅ | - | 1 |
| mul_X_out_attn → X_out_attn | 8 | ∅ | - | 0 |
| X_out_attn → Conj_X_mlp | 8 | ∅ | - | 0 |
| Conj_X_mlp → Mul_mask_mlp | 4 | B1 | insert_020_Bootstrap1 | 14 |
| Mul_mask_mlp → PCMM3_mlp | 64 | ∅ | - | 13 |
| PCMM3_mlp → Mul_affine_mlp | 16 | ∅ | - | 11 |
| Mul_affine_mlp → GELU_mlp | 16 | ∅ | - | 10 |
| GELU_mlp → PCMM4_mlp | 16 | ∅ | - | 2 |
| PCMM4_mlp → Add_res_mlp | 8 | ∅ | - | 0 |
| X_out_attn → Add_res_mlp | 8 | ∅ | - | 0 |
| Add_res_mlp → x_mask2_mlp | 8 | B2 → M(12) | insert_021_Bootstrap2, insert_022_Modswitch | 12 |
| x_mask2_mlp → sum_mu_mlp | 8 | ∅ | - | 11 |
| x_mask2_mlp → add_z_mlp | 8 | M(9) | insert_023_Modswitch | 9 |
| sum_mu_mlp → mask_mu_mlp | 1 | ∅ | - | 11 |
| mask_mu_mlp → div_768_mlp | 1 | ∅ | - | 10 |
| div_768_mlp → add_z_mlp | 1 | ∅ | - | 9 |
| add_z_mlp → mul_z_sq_mlp | 8 | ∅ | - | 9 |
| add_z_mlp → mul_z_gamma_mlp | 8 | M(2) | insert_024_Modswitch | 2 |
| mul_z_sq_mlp → sum_y_mlp | 8 | ∅ | - | 8 |
| sum_y_mlp → mul_var_mlp | 1 | ∅ | - | 8 |
| mul_var_mlp → invsqrt_var_mlp | 1 | ∅ | - | 7 |
| invsqrt_var_mlp → mask_lam_mlp | 1 | ∅ | - | 2 |
| mask_lam_mlp → mul_X_out_mlp | 1 | ∅ | - | 1 |
| mul_z_gamma_mlp → mul_X_out_mlp | 8 | ∅ | - | 1 |
| mul_X_out_mlp → X_out_mlp | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_attn | 10 | 10 |
| Conj_back_X_attn | 6 | 6 |
| X_div2_attn | 6 | 5 |
| V_Wv_attn | 4 | 2 |
| Conj_V_attn | 2 | 2 |
| Q_Wq_attn | 6 | 4 |
| K_Wk_attn | 6 | 4 |
| QK_mul_attn | 4 | 0 |
| qk_div2_attn | 7 | 6 |
| qk_affine_attn | 6 | 5 |
| exp_y_attn | 5 | 0 |
| mask_y_attn | 12 | 11 |
| iter1_y_sq_attn | 10 | 9 |
| iter1_sum_s_attn | 9 | 9 |
| iter1_affine_s_attn | 9 | 8 |
| iter1_invsqrt_attn | 8 | 0 |
| iter1_ylam_attn | 11 | 10 |
| iter1_y_sq2_attn | 10 | 9 |
| iter2_y_sq_attn | 7 | 6 |
| iter2_sum_s_attn | 6 | 6 |
| iter2_affine_s_attn | 6 | 5 |
| iter2_invsqrt_attn | 5 | 0 |
| iter2_ylam_attn | 9 | 8 |
| iter2_y_sq2_attn | 8 | 7 |
| iter3_y_sq_attn | 7 | 6 |
| iter3_sum_s_attn | 6 | 6 |
| iter3_affine_s_attn | 6 | 5 |
| iter3_invsqrt_attn | 5 | 0 |
| iter3_ylam_attn | 5 | 4 |
| iter3_S_attn | 4 | 3 |
| conj_S_attn | 3 | 3 |
| S_mask_attn | 3 | 2 |
| conj_back_S_attn | 2 | 2 |
| SV_mul_attn | 2 | 0 |
| rotate_SV_attn | 8 | 8 |
| x_SV_Wo_attn | 8 | 6 |
| x_mask_attn | 6 | 5 |
| add_out_attn | 5 | 5 |
| x_mask2_attn | 5 | 4 |
| sum_mu_attn | 4 | 4 |
| mask_mu_attn | 4 | 3 |
| div_768_attn | 3 | 2 |
| add_z_attn | 2 | 2 |
| mul_z_sq_attn | 2 | 1 |
| sum_y_attn | 1 | 1 |
| mul_var_attn | 1 | 0 |
| invsqrt_var_attn | 7 | 2 |
| mask_lam_attn | 2 | 1 |
| mul_z_gamma_attn | 2 | 1 |
| mul_X_out_attn | 1 | 0 |
| X_out_attn | 0 | 0 |
| Conj_X_mlp | 0 | 0 |
| Mul_mask_mlp | 14 | 13 |
| PCMM3_mlp | 13 | 11 |
| Mul_affine_mlp | 11 | 10 |
| GELU_mlp | 10 | 2 |
| PCMM4_mlp | 2 | 0 |
| Add_res_mlp | 0 | 0 |
| x_mask2_mlp | 12 | 11 |
| sum_mu_mlp | 11 | 11 |
| mask_mu_mlp | 11 | 10 |
| div_768_mlp | 10 | 9 |
| add_z_mlp | 9 | 9 |
| mul_z_sq_mlp | 9 | 8 |
| sum_y_mlp | 8 | 8 |
| mul_var_mlp | 8 | 7 |
| invsqrt_var_mlp | 7 | 2 |
| mask_lam_mlp | 2 | 1 |
| mul_z_gamma_mlp | 2 | 1 |
| mul_X_out_mlp | 1 | 0 |
| X_out_mlp | 0 | 0 |
| insert_000_Modswitch | 10 | 6 |
| insert_001_Modswitch | 10 | 4 |
| insert_002_Bootstrap2 | 0 | 13 |
| insert_003_Modswitch | 13 | 7 |
| insert_004_Bootstrap2 | 0 | 13 |
| insert_005_Modswitch | 13 | 12 |
| insert_006_Modswitch | 11 | 10 |
| insert_007_Bootstrap1 | 0 | 14 |
| insert_008_Modswitch | 14 | 11 |
| insert_009_Modswitch | 9 | 7 |
| insert_010_Bootstrap1 | 0 | 14 |
| insert_011_Modswitch | 14 | 9 |
| insert_012_Modswitch | 7 | 5 |
| insert_013_Bootstrap1 | 0 | 14 |
| insert_014_Modswitch | 14 | 5 |
| insert_015_Bootstrap1 | 0 | 14 |
| insert_016_Modswitch | 14 | 8 |
| insert_017_Modswitch | 4 | 2 |
| insert_018_Bootstrap1 | 0 | 14 |
| insert_019_Modswitch | 14 | 7 |
| insert_020_Bootstrap1 | 0 | 14 |
| insert_021_Bootstrap2 | 0 | 13 |
| insert_022_Modswitch | 13 | 12 |
| insert_023_Modswitch | 11 | 9 |
| insert_024_Modswitch | 9 | 2 |

## combined / L_init=11

延迟 67607.6188 ms；#B1=10；#B2=12；depth=88；budget=307；utilization=0.286645。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_attn → Conj_back_X_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| X_in_attn → V_Wv_attn | 4 | M(4) | insert_001_Modswitch | 4 |
| X_in_attn → Q_Wq_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| X_in_attn → K_Wk_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| Conj_back_X_attn → X_div2_attn | 8 | ∅ | - | 6 |
| V_Wv_attn → Conj_V_attn | 4 | ∅ | - | 2 |
| Q_Wq_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| K_Wk_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| Conj_V_attn → SV_mul_attn | 2 | ∅ | - | 2 |
| QK_mul_attn → qk_div2_attn | 8 | B2 → M(7) | insert_002_Bootstrap2, insert_003_Modswitch | 7 |
| qk_div2_attn → qk_affine_attn | 8 | ∅ | - | 6 |
| qk_affine_attn → exp_y_attn | 8 | ∅ | - | 5 |
| exp_y_attn → mask_y_attn | 8 | B2 → M(12) | insert_004_Bootstrap2, insert_005_Modswitch | 12 |
| mask_y_attn → iter1_y_sq_attn | 8 | M(10) | insert_006_Modswitch | 10 |
| mask_y_attn → iter1_ylam_attn | 8 | ∅ | - | 11 |
| iter1_y_sq_attn → iter1_sum_s_attn | 8 | ∅ | - | 9 |
| iter1_sum_s_attn → iter1_affine_s_attn | 1 | ∅ | - | 9 |
| iter1_affine_s_attn → iter1_invsqrt_attn | 1 | ∅ | - | 8 |
| iter1_invsqrt_attn → iter1_ylam_attn | 1 | B1 → M(11) | insert_007_Bootstrap1, insert_008_Modswitch | 11 |
| iter1_ylam_attn → iter1_y_sq2_attn | 8 | ∅ | - | 10 |
| iter1_y_sq2_attn → iter2_y_sq_attn | 8 | M(7) | insert_009_Modswitch | 7 |
| iter1_y_sq2_attn → iter2_ylam_attn | 8 | ∅ | - | 9 |
| iter2_y_sq_attn → iter2_sum_s_attn | 8 | ∅ | - | 6 |
| iter2_sum_s_attn → iter2_affine_s_attn | 1 | ∅ | - | 6 |
| iter2_affine_s_attn → iter2_invsqrt_attn | 1 | ∅ | - | 5 |
| iter2_invsqrt_attn → iter2_ylam_attn | 1 | B1 → M(9) | insert_010_Bootstrap1, insert_011_Modswitch | 9 |
| iter2_ylam_attn → iter2_y_sq2_attn | 8 | ∅ | - | 8 |
| iter2_y_sq2_attn → iter3_y_sq_attn | 8 | ∅ | - | 7 |
| iter2_y_sq2_attn → iter3_ylam_attn | 8 | M(5) | insert_012_Modswitch | 5 |
| iter3_y_sq_attn → iter3_sum_s_attn | 8 | ∅ | - | 6 |
| iter3_sum_s_attn → iter3_affine_s_attn | 1 | ∅ | - | 6 |
| iter3_affine_s_attn → iter3_invsqrt_attn | 1 | ∅ | - | 5 |
| iter3_invsqrt_attn → iter3_ylam_attn | 1 | B1 → M(5) | insert_013_Bootstrap1, insert_014_Modswitch | 5 |
| iter3_ylam_attn → iter3_S_attn | 8 | ∅ | - | 4 |
| iter3_S_attn → conj_S_attn | 8 | ∅ | - | 3 |
| conj_S_attn → S_mask_attn | 4 | ∅ | - | 3 |
| S_mask_attn → conj_back_S_attn | 64 | ∅ | - | 2 |
| conj_back_S_attn → SV_mul_attn | 128 | ∅ | - | 2 |
| SV_mul_attn → rotate_SV_attn | 2 | B1 → M(8) | insert_015_Bootstrap1, insert_016_Modswitch | 8 |
| rotate_SV_attn → x_SV_Wo_attn | 32 | ∅ | - | 8 |
| x_SV_Wo_attn → x_mask_attn | 8 | ∅ | - | 6 |
| x_mask_attn → add_out_attn | 8 | ∅ | - | 5 |
| X_div2_attn → add_out_attn | 8 | ∅ | - | 5 |
| add_out_attn → x_mask2_attn | 8 | ∅ | - | 5 |
| x_mask2_attn → sum_mu_attn | 8 | ∅ | - | 4 |
| x_mask2_attn → add_z_attn | 8 | M(2) | insert_017_Modswitch | 2 |
| sum_mu_attn → mask_mu_attn | 1 | ∅ | - | 4 |
| mask_mu_attn → div_768_attn | 1 | ∅ | - | 3 |
| div_768_attn → add_z_attn | 1 | ∅ | - | 2 |
| add_z_attn → mul_z_sq_attn | 8 | ∅ | - | 2 |
| add_z_attn → mul_z_gamma_attn | 8 | ∅ | - | 2 |
| mul_z_sq_attn → sum_y_attn | 8 | ∅ | - | 1 |
| sum_y_attn → mul_var_attn | 1 | ∅ | - | 1 |
| mul_var_attn → invsqrt_var_attn | 1 | B1 → M(7) | insert_018_Bootstrap1, insert_019_Modswitch | 7 |
| invsqrt_var_attn → mask_lam_attn | 1 | ∅ | - | 2 |
| mask_lam_attn → mul_X_out_attn | 1 | ∅ | - | 1 |
| mul_z_gamma_attn → mul_X_out_attn | 8 | ∅ | - | 1 |
| mul_X_out_attn → X_out_attn | 8 | ∅ | - | 0 |
| X_out_attn → Conj_X_mlp | 8 | ∅ | - | 0 |
| Conj_X_mlp → Mul_mask_mlp | 4 | B1 | insert_020_Bootstrap1 | 14 |
| Mul_mask_mlp → PCMM3_mlp | 64 | ∅ | - | 13 |
| PCMM3_mlp → Mul_affine_mlp | 16 | ∅ | - | 11 |
| Mul_affine_mlp → GELU_mlp | 16 | ∅ | - | 10 |
| GELU_mlp → PCMM4_mlp | 16 | ∅ | - | 2 |
| PCMM4_mlp → Add_res_mlp | 8 | ∅ | - | 0 |
| X_out_attn → Add_res_mlp | 8 | ∅ | - | 0 |
| Add_res_mlp → x_mask2_mlp | 8 | B2 → M(12) | insert_021_Bootstrap2, insert_022_Modswitch | 12 |
| x_mask2_mlp → sum_mu_mlp | 8 | ∅ | - | 11 |
| x_mask2_mlp → add_z_mlp | 8 | M(9) | insert_023_Modswitch | 9 |
| sum_mu_mlp → mask_mu_mlp | 1 | ∅ | - | 11 |
| mask_mu_mlp → div_768_mlp | 1 | ∅ | - | 10 |
| div_768_mlp → add_z_mlp | 1 | ∅ | - | 9 |
| add_z_mlp → mul_z_sq_mlp | 8 | ∅ | - | 9 |
| add_z_mlp → mul_z_gamma_mlp | 8 | M(2) | insert_024_Modswitch | 2 |
| mul_z_sq_mlp → sum_y_mlp | 8 | ∅ | - | 8 |
| sum_y_mlp → mul_var_mlp | 1 | ∅ | - | 8 |
| mul_var_mlp → invsqrt_var_mlp | 1 | ∅ | - | 7 |
| invsqrt_var_mlp → mask_lam_mlp | 1 | ∅ | - | 2 |
| mask_lam_mlp → mul_X_out_mlp | 1 | ∅ | - | 1 |
| mul_z_gamma_mlp → mul_X_out_mlp | 8 | ∅ | - | 1 |
| mul_X_out_mlp → X_out_mlp | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_attn | 11 | 11 |
| Conj_back_X_attn | 6 | 6 |
| X_div2_attn | 6 | 5 |
| V_Wv_attn | 4 | 2 |
| Conj_V_attn | 2 | 2 |
| Q_Wq_attn | 6 | 4 |
| K_Wk_attn | 6 | 4 |
| QK_mul_attn | 4 | 0 |
| qk_div2_attn | 7 | 6 |
| qk_affine_attn | 6 | 5 |
| exp_y_attn | 5 | 0 |
| mask_y_attn | 12 | 11 |
| iter1_y_sq_attn | 10 | 9 |
| iter1_sum_s_attn | 9 | 9 |
| iter1_affine_s_attn | 9 | 8 |
| iter1_invsqrt_attn | 8 | 0 |
| iter1_ylam_attn | 11 | 10 |
| iter1_y_sq2_attn | 10 | 9 |
| iter2_y_sq_attn | 7 | 6 |
| iter2_sum_s_attn | 6 | 6 |
| iter2_affine_s_attn | 6 | 5 |
| iter2_invsqrt_attn | 5 | 0 |
| iter2_ylam_attn | 9 | 8 |
| iter2_y_sq2_attn | 8 | 7 |
| iter3_y_sq_attn | 7 | 6 |
| iter3_sum_s_attn | 6 | 6 |
| iter3_affine_s_attn | 6 | 5 |
| iter3_invsqrt_attn | 5 | 0 |
| iter3_ylam_attn | 5 | 4 |
| iter3_S_attn | 4 | 3 |
| conj_S_attn | 3 | 3 |
| S_mask_attn | 3 | 2 |
| conj_back_S_attn | 2 | 2 |
| SV_mul_attn | 2 | 0 |
| rotate_SV_attn | 8 | 8 |
| x_SV_Wo_attn | 8 | 6 |
| x_mask_attn | 6 | 5 |
| add_out_attn | 5 | 5 |
| x_mask2_attn | 5 | 4 |
| sum_mu_attn | 4 | 4 |
| mask_mu_attn | 4 | 3 |
| div_768_attn | 3 | 2 |
| add_z_attn | 2 | 2 |
| mul_z_sq_attn | 2 | 1 |
| sum_y_attn | 1 | 1 |
| mul_var_attn | 1 | 0 |
| invsqrt_var_attn | 7 | 2 |
| mask_lam_attn | 2 | 1 |
| mul_z_gamma_attn | 2 | 1 |
| mul_X_out_attn | 1 | 0 |
| X_out_attn | 0 | 0 |
| Conj_X_mlp | 0 | 0 |
| Mul_mask_mlp | 14 | 13 |
| PCMM3_mlp | 13 | 11 |
| Mul_affine_mlp | 11 | 10 |
| GELU_mlp | 10 | 2 |
| PCMM4_mlp | 2 | 0 |
| Add_res_mlp | 0 | 0 |
| x_mask2_mlp | 12 | 11 |
| sum_mu_mlp | 11 | 11 |
| mask_mu_mlp | 11 | 10 |
| div_768_mlp | 10 | 9 |
| add_z_mlp | 9 | 9 |
| mul_z_sq_mlp | 9 | 8 |
| sum_y_mlp | 8 | 8 |
| mul_var_mlp | 8 | 7 |
| invsqrt_var_mlp | 7 | 2 |
| mask_lam_mlp | 2 | 1 |
| mul_z_gamma_mlp | 2 | 1 |
| mul_X_out_mlp | 1 | 0 |
| X_out_mlp | 0 | 0 |
| insert_000_Modswitch | 11 | 6 |
| insert_001_Modswitch | 11 | 4 |
| insert_002_Bootstrap2 | 0 | 13 |
| insert_003_Modswitch | 13 | 7 |
| insert_004_Bootstrap2 | 0 | 13 |
| insert_005_Modswitch | 13 | 12 |
| insert_006_Modswitch | 11 | 10 |
| insert_007_Bootstrap1 | 0 | 14 |
| insert_008_Modswitch | 14 | 11 |
| insert_009_Modswitch | 9 | 7 |
| insert_010_Bootstrap1 | 0 | 14 |
| insert_011_Modswitch | 14 | 9 |
| insert_012_Modswitch | 7 | 5 |
| insert_013_Bootstrap1 | 0 | 14 |
| insert_014_Modswitch | 14 | 5 |
| insert_015_Bootstrap1 | 0 | 14 |
| insert_016_Modswitch | 14 | 8 |
| insert_017_Modswitch | 4 | 2 |
| insert_018_Bootstrap1 | 0 | 14 |
| insert_019_Modswitch | 14 | 7 |
| insert_020_Bootstrap1 | 0 | 14 |
| insert_021_Bootstrap2 | 0 | 13 |
| insert_022_Modswitch | 13 | 12 |
| insert_023_Modswitch | 11 | 9 |
| insert_024_Modswitch | 9 | 2 |

## combined / L_init=12

延迟 67607.6188 ms；#B1=10；#B2=12；depth=88；budget=308；utilization=0.285714。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_attn → Conj_back_X_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| X_in_attn → V_Wv_attn | 4 | M(4) | insert_001_Modswitch | 4 |
| X_in_attn → Q_Wq_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| X_in_attn → K_Wk_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| Conj_back_X_attn → X_div2_attn | 8 | ∅ | - | 6 |
| V_Wv_attn → Conj_V_attn | 4 | ∅ | - | 2 |
| Q_Wq_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| K_Wk_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| Conj_V_attn → SV_mul_attn | 2 | ∅ | - | 2 |
| QK_mul_attn → qk_div2_attn | 8 | B2 → M(7) | insert_002_Bootstrap2, insert_003_Modswitch | 7 |
| qk_div2_attn → qk_affine_attn | 8 | ∅ | - | 6 |
| qk_affine_attn → exp_y_attn | 8 | ∅ | - | 5 |
| exp_y_attn → mask_y_attn | 8 | B2 → M(12) | insert_004_Bootstrap2, insert_005_Modswitch | 12 |
| mask_y_attn → iter1_y_sq_attn | 8 | M(10) | insert_006_Modswitch | 10 |
| mask_y_attn → iter1_ylam_attn | 8 | ∅ | - | 11 |
| iter1_y_sq_attn → iter1_sum_s_attn | 8 | ∅ | - | 9 |
| iter1_sum_s_attn → iter1_affine_s_attn | 1 | ∅ | - | 9 |
| iter1_affine_s_attn → iter1_invsqrt_attn | 1 | ∅ | - | 8 |
| iter1_invsqrt_attn → iter1_ylam_attn | 1 | B1 → M(11) | insert_007_Bootstrap1, insert_008_Modswitch | 11 |
| iter1_ylam_attn → iter1_y_sq2_attn | 8 | ∅ | - | 10 |
| iter1_y_sq2_attn → iter2_y_sq_attn | 8 | M(7) | insert_009_Modswitch | 7 |
| iter1_y_sq2_attn → iter2_ylam_attn | 8 | ∅ | - | 9 |
| iter2_y_sq_attn → iter2_sum_s_attn | 8 | ∅ | - | 6 |
| iter2_sum_s_attn → iter2_affine_s_attn | 1 | ∅ | - | 6 |
| iter2_affine_s_attn → iter2_invsqrt_attn | 1 | ∅ | - | 5 |
| iter2_invsqrt_attn → iter2_ylam_attn | 1 | B1 → M(9) | insert_010_Bootstrap1, insert_011_Modswitch | 9 |
| iter2_ylam_attn → iter2_y_sq2_attn | 8 | ∅ | - | 8 |
| iter2_y_sq2_attn → iter3_y_sq_attn | 8 | ∅ | - | 7 |
| iter2_y_sq2_attn → iter3_ylam_attn | 8 | M(5) | insert_012_Modswitch | 5 |
| iter3_y_sq_attn → iter3_sum_s_attn | 8 | ∅ | - | 6 |
| iter3_sum_s_attn → iter3_affine_s_attn | 1 | ∅ | - | 6 |
| iter3_affine_s_attn → iter3_invsqrt_attn | 1 | ∅ | - | 5 |
| iter3_invsqrt_attn → iter3_ylam_attn | 1 | B1 → M(5) | insert_013_Bootstrap1, insert_014_Modswitch | 5 |
| iter3_ylam_attn → iter3_S_attn | 8 | ∅ | - | 4 |
| iter3_S_attn → conj_S_attn | 8 | ∅ | - | 3 |
| conj_S_attn → S_mask_attn | 4 | ∅ | - | 3 |
| S_mask_attn → conj_back_S_attn | 64 | ∅ | - | 2 |
| conj_back_S_attn → SV_mul_attn | 128 | ∅ | - | 2 |
| SV_mul_attn → rotate_SV_attn | 2 | B1 → M(8) | insert_015_Bootstrap1, insert_016_Modswitch | 8 |
| rotate_SV_attn → x_SV_Wo_attn | 32 | ∅ | - | 8 |
| x_SV_Wo_attn → x_mask_attn | 8 | ∅ | - | 6 |
| x_mask_attn → add_out_attn | 8 | ∅ | - | 5 |
| X_div2_attn → add_out_attn | 8 | ∅ | - | 5 |
| add_out_attn → x_mask2_attn | 8 | ∅ | - | 5 |
| x_mask2_attn → sum_mu_attn | 8 | ∅ | - | 4 |
| x_mask2_attn → add_z_attn | 8 | M(2) | insert_017_Modswitch | 2 |
| sum_mu_attn → mask_mu_attn | 1 | ∅ | - | 4 |
| mask_mu_attn → div_768_attn | 1 | ∅ | - | 3 |
| div_768_attn → add_z_attn | 1 | ∅ | - | 2 |
| add_z_attn → mul_z_sq_attn | 8 | ∅ | - | 2 |
| add_z_attn → mul_z_gamma_attn | 8 | ∅ | - | 2 |
| mul_z_sq_attn → sum_y_attn | 8 | ∅ | - | 1 |
| sum_y_attn → mul_var_attn | 1 | ∅ | - | 1 |
| mul_var_attn → invsqrt_var_attn | 1 | B1 → M(7) | insert_018_Bootstrap1, insert_019_Modswitch | 7 |
| invsqrt_var_attn → mask_lam_attn | 1 | ∅ | - | 2 |
| mask_lam_attn → mul_X_out_attn | 1 | ∅ | - | 1 |
| mul_z_gamma_attn → mul_X_out_attn | 8 | ∅ | - | 1 |
| mul_X_out_attn → X_out_attn | 8 | ∅ | - | 0 |
| X_out_attn → Conj_X_mlp | 8 | ∅ | - | 0 |
| Conj_X_mlp → Mul_mask_mlp | 4 | B1 | insert_020_Bootstrap1 | 14 |
| Mul_mask_mlp → PCMM3_mlp | 64 | ∅ | - | 13 |
| PCMM3_mlp → Mul_affine_mlp | 16 | ∅ | - | 11 |
| Mul_affine_mlp → GELU_mlp | 16 | ∅ | - | 10 |
| GELU_mlp → PCMM4_mlp | 16 | ∅ | - | 2 |
| PCMM4_mlp → Add_res_mlp | 8 | ∅ | - | 0 |
| X_out_attn → Add_res_mlp | 8 | ∅ | - | 0 |
| Add_res_mlp → x_mask2_mlp | 8 | B2 → M(12) | insert_021_Bootstrap2, insert_022_Modswitch | 12 |
| x_mask2_mlp → sum_mu_mlp | 8 | ∅ | - | 11 |
| x_mask2_mlp → add_z_mlp | 8 | M(9) | insert_023_Modswitch | 9 |
| sum_mu_mlp → mask_mu_mlp | 1 | ∅ | - | 11 |
| mask_mu_mlp → div_768_mlp | 1 | ∅ | - | 10 |
| div_768_mlp → add_z_mlp | 1 | ∅ | - | 9 |
| add_z_mlp → mul_z_sq_mlp | 8 | ∅ | - | 9 |
| add_z_mlp → mul_z_gamma_mlp | 8 | M(2) | insert_024_Modswitch | 2 |
| mul_z_sq_mlp → sum_y_mlp | 8 | ∅ | - | 8 |
| sum_y_mlp → mul_var_mlp | 1 | ∅ | - | 8 |
| mul_var_mlp → invsqrt_var_mlp | 1 | ∅ | - | 7 |
| invsqrt_var_mlp → mask_lam_mlp | 1 | ∅ | - | 2 |
| mask_lam_mlp → mul_X_out_mlp | 1 | ∅ | - | 1 |
| mul_z_gamma_mlp → mul_X_out_mlp | 8 | ∅ | - | 1 |
| mul_X_out_mlp → X_out_mlp | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_attn | 12 | 12 |
| Conj_back_X_attn | 6 | 6 |
| X_div2_attn | 6 | 5 |
| V_Wv_attn | 4 | 2 |
| Conj_V_attn | 2 | 2 |
| Q_Wq_attn | 6 | 4 |
| K_Wk_attn | 6 | 4 |
| QK_mul_attn | 4 | 0 |
| qk_div2_attn | 7 | 6 |
| qk_affine_attn | 6 | 5 |
| exp_y_attn | 5 | 0 |
| mask_y_attn | 12 | 11 |
| iter1_y_sq_attn | 10 | 9 |
| iter1_sum_s_attn | 9 | 9 |
| iter1_affine_s_attn | 9 | 8 |
| iter1_invsqrt_attn | 8 | 0 |
| iter1_ylam_attn | 11 | 10 |
| iter1_y_sq2_attn | 10 | 9 |
| iter2_y_sq_attn | 7 | 6 |
| iter2_sum_s_attn | 6 | 6 |
| iter2_affine_s_attn | 6 | 5 |
| iter2_invsqrt_attn | 5 | 0 |
| iter2_ylam_attn | 9 | 8 |
| iter2_y_sq2_attn | 8 | 7 |
| iter3_y_sq_attn | 7 | 6 |
| iter3_sum_s_attn | 6 | 6 |
| iter3_affine_s_attn | 6 | 5 |
| iter3_invsqrt_attn | 5 | 0 |
| iter3_ylam_attn | 5 | 4 |
| iter3_S_attn | 4 | 3 |
| conj_S_attn | 3 | 3 |
| S_mask_attn | 3 | 2 |
| conj_back_S_attn | 2 | 2 |
| SV_mul_attn | 2 | 0 |
| rotate_SV_attn | 8 | 8 |
| x_SV_Wo_attn | 8 | 6 |
| x_mask_attn | 6 | 5 |
| add_out_attn | 5 | 5 |
| x_mask2_attn | 5 | 4 |
| sum_mu_attn | 4 | 4 |
| mask_mu_attn | 4 | 3 |
| div_768_attn | 3 | 2 |
| add_z_attn | 2 | 2 |
| mul_z_sq_attn | 2 | 1 |
| sum_y_attn | 1 | 1 |
| mul_var_attn | 1 | 0 |
| invsqrt_var_attn | 7 | 2 |
| mask_lam_attn | 2 | 1 |
| mul_z_gamma_attn | 2 | 1 |
| mul_X_out_attn | 1 | 0 |
| X_out_attn | 0 | 0 |
| Conj_X_mlp | 0 | 0 |
| Mul_mask_mlp | 14 | 13 |
| PCMM3_mlp | 13 | 11 |
| Mul_affine_mlp | 11 | 10 |
| GELU_mlp | 10 | 2 |
| PCMM4_mlp | 2 | 0 |
| Add_res_mlp | 0 | 0 |
| x_mask2_mlp | 12 | 11 |
| sum_mu_mlp | 11 | 11 |
| mask_mu_mlp | 11 | 10 |
| div_768_mlp | 10 | 9 |
| add_z_mlp | 9 | 9 |
| mul_z_sq_mlp | 9 | 8 |
| sum_y_mlp | 8 | 8 |
| mul_var_mlp | 8 | 7 |
| invsqrt_var_mlp | 7 | 2 |
| mask_lam_mlp | 2 | 1 |
| mul_z_gamma_mlp | 2 | 1 |
| mul_X_out_mlp | 1 | 0 |
| X_out_mlp | 0 | 0 |
| insert_000_Modswitch | 12 | 6 |
| insert_001_Modswitch | 12 | 4 |
| insert_002_Bootstrap2 | 0 | 13 |
| insert_003_Modswitch | 13 | 7 |
| insert_004_Bootstrap2 | 0 | 13 |
| insert_005_Modswitch | 13 | 12 |
| insert_006_Modswitch | 11 | 10 |
| insert_007_Bootstrap1 | 0 | 14 |
| insert_008_Modswitch | 14 | 11 |
| insert_009_Modswitch | 9 | 7 |
| insert_010_Bootstrap1 | 0 | 14 |
| insert_011_Modswitch | 14 | 9 |
| insert_012_Modswitch | 7 | 5 |
| insert_013_Bootstrap1 | 0 | 14 |
| insert_014_Modswitch | 14 | 5 |
| insert_015_Bootstrap1 | 0 | 14 |
| insert_016_Modswitch | 14 | 8 |
| insert_017_Modswitch | 4 | 2 |
| insert_018_Bootstrap1 | 0 | 14 |
| insert_019_Modswitch | 14 | 7 |
| insert_020_Bootstrap1 | 0 | 14 |
| insert_021_Bootstrap2 | 0 | 13 |
| insert_022_Modswitch | 13 | 12 |
| insert_023_Modswitch | 11 | 9 |
| insert_024_Modswitch | 9 | 2 |

## combined / L_init=13

延迟 67607.6188 ms；#B1=10；#B2=12；depth=88；budget=309；utilization=0.284790。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_attn → Conj_back_X_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| X_in_attn → V_Wv_attn | 4 | M(4) | insert_001_Modswitch | 4 |
| X_in_attn → Q_Wq_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| X_in_attn → K_Wk_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| Conj_back_X_attn → X_div2_attn | 8 | ∅ | - | 6 |
| V_Wv_attn → Conj_V_attn | 4 | ∅ | - | 2 |
| Q_Wq_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| K_Wk_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| Conj_V_attn → SV_mul_attn | 2 | ∅ | - | 2 |
| QK_mul_attn → qk_div2_attn | 8 | B2 → M(7) | insert_002_Bootstrap2, insert_003_Modswitch | 7 |
| qk_div2_attn → qk_affine_attn | 8 | ∅ | - | 6 |
| qk_affine_attn → exp_y_attn | 8 | ∅ | - | 5 |
| exp_y_attn → mask_y_attn | 8 | B2 → M(12) | insert_004_Bootstrap2, insert_005_Modswitch | 12 |
| mask_y_attn → iter1_y_sq_attn | 8 | M(10) | insert_006_Modswitch | 10 |
| mask_y_attn → iter1_ylam_attn | 8 | ∅ | - | 11 |
| iter1_y_sq_attn → iter1_sum_s_attn | 8 | ∅ | - | 9 |
| iter1_sum_s_attn → iter1_affine_s_attn | 1 | ∅ | - | 9 |
| iter1_affine_s_attn → iter1_invsqrt_attn | 1 | ∅ | - | 8 |
| iter1_invsqrt_attn → iter1_ylam_attn | 1 | B1 → M(11) | insert_007_Bootstrap1, insert_008_Modswitch | 11 |
| iter1_ylam_attn → iter1_y_sq2_attn | 8 | ∅ | - | 10 |
| iter1_y_sq2_attn → iter2_y_sq_attn | 8 | M(7) | insert_009_Modswitch | 7 |
| iter1_y_sq2_attn → iter2_ylam_attn | 8 | ∅ | - | 9 |
| iter2_y_sq_attn → iter2_sum_s_attn | 8 | ∅ | - | 6 |
| iter2_sum_s_attn → iter2_affine_s_attn | 1 | ∅ | - | 6 |
| iter2_affine_s_attn → iter2_invsqrt_attn | 1 | ∅ | - | 5 |
| iter2_invsqrt_attn → iter2_ylam_attn | 1 | B1 → M(9) | insert_010_Bootstrap1, insert_011_Modswitch | 9 |
| iter2_ylam_attn → iter2_y_sq2_attn | 8 | ∅ | - | 8 |
| iter2_y_sq2_attn → iter3_y_sq_attn | 8 | ∅ | - | 7 |
| iter2_y_sq2_attn → iter3_ylam_attn | 8 | M(5) | insert_012_Modswitch | 5 |
| iter3_y_sq_attn → iter3_sum_s_attn | 8 | ∅ | - | 6 |
| iter3_sum_s_attn → iter3_affine_s_attn | 1 | ∅ | - | 6 |
| iter3_affine_s_attn → iter3_invsqrt_attn | 1 | ∅ | - | 5 |
| iter3_invsqrt_attn → iter3_ylam_attn | 1 | B1 → M(5) | insert_013_Bootstrap1, insert_014_Modswitch | 5 |
| iter3_ylam_attn → iter3_S_attn | 8 | ∅ | - | 4 |
| iter3_S_attn → conj_S_attn | 8 | ∅ | - | 3 |
| conj_S_attn → S_mask_attn | 4 | ∅ | - | 3 |
| S_mask_attn → conj_back_S_attn | 64 | ∅ | - | 2 |
| conj_back_S_attn → SV_mul_attn | 128 | ∅ | - | 2 |
| SV_mul_attn → rotate_SV_attn | 2 | B1 → M(8) | insert_015_Bootstrap1, insert_016_Modswitch | 8 |
| rotate_SV_attn → x_SV_Wo_attn | 32 | ∅ | - | 8 |
| x_SV_Wo_attn → x_mask_attn | 8 | ∅ | - | 6 |
| x_mask_attn → add_out_attn | 8 | ∅ | - | 5 |
| X_div2_attn → add_out_attn | 8 | ∅ | - | 5 |
| add_out_attn → x_mask2_attn | 8 | ∅ | - | 5 |
| x_mask2_attn → sum_mu_attn | 8 | ∅ | - | 4 |
| x_mask2_attn → add_z_attn | 8 | M(2) | insert_017_Modswitch | 2 |
| sum_mu_attn → mask_mu_attn | 1 | ∅ | - | 4 |
| mask_mu_attn → div_768_attn | 1 | ∅ | - | 3 |
| div_768_attn → add_z_attn | 1 | ∅ | - | 2 |
| add_z_attn → mul_z_sq_attn | 8 | ∅ | - | 2 |
| add_z_attn → mul_z_gamma_attn | 8 | ∅ | - | 2 |
| mul_z_sq_attn → sum_y_attn | 8 | ∅ | - | 1 |
| sum_y_attn → mul_var_attn | 1 | ∅ | - | 1 |
| mul_var_attn → invsqrt_var_attn | 1 | B1 → M(7) | insert_018_Bootstrap1, insert_019_Modswitch | 7 |
| invsqrt_var_attn → mask_lam_attn | 1 | ∅ | - | 2 |
| mask_lam_attn → mul_X_out_attn | 1 | ∅ | - | 1 |
| mul_z_gamma_attn → mul_X_out_attn | 8 | ∅ | - | 1 |
| mul_X_out_attn → X_out_attn | 8 | ∅ | - | 0 |
| X_out_attn → Conj_X_mlp | 8 | ∅ | - | 0 |
| Conj_X_mlp → Mul_mask_mlp | 4 | B1 | insert_020_Bootstrap1 | 14 |
| Mul_mask_mlp → PCMM3_mlp | 64 | ∅ | - | 13 |
| PCMM3_mlp → Mul_affine_mlp | 16 | ∅ | - | 11 |
| Mul_affine_mlp → GELU_mlp | 16 | ∅ | - | 10 |
| GELU_mlp → PCMM4_mlp | 16 | ∅ | - | 2 |
| PCMM4_mlp → Add_res_mlp | 8 | ∅ | - | 0 |
| X_out_attn → Add_res_mlp | 8 | ∅ | - | 0 |
| Add_res_mlp → x_mask2_mlp | 8 | B2 → M(12) | insert_021_Bootstrap2, insert_022_Modswitch | 12 |
| x_mask2_mlp → sum_mu_mlp | 8 | ∅ | - | 11 |
| x_mask2_mlp → add_z_mlp | 8 | M(9) | insert_023_Modswitch | 9 |
| sum_mu_mlp → mask_mu_mlp | 1 | ∅ | - | 11 |
| mask_mu_mlp → div_768_mlp | 1 | ∅ | - | 10 |
| div_768_mlp → add_z_mlp | 1 | ∅ | - | 9 |
| add_z_mlp → mul_z_sq_mlp | 8 | ∅ | - | 9 |
| add_z_mlp → mul_z_gamma_mlp | 8 | M(2) | insert_024_Modswitch | 2 |
| mul_z_sq_mlp → sum_y_mlp | 8 | ∅ | - | 8 |
| sum_y_mlp → mul_var_mlp | 1 | ∅ | - | 8 |
| mul_var_mlp → invsqrt_var_mlp | 1 | ∅ | - | 7 |
| invsqrt_var_mlp → mask_lam_mlp | 1 | ∅ | - | 2 |
| mask_lam_mlp → mul_X_out_mlp | 1 | ∅ | - | 1 |
| mul_z_gamma_mlp → mul_X_out_mlp | 8 | ∅ | - | 1 |
| mul_X_out_mlp → X_out_mlp | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_attn | 13 | 13 |
| Conj_back_X_attn | 6 | 6 |
| X_div2_attn | 6 | 5 |
| V_Wv_attn | 4 | 2 |
| Conj_V_attn | 2 | 2 |
| Q_Wq_attn | 6 | 4 |
| K_Wk_attn | 6 | 4 |
| QK_mul_attn | 4 | 0 |
| qk_div2_attn | 7 | 6 |
| qk_affine_attn | 6 | 5 |
| exp_y_attn | 5 | 0 |
| mask_y_attn | 12 | 11 |
| iter1_y_sq_attn | 10 | 9 |
| iter1_sum_s_attn | 9 | 9 |
| iter1_affine_s_attn | 9 | 8 |
| iter1_invsqrt_attn | 8 | 0 |
| iter1_ylam_attn | 11 | 10 |
| iter1_y_sq2_attn | 10 | 9 |
| iter2_y_sq_attn | 7 | 6 |
| iter2_sum_s_attn | 6 | 6 |
| iter2_affine_s_attn | 6 | 5 |
| iter2_invsqrt_attn | 5 | 0 |
| iter2_ylam_attn | 9 | 8 |
| iter2_y_sq2_attn | 8 | 7 |
| iter3_y_sq_attn | 7 | 6 |
| iter3_sum_s_attn | 6 | 6 |
| iter3_affine_s_attn | 6 | 5 |
| iter3_invsqrt_attn | 5 | 0 |
| iter3_ylam_attn | 5 | 4 |
| iter3_S_attn | 4 | 3 |
| conj_S_attn | 3 | 3 |
| S_mask_attn | 3 | 2 |
| conj_back_S_attn | 2 | 2 |
| SV_mul_attn | 2 | 0 |
| rotate_SV_attn | 8 | 8 |
| x_SV_Wo_attn | 8 | 6 |
| x_mask_attn | 6 | 5 |
| add_out_attn | 5 | 5 |
| x_mask2_attn | 5 | 4 |
| sum_mu_attn | 4 | 4 |
| mask_mu_attn | 4 | 3 |
| div_768_attn | 3 | 2 |
| add_z_attn | 2 | 2 |
| mul_z_sq_attn | 2 | 1 |
| sum_y_attn | 1 | 1 |
| mul_var_attn | 1 | 0 |
| invsqrt_var_attn | 7 | 2 |
| mask_lam_attn | 2 | 1 |
| mul_z_gamma_attn | 2 | 1 |
| mul_X_out_attn | 1 | 0 |
| X_out_attn | 0 | 0 |
| Conj_X_mlp | 0 | 0 |
| Mul_mask_mlp | 14 | 13 |
| PCMM3_mlp | 13 | 11 |
| Mul_affine_mlp | 11 | 10 |
| GELU_mlp | 10 | 2 |
| PCMM4_mlp | 2 | 0 |
| Add_res_mlp | 0 | 0 |
| x_mask2_mlp | 12 | 11 |
| sum_mu_mlp | 11 | 11 |
| mask_mu_mlp | 11 | 10 |
| div_768_mlp | 10 | 9 |
| add_z_mlp | 9 | 9 |
| mul_z_sq_mlp | 9 | 8 |
| sum_y_mlp | 8 | 8 |
| mul_var_mlp | 8 | 7 |
| invsqrt_var_mlp | 7 | 2 |
| mask_lam_mlp | 2 | 1 |
| mul_z_gamma_mlp | 2 | 1 |
| mul_X_out_mlp | 1 | 0 |
| X_out_mlp | 0 | 0 |
| insert_000_Modswitch | 13 | 6 |
| insert_001_Modswitch | 13 | 4 |
| insert_002_Bootstrap2 | 0 | 13 |
| insert_003_Modswitch | 13 | 7 |
| insert_004_Bootstrap2 | 0 | 13 |
| insert_005_Modswitch | 13 | 12 |
| insert_006_Modswitch | 11 | 10 |
| insert_007_Bootstrap1 | 0 | 14 |
| insert_008_Modswitch | 14 | 11 |
| insert_009_Modswitch | 9 | 7 |
| insert_010_Bootstrap1 | 0 | 14 |
| insert_011_Modswitch | 14 | 9 |
| insert_012_Modswitch | 7 | 5 |
| insert_013_Bootstrap1 | 0 | 14 |
| insert_014_Modswitch | 14 | 5 |
| insert_015_Bootstrap1 | 0 | 14 |
| insert_016_Modswitch | 14 | 8 |
| insert_017_Modswitch | 4 | 2 |
| insert_018_Bootstrap1 | 0 | 14 |
| insert_019_Modswitch | 14 | 7 |
| insert_020_Bootstrap1 | 0 | 14 |
| insert_021_Bootstrap2 | 0 | 13 |
| insert_022_Modswitch | 13 | 12 |
| insert_023_Modswitch | 11 | 9 |
| insert_024_Modswitch | 9 | 2 |

## combined / L_init=14

延迟 67607.6188 ms；#B1=10；#B2=12；depth=88；budget=310；utilization=0.283871。

| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |
|---|---:|---|---|---:|
| X_in_attn → Conj_back_X_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| X_in_attn → V_Wv_attn | 4 | M(4) | insert_001_Modswitch | 4 |
| X_in_attn → Q_Wq_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| X_in_attn → K_Wk_attn | 4 | M(6) | insert_000_Modswitch | 6 |
| Conj_back_X_attn → X_div2_attn | 8 | ∅ | - | 6 |
| V_Wv_attn → Conj_V_attn | 4 | ∅ | - | 2 |
| Q_Wq_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| K_Wk_attn → QK_mul_attn | 4 | ∅ | - | 4 |
| Conj_V_attn → SV_mul_attn | 2 | ∅ | - | 2 |
| QK_mul_attn → qk_div2_attn | 8 | B2 → M(7) | insert_002_Bootstrap2, insert_003_Modswitch | 7 |
| qk_div2_attn → qk_affine_attn | 8 | ∅ | - | 6 |
| qk_affine_attn → exp_y_attn | 8 | ∅ | - | 5 |
| exp_y_attn → mask_y_attn | 8 | B2 → M(12) | insert_004_Bootstrap2, insert_005_Modswitch | 12 |
| mask_y_attn → iter1_y_sq_attn | 8 | M(10) | insert_006_Modswitch | 10 |
| mask_y_attn → iter1_ylam_attn | 8 | ∅ | - | 11 |
| iter1_y_sq_attn → iter1_sum_s_attn | 8 | ∅ | - | 9 |
| iter1_sum_s_attn → iter1_affine_s_attn | 1 | ∅ | - | 9 |
| iter1_affine_s_attn → iter1_invsqrt_attn | 1 | ∅ | - | 8 |
| iter1_invsqrt_attn → iter1_ylam_attn | 1 | B1 → M(11) | insert_007_Bootstrap1, insert_008_Modswitch | 11 |
| iter1_ylam_attn → iter1_y_sq2_attn | 8 | ∅ | - | 10 |
| iter1_y_sq2_attn → iter2_y_sq_attn | 8 | M(7) | insert_009_Modswitch | 7 |
| iter1_y_sq2_attn → iter2_ylam_attn | 8 | ∅ | - | 9 |
| iter2_y_sq_attn → iter2_sum_s_attn | 8 | ∅ | - | 6 |
| iter2_sum_s_attn → iter2_affine_s_attn | 1 | ∅ | - | 6 |
| iter2_affine_s_attn → iter2_invsqrt_attn | 1 | ∅ | - | 5 |
| iter2_invsqrt_attn → iter2_ylam_attn | 1 | B1 → M(9) | insert_010_Bootstrap1, insert_011_Modswitch | 9 |
| iter2_ylam_attn → iter2_y_sq2_attn | 8 | ∅ | - | 8 |
| iter2_y_sq2_attn → iter3_y_sq_attn | 8 | ∅ | - | 7 |
| iter2_y_sq2_attn → iter3_ylam_attn | 8 | M(5) | insert_012_Modswitch | 5 |
| iter3_y_sq_attn → iter3_sum_s_attn | 8 | ∅ | - | 6 |
| iter3_sum_s_attn → iter3_affine_s_attn | 1 | ∅ | - | 6 |
| iter3_affine_s_attn → iter3_invsqrt_attn | 1 | ∅ | - | 5 |
| iter3_invsqrt_attn → iter3_ylam_attn | 1 | B1 → M(5) | insert_013_Bootstrap1, insert_014_Modswitch | 5 |
| iter3_ylam_attn → iter3_S_attn | 8 | ∅ | - | 4 |
| iter3_S_attn → conj_S_attn | 8 | ∅ | - | 3 |
| conj_S_attn → S_mask_attn | 4 | ∅ | - | 3 |
| S_mask_attn → conj_back_S_attn | 64 | ∅ | - | 2 |
| conj_back_S_attn → SV_mul_attn | 128 | ∅ | - | 2 |
| SV_mul_attn → rotate_SV_attn | 2 | B1 → M(8) | insert_015_Bootstrap1, insert_016_Modswitch | 8 |
| rotate_SV_attn → x_SV_Wo_attn | 32 | ∅ | - | 8 |
| x_SV_Wo_attn → x_mask_attn | 8 | ∅ | - | 6 |
| x_mask_attn → add_out_attn | 8 | ∅ | - | 5 |
| X_div2_attn → add_out_attn | 8 | ∅ | - | 5 |
| add_out_attn → x_mask2_attn | 8 | ∅ | - | 5 |
| x_mask2_attn → sum_mu_attn | 8 | ∅ | - | 4 |
| x_mask2_attn → add_z_attn | 8 | M(2) | insert_017_Modswitch | 2 |
| sum_mu_attn → mask_mu_attn | 1 | ∅ | - | 4 |
| mask_mu_attn → div_768_attn | 1 | ∅ | - | 3 |
| div_768_attn → add_z_attn | 1 | ∅ | - | 2 |
| add_z_attn → mul_z_sq_attn | 8 | ∅ | - | 2 |
| add_z_attn → mul_z_gamma_attn | 8 | ∅ | - | 2 |
| mul_z_sq_attn → sum_y_attn | 8 | ∅ | - | 1 |
| sum_y_attn → mul_var_attn | 1 | ∅ | - | 1 |
| mul_var_attn → invsqrt_var_attn | 1 | B1 → M(7) | insert_018_Bootstrap1, insert_019_Modswitch | 7 |
| invsqrt_var_attn → mask_lam_attn | 1 | ∅ | - | 2 |
| mask_lam_attn → mul_X_out_attn | 1 | ∅ | - | 1 |
| mul_z_gamma_attn → mul_X_out_attn | 8 | ∅ | - | 1 |
| mul_X_out_attn → X_out_attn | 8 | ∅ | - | 0 |
| X_out_attn → Conj_X_mlp | 8 | ∅ | - | 0 |
| Conj_X_mlp → Mul_mask_mlp | 4 | B1 | insert_020_Bootstrap1 | 14 |
| Mul_mask_mlp → PCMM3_mlp | 64 | ∅ | - | 13 |
| PCMM3_mlp → Mul_affine_mlp | 16 | ∅ | - | 11 |
| Mul_affine_mlp → GELU_mlp | 16 | ∅ | - | 10 |
| GELU_mlp → PCMM4_mlp | 16 | ∅ | - | 2 |
| PCMM4_mlp → Add_res_mlp | 8 | ∅ | - | 0 |
| X_out_attn → Add_res_mlp | 8 | ∅ | - | 0 |
| Add_res_mlp → x_mask2_mlp | 8 | B2 → M(12) | insert_021_Bootstrap2, insert_022_Modswitch | 12 |
| x_mask2_mlp → sum_mu_mlp | 8 | ∅ | - | 11 |
| x_mask2_mlp → add_z_mlp | 8 | M(9) | insert_023_Modswitch | 9 |
| sum_mu_mlp → mask_mu_mlp | 1 | ∅ | - | 11 |
| mask_mu_mlp → div_768_mlp | 1 | ∅ | - | 10 |
| div_768_mlp → add_z_mlp | 1 | ∅ | - | 9 |
| add_z_mlp → mul_z_sq_mlp | 8 | ∅ | - | 9 |
| add_z_mlp → mul_z_gamma_mlp | 8 | M(2) | insert_024_Modswitch | 2 |
| mul_z_sq_mlp → sum_y_mlp | 8 | ∅ | - | 8 |
| sum_y_mlp → mul_var_mlp | 1 | ∅ | - | 8 |
| mul_var_mlp → invsqrt_var_mlp | 1 | ∅ | - | 7 |
| invsqrt_var_mlp → mask_lam_mlp | 1 | ∅ | - | 2 |
| mask_lam_mlp → mul_X_out_mlp | 1 | ∅ | - | 1 |
| mul_z_gamma_mlp → mul_X_out_mlp | 8 | ∅ | - | 1 |
| mul_X_out_mlp → X_out_mlp | 8 | ∅ | - | 0 |

| 节点 | 输入等级 | 输出等级 |
|---|---:|---:|
| X_in_attn | 14 | 14 |
| Conj_back_X_attn | 6 | 6 |
| X_div2_attn | 6 | 5 |
| V_Wv_attn | 4 | 2 |
| Conj_V_attn | 2 | 2 |
| Q_Wq_attn | 6 | 4 |
| K_Wk_attn | 6 | 4 |
| QK_mul_attn | 4 | 0 |
| qk_div2_attn | 7 | 6 |
| qk_affine_attn | 6 | 5 |
| exp_y_attn | 5 | 0 |
| mask_y_attn | 12 | 11 |
| iter1_y_sq_attn | 10 | 9 |
| iter1_sum_s_attn | 9 | 9 |
| iter1_affine_s_attn | 9 | 8 |
| iter1_invsqrt_attn | 8 | 0 |
| iter1_ylam_attn | 11 | 10 |
| iter1_y_sq2_attn | 10 | 9 |
| iter2_y_sq_attn | 7 | 6 |
| iter2_sum_s_attn | 6 | 6 |
| iter2_affine_s_attn | 6 | 5 |
| iter2_invsqrt_attn | 5 | 0 |
| iter2_ylam_attn | 9 | 8 |
| iter2_y_sq2_attn | 8 | 7 |
| iter3_y_sq_attn | 7 | 6 |
| iter3_sum_s_attn | 6 | 6 |
| iter3_affine_s_attn | 6 | 5 |
| iter3_invsqrt_attn | 5 | 0 |
| iter3_ylam_attn | 5 | 4 |
| iter3_S_attn | 4 | 3 |
| conj_S_attn | 3 | 3 |
| S_mask_attn | 3 | 2 |
| conj_back_S_attn | 2 | 2 |
| SV_mul_attn | 2 | 0 |
| rotate_SV_attn | 8 | 8 |
| x_SV_Wo_attn | 8 | 6 |
| x_mask_attn | 6 | 5 |
| add_out_attn | 5 | 5 |
| x_mask2_attn | 5 | 4 |
| sum_mu_attn | 4 | 4 |
| mask_mu_attn | 4 | 3 |
| div_768_attn | 3 | 2 |
| add_z_attn | 2 | 2 |
| mul_z_sq_attn | 2 | 1 |
| sum_y_attn | 1 | 1 |
| mul_var_attn | 1 | 0 |
| invsqrt_var_attn | 7 | 2 |
| mask_lam_attn | 2 | 1 |
| mul_z_gamma_attn | 2 | 1 |
| mul_X_out_attn | 1 | 0 |
| X_out_attn | 0 | 0 |
| Conj_X_mlp | 0 | 0 |
| Mul_mask_mlp | 14 | 13 |
| PCMM3_mlp | 13 | 11 |
| Mul_affine_mlp | 11 | 10 |
| GELU_mlp | 10 | 2 |
| PCMM4_mlp | 2 | 0 |
| Add_res_mlp | 0 | 0 |
| x_mask2_mlp | 12 | 11 |
| sum_mu_mlp | 11 | 11 |
| mask_mu_mlp | 11 | 10 |
| div_768_mlp | 10 | 9 |
| add_z_mlp | 9 | 9 |
| mul_z_sq_mlp | 9 | 8 |
| sum_y_mlp | 8 | 8 |
| mul_var_mlp | 8 | 7 |
| invsqrt_var_mlp | 7 | 2 |
| mask_lam_mlp | 2 | 1 |
| mul_z_gamma_mlp | 2 | 1 |
| mul_X_out_mlp | 1 | 0 |
| X_out_mlp | 0 | 0 |
| insert_000_Modswitch | 14 | 6 |
| insert_001_Modswitch | 14 | 4 |
| insert_002_Bootstrap2 | 0 | 13 |
| insert_003_Modswitch | 13 | 7 |
| insert_004_Bootstrap2 | 0 | 13 |
| insert_005_Modswitch | 13 | 12 |
| insert_006_Modswitch | 11 | 10 |
| insert_007_Bootstrap1 | 0 | 14 |
| insert_008_Modswitch | 14 | 11 |
| insert_009_Modswitch | 9 | 7 |
| insert_010_Bootstrap1 | 0 | 14 |
| insert_011_Modswitch | 14 | 9 |
| insert_012_Modswitch | 7 | 5 |
| insert_013_Bootstrap1 | 0 | 14 |
| insert_014_Modswitch | 14 | 5 |
| insert_015_Bootstrap1 | 0 | 14 |
| insert_016_Modswitch | 14 | 8 |
| insert_017_Modswitch | 4 | 2 |
| insert_018_Bootstrap1 | 0 | 14 |
| insert_019_Modswitch | 14 | 7 |
| insert_020_Bootstrap1 | 0 | 14 |
| insert_021_Bootstrap2 | 0 | 13 |
| insert_022_Modswitch | 13 | 12 |
| insert_023_Modswitch | 11 | 9 |
| insert_024_Modswitch | 9 | 2 |
