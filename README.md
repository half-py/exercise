# Chebyshev Inequality Interactive Demo

這是一個使用 **Streamlit + NumPy + Matplotlib** 製作的柴比雪夫不等式互動教學專案。

本專案用模擬與圖形化方式說明兩種常見版本的柴比雪夫不等式：

1. 單一隨機變數版本
2. 樣本平均數版本

同時也加入「不限分布模擬」頁面，用多種不同分布說明柴比雪夫不等式不依賴常態分布假設。

---

## 專案目標

本專案希望用互動式介面說明：

$$
P(|X-\mu|\ge k\sigma)\le \frac{1}{k^2}
$$

以及樣本平均數版本：

$$
P(|\bar X-\mu|\ge k\sigma)\le \frac{1}{nk^2}
$$

其中：

- $\mu$：母體平均數
- $\sigma$：母體標準差
- $k$：標準差倍數
- $n$：每組樣本數
- $N$：單一隨機變數版本的模擬樣本數
- $M$：樣本平均數版本的重複模擬次數

---

## 功能特色

### 1. 單一隨機變數版本

展示：

$$
P(|X-\mu|\ge k\sigma)\le \frac{1}{k^2}
$$

介面會模擬大量單一觀測值 $X$，並計算：

$$
\frac{1}{N}\sum_{i=1}^{N} I(|X_i-\mu|\ge k\sigma)
$$

用來比較實際外側比例與柴比雪夫理論上界。

---

### 2. 樣本平均數版本

展示：

$$
P(|\bar X-\mu|\ge k\sigma)\le \frac{1}{nk^2}
$$

因為：

$$
Var(\bar X)=\frac{\sigma^2}{n}
$$

所以樣本平均數會比單一觀測值更集中。

---

### 3. 不限分布模擬

本專案也提供多種分布比較：

- Normal
- Uniform
- Exponential
- Gamma
- Student-t df=3
- Mixture Normal

每個分布都會先標準化，再轉換成相同的平均數與標準差：

$$
Z=\frac{X-\bar X}{s}
$$

$$
Y=\mu+\sigma Z
$$

這樣可以公平比較不同分布在柴比雪夫不等式下的實際外側比例。

---

## 專案架構

```text
chebyshev_app/
│
├── app.py
│
├── core/
│   ├── __init__.py
│   ├── chebyshev.py
│   └── distributions.py
│
├── ui/
│   ├── __init__.py
│   ├── layout.py
│   ├── sidebar.py
│   ├── pages.py
│   └── plots.py
│
└── requirements.txt
```

---

## 模組說明

### `app.py`

Streamlit 主程式入口。

主要負責：

- 初始化頁面
- 讀取側邊欄參數
- 呼叫核心模擬函數
- 組裝各個分頁

---

### `core/chebyshev.py`

負責柴比雪夫不等式的主要模擬。

包含：

```python
simulate_single_variable(mu, sigma, k, N, seed)
```

用來模擬單一隨機變數版本：

$$
P(|X-\mu|\ge k\sigma)\le \frac{1}{k^2}
$$

以及：

```python
simulate_sample_mean(mu, sigma, k, n, M, seed)
```

用來模擬樣本平均數版本：

$$
P(|\bar X-\mu|\ge k\sigma)\le \frac{1}{nk^2}
$$

---

### `core/distributions.py`

負責產生不同分布，並進行標準化處理。

包含：

```python
standardize_data(x)
```

將資料標準化為平均數約為 0、標準差約為 1。

```python
transform_to_mu_sigma(z, mu, sigma)
```

將標準化資料轉換成指定平均數與標準差。

```python
generate_distribution_samples(mu, sigma, N, seed)
```

產生多種分布資料。

```python
compute_chebyshev_comparison(samples, mu, sigma, k)
```

計算各分布的實際外側比例與柴比雪夫上界。

---

### `ui/layout.py`

負責頁面整體排版與樣式。

包含：

```python
setup_page()
inject_css()
show_header()
```

---

