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
