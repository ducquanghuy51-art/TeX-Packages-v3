# `faststat`: gói cũ, gói hiện nay, chuẩn mới

Sinh bằng `python3 docs/design/design-001/kiem.py`; sửa ở `cach-viet-moi.txt` và `goi/*.map`, không sửa tay tệp này. Ghi `bỏ` hoặc ý kiến vào cột *Bạn quyết*; để trống là đồng ý.

| Phần | Số lượng |
| :--- | :--- |
| 1. Lệnh cũ | 195: 148 có cách viết mới, 20 đã có cách khác thay, 27 đề nghị không khôi phục |
| 2. Khóa cũ, đếm theo từng họ | 165 |
| 3. Giá trị lựa chọn cũ | 57 |
| 4. Trường kết quả cũ | 56 |
| 5. Gói hiện nay | 4 đối tượng, 12 lệnh, 12 khóa, 32 trường |
| 6. Chuẩn mới | 5 đối tượng |

## 1. Từng lệnh cũ

Dòng thứ hai trong ô đầu là một lời gọi thật ở tài liệu hoặc bài test cũ; không có thì là chữ ký.

### 1. Cấu hình, Phiên bản & Phạm vi

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\StatClearWorkspace` | 0. Cấu hình, Phiên bản & Phạm vi (9 lệnh + 1 env) | lệnh chung | `\StatClear{}`: không ghi `id` thì xóa hết đối tượng của gói |  |
| `\StatRequireVersion`<br>`` \StatRequireVersion{1.0.0} `` | 0. Cấu hình, Phiên bản & Phạm vi (9 lệnh + 1 env) | đã bỏ | đã thay: ngày tối thiểu viết ở `\usepackage{gói}[năm/tháng/ngày]` của LaTeX |  |
| `\StatScopeBegin` | 0. Cấu hình, Phiên bản & Phạm vi (9 lệnh + 1 env) | lệnh chung | `\begin{StatScope}[…]` |  |
| `\StatScopeEnd` | 0. Cấu hình, Phiên bản & Phạm vi (9 lệnh + 1 env) | lệnh chung | `\end{StatScope}` |  |
| `\StatSetup`<br>`` \StatSetup{on-error=warning, locale=vi, backend=l3fp} `` | 0. Cấu hình, Phiên bản & Phạm vi (9 lệnh + 1 env) | lệnh chung | giữ: `\StatSetup{khóa=giá trị}` |  |
| `\StatSetupPop` | 0. Cấu hình, Phiên bản & Phạm vi (9 lệnh + 1 env) | lệnh chung | `\end{StatScope}` |  |
| `\StatSetupPush` | 0. Cấu hình, Phiên bản & Phạm vi (9 lệnh + 1 env) | lệnh chung | `\begin{StatScope}[khóa=giá trị]`: thiết lập chỉ có tác dụng trong môi trường |  |
| `\StatVersion` | 0. Cấu hình, Phiên bản & Phạm vi (9 lệnh + 1 env) | đã bỏ | không giữ: số phiên bản và ngày có trong tệp log của LaTeX |  |
| `\StatVersionDate` | 0. Cấu hình, Phiên bản & Phạm vi (9 lệnh + 1 env) | đã bỏ | không giữ: số phiên bản và ngày có trong tệp log của LaTeX |  |

### 2. Khởi tạo Dữ liệu Rời rạc & Định danh

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\StatCreateCategorical`<br>`` \StatCreateCategorical{id=hoc_luc, data={Gioi/12, Kha/20, TB/8}} `` | M1.1 Rời rạc & Định danh (17 lệnh + 4 alias) | mất | `\StatDefineDataset{freq-table}` |  |
| `\StatCreateCategoricalLists`<br>`` \StatCreateCategoricalLists{id=z15, labels={A,B}, weights={2,3}} `` | M1.1 Rời rạc & Định danh (17 lệnh + 4 alias) | mất | `\StatDefineDataset{freq-table}` |  |
| `\StatCreateCategoricalRaw`<br>`` \StatCreateCategoricalRaw{id=vote, items={B, A, C, A, B, A, D}, sort=freq_desc} `` | M1.1 Rời rạc & Định danh (17 lệnh + 4 alias) | mất | `\StatDefineDataset{data}`; tần số ở trường Dataset.freqs |  |
| `\StatCreateCumFreq`<br>`` \StatCreateCumFreq{id=cf, data={1/30, 2/100, 3/160, 4/200}} `` | M1.1 Rời rạc & Định danh (17 lệnh + 4 alias) | mất | `\StatDefineDataset{cumulative}` |  |
| `\StatCreateCumRelFreq`<br>`` \StatCreateCumRelFreq{id=z13, n=10, data={1/40\%, 2/100\%}} `` | M1.1 Rời rạc & Định danh (17 lệnh + 4 alias) | mất | `\StatDefineDataset{cumulative, relative}` |  |
| `\StatCreateFreq`<br>`` \StatCreateFreq{id=fr, data={{1/2}/4, {3/2}/6}} `` | M1.1 Rời rạc & Định danh (17 lệnh + 4 alias) | đủ: Dataset | `\StatDefineDataset{freq-table}` |  |
| `\StatCreateFreqFromTally`<br>`` \StatCreateFreqFromTally{id=tally, data={38/\|\|\|, 39/\|\|\|\|\|, 40/\|\|}} `` | M1.1 Rời rạc & Định danh (17 lệnh + 4 alias) | mất | `\StatDefineDataset{data}`; tần số ở trường Dataset.freqs |  |
| `\StatCreateFreqLists`<br>`` \StatCreateFreqLists{id=z7, values={1,2}, weights={2,3}} `` | M1.1 Rời rạc & Định danh (17 lệnh + 4 alias) | đủ: Dataset | `\StatDefineDataset{data, weights}` |  |
| `\StatCreateFreqTable`<br>`` \StatCreateFreqTable{id=z8, data={1,2; 2,3}} `` | M1.1 Rời rạc & Định danh (17 lệnh + 4 alias) | mất | `\StatDefineDataset{freq-table}` |  |
| `\StatCreateRaw`<br>`` \StatCreateRaw{id=toan10, values={7, 8, 6, 8, 9, 7, 10, 8, 2}} `` | M1.1 Rời rạc & Định danh (17 lệnh + 4 alias) | đủ: Dataset | `\StatDefineDataset{data, sort}` |  |
| `\StatCreateRawMatrix`<br>`` \StatCreateRawMatrix{id=mat, data={1, 2; 3, 4; 5}} `` | M1.1 Rời rạc & Định danh (17 lệnh + 4 alias) | mất | `\StatDefineDataset{table, column}` |  |
| `\StatCreateRawRange`<br>`` \StatCreateRawRange{id=z4, a=1, b=5, step=2} `` | M1.1 Rời rạc & Định danh (17 lệnh + 4 alias) | mất | `\StatDefineDataset{lower, upper, step-size}` |  |
| `\StatCreateRawRepeat`<br>`` \StatCreateRawRepeat{id=rep, data={6, 3*8, 2*7, 9, 10, 2}} `` | M1.1 Rời rạc & Định danh (17 lệnh + 4 alias) | một phần: nhập bằng data, weights | `\StatDefineDataset{data, weights}` |  |
| `\StatCreateRawUnsorted`<br>`` \StatCreateRawUnsorted{id=z2, values={3,1,2}} `` | M1.1 Rời rạc & Định danh (17 lệnh + 4 alias) | một phần: nhập bằng data, weights | `\StatDefineDataset{data, sort}` |  |
| `\StatCreateRelFreq`<br>`` \StatCreateRelFreq{id=rel, n=200, data={1/15\%, 2/35\%, 3/30\%, 4/20\%}} `` | M1.1 Rời rạc & Định danh (17 lệnh + 4 alias) | mất | `\StatDefineDataset{relative-table}` |  |
| `\StatCreateRelFreqLists`<br>`` \StatCreateRelFreqLists{id=z11, n=10, values={1,2}, rel_weights={0.4,0.6}} `` | M1.1 Rời rạc & Định danh (17 lệnh + 4 alias) | mất | `\StatDefineDataset{relative-table}` |  |