### `ui/sidebar.py`

負責側邊欄參數控制。

包含：

```python
sidebar_controls()
```

使用者可以調整：

- 母體平均數 $\mu$
- 母體標準差 $\sigma$
- 標準差倍數 $k$
- 單一觀測值樣本數 $N$
- 每組樣本數 $n$
- 重複實驗次數 $M$
- 隨機種子

---

### `ui/pages.py`

負責顯示各個分頁內容。

包含：

```python
show_formula_overview_page()
show_single_variable_page()
show_sample_mean_page()
show_distribution_free_page()
show_convergence_page()
```

---

### `ui/plots.py`

負責圖形繪製。

包含：

```python
plot_chebyshev()
plot_distribution_comparison()
```

主要繪製：

- 柴比雪夫不等式直方圖
- 不同分布下的實際外側比例與理論上界比較圖

---

## 模組架構圖

```mermaid
flowchart TB

    User[使用者<br/>調整參數與觀看結果]

    subgraph APP[入口層]
        App[app.py<br/>Streamlit 主程式入口]
    end

    subgraph UI[UI 顯示層]
        Layout[ui.layout.py<br/>頁面設定 / CSS / 標題]
        Sidebar[ui.sidebar.py<br/>側邊欄參數控制]
        Pages[ui.pages.py<br/>分頁內容顯示]
        Plots[ui.plots.py<br/>圖形繪製]
    end

    subgraph CORE[核心計算層]
        Cheb[core.chebyshev.py<br/>單一變數與樣本平均數模擬]
        Dist[core.distributions.py<br/>多分布資料產生與比較]
    end

    subgraph LIB[外部函式庫]
        Numpy[numpy]
        Matplotlib[matplotlib]
        Streamlit[streamlit]
    end

    User --> App

    App --> Layout
    App --> Sidebar
    App --> Cheb
    App --> Pages

    Sidebar --> App

    Pages --> Plots
    Pages --> Dist

    Cheb --> Numpy
    Dist --> Numpy
    Plots --> Matplotlib

    App --> Streamlit
    Layout --> Streamlit
    Sidebar --> Streamlit
    Pages --> Streamlit
```

---

## 執行流程圖

```mermaid
sequenceDiagram
    participant User as 使用者
    participant App as app.py
    participant Sidebar as ui.sidebar
    participant Cheb as core.chebyshev
    participant Dist as core.distributions
    participant Pages as ui.pages
    participant Plots as ui.plots

    User->>App: 開啟 Streamlit 網頁 / 調整參數
    App->>Sidebar: sidebar_controls()
    Sidebar-->>App: 回傳 mu, sigma, k, N, n, M, seed

    App->>Cheb: simulate_single_variable()
    Cheb-->>App: X, outside_ratio_X, bound_X, C

    App->>Cheb: simulate_sample_mean()
    Cheb-->>App: X_bar, outside_ratio_Xbar, bound_Xbar, var_xbar, C

    App->>Pages: 顯示分頁內容

    Pages->>Dist: generate_distribution_samples()
    Dist-->>Pages: samples

    Pages->>Dist: compute_chebyshev_comparison()
    Dist-->>Pages: results

    Pages->>Plots: plot_chebyshev()
    Plots-->>Pages: 直方圖

    Pages->>Plots: plot_distribution_comparison()
    Plots-->>Pages: 長條圖

    Pages-->>User: 顯示公式、圖形、數值結果
```

---

## 安裝方式

建議使用虛擬環境。

### 1. 建立虛擬環境

```bash
python -m venv .venv
```

### 2. 啟動虛擬環境

Windows PowerShell：

```bash
.venv\Scripts\Activate.ps1
```

Windows CMD：

```bash
.venv\Scripts\activate.bat
```

macOS / Linux：

```bash
source .venv/bin/activate
```

### 3. 安裝套件

```bash
pip install -r requirements.txt
```

---

## `requirements.txt`

```txt
streamlit
numpy
matplotlib
```

---

## 執行方式

在專案根目錄下執行：

