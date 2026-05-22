import numpy as np


def simulate_single_variable(mu, sigma, k, N, seed):
    """
    模擬版本一：單一隨機變數 X。

    這個函數要示範的柴比雪夫不等式是：

        P(|X - μ| >= kσ) <= 1 / k²

    也就是說：

        一個隨機變數 X 距離平均數 μ 超過 k 個標準差 σ 的機率，
        不會超過 1 / k²。

    參數說明：
        mu    : 母體平均數 μ
        sigma : 母體標準差 σ
        k     : 標準差倍數，例如 k=2 代表觀察 μ ± 2σ 之外的比例
        N     : 抽樣數，也就是產生多少個 X
        seed  : 隨機種子，用來讓每次模擬結果可以重現

    回傳：
        X                 : 模擬產生的 N 個單一觀測值
        outside_ratio     : 實際落在 μ ± kσ 外面的比例
        chebyshev_bound   : 柴比雪夫不等式給出的理論上界
        C                 : 實際距離 C = kσ
    """

    # 亂數種子。

    np.random.seed(seed)

    # 從常態分布 N(mu, sigma^2) 中產生 N 個樣本。
    #
    # np.random.normal(loc, scale, size)
    # loc   : 平均數
    # scale : 標準差
    # size  : 要產生幾個樣本
    
    X = np.random.normal(mu, sigma, N)

    # 將「k 倍標準差」轉成真正的距離 C。
    
    C = k * sigma

    # 計算實際落在區間外的比例。
    #
    # np.abs(X - mu) >= C
    # 會得到一組布林值：
    #
    # True  表示該資料點落在 μ ± kσ 外面
    # False 表示該資料點落在 μ ± kσ 裡面
    #
    # np.mean(...) 會把 True 當成 1，False 當成 0，
    # 所以可以直接算出 True 的比例。
    outside_ratio = np.mean(np.abs(X - mu) >= C)

    # 柴比雪夫不等式：
    #
    # P(|X - μ| >= kσ) <= 1 / k²
    #
    # 所以理論上界是 1 / k^2。
    chebyshev_bound = 1 / k**2

    # 因為機率最大只能是 1。
    #
    # 當 k < 1 時，1 / k^2 可能會大於 1，
    # 例如 k = 0.5 時，1 / k^2 = 4。
    #
    # 但機率不可能大於 1，所以顯示時把它限制在 1。
    chebyshev_bound = min(chebyshev_bound, 1)

    # 回傳模擬資料、實際比例、理論上界、實際距離 C。
    return X, outside_ratio, chebyshev_bound, C


def simulate_sample_mean(mu, sigma, k, n, M, seed):
    """
    模擬版本二：樣本平均數 X_bar。

    這個函數要示範的柴比雪夫不等式是：

        P(|X_bar - μ| >= kσ) <= σ² / (n(kσ)²)

    因為：

        Var(X_bar) = σ² / n

    所以：

        P(|X_bar - μ| >= kσ) <= 1 / (nk²)

    注意：

        這裡的門檻使用的是 k 個「母體標準差 σ」，
        也就是：

            C = kσ

        而不是 k 個「樣本平均數的標準差」。

    參數說明：
        mu    : 母體平均數 μ
        sigma : 母體標準差 σ
        k     : 標準差倍數
        n     : 每一組樣本的大小，也就是每次平均幾個觀測值
        M     : 重複模擬次數，也就是產生幾個 X_bar
        seed  : 隨機種子

    回傳：
        X_bar             : M 個樣本平均數
        outside_ratio     : 實際落在 μ ± kσ 外面的樣本平均數比例
        chebyshev_bound   : 柴比雪夫不等式給出的理論上界
        var_xbar          : 樣本平均數的理論變異數 σ² / n
        C                 : 實際距離 C = kσ
    """

    # 亂數種子。
    
    np.random.seed(seed + 1)

    # 產生 M 組樣本，每組有 n 個觀測值。
    
    samples = np.random.normal(mu, sigma, size=(M, n))

    # 對每一組樣本取平均。
    #
    # axis=1 表示沿著「每一列」取平均。
    #
    # 如果 samples 的形狀是 (M, n)，
    # 那麼 samples.mean(axis=1) 會得到 M 個平均數。
    #
    # 這 M 個平均數就是：
    #
    #     X_bar_1, X_bar_2, ..., X_bar_M
    X_bar = samples.mean(axis=1)

    # 門檻仍然使用 k 個母體標準差 σ。

    C = k * sigma

    # 計算樣本平均數落在 μ ± kσ 外面的比例。
    #
    # np.abs(X_bar - mu) >= C
    # 會檢查每一個樣本平均數是否離 μ 超過 C。
    outside_ratio = np.mean(np.abs(X_bar - mu) >= C)

    # 樣本平均數的理論變異數：
    #
    # Var(X_bar) = σ² / n
    #
    # n 越大，X_bar 的變異數越小，
    # 所以樣本平均數會越集中在 μ 附近。
    var_xbar = sigma**2 / n

    # 柴比雪夫不等式的一般形式：
    #
    # P(|Y - E(Y)| >= C) <= Var(Y) / C²
    #
    # 這裡令：
    #
    #     Y = X_bar
    #
    # 所以：
    #
    #     P(|X_bar - μ| >= C) <= Var(X_bar) / C²
    #
    # 又因為：
    #
    #     Var(X_bar) = σ² / n
    #     C = kσ
    #
    # 所以：
    #
    #     Var(X_bar) / C²
    #     = (σ² / n) / (kσ)²
    #     = 1 / (nk²)
    chebyshev_bound = var_xbar / C**2

    # 機率最大不超過 1。
    chebyshev_bound = min(chebyshev_bound, 1)

    # 回傳樣本平均數資料、實際比例、理論上界、
    # 樣本平均數變異數、實際距離 C。
    return X_bar, outside_ratio, chebyshev_bound, var_xbar, C