### 3. Khởi tạo Dữ liệu Ghép nhóm

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\StatCreateGrouped`<br>`` \StatCreateGrouped{id=diem_thi, data={[5;6)/5, [6;7)/12, [7;8)/18, [8;9)/10, [9;10)/5}} `` | M1.2 Ghép nhóm (15 lệnh) | đủ: Grouped | `\StatDefineGrouped{bins, freqs, closed}` |  |
| `\StatCreateGroupedBounds`<br>`` \StatCreateGroupedBounds{id=g_bounds, bounds={5, 6, 7, 8, 9, 10}, weights={5, 12, 18, 10, 5}} `` | M1.2 Ghép nhóm (15 lệnh) | đủ: Grouped | `\StatDefineGrouped{bins, freqs, closed}` |  |
| `\StatCreateGroupedCumFreq`<br>`` \StatCreateGroupedCumFreq{id=g_cum, data={[5;6)/5, [6;7)/17, [7;8)/35, [8;9)/45, [9;10)/50}} `` | M1.2 Ghép nhóm (15 lệnh) | mất | `\StatDefineGrouped{bins, cumulative-freqs}` |  |
| `\StatCreateGroupedCumFreqUpper`<br>`` \StatCreateGroupedCumFreqUpper{id=g_cum_up, start=5, data={6/5, 7/17, 8/35, 9/45, 10/50}} `` | M1.2 Ghép nhóm (15 lệnh) | mất | `\StatDefineGrouped{bins, cumulative-freqs}` |  |
| `\StatCreateGroupedDensity`<br>`` \StatCreateGroupedDensity{id=g_dens, data={[0;10)/2, [10;30)/3, [30;40)/2}} `` | M1.2 Ghép nhóm (15 lệnh) | mất | `\StatDefineGrouped{bins, densities}` |  |
| `\StatCreateGroupedFromDiscreteBins`<br>`` \StatCreateGroupedFromDiscreteBins{id=g_from_disc, data={1-5/4, 6-10/10, 11-15/6}} `` | M1.2 Ghép nhóm (15 lệnh) | mất | `\StatDefineGrouped{dataset, start, width}` |  |
| `\StatCreateGroupedLists`<br>`` \StatCreateGroupedLists{id=g_lists, intervals={[5;6), [6;7), [7;8), [8;9), [9;10)}, weights={5, 12, 18, 10, 5}} `` | M1.2 Ghép nhóm (15 lệnh) | đủ: Grouped | `\StatDefineGrouped{bins, freqs, closed}` |  |
| `\StatCreateGroupedMidpoints`<br>`` \StatCreateGroupedMidpoints{id=g_mid, data={5.5/5, 6.5/12, 7.5/18}, width=1} `` | M1.2 Ghép nhóm (15 lệnh) | một phần: Grouped, đọc từ bins, midpoints | `\StatDefineGrouped{midpoints, freqs}` |  |
| `\StatCreateGroupedMidpointsLists`<br>`` \StatCreateGroupedMidpointsLists{id=g_mid_lists, midpoints={5.5, 6.5, 7.5}, weights={5, 12, 18}} `` | M1.2 Ghép nhóm (15 lệnh) | một phần: Grouped, đọc từ bins, midpoints | `\StatDefineGrouped{midpoints, freqs}` |  |
| `\StatCreateGroupedRelFreq`<br>`` \StatCreateGroupedRelFreq{id=g_rel, n=50, data={[5;6)/10\%, [6;7)/24\%, [7;8)/36\%, [8;9)/20\%, [9;10)/10\%}} `` | M1.2 Ghép nhóm (15 lệnh) | mất | `\StatDefineGrouped{bins, relative-freqs}` |  |
| `\StatCreateGroupedRelFreqLists`<br>`` \StatCreateGroupedRelFreqLists{id=g_rel_lists, intervals={[5;6), [6;7), [7;8)}, rel_weights={0.2, 0.5, 0.3}, n=50} `` | M1.2 Ghép nhóm (15 lệnh) | mất | `\StatDefineGrouped{bins, relative-freqs}` |  |
| `\StatCreateGroupedTable`<br>`` \StatCreateGroupedTable{id=g_table, data={[5;6), [6;7), [7;8); 5, 12, 18}} `` | M1.2 Ghép nhóm (15 lệnh) | mất | `\StatDefineGrouped{bins, freqs, closed}` |  |
| `\StatCreateGroupedUniform`<br>`` \StatCreateGroupedUniform{id=g_uniform, start=5, width=1, weights={5, 12, 18, 10, 5}} `` | M1.2 Ghép nhóm (15 lệnh) | mất | `\StatDefineGrouped{start, width, freqs}` |  |
| `\StatGroupQuantiles`<br>`` \StatGroupQuantiles{new_id=g_from_q, src_id=toan10, q=3} `` | M1.2 Ghép nhóm (15 lệnh) | mất | trường Grouped.quartiles, Grouped.deciles, Grouped.quantile |  |
| `\StatGroupRaw`<br>`` \StatGroupRaw{new_id=g_from_raw, src_id=toan10, bins=3} `` | M1.2 Ghép nhóm (15 lệnh) | mất | `\StatDefineGrouped{dataset, start, width}` |  |

### 4. Biến Ngẫu nhiên, Chuỗi Thời gian & Đa chiều

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\StatCreateBernoulli`<br>`` \StatCreateBernoulli{id=bern, p=0.3} `` | M1.3 BNN, Chuỗi & Đa chiều (17 lệnh) | một phần: khai bằng bảng hoặc n=1 | chuyển sang fastprob: `\ProbDefineDistribution{kind=bernoulli, p}` |  |
| `\StatCreateBinomial`<br>`` \StatCreateBinomial{id=binom, n=5, p=0.8} `` | M1.3 BNN, Chuỗi & Đa chiều (17 lệnh) | đủ: RV | chuyển sang fastprob: `\ProbDefineDistribution{kind=binomial, n, p}` |  |
| `\StatCreateBivariate`<br>`` \StatCreateBivariate{id=reg, data={1/2, 2/4, 3/5, 4/4, 5/5}} `` | M1.3 BNN, Chuỗi & Đa chiều (17 lệnh) | một phần: tự suy từ trường của Contingency | `\StatDefineBivariate{x-vals, y-vals}` |  |
| `\StatCreateBivariateLists`<br>`` \StatCreateBivariateLists{id=biv_l, x={1, 2, 3, 4}, y={2, 4, 5, 7}} `` | M1.3 BNN, Chuỗi & Đa chiều (17 lệnh) | đủ: Contingency | `\StatDefineBivariate{x-vals, y-vals}` |  |
| `\StatCreateBivariateWeighted`<br>`` \StatCreateBivariateWeighted{id=biv_w, data={1/2/2, 2/4/3, 3/5/1}} `` | M1.3 BNN, Chuỗi & Đa chiều (17 lệnh) | một phần: tự suy từ trường của Contingency | `\StatDefineBivariate{x-vals, y-vals, weights}` |  |
| `\StatCreateContingency`<br>`` \StatCreateContingency{id=ct, rows={Nam, Nu}, cols={Dat, Truot}, data={18, 2 ; 12, 8}} `` | M1.3 BNN, Chuỗi & Đa chiều (17 lệnh) | đủ: Contingency | `\StatDefineContingency{counts, row-labels, col-labels}` |  |
| `\StatCreateDiscreteUniform`<br>`` \StatCreateDiscreteUniform{id=dunif, a=1, b=6, step=1} `` | M1.3 BNN, Chuỗi & Đa chiều (17 lệnh) | một phần: khai bằng bảng hoặc n=1 | chuyển sang fastprob: `\ProbDefineDistribution{kind=uniform, lower, upper}` |  |
| `\StatCreateGeometricTruncated`<br>`` \StatCreateGeometricTruncated{id=geom_abs, p=0.5, max_trials=4, overflow_mode=absorb} `` | M1.3 BNN, Chuỗi & Đa chiều (17 lệnh) | mất | chuyển sang fastprob: `\ProbDefineDistribution{kind=geometric, p, max-k}` |  |
| `\StatCreateHypergeometric`<br>`` \StatCreateHypergeometric{id=hyper, N=10, K=4, n=3} `` | M1.3 BNN, Chuỗi & Đa chiều (17 lệnh) | mất | chuyển sang fastprob: `\ProbDefineDistribution{kind=hypergeom, population, successes, draws}` |  |
| `\StatCreateMultiSeries`<br>`` \StatCreateMultiSeries{id=ms1, labels={2022, 2023, 2024}, series={A={10, 20, 30}, B={5, 15, 25}}} `` | M1.3 BNN, Chuỗi & Đa chiều (17 lệnh) | mất | `\StatDefineSeries{columns, labels}` |  |
| `\StatCreateRV`<br>`` \StatCreateRV{id=rv_x, data={-1/0.2, 0/0.5, 1/0.3}} `` | M1.3 BNN, Chuỗi & Đa chiều (17 lệnh) | đủ: RV | chuyển sang fastprob: `\ProbDefineRV{probabilities}` |  |
| `\StatCreateRVAutoLast`<br>`` \StatCreateRVAutoLast{id=rv_auto, data={0/0.15, 1/0.3, 2/0.3, 3/?}} `` | M1.3 BNN, Chuỗi & Đa chiều (17 lệnh) | mất | chuyển sang fastprob: `\ProbDefineRV{probabilities}` |  |
| `\StatCreateRVCumDist`<br>`` \StatCreateRVCumDist{id=rv_cdf, data={1/0.2, 2/0.7, 3/1.0}} `` | M1.3 BNN, Chuỗi & Đa chiều (17 lệnh) | mất | chuyển sang fastprob: `\ProbDefineRV{cumulative}` |  |
| `\StatCreateRVLists`<br>`` \StatCreateRVLists{id=rv_l, values={0, 1, 2}, probs={0.2, 0.5, 0.3}} `` | M1.3 BNN, Chuỗi & Đa chiều (17 lệnh) | đủ: RV | chuyển sang fastprob: `\ProbDefineRV{probabilities}` |  |
| `\StatCreateRVTable`<br>`` \StatCreateRVTable{id=rv_t, data={0, 1, 2; 0.2, 0.5, 0.3}} `` | M1.3 BNN, Chuỗi & Đa chiều (17 lệnh) | mất | chuyển sang fastprob: `\ProbDefineRV{probabilities}` |  |
| `\StatCreateSeries`<br>`` \StatCreateSeries{id=dt, data={2022/100, 2023/120, 2024/144}} `` | M1.3 BNN, Chuỗi & Đa chiều (17 lệnh) | mất | `\StatDefineSeries{values, labels}` |  |
| `\StatCreateSeriesLists`<br>`` \StatCreateSeriesLists{id=ser_l, labels={2022, 2023, 2024}, values={100, 120, 144}} `` | M1.3 BNN, Chuỗi & Đa chiều (17 lệnh) | mất | `\StatDefineSeries{values, labels}` |  |

