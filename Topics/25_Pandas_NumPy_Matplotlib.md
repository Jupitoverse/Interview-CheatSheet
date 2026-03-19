# Pandas, NumPy, Matplotlib – Detailed Interview Guide

---

## 1. NumPy

### 1.1 Arrays
- `np.array()`, `np.zeros()`, `np.ones()`
- `reshape()`, `ravel()`, `flatten()`
- **Broadcasting**: Different shapes; auto-expand

**Q: Broadcasting?**  
A: Smaller array "stretches" to match; element-wise ops without explicit loop.

**Q: axis?**  
A: 0=rows, 1=cols; axis of reduction (e.g. np.mean(axis=0) = mean per col).

### 1.2 Indexing
- `arr[1:5]`, `arr[:, 2]`, `arr[arr > 0]`
- **Fancy indexing**: `arr[[0,2,4]]`

### 1.3 Aggregation
- `np.mean`, `np.sum`, `np.std`, `np.max`

---

## 2. Pandas

### 2.1 DataFrame
- `read_csv()`, `read_excel()`
- `df["col"]`, `df.loc[]`, `df.iloc[]`
- **loc** = label; **iloc** = integer position

**Q: loc vs iloc?**  
A: loc = by label; iloc = by integer index.

### 2.2 Filtering
- `df[df.col > 0]`, `df.query("col > 0")`
- `df.isna()`, `df.dropna()`, `df.fillna()`

### 2.3 GroupBy
- `df.groupby("col").agg({"a": "mean", "b": "sum"})`
- `df.groupby("col")["val"].mean()`

**Q: GroupBy?**  
A: Split by key; apply aggregate; combine.

### 2.4 Merge
- `pd.merge(df1, df2, on="key")` – SQL-like join
- `how`: inner, left, right, outer

**Q: merge vs join?**  
A: merge = flexible, on columns; join = on index.

---

## 3. Matplotlib

### 3.1 Basics
- `plt.plot(x, y)`, `plt.scatter(x, y)`
- `plt.xlabel()`, `plt.title()`, `plt.legend()`
- `plt.savefig("file.png")`

### 3.2 Subplots
- `fig, axes = plt.subplots(2, 2)`
- `axes[0,0].plot(...)`

**Q: fig vs ax?**  
A: fig = figure; ax = axes (plot); fig contains axes.

---

## 4. Interview Q&A (Quick Reference)

| # | Question | Answer |
|---|----------|--------|
| 1 | loc vs iloc? | Label vs integer index |
| 2 | Broadcasting? | Auto-expand for element-wise |
| 3 | axis? | 0=rows, 1=cols; reduction direction |
| 4 | GroupBy? | Split, apply, combine |
| 5 | merge how? | inner, left, right, outer |
| 6 | dropna vs fillna? | Remove vs fill missing |
| 7 | query? | String filter: df.query("col>0") |
| 8 | fig vs ax? | Figure vs axes |
| 9 | read_csv params? | sep, header, index_col, dtype |
| 10 | NumPy vs Pandas? | Array ops vs tabular; Pandas built on NumPy |
