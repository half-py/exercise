# 統計極限定理互動教學

這是一個用 Streamlit 製作的統計視覺化教學專案，主題包含：

- 母體分布
- 弱大數法則 WLLN
- 中央極限定理 CLT

## 執行方式

```bash
pip install -r requirements.txt
streamlit run app.py
```

## 專案結構

```text
stat_limit_theorems_app/
├─ app.py
├─ requirements.txt
├─ core/
│  ├─ distributions.py
│  └─ simulation.py
└─ ui/
   ├─ sidebar.py
   ├─ layout.py
   ├─ plot_style.py
   ├─ plots.py
   └─ pages/
      ├─ population_page.py
      ├─ wlln_page.py
      └─ clt_page.py
```

## 模組分工

- `core/`：統計邏輯、分布設定、模擬計算
- `ui/`：Streamlit 介面、頁面、圖表樣式
- `app.py`：程式入口
## 程式流程圖

```mermaid
flowchart TD
    A[啟動 app.py] --> B[設定 Streamlit 頁面]
    B --> C[render_sidebar]
    C --> D[選擇頁面]
    C --> E[選擇母體分布與參數]
    E --> F[建立隨機抽樣函數 sample]
    F --> G[回傳 AppState]

    G --> H[render_header 與 render_info_cards]

    H --> I{使用者選擇頁面}

    I -->|母體分布| J[render_population_page]
    J --> J1[simulate_population]
    J1 --> J2[plot_population]
    J2 --> J3[顯示母體分布圖]

    I -->|弱大數法則 WLLN| K[render_wlln_page]
    K --> K1[simulate_wlln]
    K1 --> K2[計算樣本平均 Xbar_n]
    K1 --> K3[計算誤差 abs Xbar_n - mu]
    K2 --> K4[plot_wlln_mean]
    K3 --> K5[plot_wlln_error]
    K4 --> K6[顯示收斂圖]
    K5 --> K7[顯示誤差圖]

    I -->|中央極限定理 CLT| L[render_clt_page]
    L --> L1[simulate_population]
    L --> L2[simulate_clt]
    L2 --> L3[重複抽樣取得 Xbar]
    L2 --> L4[標準化取得 Z]
    L1 --> L5[plot_population]
    L3 --> L6[plot_sample_means]
    L4 --> L7[plot_standardized_z]
    L5 --> L8[顯示母體分布]
    L6 --> L9[顯示樣本平均分布]
    L7 --> L10[顯示標準常態近似]
```

## 模組依賴圖

```mermaid
flowchart LR
    app[app.py]

    subgraph core[core 統計邏輯]
        distributions[distributions.py]
        simulation[simulation.py]
    end

    subgraph ui[ui 介面與視覺化]
        sidebar[sidebar.py]
        layout[layout.py]
        plot_style[plot_style.py]
        plots[plots.py]

        subgraph pages[ui/pages 頁面]
            population_page[population_page.py]
            wlln_page[wlln_page.py]
            clt_page[clt_page.py]
        end
    end

    app --> sidebar
    app --> layout
    app --> population_page
    app --> wlln_page
    app --> clt_page

    sidebar --> distributions

    population_page --> simulation
    population_page --> plots

    wlln_page --> simulation
    wlln_page --> plots

    clt_page --> simulation
    clt_page --> plots

    plots --> plot_style
    plots --> simulation
```

## 教學流程說明

```text
母體分布
  ↓
觀察原始資料 X 的形狀
  ↓
弱大數法則 WLLN
  ↓
觀察樣本平均 Xbar_n 如何靠近 mu
  ↓
中央極限定理 CLT
  ↓
觀察樣本平均 Xbar 的分布
  ↓
標準化後觀察 Z 是否接近 N(0,1)
```

## 各模組角色

| 模組 | 功能 |
|---|---|
| `app.py` | 程式入口，決定目前要渲染哪一個頁面 |
| `core/distributions.py` | 建立母體分布、理論平均數、理論變異數與抽樣函數 |
| `core/simulation.py` | 負責 WLLN、CLT 與母體抽樣的統計模擬 |
| `ui/sidebar.py` | 管理側邊欄參數與頁面狀態 |
| `ui/layout.py` | 管理標題與資訊卡 |
| `ui/plot_style.py` | 統一 Matplotlib 深色風格與中文字體設定 |
| `ui/plots.py` | 集中管理所有圖表繪製函數 |
| `ui/pages/` | 各頁面的 Streamlit 排版與教學說明 |