### 5. Biến đổi, Lọc, Gộp & Đại số Dữ liệu

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\StatAppend`<br>`` \StatAppend{id=toan10, items={8, 9}} `` | M1.4 Biến đổi & Đại số (24 lệnh) | mất | `\StatDefineDataset{dataset, op=append, with}` |  |
| `\StatCenter`<br>`` \StatCenter{new_id=g_c, src_id=toan10} `` | M1.4 Biến đổi & Đại số (24 lệnh) | mất | `\StatDefineDataset{dataset, op=center}` |  |
| `\StatConcatSeries`<br>`` \StatConcatSeries{new_id=s_all, ids={s1, s2}} `` | M1.4 Biến đổi & Đại số (24 lệnh) | mất | `\StatDefineSeries{series, op=concat, with}` |  |
| `\StatConditionalSlice`<br>`` \StatConditionalSlice{new_id=cond_nam, src_id=ct, dim=row, at=Nam, normalize=true} `` | M1.4 Biến đổi & Đại số (24 lệnh) | mất | trường Contingency.slice của `\StatSolveContingency{counts, given}` |  |
| `\StatConvolutionRV`<br>`` \StatConvolutionRV{new_id=rv_sum, id1=rv_x, id2=rv_x} `` | M1.4 Biến đổi & Đại số (24 lệnh) | mất | chuyển sang fastprob: `\ProbDefineRV{summands}` |  |
| `\StatDiscretize`<br>`` \StatDiscretize{new_id=diem_disc, src_id=diem_thi, precision=1} `` | M1.4 Biến đổi & Đại số (24 lệnh) | mất | `\StatDefineGrouped{dataset, start, width}` |  |
| `\StatExpandToRaw`<br>`` \StatExpandToRaw{new_id=raw1, src_id=fr1} `` | M1.4 Biến đổi & Đại số (24 lệnh) | mất | `\StatDefineDataset{dataset, op=expand}` |  |
| `\StatExtractAxis`<br>`` \StatExtractAxis{new_id=reg_y, src_id=reg, axis=y} `` | M1.4 Biến đổi & Đại số (24 lệnh) | mất | trường Bivariate.x-vals, Bivariate.y-vals |  |
| `\StatExtractSeries`<br>`` \StatExtractSeries{new_id=ms_a, src_id=ms1, series=A} `` | M1.4 Biến đổi & Đại số (24 lệnh) | mất | `\StatDefineSeries{series, op=pick, with}` |  |
| `\StatFilter`<br>`` \StatFilter{new_id=toan10_hi, src_id=toan10, where={val >= 8}} `` | M1.4 Biến đổi & Đại số (24 lệnh) | mất | `\StatDefineDataset{dataset, op=filter, where}` |  |
| `\StatMarginalize`<br>`` \StatMarginalize{new_id=m_row, src_id=ct, dim=row} `` | M1.4 Biến đổi & Đại số (24 lệnh) | mất | trường Contingency.col-totals |  |
| `\StatMerge`<br>`` \StatMerge{new_id=khoi10, ids={toan10, lopB}} `` | M1.4 Biến đổi & Đại số (24 lệnh) | mất | `\StatDefineDataset{dataset, op=merge, with}` |  |
| `\StatNormalizeWeights`<br>`` \StatNormalizeWeights{new_id=norm_t, src_id=toan10, target=100} `` | M1.4 Biến đổi & Đại số (24 lệnh) | mất | trường Dataset.relative |  |
| `\StatRebin`<br>`` \StatRebin{new_id=d3, src_id=d6, spec={2, 2, 2}} `` | M1.4 Biến đổi & Đại số (24 lệnh) | mất | `\StatDefineGrouped{grouped, bins}` |  |
| `\StatScaleMinMax`<br>`` \StatScaleMinMax{new_id=g_mm, src_id=toan10, min=0, max=10} `` | M1.4 Biến đổi & Đại số (24 lệnh) | mất | `\StatDefineDataset{dataset, op=min-max}` |  |
| `\StatSlice`<br>`` \StatSlice{new_id=rv_slice, src_id=rv_x, start=0, end=1, mode=value, normalize=true} `` | M1.4 Biến đổi & Đại số (24 lệnh) | mất | `\StatDefineDataset{dataset, op=slice, where}` |  |
| `\StatSort`<br>`` \StatSort{new_id=toan10_sorted, src_id=toan10, by=val_desc} `` | M1.4 Biến đổi & Đại số (24 lệnh) | mất | `\StatDefineDataset{dataset, op=sort, sort=ascending}` |  |
| `\StatStandardize`<br>`` \StatStandardize{new_id=g_z, src_id=toan10, mode=pop} `` | M1.4 Biến đổi & Đại số (24 lệnh) | mất | `\StatDefineDataset{dataset, op=standardize}` |  |
| `\StatTopK`<br>`` \StatTopK{new_id=top2, src_id=toan10, k=2, mode=most_freq} `` | M1.4 Biến đổi & Đại số (24 lệnh) | mất | `\StatDefineDataset{dataset, op=top, sizes}` |  |
| `\StatTransformLinear`<br>`` \StatTransformLinear{new_id=g_lin, src_id=toan10, a=2, b=1} `` | M1.4 Biến đổi & Đại số (24 lệnh) | mất | `\StatDefineDataset{dataset, op=linear, linear}` |  |
| `\StatTransformMap`<br>`` \StatTransformMap{new_id=rv_sq, src_id=rv_x, expr={x^2}} `` | M1.4 Biến đổi & Đại số (24 lệnh) | mất | `\StatDefineDataset{dataset, op=map, expr}` |  |
| `\StatTrimOutliers`<br>`` \StatTrimOutliers{new_id=toan10_clean, src_id=toan10, method=iqr, threshold=1.5} `` | M1.4 Biến đổi & Đại số (24 lệnh) | mất | `\StatDefineDataset{dataset, op=trim-outliers}` |  |
| `\StatTrimPercent`<br>`` \StatTrimPercent{new_id=toan10_tp, src_id=toan10, alpha=0.2} `` | M1.4 Biến đổi & Đại số (24 lệnh) | mất | `\StatDefineDataset{dataset, op=trim, trim}` |  |
| `\StatZipBivariate`<br>`` \StatZipBivariate{new_id=s_biv, x_id=s1, y_id=s2} `` | M1.4 Biến đổi & Đại số (24 lệnh) | mất | `\StatDefineBivariate{x-data, y-data}` |  |

### 6. Vòng đời Dataset, Siêu dữ liệu & Kiểm định

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\StatAssertCompatibleF`<br>`` \StatAssertCompatibleF{id1=toan10, id2=diem_thi, op=merge}{Hai dataset khác loại nên không gộp trực tiếp.} `` | Kiểm tra hợp lệ / tương thích phép toán (merge, zip, conv, bivariate) | mất | tiện ích: hai bộ số liệu không ghép được thì lệnh ghép tự báo lỗi |  |
| `\StatAssertCompatibleT`<br>`` \StatAssertCompatibleT{id1=toan10, id2=lopB, op=merge}{Hai dataset tương thích phép gộp.} `` | Lệnh công khai thuộc src/faststats-m1-lifecycle.code.tex (faststats.sty). | mất | tiện ích: hai bộ số liệu không ghép được thì lệnh ghép tự báo lỗi |  |
| `\StatAssertCompatibleTF`<br>`` \StatAssertCompatibleTF{id1=toan10, id2=lopB, op=merge}{Có}{Không} `` | M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định) | mất | tiện ích: hai bộ số liệu không ghép được thì lệnh ghép tự báo lỗi |  |
| `\StatClone`<br>`` \StatClone{new_id=d_copy, src_id=toan10} `` | M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định) | mất | tiện ích: khai đối tượng mới bằng khóa dataset |  |
| `\StatCopyMeta`<br>`` \StatCopyMeta{target_id=lopB, src_id=toan10, keys={unit}} `` | M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định) | mất | tiện ích: tên trục, đơn vị, tiêu đề là khóa axis-labels, title của TCFigure; cách tính là khóa quantile-method |  |
| `\StatCountDatasets` | M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định) | mất | đã thay: `\StatShow{}` liệt kê, `\StatShow{id=…}` in mọi trường |  |
| `\StatDebugDump`<br>`` \StatDebugDump{id=toan10, mode=log} `` | M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định) | mất | đã thay: `\StatShow{}` liệt kê, `\StatShow{id=…}` in mọi trường |  |
| `\StatDelete`<br>`` \StatDelete{id=toan10} `` | M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định) | lệnh chung | ? |  |
| `\StatDeleteMany`<br>`` \StatDeleteMany{ids={toan10, lopB}} `` | M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định) | lệnh chung | ? |  |
| `\StatGetMeta`<br>`` \StatGetMeta{id=toan10, key=unit} `` | M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định) | mất | tiện ích: tên trục, đơn vị, tiêu đề là khóa axis-labels, title của TCFigure; cách tính là khóa quantile-method |  |
| `\StatGetType`<br>`` \StatGetType{d1} `` | M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định) | mất | đã thay: `\StatVal{id.type}` |  |
| `\StatHasMetaF`<br>`` \StatHasMetaF{id=toan10, key=missing_key}{Chưa có khóa \texttt{missing\_key}.} `` | Kiểm tra khóa meta tồn tại | mất | tiện ích: không còn thông tin mô tả gắn vào dữ liệu |  |
| `\StatHasMetaT`<br>`` \StatHasMetaT{id=toan10, key=title}{Có tiêu đề \texttt{title}.} `` | Lệnh công khai thuộc src/faststats-m1-lifecycle.code.tex (faststats.sty). | mất | tiện ích: không còn thông tin mô tả gắn vào dữ liệu |  |
| `\StatHasMetaTF`<br>`` \StatHasMetaTF{id=toan10, key=title}{Có}{Không} `` | M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định) | mất | tiện ích: không còn thông tin mô tả gắn vào dữ liệu |  |
| `\StatIfExistF`<br>`` \StatIfExistF{missing_ds}{Dataset \texttt{missing\_ds} chưa được tạo.} `` | Kiểm tra dataset tồn tại | mất | tiện ích: chưa khai hoặc sai loại thì lệnh tự báo lỗi |  |
| `\StatIfExistT`<br>`` \StatIfExistT{toan10}{Dataset \texttt{toan10} đang tồn tại.} `` | Lệnh công khai thuộc src/faststats-m1-lifecycle.code.tex (faststats.sty). | mất | tiện ích: chưa khai hoặc sai loại thì lệnh tự báo lỗi |  |
| `\StatIfExistTF`<br>`` \StatIfExistTF{toan10}{Có}{Không} `` | M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định) | mất | tiện ích: chưa khai hoặc sai loại thì lệnh tự báo lỗi |  |
| `\StatIfTypeF`<br>`` \StatIfTypeF{id=toan10, types={grouped}}{\texttt{toan10} không phải loại \texttt{grouped}.} `` | Kiểm tra kiểu dữ liệu | mất | tiện ích: chưa khai hoặc sai loại thì lệnh tự báo lỗi |  |
| `\StatIfTypeT`<br>`` \StatIfTypeT{id=diem_thi, types={grouped}}{\texttt{diem\_thi} thuộc loại \texttt{grouped}.} `` | Lệnh công khai thuộc src/faststats-m1-lifecycle.code.tex (faststats.sty). | mất | tiện ích: chưa khai hoặc sai loại thì lệnh tự báo lỗi |  |
| `\StatIfTypeTF`<br>`` \StatIfTypeTF{id=diem_thi, types={grouped}}{Đúng}{Sai} `` | M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định) | mất | tiện ích: chưa khai hoặc sai loại thì lệnh tự báo lỗi |  |
| `\StatInitEmpty`<br>`` \StatInitEmpty{id=d1, type=raw} `` | M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định) | mất | tiện ích: khai thẳng với dữ liệu |  |
| `\StatIsValidF`<br>`` \StatIsValidF{missing_ds}{Dataset \texttt{missing\_ds} không hợp lệ.} `` | Kiểm tra hợp lệ / tương thích phép toán (merge, zip, conv, bivariate) | mất | tiện ích: dữ liệu được kiểm ngay khi khai |  |
| `\StatIsValidT`<br>`` \StatIsValidT{toan10}{Dataset \texttt{toan10} hợp lệ.} `` | Lệnh công khai thuộc src/faststats-m1-lifecycle.code.tex (faststats.sty). | mất | tiện ích: dữ liệu được kiểm ngay khi khai |  |
| `\StatIsValidTF`<br>`` \StatIsValidTF{toan10}{Đạt}{Lỗi} `` | M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định) | mất | tiện ích: dữ liệu được kiểm ngay khi khai |  |
| `\StatListDatasets` | M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định) | mất | đã thay: `\StatShow{}` liệt kê, `\StatShow{id=…}` in mọi trường |  |
| `\StatPurgePrefix`<br>`` \StatPurgePrefix{prefix=tmp_} `` | M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định) | mất | đã thay: đặt trong `\begin{StatScope}`, hết môi trường thì các đối tượng tạm được xóa |  |
| `\StatRebuildCache`<br>`` \StatRebuildCache{toan10} `` | M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định) | mất | tiện ích: trường tính khi được hỏi, không có bộ nhớ đệm cần dựng lại |  |
| `\StatRemoveMeta`<br>`` \StatRemoveMeta{id=toan10, keys={unit}} `` | M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định) | mất | tiện ích: tên trục, đơn vị, tiêu đề là khóa axis-labels, title của TCFigure; cách tính là khóa quantile-method |  |
| `\StatRename`<br>`` \StatRename{old_id=toan10, new_id=toan10_new} `` | M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định) | mất | tiện ích: đặt đúng `id` ngay khi khai |  |
| `\StatResetAll`<br>`` \StatResetAll[mode=full] `` | M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định) | lệnh chung | ? |  |
| `\StatSerialize`<br>`` \StatSerialize{toan10} `` | M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định) | mất | đã thay: `\StatShow{}` liệt kê, `\StatShow{id=…}` in mọi trường |  |
| `\StatSetDefaultMeta`<br>`` \StatSetDefaultMeta{round=3, quantile_method=inclusive} `` | M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định) | mất | tiện ích: tên trục, đơn vị, tiêu đề là khóa axis-labels, title của TCFigure; cách tính là khóa quantile-method |  |
| `\StatSetMeta`<br>`` \StatSetMeta{id=toan10, round=2, unit={diem}, title={Diem Toan}} `` | M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định) | mất | tiện ích: tên trục, đơn vị, tiêu đề là khóa axis-labels, title của TCFigure; cách tính là khóa quantile-method |  |
| `\StatValidate`<br>`` \StatValidate{id=toan10, mode=strict} `` | M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định) | mất | tiện ích: dữ liệu được kiểm ngay khi khai |  |