```bash
streamlit run app.py
```

啟動後，瀏覽器會開啟互動式網頁介面。

---

## 介面說明

本專案包含五個主要分頁：

### 1. 公式總覽

說明單一隨機變數版本與樣本平均數版本的差異。

### 2. 單一隨機變數 X

展示：

$$
P(|X-\mu|\ge k\sigma)\le \frac{1}{k^2}
$$

並畫出 $X$ 的分布與區間：

$$
[\mu-k\sigma,\ \mu+k\sigma]
$$

### 3. 樣本平均數 X_bar

展示：

$$
P(|\bar X-\mu|\ge k\sigma)\le \frac{1}{nk^2}
$$

並觀察樣本平均數的分布如何隨 $n$ 改變而變得更集中。

### 4. 不限分布模擬

比較不同分布下的實際外側比例與柴比雪夫上界。

此頁面用來說明：

> 柴比雪夫不等式不是常態分布專用，只要平均數與變異數存在就可以使用。

### 5. 收斂觀察

說明：

- 單一觀測值 $X$ 本身通常不會收斂到 $\mu$
- 樣本平均數 $\bar X$ 會隨 $n$ 增加而收斂到 $\mu$

---

## 數學重點

### 單一隨機變數版本

$$
P(|X-\mu|\ge k\sigma)\le \frac{1}{k^2}
$$

這個版本觀察的是一個單一觀測值 $X$ 是否偏離平均數太遠。

---

### 樣本平均數版本

$$
P(|\bar X-\mu|\ge k\sigma)\le \frac{1}{nk^2}
$$

因為：

$$
Var(\bar X)=\frac{\sigma^2}{n}
$$

所以：

$$
P(|\bar X-\mu|\ge k\sigma)
\le
\frac{Var(\bar X)}{(k\sigma)^2}
=
\frac{\sigma^2/n}{k^2\sigma^2}
=
\frac{1}{nk^2}
$$

---

### 單一觀測值與樣本平均數的差異

單一觀測值：

$$
X_1,X_2,X_3,\dots
$$

通常不會收斂到 $\mu$。

但是外側比例會收斂：

$$
\frac{1}{N}\sum_{i=1}^{N}I(|X_i-\mu|\ge k\sigma)
\to
P(|X-\mu|\ge k\sigma)
$$

樣本平均數：

$$
\bar X_n=\frac{1}{n}\sum_{i=1}^{n}X_i
$$

會根據大數法則收斂到 $\mu$：

$$
\bar X_n \to \mu
$$

---

## 為什麼要做不限分布模擬？

柴比雪夫不等式的優點是分布假設很少。

它不要求：

$$
X\sim N(\mu,\sigma^2)
$$

只需要：

$$
E(X)=\mu
$$

以及：

$$
Var(X)=\sigma^2<\infty
$$

因此它可以用於很多不同形狀的分布，例如右偏、厚尾、雙峰等分布。

---

## 注意事項

1. 本專案主要用於教學與視覺化理解。
2. 圖中的分布模擬預設使用 NumPy 亂數產生。
3. 柴比雪夫不等式通常是保守上界，因此實際比例可能遠小於理論上界。
4. 若圖中的中文字無法顯示，請確認系統是否有可用中文字體，例如：
   - Windows：Microsoft JhengHei
   - macOS：PingFang TC
   - Linux：Noto Sans CJK TC

---

## 後續可擴充方向

- 新增更多分布，例如 Laplace、Beta、Lognormal
- 新增信賴區間與大數法則頁面
- 加入中央極限定理互動示範
- 加入動畫顯示 $n$ 增加時 $\bar X$ 分布如何變窄
- 將圖形改成 Plotly，支援滑鼠互動
- 加入單元測試與 GitHub Actions

---

## 專案定位

本專案是一個統計教學用互動式工具，適合用來說明：

- 柴比雪夫不等式
- 標準差倍數的意義
- 樣本平均數的集中性
- 分布無關性
- 大數法則與模擬估計的關係
