import numpy as np


def standardize_data(x):
    """
    將資料標準化成平均數 0、標準差 1。

    數學上是：

        Z = (X - mean(X)) / std(X)

    目的：
        不同分布原本的平均數與標準差可能不同。
        為了公平比較柴比雪夫不等式，我們先把資料統一標準化。

    參數：
        x : 原始資料，一維 NumPy array

    回傳：
        z : 標準化後的資料，平均數約為 0，標準差約為 1
    """

    # np.mean(x) 計算資料 x 的樣本平均數
    # np.std(x, ddof=1) 計算樣本標準差
    #
    # ddof=1 代表使用樣本標準差：
    #
    #     s = sqrt( sum((x_i - x_bar)^2) / (n - 1) )
    #
    # 而不是除以 n。
    return (x - np.mean(x)) / np.std(x, ddof=1)


def transform_to_mu_sigma(z, mu, sigma):
    """
    將標準化資料 Z 轉換成指定平均數 mu 與標準差 sigma。

    數學上是：

        Y = mu + sigma * Z

    如果 Z 的平均數約為 0，標準差約為 1，
    那麼 Y 的平均數約為 mu，標準差約為 sigma。

    參數：
        z     : 標準化後的資料
        mu    : 目標平均數
        sigma : 目標標準差

    回傳：
        y : 轉換後的資料，平均數約為 mu，標準差約為 sigma
    """

    # 先把 z 放大 sigma 倍，再平移 mu。
    #
    # 例如：
    # z 的平均數是 0，標準差是 1
    # y = 10 + 3z
    #
    # 則 y 的平均數約為 10，標準差約為 3。
    return mu + sigma * z


def generate_distribution_samples(mu, sigma, N, seed):
    """
    產生多種不同形狀的分布。

    這裡會產生：
        1. Normal：常態分布
        2. Uniform：均勻分布
        3. Exponential：指數分布
        4. Gamma：Gamma 分布
        5. Student-t df=3：自由度 3 的 t 分布
        6. Mixture Normal：混合常態分布，會形成雙峰形狀

    重要觀念：
        柴比雪夫不等式不要求資料是常態分布。
        只要平均數與變異數存在，就可以使用。

    為了公平比較，所有分布最後都會轉換成：
        平均數約為 mu
        標準差約為 sigma

    參數：
        mu    : 目標平均數
        sigma : 目標標準差
        N     : 每個分布要產生的樣本數
        seed  : 隨機種子

    回傳：
        samples : 字典 dictionary
                  key 是分布名稱
                  value 是該分布產生並轉換後的資料
    """

    # 建立新的亂數產生器。
    rng = np.random.default_rng(seed)

    # raw_samples 是一個 dictionary。
    
    raw_samples = {
        # 常態分布
        #
        # rng.normal(loc, scale, size)
        # loc   : 平均數
        # scale : 標準差
        # size  : 樣本數
        "Normal": rng.normal(0, 1, N),

        # 均勻分布
        #
        # 在 -1 到 1 之間均勻抽樣。
        "Uniform": rng.uniform(-1, 1, N),

        # 指數分布
        #
        # scale=1 代表平均數為 1。
        # 指數分布是右偏分布。
        "Exponential": rng.exponential(scale=1, size=N),

        # Gamma 分布
        #
        # shape=2, scale=1
        # 也是右偏分布，但形狀比指數分布稍微平滑。
        "Gamma": rng.gamma(shape=2, scale=1, size=N),

        # Student-t 分布，自由度 df=3
        #
        # t 分布有比較厚的尾巴。
        # df=3 時變異數存在，所以可以使用柴比雪夫不等式。
        
        "Student-t df=3": rng.standard_t(df=3, size=N),

        # 混合常態分布
        #
        # np.concatenate([...]) 會把兩組資料接在一起。
        #
        # 第一半資料來自平均數 -2、標準差 0.7 的常態分布。
        # 第二半資料來自平均數 2、標準差 0.7 的常態分布。
        #
        # 合起來會形成雙峰分布。
        "Mixture Normal": np.concatenate([
            rng.normal(-2, 0.7, N // 2),
            rng.normal(2, 0.7, N - N // 2)
        ])
    }

    # 建立一個空 dictionary，用來放轉換後的資料。
    samples = {}

    # .items() 會同時取出 dictionary 的 key 和 value。
    
    for name, x in raw_samples.items():

        # 先把原始資料標準化成平均數 0、標準差 1。
        z = standardize_data(x)

        # 再把標準化後的資料轉成指定平均數 mu、標準差 sigma。
        y = transform_to_mu_sigma(z, mu, sigma)

        # 把轉換後的資料存進 samples。
        #
        # 例如：
        # samples["Normal"] = y
        samples[name] = y

    # 回傳所有分布資料。
    return samples


def compute_chebyshev_comparison(samples, mu, sigma, k):
    """
    計算不同分布在柴比雪夫不等式下的實際外側比例。

    對每一個分布，我們都計算：

        實際外側比例 = mean(|X - mu| >= k sigma)

    並與柴比雪夫不等式上界比較：

        P(|X - μ| >= kσ) <= 1 / k²

    參數：
        samples : 不同分布的資料字典
        mu      : 平均數 μ
        sigma   : 標準差 σ
        k       : 標準差倍數

    回傳：
        results : list of dictionary

        每一筆格式為：

        {
            "distribution": 分布名稱,
            "outside_ratio": 實際外側比例,
            "chebyshev_bound": 柴比雪夫上界
        }
    """

    # 將 k 個標準差轉成實際距離 C。
    
    C = k * sigma

    # 柴比雪夫上界：
    #
    #     1 / k^2
    #
    # 但機率最多只能是 1。
    #
    # 如果 k < 1，1 / k^2 會大於 1，
    # 所以用 min(..., 1) 限制最大值為 1。
    bound = min(1 / k**2, 1)

    # 建立空 list，用來存放每個分布的比較結果。
    results = []

    # 逐一處理每一個分布。
    #
    # name 是分布名稱。
    # data 是該分布的樣本資料。
    for name, data in samples.items():

        # np.abs(data - mu) >= C
        # 會得到一組 True / False：
        #
        # True  表示該資料點落在 μ ± kσ 外面
        # False 表示該資料點落在 μ ± kσ 裡面
        #
        # np.mean(...) 會把 True 當成 1，False 當成 0，
        # 所以可以直接算出外側比例。
        outside_ratio = np.mean(np.abs(data - mu) >= C)

        # 將這個分布的結果包成 dictionary，
        # 再放進 results 這個 list 裡。
        results.append({
            "distribution": name,
            "outside_ratio": outside_ratio,
            "chebyshev_bound": bound
        })

    # 回傳所有分布的比較結果。
    return results