### 7. Thống kê Mô tả, Xác suất & Hồi quy

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\StatBinWidthAt`<br>`` \StatBinWidthAt{id=diem_thi, index=3} `` | M2.1 Kích thước & Phần tử (14 lệnh) | đủ: Grouped | trường Grouped.widths |  |
| `\StatCV`<br>`` \StatCV{toan10} `` | M2.3 Phân tán, Ngoại lai & Hình dạng (22 lệnh) | đủ: Dataset | trường Dataset.cv |  |
| `\StatCellAt`<br>`` \StatCellAt{id=ct, row=2, col=2} `` | M2.6 Bảng chéo & Chuỗi Thời gian (9 lệnh) | một phần: tự suy từ trường của Contingency | trường Contingency.cells |  |
| `\StatColTotal`<br>`` \StatColTotal{id=ct, col=1} `` | M2.6 Bảng chéo & Chuỗi Thời gian (9 lệnh) | đủ: Contingency | trường Contingency.col-totals |  |
| `\StatCumFreqAt`<br>`` \StatCumFreqAt{id=diem_thi, index=3} `` | M2.1 Kích thước & Phần tử (14 lệnh) | mất | trường Dataset.cumulative, Dataset.count-at |  |
| `\StatCumFreqOf`<br>`` \StatCumFreqOf{id=diem_thi, x=7.5} `` | M2.1 Kích thước & Phần tử (14 lệnh) | mất | trường Dataset.cumulative, Dataset.count-at |  |
| `\StatDecile`<br>`` \StatDecile{id=toan10, k=5} `` | M2.2 Xu hướng Trung tâm & Vị trí (12 lệnh) | mất | trường Dataset.deciles |  |
| `\StatDensityAt`<br>`` \StatDensityAt{id=diem_thi, index=3} `` | M2.1 Kích thước & Phần tử (14 lệnh) | mất | trường Grouped.densities |  |
| `\StatExpectedCellAt`<br>`` \StatExpectedCellAt{id=ct, row=1, col=1} `` | M2.6 Bảng chéo & Chuỗi Thời gian (9 lệnh) | mất | trường Contingency.expected |  |
| `\StatExportSymbolicSteps`<br>`` \StatExportSymbolicSteps{id=diem_thi, key=mean, format=raw} `` | M2.7 Lô, Biểu thức, Symbolic & Access (10 lệnh) | đã bỏ | ? |  |
| `\StatExprMean`<br>`` \StatExprMean{toan10} `` | M2.7 Lô, Biểu thức, Symbolic & Access (10 lệnh) | mất | trường Dataset.mean |  |
| `\StatExprMedian`<br>`` \StatExprMedian{id=diem_thi} `` | M2.7 Lô, Biểu thức, Symbolic & Access (10 lệnh) | mất | trường Dataset.median |  |
| `\StatExprQuartile`<br>`` \StatExprQuartile{id=diem_thi, q=1} `` | M2.7 Lô, Biểu thức, Symbolic & Access (10 lệnh) | mất | trường Dataset.quartiles của `\StatSolveDataset{data, quantile-method}` |  |
| `\StatExprVarPop`<br>`` \StatExprVarPop{toan10} `` | M2.7 Lô, Biểu thức, Symbolic & Access (10 lệnh) | mất | trường Dataset.variance |  |
| `\StatFreqAt`<br>`` \StatFreqAt{id=rel, index=2} `` | M2.1 Kích thước & Phần tử (14 lệnh) | mất | trường Dataset.freqs, Dataset.freq-at |  |
| `\StatFreqOf`<br>`` \StatFreqOf{id=diem_thi, x=7.5} `` | M2.1 Kích thước & Phần tử (14 lệnh) | mất | trường Dataset.freqs, Dataset.freq-at |  |
| `\StatGetMetrics`<br>`` \StatGetMetrics{id=toan10, keys={mean, sd_sample}, round=2} `` | M2.7 Lô, Biểu thức, Symbolic & Access (10 lệnh) | mất | mọi trường của Dataset, Grouped, Bivariate |  |
| `\StatGetRaw`<br>`` \StatGetRaw{id=toan10, key=mean} `` | M2.2 Xu hướng Trung tâm & Vị trí (12 lệnh) | mất | trường Dataset.values |  |
| `\StatGroupCount`<br>`` \StatGroupCount{diem_thi} `` | M2.1 Kích thước & Phần tử (14 lệnh) | đủ: Grouped | trường Grouped.freqs.count |  |
| `\StatGrowthAbs`<br>`` \StatGrowthAbs{id=dt, from=1, to=2} `` | M2.6 Bảng chéo & Chuỗi Thời gian (9 lệnh) | mất | trường Series.growth |  |
| `\StatGrowthRate`<br>`` \StatGrowthRate{id=dt, from=1, to=2} `` | M2.6 Bảng chéo & Chuỗi Thời gian (9 lệnh) | mất | trường Series.growth-rate |  |
| `\StatLabelAt`<br>`` \StatLabelAt{id=z15, index=1} `` | M2.1 Kích thước & Phần tử (14 lệnh) | mất | trường Series.values, Series.labels |  |
| `\StatLowerAt`<br>`` \StatLowerAt{id=diem_thi, index=3} `` | M2.1 Kích thước & Phần tử (14 lệnh) | một phần: Grouped, đọc từ bins, midpoints | trường Grouped.lowers |  |
| `\StatModalClass`<br>`` \StatModalClass{diem_thi} `` | M2.2 Xu hướng Trung tâm & Vị trí (12 lệnh) | đủ: Grouped | trường Grouped.modal-class |  |
| `\StatMode`<br>`` \StatMode{tally} `` | M2.2 Xu hướng Trung tâm & Vị trí (12 lệnh) | đủ: Dataset | trường Dataset.modes |  |
| `\StatOutlierBounds`<br>`` \StatOutlierBounds{toan10} `` | M2.3 Phân tán, Ngoại lai & Hình dạng (22 lệnh) | mất | trường Dataset.fences |  |
| `\StatOutlierCount`<br>`` \StatOutlierCount{toan10} `` | M2.3 Phân tán, Ngoại lai & Hình dạng (22 lệnh) | mất | trường Dataset.outliers |  |
| `\StatOutliers`<br>`` \StatOutliers{toan10} `` | M2.3 Phân tán, Ngoại lai & Hình dạng (22 lệnh) | đủ: Dataset | trường Dataset.outliers |  |
| `\StatPercentAt`<br>`` \StatPercentAt{id=diem_thi, index=3} `` | M2.1 Kích thước & Phần tử (14 lệnh) | mất | trường Dataset.relative, Grouped.percents |  |
| `\StatPercentile`<br>`` \StatPercentile{id=toan10, p=90} `` | M2.2 Xu hướng Trung tâm & Vị trí (12 lệnh) | mất | trường Dataset.percentiles; một mức bất kỳ: Dataset.quantile của `\StatSolveDataset{data, at}` |  |
| `\StatPredictY`<br>`` \StatPredictY{id=reg, x=6} `` | M2.5 Tương quan & Hồi quy (13 lệnh) | một phần: tự suy từ trường của Contingency | trường Bivariate.predicted của `\StatSolveBivariate{x-vals, y-vals, at}` |  |
| `\StatProbBetween`<br>`` \StatProbBetween{id=rv_auto, a=1, b=2} `` | M2.4 Xác suất BNN rv (9 lệnh) | một phần: query-prob, chỉ dạng a ≤ X ≤ b | hiệu hai trường RV.cdf-at |  |
| `\StatProbEq`<br>`` \StatProbEq{id=rv_auto, x=2} `` | M2.4 Xác suất BNN rv (9 lệnh) | một phần: query-prob, chỉ dạng a ≤ X ≤ b | trường RV.pmf-at của `\ProbSolveRV{probabilities, at}` |  |
| `\StatProbGe`<br>`` \StatProbGe{id=rv_auto, x=2} `` | M2.4 Xác suất BNN rv (9 lệnh) | một phần: query-prob, chỉ dạng a ≤ X ≤ b | trường RV.sf-at của `\ProbSolveRV{probabilities, at}` |  |
| `\StatProbGt`<br>`` \StatProbGt{id=rv_auto, x=1} `` | M2.4 Xác suất BNN rv (9 lệnh) | một phần: query-prob, chỉ dạng a ≤ X ≤ b | trường RV.sf-at của `\ProbSolveRV{probabilities, at}` |  |
| `\StatProbLe`<br>`` \StatProbLe{id=rv_auto, x=1} `` | M2.4 Xác suất BNN rv (9 lệnh) | một phần: query-prob, chỉ dạng a ≤ X ≤ b | trường RV.cdf-at của `\ProbSolveRV{probabilities, at}` |  |
| `\StatProbLt`<br>`` \StatProbLt{id=rv_auto, x=2} `` | M2.4 Xác suất BNN rv (9 lệnh) | một phần: query-prob, chỉ dạng a ≤ X ≤ b | trường RV.cdf-at của `\ProbSolveRV{probabilities, at}` |  |
| `\StatQuartile`<br>`` \StatQuartile{id=toan10, r=1} `` | M2.2 Xu hướng Trung tâm & Vị trí (12 lệnh) | một phần: mất chọn cách tính tứ phân vị (quantile-method) | trường Dataset.quartiles của `\StatSolveDataset{data, quantile-method}` |  |
| `\StatRelFreqAt`<br>`` \StatRelFreqAt{id=diem_thi, index=3} `` | M2.1 Kích thước & Phần tử (14 lệnh) | mất | trường Dataset.relative, Grouped.percents |  |
| `\StatRowTotal`<br>`` \StatRowTotal{id=ct, row=1} `` | M2.6 Bảng chéo & Chuỗi Thời gian (9 lệnh) | đủ: Contingency | trường Contingency.row-totals |  |
| `\StatSDX`<br>`` \StatSDX{id=reg, mode=pop} `` | M2.5 Tương quan & Hồi quy (13 lệnh) | đủ: Contingency | trường Bivariate.sd-x |  |
| `\StatSDY`<br>`` \StatSDY{id=reg, mode=pop} `` | M2.5 Tương quan & Hồi quy (13 lệnh) | đủ: Contingency | trường Bivariate.sd-y |  |
| `\StatTrimmedMean`<br>`` \StatTrimmedMean{id=toan10, alpha=0.12} `` | M2.2 Xu hướng Trung tâm & Vị trí (12 lệnh) | mất | trường Dataset.trimmed-mean của `\StatSolveDataset{dataset, op=trim, trim}` |  |
| `\StatUpperAt`<br>`` \StatUpperAt{id=diem_thi, index=3} `` | M2.1 Kích thước & Phần tử (14 lệnh) | một phần: Grouped, đọc từ bins, midpoints | trường Grouped.uppers |  |
| `\StatValAt`<br>`` \StatValAt{id=z2, index=1} `` | M2.1 Kích thước & Phần tử (14 lệnh) | mất | trường Dataset.values |  |
| `\StatVarX`<br>`` \StatVarX{reg} `` | M2.5 Tương quan & Hồi quy (13 lệnh) | một phần: tự suy từ trường của Contingency | trường Bivariate.var-x |  |
| `\StatVarY`<br>`` \StatVarY{reg} `` | M2.5 Tương quan & Hồi quy (13 lệnh) | một phần: tự suy từ trường của Contingency | trường Bivariate.var-y |  |

### 8. Truy xuất Giá trị, Bộ lặp & Xuất IR

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\StatExportBoxSummary`<br>`` \StatExportBoxSummary{id=toan10, mode=tukey} `` | M2.9 Xuất IR Trung gian (13 lệnh) | mất | đã thay: `\StatExport{format=csv}` hoặc `\StatExport{format=tikz}`; tọa độ lấy từ các trường |  |
| `\StatExportContingencyMatrix`<br>`` \StatExportContingencyMatrix{id=ct, include_margins=true} `` | M2.9 Xuất IR Trung gian (13 lệnh) | mất | đã thay: `\StatExport{format=csv}` |  |
| `\StatExportCoords`<br>`` \StatExportCoords{id=diem_thi, y=freq, x=value} `` | M2.9 Xuất IR Trung gian (13 lệnh) | mất | `\StatExport{format=tikz}` |  |
| `\StatExportDelimited`<br>`` \StatExportDelimited{id=rv_x, col_sep={\|}, row_sep={;}, fields={index, value, weight}} `` | M2.9 Xuất IR Trung gian (13 lệnh) | mất | đã thay: `\StatExport{format=csv}` |  |
| `\StatExportForPlotEngine`<br>`` \StatExportForPlotEngine{id=diem_thi, kind=histogram, round=2} `` | M2.9 Xuất IR Trung gian (13 lệnh) | mất | đã thay: `\StatExport{format=csv}` hoặc `\StatExport{format=tikz}`; tọa độ lấy từ các trường |  |
| `\StatExportFreqPolygon`<br>`` \StatExportFreqPolygon{id=diem_thi, y=freq} `` | M2.9 Xuất IR Trung gian (13 lệnh) | mất | đã thay: `\StatExport{format=csv}` hoặc `\StatExport{format=tikz}`; tọa độ lấy từ các trường |  |
| `\StatExportHistRects`<br>`` \StatExportHistRects{id=diem_thi, y=freq} `` | M2.9 Xuất IR Trung gian (13 lệnh) | mất | đã thay: `\StatExport{format=csv}` hoặc `\StatExport{format=tikz}`; tọa độ lấy từ các trường |  |
| `\StatExportOgiveCoords`<br>`` \StatExportOgiveCoords{id=diem_thi, y=freq} `` | M2.9 Xuất IR Trung gian (13 lệnh) | mất | đã thay: `\StatExport{format=csv}` hoặc `\StatExport{format=tikz}`; tọa độ lấy từ các trường |  |
| `\StatExportPieAngles`<br>`` \StatExportPieAngles{id=hoc_luc, start=0} `` | M2.9 Xuất IR Trung gian (13 lệnh) | mất | đã thay: `\StatExport{format=csv}` hoặc `\StatExport{format=tikz}`; tọa độ lấy từ các trường |  |
| `\StatExportRegressionSegment`<br>`` \StatExportRegressionSegment{id=reg, round=2} `` | M2.9 Xuất IR Trung gian (13 lệnh) | mất | đã thay: `\StatExport{format=csv}` hoặc `\StatExport{format=tikz}`; tọa độ lấy từ các trường |  |
| `\StatExportScatterCoords`<br>`` \StatExportScatterCoords{id=reg} `` | M2.9 Xuất IR Trung gian (13 lệnh) | mất | đã thay: `\StatExport{format=csv}` hoặc `\StatExport{format=tikz}`; tọa độ lấy từ các trường |  |
| `\StatExportStepCDF`<br>`` \StatExportStepCDF{id=rv_x} `` | M2.9 Xuất IR Trung gian (13 lệnh) | mất | đã thay: `\StatExport{format=csv}` hoặc `\StatExport{format=tikz}`; tọa độ lấy từ các trường |  |
| `\StatExportTickSpecs`<br>`` \StatExportTickSpecs{id=diem_thi, mode=bounds} `` | M2.9 Xuất IR Trung gian (13 lệnh) | mất | đã thay: `\StatExport{format=csv}` hoặc `\StatExport{format=tikz}`; tọa độ lấy từ các trường |  |
| `\StatGet`<br>`` \StatGet{toan10.mean}[into=\MyMean, round=2] `` | M2.7 Lô, Biểu thức, Symbolic & Access (10 lệnh) | lệnh chung | giữ: `\StatGet{from=id.trường, into=\tên}` |  |
| `\StatMapBivariate`<br>`` \StatMapBivariate{id=reg, round=2}{(#2,#3) } `` | M2.8 Bộ lặp Cấu trúc (4 lệnh) | mất | `\StatDefineBivariate{bivariate, x-map, y-map}` |  |
| `\StatMapCells`<br>`` \StatMapCells{id=ct, round=2}{#3 & #4 & #5 & #6 \\\hline} `` | M2.8 Bộ lặp Cấu trúc (4 lệnh) | mất | trường Contingency.cells |  |
| `\StatMapMultiSeries`<br>`` \StatMapMultiSeries{id=ms1}{[#1:#2:#3] } `` | M2.8 Bộ lặp Cấu trúc (4 lệnh) | mất | trường Series.values, Series.labels |  |
| `\StatMapRows`<br>`` \StatMapRows{id=diem_thi, round=2}{#1 & #2 & #3 & #4 \\\hline} `` | M2.8 Bộ lặp Cấu trúc (4 lệnh) | mất | trường Contingency.cells |  |
| `\StatPrint`<br>`` \StatPrint{toan10.sd_sample}[round=2] `` | M2.7 Lô, Biểu thức, Symbolic & Access (10 lệnh) | lệnh chung | giữ: `\StatPrint{from=id.trường, form, decimals}` |  |
| `\StatVal`<br>`` \StatVal{toan10.mean} `` | M2.7 Lô, Biểu thức, Symbolic & Access (10 lệnh) | lệnh chung | giữ: `\StatVal{id.trường}` |  |
| `\StatValStrict`<br>`` \StatValStrict{toan10.mean} `` | M2.7 Lô, Biểu thức, Symbolic & Access (10 lệnh) | lệnh chung | đã thay: `\StatVal`, luôn báo lỗi khi tên hoặc trường không có |  |

### 9. Vẽ Biểu đồ Thống kê (fastplots)

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\StatMapHistRects`<br>`` \StatMapHistRects{id=diem_thi, y=freq}{ \path[draw=black, fill=blue!20] (#2,0) rectangle (#3,#4); \node[above] at ({(#2+#3)/2},#4) {#4}; } `` | Đồ họa fastplots.sty (11 lệnh) | mất | `\StatDrawGrouped{view=histogram, by=density, show-values}` |  |
| `\StatMapPieSlices`<br>`` \StatMapPieSlices{id=hoc_luc, start=0}{ \fill[draw=white, fill=blue!30] (0,0) -- (#2:1.5) arc (#2:#3:1.5) -- cycle; \node at ({(#2+#3)/2}:1.0) {#1}; } `` | Đồ họa fastplots.sty (11 lệnh) | mất | `\StatDrawDataset{view=pie, labels, show-values}` |  |
| `\StatMapStepCDF`<br>`` \StatMapStepCDF{id=rv_x}{ \draw[thick, blue] (#1,#3) -- (#2,#3); \fill (#1,#3) circle (1.5pt) node[above] {#3}; } `` | Đồ họa fastplots.sty (11 lệnh) | mất | `\StatDrawDataset{view=cdf}` |  |
| `\StatPlotCoords`<br>`` \StatPlotCoords[stat line]{ \StatExportOgiveCoords{id=diem_thi, y=freq} } `` | Đồ họa fastplots.sty (11 lệnh) | mất | `\begin{TCFigure}[axes, ticks, axis-labels]` |  |
| `\StatPlotHistogram`<br>`` \StatPlotHistogram[theme=modern_flat, y=freq, width=7cm, height=4cm, xlabel={Điểm}, ylabel={Tần số}]{diem_thi} `` | Đồ họa fastplots.sty (11 lệnh) | một phần: hình có, mọi tùy chọn vẽ đã mất | `\StatDrawGrouped{view=histogram, by=density, show-values}` |  |
| `\StatPlotOgive`<br>`` \StatPlotOgive[theme=modern_flat, show quartiles=true, width=7cm, height=4cm, xlabel={Điểm}, ylabel={Tần số tích lũy}]{diem_thi} `` | Đồ họa fastplots.sty (11 lệnh) | mất | `\StatDrawGrouped{view=ogive, by=relative}` |  |
| `\StatPlotPie`<br>`` \StatPlotPie[theme=cornell_pastel, donut=0.45, label mode=auto, legend=right, radius=1.8cm]{hoc_luc} `` | Đồ họa fastplots.sty (11 lệnh) | mất | `\StatDrawDataset{view=pie, labels, show-values}` |  |
| `\StatPlotScatter`<br>`` \StatPlotScatter[theme=academic_serif, regression=true, show eq=true, width=7cm, height=4cm, xlabel={\(x\)}, ylabel={\(y\)}]{reg} `` | Đồ họa fastplots.sty (11 lệnh) | một phần: hình có, mọi tùy chọn vẽ đã mất | `\StatDrawBivariate{view=regression, show}` |  |
| `\StatPlotStepCDF`<br>`` \StatPlotStepCDF[theme=academic_serif, show jumps=true, show values=true, width=7cm, height=4cm, xlabel={\(x\)}, ylabel={\(F(x)\)}]{rv_x} `` | Đồ họa fastplots.sty (11 lệnh) | mất | `\StatDrawDataset{view=cdf}` |  |

### 10. Hệ thống Theme

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\StatDefineTheme`<br>`` \StatDefineTheme{my-stat}[sgk-vietnam]{canvas-bg=white} `` | Đồ họa fastplots.sty (11 lệnh) | lệnh chung | `\TCDefineTheme`, chung cho mọi gói |  |
| `\StatTheme`<br>`` \StatTheme{sgk-vietnam} `` | Đồ họa fastplots.sty (11 lệnh) | lệnh chung | `\TCTheme{name=…, for=…}`, chung cho mọi gói |  |
| `\StatThemeStyle`<br>`` \StatThemeStyle{theme} `` | Đồ họa fastplots.sty (11 lệnh) | lệnh chung | `\TCToken{…}` để lấy một màu hoặc nét của theme |  |

## 2. Từng khóa cũ

Một họ khóa là một bảng khóa trong mã gói cũ; nhiều lệnh có thể dùng chung một họ. Khóa có gạch dưới và gạch ngang là một.

### Họ khóa `create_grouped`

Dùng ở: `\StatCreateGrouped`, `\StatCreateGroupedBounds`, `\StatCreateGroupedCumFreq`, `\StatCreateGroupedCumFreqUpper`, `\StatCreateGroupedDensity`, `\StatCreateGroupedFromDiscreteBins`, `\StatCreateGroupedLists`, `\StatCreateGroupedMidpoints`, `\StatCreateGroupedMidpointsLists`, `\StatCreateGroupedRelFreq`, `\StatCreateGroupedRelFreqLists`, `\StatCreateGroupedTable`, `\StatCreateGroupedUniform`, `\StatGroupQuantiles`, `\StatGroupRaw`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `bins`, `bounds`, `close-last`, `data`, `intervals`, `midpoints`, `n`, `q`, `rel-weights`, `right-closed`, `rule`, `src-id`, `start`, `weights` | ? |  |
| `id`, `new-id` | `id` |  |
| `width` | `figure-width` |  |

### Họ khóa `create_discrete`

Dùng ở: `\StatCreateCategorical`, `\StatCreateCategoricalLists`, `\StatCreateCategoricalRaw`, `\StatCreateCumFreq`, `\StatCreateCumRelFreq`, `\StatCreateFreq`, `\StatCreateFreqFromTally`, `\StatCreateFreqLists`, `\StatCreateFreqTable`, `\StatCreateRaw`, `\StatCreateRawMatrix`, `\StatCreateRawRange`, `\StatCreateRawRepeat`, `\StatCreateRawUnsorted`, `\StatCreateRelFreq`, `\StatCreateRelFreqLists`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `a`, `b`, `data`, `items`, `labels`, `n`, `rel-weights`, `sort`, `step`, `values`, `weights` | ? |  |
| `id` | `id` |  |

### Họ khóa `map`

Dùng ở: `\StatMapBivariate`, `\StatMapCells`, `\StatMapHistRects`, `\StatMapMultiSeries`, `\StatMapPieSlices`, `\StatMapRows`, `\StatMapStepCDF`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `id` | `id` |  |
| `round`, `start`, `xmax`, `xmin`, `y` | ? |  |

### Họ khóa `get`

Dùng ở: `\StatGet`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `into` | `\StatGet` với `into` |  |
| `round` | ? |  |

### Họ khóa `transform`

Dùng ở: `\StatAppend`, `\StatCenter`, `\StatConcatSeries`, `\StatConditionalSlice`, `\StatConvolutionRV`, `\StatDiscretize`, `\StatExpandToRaw`, `\StatExtractAxis`, `\StatExtractSeries`, `\StatFilter`, `\StatMarginalize`, `\StatMerge`, `\StatNormalizeWeights`, `\StatRebin`, `\StatScaleMinMax`, `\StatSlice`, `\StatSort`, `\StatStandardize`, `\StatTopK`, `\StatTransformLinear`, `\StatTransformMap`, `\StatTrimOutliers`, `\StatTrimPercent`, `\StatZipBivariate`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `a`, `alpha`, `at`, `axis`, `b`, `by`, `dim`, `end`, `expr`, `id1`, `id2`, `ids`, `items`, `k`, `max`, `method`, `min`, `mode`, `normalize`, `series`, `spec`, `src-id`, `start`, `target`, `threshold`, `where`, `x-id`, `y-id` | ? |  |
| `decimals`, `precision` | `decimals` |  |
| `id`, `new-id` | `id` |  |

### Họ khóa `init_empty`

Dùng ở: `\StatInitEmpty`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `id` | `id` |  |
| `type` | ? |  |

### Họ khóa `remove_meta`

Dùng ở: `\StatRemoveMeta`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `id` | `id` |  |
| `keys` | ? |  |

### Họ khóa `copy_meta`

Dùng ở: `\StatCopyMeta`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `keys`, `src-id`, `target-id` | ? |  |

### Họ khóa `clone`

Dùng ở: `\StatClone`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `new-id` | `id` |  |
| `src-id` | ? |  |

### Họ khóa `rename`

Dùng ở: `\StatRename`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `force`, `old-id` | ? |  |
| `new-id` | `id` |  |

### Họ khóa `delete`

Dùng ở: `\StatDelete`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `id` | `id` |  |

### Họ khóa `delete_many`

Dùng ở: `\StatDeleteMany`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `ids` | ? |  |

### Họ khóa `purge_prefix`

Dùng ở: `\StatPurgePrefix`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `prefix` | không giữ: điểm trong TCFigure mang đúng `id` đã đặt |  |

### Họ khóa `reset_all`

Dùng ở: `\StatResetAll`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `mode` | ? |  |

### Họ khóa `validate`

Dùng ở: `\StatValidate`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `id` | `id` |  |
| `mode` | ? |  |

### Họ khóa `rebuild`

Dùng ở: `\StatRebuildCache`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `id` | `id` |  |

### Họ khóa `debug_dump`

Dùng ở: `\StatDebugDump`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `id` | `id` |  |
| `mode` | ? |  |

### Họ khóa `serialize`

Dùng ở: `\StatSerialize`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `id` | `id` |  |

### Họ khóa `create_probmult`

Dùng ở: `\StatCreateBernoulli`, `\StatCreateBinomial`, `\StatCreateBivariate`, `\StatCreateBivariateLists`, `\StatCreateBivariateWeighted`, `\StatCreateContingency`, `\StatCreateDiscreteUniform`, `\StatCreateGeometricTruncated`, `\StatCreateHypergeometric`, `\StatCreateMultiSeries`, `\StatCreateRV`, `\StatCreateRVAutoLast`, `\StatCreateRVCumDist`, `\StatCreateRVLists`, `\StatCreateRVTable`, `\StatCreateSeries`, `\StatCreateSeriesLists`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `K`, `N`, `a`, `b`, `cols`, `data`, `labels`, `max-trials`, `n`, `overflow-mode`, `p`, `probs`, `rows`, `series`, `step`, `values`, `x`, `y` | ? |  |
| `id` | `id` |  |

### Họ khóa `setup`

Dùng ở: `\StatSetup`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `backend` | không giữ: gói tự chọn cách tính, không để người viết chọn |  |
| `locale` | `locale` |  |
| `on-error` | `on-error` |  |

### Họ khóa `meta`

Dùng ở: `\StatSetDefaultMeta`, `\StatSetMeta`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `author`, `grade-level`, `notes`, `quantile-method`, `round`, `source`, `subtitle`, `title`, `tolerance`, `unit`, `var-mode`, `x-label`, `x-unit`, `y-label`, `y-unit` | ? |  |
| `id` | `id` |  |

### Họ khóa `chart`

Dùng ở: `\StatPlotHistogram`, `\StatPlotOgive`, `\StatPlotPie`, `\StatPlotScatter`, `\StatPlotStepCDF`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `donut`, `label-mode`, `legend`, `polygon`, `radius`, `regression`, `round`, `show-eq`, `show-jumps`, `show-points`, `show-quartiles`, `show-values`, `start-angle`, `y` | ? |  |
| `theme` | `theme` |  |

### Họ khóa `theme_def`

Dùng ở: `\StatDefineTheme`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `axis`, `bar-style`, `grid`, `line-style`, `palette`, `shadow` | ? |  |
| `canvas`, `canvas-bg` | màu nền lấy từ `theme` |  |

### Họ khóa `axis`

Dùng ở: `\StatPlotHistogram`, `\StatPlotOgive`, `\StatPlotScatter`, `\StatPlotStepCDF`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `grid`, `title`, `xlabel`, `xmax`, `xmin`, `xticks`, `ylabel`, `ymax`, `ymin`, `ypad`, `yticks` | ? |  |
| `height` | `figure-height` |  |
| `width` | `figure-width` |  |

## 3. Giá trị lựa chọn cũ

### `rule` của ghép nhóm tự động

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `fd`, `rice`, `scott`, `sturges` | ? |  |

### Đại lượng của `\StatGet`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `mean`, `median`, `mode`, `q1`, `q2`, `q3`, `var_pop`, `var_sample` | ? |  |

### Tần số theo

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `cum`, `cum_percent`, `cum_rel`, `density`, `freq`, `percent`, `rel` | ? |  |

### `method` lọc ngoại lệ

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `iqr`, `zscore` | ? |  |

### `mode` của `\StatTopK`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `highest`, `least_freq`, `lowest`, `most_freq` | ? |  |

### `by` của `\StatSort`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `freq_asc`, `freq_desc`, `label_asc`, `val_asc`, `val_desc` | ? |  |

### `quantile-method`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `exclusive`, `inclusive`, `legacy` | ? |  |

### `var-mode`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `pop`, `sample` | ? |  |

### Dạng xuất cho bộ vẽ

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `bar`, `boxplot`, `histogram`, `line`, `ogive`, `pie`, `polygon`, `scatter`, `step_cdf` | ? |  |

### Trục vẽ

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `arrow`, `box`, `none` | ? |  |

### Nhãn của `\StatPlotPie`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `auto`, `outside` | ? |  |

### khóa `on-error`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `error` | `on-error=error` |  |
| `silent` | `on-error=silent` |  |
| `warning` | `on-error=warning` |  |

### khóa `locale`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `en` | `locale=en` |  |
| `vi` | `locale=vi` |  |

### khóa `backend`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `exact`, `fp`, `l3fp` | không giữ: gói tự chọn cách tính |  |

## 4. Trường kết quả cũ

Các trường được đọc trong bài test và tài liệu của gói cũ. `N` là một số bất kỳ.

| Trường cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `cagr`, `chi-square`, `cov-pop`, `cov-sample`, `cramers-v`, `cv-pop`, `cv-sample`, `expected`, `geo-mean`, `harmonic-mean`, `inferred-prob`, `iqr`, `is-contiguous`, `is-uniform-width`, `kurtosis`, `lower-fence`, `mad`, `max`, `mean`, `mean-x`, `mean-y`, `median`, `min`, `modal-class`, `mode`, `n`, `outlier-count`, `outliers`, `pearson-r`, `q1`, `q2`, `q3`, `quartile-coeff`, `r-squared`, `range`, `reg-intercept`, `reg-slope`, `sd-pop`, `sd-sample`, `sd-x`, `sd-x-pop`, `sd-y`, `sd-y-pop`, `sem`, `skewness`, `sorted`, `sum-dev-sq`, `sum-x`, `sum-x-sq`, `upper-fence`, `var-pop`, `var-sample`, `var-x`, `var-x-pop`, `var-y`, `var-y-pop` | ? |  |

## 5. Gói hiện nay

### `Dataset`: `\StatDefineDataset`, `\StatSolveDataset`, `\StatDrawDataset`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `data`, `weights` | giữ |
| trường | `n`, `mean`, `median`, `modes`, `variance`, `sd`, `cv`, `quartiles`, `outliers` | giữ |

### `Grouped`: `\StatDefineGrouped`, `\StatSolveGrouped`, `\StatDrawGrouped`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `bins`, `freqs` | giữ |
| trường | `n`, `midpoints`, `widths`, `mean`, `median`, `modal-class`, `variance`, `sd` | giữ |

### `Contingency`: `\StatDefineContingency`, `\StatSolveContingency`, `\StatDrawContingency`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `x-vals`, `y-vals` | ? |
| nhập | `counts` | giữ |
| trường | `total`, `row-totals`, `col-totals` | giữ |
| trường | `mean-x`, `mean-y`, `sd-x`, `sd-y`, `corr`, `slope`, `intercept` | ? |

### `RV`: `\StatDefineRV`, `\StatSolveRV`, `\StatDrawRV`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `kind`, `x-vals`, `y-vals`, `n`, `prob` | ? |
| trường | `mean`, `variance`, `sd`, `cdf`, `query-prob` | ? |

## 6. Lệnh của chuẩn mới

Kiểu nhập, khóa, trường của từng đối tượng: [phụ lục B](../phu-luc-b_doi-tuong.md#faststat). Ngoài ra mọi gói có `\StatSetup`, `StatScope`, `\StatVal`, `\StatGet`, `\StatPrint`, `\StatClear`, `\StatShow`, `\StatExport`.

| Lệnh | Nghĩa | Kiểu nhập | Khóa | Trường | Gói hiện nay |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `\StatDefineDataset`, `\StatSolveDataset`, `\StatDrawDataset` | Mẫu số liệu một biến, số hoặc phân loại | 7 | 24 | 38 | có, sẽ mở rộng |
| `\StatDefineGrouped`, `\StatSolveGrouped`, `\StatDrawGrouped` | Mẫu số liệu ghép nhóm | 8 | 16 | 27 | có, sẽ mở rộng |
| `\StatDefineBivariate`, `\StatSolveBivariate`, `\StatDrawBivariate` | Mẫu số liệu hai biến và hồi quy | 3 | 9 | 20 | **mới** |
| `\StatDefineContingency`, `\StatSolveContingency`, `\StatDrawContingency` | Bảng tần số hai chiều | 1 | 4 | 10 | có, sẽ mở rộng |
| `\StatDefineSeries`, `\StatSolveSeries`, `\StatDrawSeries` | Một hoặc nhiều dãy số liệu theo thời gian hay nhóm | 3 | 6 | 7 | **mới** |
