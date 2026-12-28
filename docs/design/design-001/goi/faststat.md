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
| `\StatClearWorkspace` | Xóa mọi bộ số liệu đang có | lệnh chung | `\StatClear{}`: không ghi `id` thì xóa hết đối tượng của gói |  |
| `\StatRequireVersion`<br>`` \StatRequireVersion{1.0.0} `` | Kiểm phiên bản tối thiểu của gói | đã bỏ | đã thay: ngày tối thiểu viết ở `\usepackage{gói}[năm/tháng/ngày]` của LaTeX |  |
| `\StatScopeBegin` | Bắt đầu một phạm vi: bộ số liệu khai bên trong không lọt ra ngoài | lệnh chung | `\begin{StatScope}[…]` |  |
| `\StatScopeEnd` | Kết thúc phạm vi | lệnh chung | `\end{StatScope}` |  |
| `\StatSetup`<br>`` \StatSetup{on-error=warning, locale=vi, backend=l3fp} `` | Đặt cách báo lỗi, ngôn ngữ, cách tính cho cả tài liệu | lệnh chung | giữ: `\StatSetup{khóa=giá trị}` |  |
| `\StatSetupPop` | Trả lại thiết lập đã lưu gần nhất | lệnh chung | `\end{StatScope}` |  |
| `\StatSetupPush` | Lưu thiết lập hiện hành | lệnh chung | `\begin{StatScope}[khóa=giá trị]`: thiết lập chỉ có tác dụng trong môi trường |  |
| `\StatVersion` | Số phiên bản của gói | đã bỏ | không giữ: số phiên bản và ngày có trong tệp log của LaTeX |  |
| `\StatVersionDate` | Ngày phát hành của gói | đã bỏ | không giữ: số phiên bản và ngày có trong tệp log của LaTeX |  |

### 2. Khởi tạo Dữ liệu Rời rạc & Định danh

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\StatCreateCategorical`<br>`` \StatCreateCategorical{id=hoc_luc, data={Gioi/12, Kha/20, TB/8}} `` | Khai số liệu phân loại kèm tần số | mất | `\StatDefineDataset{freq-table}` |  |
| `\StatCreateCategoricalLists`<br>`` \StatCreateCategoricalLists{id=z15, labels={A,B}, weights={2,3}} `` | Khai số liệu phân loại bằng hai danh sách nhãn và tần số | mất | `\StatDefineDataset{freq-table}` |  |
| `\StatCreateCategoricalRaw`<br>`` \StatCreateCategoricalRaw{id=vote, items={B, A, C, A, B, A, D}, sort=freq_desc} `` | Khai số liệu phân loại từ danh sách thô, tự đếm tần số | mất | `\StatDefineDataset{data}`; tần số ở trường Dataset.freqs |  |
| `\StatCreateCumFreq`<br>`` \StatCreateCumFreq{id=cf, data={1/30, 2/100, 3/160, 4/200}} `` | Khai mẫu bằng bảng tần số tích lũy | mất | `\StatDefineDataset{cumulative}` |  |
| `\StatCreateCumRelFreq`<br>`` \StatCreateCumRelFreq{id=z13, n=10, data={1/40\%, 2/100\%}} `` | Khai mẫu bằng bảng tần số tương đối tích lũy | mất | `\StatDefineDataset{cumulative, relative}` |  |
| `\StatCreateFreq`<br>`` \StatCreateFreq{id=fr, data={{1/2}/4, {3/2}/6}} `` | Khai mẫu bằng bảng tần số | đủ: Dataset | `\StatDefineDataset{freq-table}` |  |
| `\StatCreateFreqFromTally`<br>`` \StatCreateFreqFromTally{id=tally, data={38/\|\|\|, 39/\|\|\|\|\|, 40/\|\|}} `` | Khai mẫu bằng bảng kiểm đếm vạch | mất | `\StatDefineDataset{freq-table}`: đếm sẵn số vạch rồi viết 38: 3 |  |
| `\StatCreateFreqLists`<br>`` \StatCreateFreqLists{id=z7, values={1,2}, weights={2,3}} `` | Khai bảng tần số bằng hai danh sách giá trị và tần số | đủ: Dataset | `\StatDefineDataset{data, weights}` |  |
| `\StatCreateFreqTable`<br>`` \StatCreateFreqTable{id=z8, data={1,2; 2,3}} `` | Khai bảng tần số viết theo hai hàng | mất | `\StatDefineDataset{freq-table}` |  |
| `\StatCreateRaw`<br>`` \StatCreateRaw{id=toan10, values={7, 8, 6, 8, 9, 7, 10, 8, 2}} `` | Khai mẫu số liệu thô, tự sắp xếp | đủ: Dataset | `\StatDefineDataset{data, sort=ascending}` |  |
| `\StatCreateRawMatrix`<br>`` \StatCreateRawMatrix{id=mat, data={1, 2; 3, 4; 5}} `` | Khai mẫu số liệu thô viết thành nhiều hàng | mất | `\StatDefineDataset{table, column}` |  |
| `\StatCreateRawRange`<br>`` \StatCreateRawRange{id=z4, a=1, b=5, step=2} `` | Khai mẫu gồm các số cách đều | mất | `\StatDefineDataset{lower, upper, step-size}` |  |
| `\StatCreateRawRepeat`<br>`` \StatCreateRawRepeat{id=rep, data={6, 3*8, 2*7, 9, 10, 2}} `` | Khai mẫu thô có số lặp, viết 3*8 | một phần: nhập bằng data, weights | `\StatDefineDataset{data, weights}` |  |
| `\StatCreateRawUnsorted`<br>`` \StatCreateRawUnsorted{id=z2, values={3,1,2}} `` | Khai mẫu số liệu thô, giữ nguyên thứ tự | một phần: nhập bằng data, weights | `\StatDefineDataset{data, sort=none}` |  |
| `\StatCreateRelFreq`<br>`` \StatCreateRelFreq{id=rel, n=200, data={1/15\%, 2/35\%, 3/30\%, 4/20\%}} `` | Khai mẫu bằng bảng tần số tương đối | mất | `\StatDefineDataset{relative-table}` |  |
| `\StatCreateRelFreqLists`<br>`` \StatCreateRelFreqLists{id=z11, n=10, values={1,2}, rel_weights={0.4,0.6}} `` | Khai mẫu bằng hai danh sách giá trị và tần số tương đối | mất | `\StatDefineDataset{relative-table}` |  |

### 3. Khởi tạo Dữ liệu Ghép nhóm

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\StatCreateGrouped`<br>`` \StatCreateGrouped{id=diem_thi, data={[5;6)/5, [6;7)/12, [7;8)/18, [8;9)/10, [9;10)/5}} `` | Khai mẫu ghép nhóm: khoảng và tần số | đủ: Grouped | `\StatDefineGrouped{bins, freqs, closed}` |  |
| `\StatCreateGroupedBounds`<br>`` \StatCreateGroupedBounds{id=g_bounds, bounds={5, 6, 7, 8, 9, 10}, weights={5, 12, 18, 10, 5}} `` | Khai mẫu ghép nhóm bằng dãy đầu mút liên tiếp | đủ: Grouped | `\StatDefineGrouped{bins, freqs, closed}` |  |
| `\StatCreateGroupedCumFreq`<br>`` \StatCreateGroupedCumFreq{id=g_cum, data={[5;6)/5, [6;7)/17, [7;8)/35, [8;9)/45, [9;10)/50}} `` | Khai mẫu ghép nhóm bằng tần số tích lũy | mất | `\StatDefineGrouped{bins, cumulative-freqs}` |  |
| `\StatCreateGroupedCumFreqUpper`<br>`` \StatCreateGroupedCumFreqUpper{id=g_cum_up, start=5, data={6/5, 7/17, 8/35, 9/45, 10/50}} `` | Khai mẫu ghép nhóm bằng đầu mút phải và tần số tích lũy | mất | `\StatDefineGrouped{bins, cumulative-freqs}` |  |
| `\StatCreateGroupedDensity`<br>`` \StatCreateGroupedDensity{id=g_dens, data={[0;10)/2, [10;30)/3, [30;40)/2}} `` | Khai mẫu ghép nhóm bằng mật độ tần số | mất | `\StatDefineGrouped{bins, densities}` |  |
| `\StatCreateGroupedFromDiscreteBins`<br>`` \StatCreateGroupedFromDiscreteBins{id=g_from_disc, data={1-5/4, 6-10/10, 11-15/6}} `` | Khai mẫu ghép lớp rời rạc kiểu 1-5, 6-10 | mất | `\StatDefineGrouped{bins, freqs}`: lớp ghép rời rạc 1-5, 6-10 viết ngay ở `bins` |  |
| `\StatCreateGroupedLists`<br>`` \StatCreateGroupedLists{id=g_lists, intervals={[5;6), [6;7), [7;8), [8;9), [9;10)}, weights={5, 12, 18, 10, 5}} `` | Khai mẫu ghép nhóm bằng hai danh sách | đủ: Grouped | `\StatDefineGrouped{bins, freqs, closed}` |  |
| `\StatCreateGroupedMidpoints`<br>`` \StatCreateGroupedMidpoints{id=g_mid, data={5.5/5, 6.5/12, 7.5/18}, width=1} `` | Khai mẫu ghép nhóm bằng giá trị đại diện và tần số | một phần: Grouped, đọc từ bins, midpoints | `\StatDefineGrouped{midpoints, freqs}` |  |
| `\StatCreateGroupedMidpointsLists`<br>`` \StatCreateGroupedMidpointsLists{id=g_mid_lists, midpoints={5.5, 6.5, 7.5}, weights={5, 12, 18}} `` | Khai mẫu ghép nhóm bằng hai danh sách giá trị đại diện và tần số | một phần: Grouped, đọc từ bins, midpoints | `\StatDefineGrouped{midpoints, freqs}` |  |
| `\StatCreateGroupedRelFreq`<br>`` \StatCreateGroupedRelFreq{id=g_rel, n=50, data={[5;6)/10\%, [6;7)/24\%, [7;8)/36\%, [8;9)/20\%, [9;10)/10\%}} `` | Khai mẫu ghép nhóm bằng tần số tương đối | mất | `\StatDefineGrouped{bins, relative-freqs}` |  |
| `\StatCreateGroupedRelFreqLists`<br>`` \StatCreateGroupedRelFreqLists{id=g_rel_lists, intervals={[5;6), [6;7), [7;8)}, rel_weights={0.2, 0.5, 0.3}, n=50} `` | Khai mẫu ghép nhóm bằng hai danh sách khoảng và tần số tương đối | mất | `\StatDefineGrouped{bins, relative-freqs}` |  |
| `\StatCreateGroupedTable`<br>`` \StatCreateGroupedTable{id=g_table, data={[5;6), [6;7), [7;8); 5, 12, 18}} `` | Khai mẫu ghép nhóm viết theo hai hàng | mất | `\StatDefineGrouped{bins, freqs, closed}` |  |
| `\StatCreateGroupedUniform`<br>`` \StatCreateGroupedUniform{id=g_uniform, start=5, width=1, weights={5, 12, 18, 10, 5}} `` | Khai mẫu ghép nhóm có độ rộng bằng nhau | mất | `\StatDefineGrouped{start, width, freqs}` |  |
| `\StatGroupQuantiles`<br>`` \StatGroupQuantiles{new_id=g_from_q, src_id=toan10, q=3} `` | Ghép nhóm sao cho các nhóm có số phần tử gần bằng nhau | mất | `\StatDefineGrouped{dataset, count, bin-rule=equal-count}` |  |
| `\StatGroupRaw`<br>`` \StatGroupRaw{new_id=g_from_raw, src_id=toan10, bins=3} `` | Ghép nhóm một mẫu thô | mất | `\StatDefineGrouped{dataset, count}`, `\StatDefineGrouped{dataset, start, width}`, `\StatDefineGrouped{dataset, bin-rule=sturges}` |  |

### 4. Biến Ngẫu nhiên, Chuỗi Thời gian & Đa chiều

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\StatCreateBernoulli`<br>`` \StatCreateBernoulli{id=bern, p=0.3} `` | Khai phân phối Bernoulli | một phần: khai bằng bảng hoặc n=1 | chuyển sang fastprob: `\ProbDefineDistribution{kind=bernoulli, p}` |  |
| `\StatCreateBinomial`<br>`` \StatCreateBinomial{id=binom, n=5, p=0.8} `` | Khai phân phối nhị thức | đủ: RV | chuyển sang fastprob: `\ProbDefineDistribution{kind=binomial, n, p}` |  |
| `\StatCreateBivariate`<br>`` \StatCreateBivariate{id=reg, data={1/2, 2/4, 3/5, 4/4, 5/5}} `` | Khai mẫu hai biến bằng các cặp x/y | một phần: tự suy từ trường của Contingency | `\StatDefineBivariate{x-vals, y-vals}` |  |
| `\StatCreateBivariateLists`<br>`` \StatCreateBivariateLists{id=biv_l, x={1, 2, 3, 4}, y={2, 4, 5, 7}} `` | Khai mẫu hai biến bằng hai danh sách | đủ: Contingency | `\StatDefineBivariate{x-vals, y-vals}` |  |
| `\StatCreateBivariateWeighted`<br>`` \StatCreateBivariateWeighted{id=biv_w, data={1/2/2, 2/4/3, 3/5/1}} `` | Khai mẫu hai biến có tần số từng cặp | một phần: tự suy từ trường của Contingency | `\StatDefineBivariate{x-vals, y-vals, weights}` |  |
| `\StatCreateContingency`<br>`` \StatCreateContingency{id=ct, rows={Nam, Nu}, cols={Dat, Truot}, data={18, 2 ; 12, 8}} `` | Khai bảng tần số hai chiều | đủ: Contingency | `\StatDefineContingency{counts, row-labels, col-labels}` |  |
| `\StatCreateDiscreteUniform`<br>`` \StatCreateDiscreteUniform{id=dunif, a=1, b=6, step=1} `` | Khai phân phối đều rời rạc | một phần: khai bằng bảng hoặc n=1 | chuyển sang fastprob: `\ProbDefineDistribution{kind=uniform, lower, upper}` |  |
| `\StatCreateGeometricTruncated`<br>`` \StatCreateGeometricTruncated{id=geom_abs, p=0.5, max_trials=4, overflow_mode=absorb} `` | Khai phân phối hình học, dừng sau số lần thử tối đa | mất | chuyển sang fastprob: `\ProbDefineDistribution{kind=geometric, p, max-k}` |  |
| `\StatCreateHypergeometric`<br>`` \StatCreateHypergeometric{id=hyper, N=10, K=4, n=3} `` | Khai phân phối siêu bội | mất | chuyển sang fastprob: `\ProbDefineDistribution{kind=hypergeom, population, successes, draws}` |  |
| `\StatCreateMultiSeries`<br>`` \StatCreateMultiSeries{id=ms1, labels={2022, 2023, 2024}, series={A={10, 20, 30}, B={5, 15, 25}}} `` | Khai nhiều dãy số liệu cùng nhãn | mất | `\StatDefineSeries{columns, labels}` |  |
| `\StatCreateRV`<br>`` \StatCreateRV{id=rv_x, data={-1/0.2, 0/0.5, 1/0.3}} `` | Khai biến ngẫu nhiên bằng bảng phân bố | đủ: RV | chuyển sang fastprob: `\ProbDefineRV{probabilities}` |  |
| `\StatCreateRVAutoLast`<br>`` \StatCreateRVAutoLast{id=rv_auto, data={0/0.15, 1/0.3, 2/0.3, 3/?}} `` | Khai biến ngẫu nhiên, để gói tự tính xác suất còn thiếu | mất | chuyển sang fastprob: `\ProbDefineRV{probabilities}` |  |
| `\StatCreateRVCumDist`<br>`` \StatCreateRVCumDist{id=rv_cdf, data={1/0.2, 2/0.7, 3/1.0}} `` | Khai biến ngẫu nhiên bằng hàm phân phối tích lũy | mất | chuyển sang fastprob: `\ProbDefineRV{cumulative}` |  |
| `\StatCreateRVLists`<br>`` \StatCreateRVLists{id=rv_l, values={0, 1, 2}, probs={0.2, 0.5, 0.3}} `` | Khai biến ngẫu nhiên bằng hai danh sách | đủ: RV | chuyển sang fastprob: `\ProbDefineRV{probabilities}` |  |
| `\StatCreateRVTable`<br>`` \StatCreateRVTable{id=rv_t, data={0, 1, 2; 0.2, 0.5, 0.3}} `` | Khai biến ngẫu nhiên viết theo hai hàng | mất | chuyển sang fastprob: `\ProbDefineRV{probabilities}` |  |
| `\StatCreateSeries`<br>`` \StatCreateSeries{id=dt, data={2022/100, 2023/120, 2024/144}} `` | Khai dãy số liệu theo thời gian | mất | `\StatDefineSeries{values, labels}` |  |
| `\StatCreateSeriesLists`<br>`` \StatCreateSeriesLists{id=ser_l, labels={2022, 2023, 2024}, values={100, 120, 144}} `` | Khai dãy số liệu bằng hai danh sách | mất | `\StatDefineSeries{values, labels}` |  |

### 5. Biến đổi, Lọc, Gộp & Đại số Dữ liệu

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\StatAppend`<br>`` \StatAppend{id=toan10, items={8, 9}} `` | Thêm số liệu vào cuối một mẫu đã có | mất | `\StatDefineDataset{dataset, op=append, with}` |  |
| `\StatCenter`<br>`` \StatCenter{new_id=g_c, src_id=toan10} `` | Trừ mọi số liệu cho số trung bình | mất | `\StatDefineDataset{dataset, op=center}` |  |
| `\StatConcatSeries`<br>`` \StatConcatSeries{new_id=s_all, ids={s1, s2}} `` | Nối nhiều dãy số liệu thành một dãy | mất | `\StatDefineSeries{series, op=concat, with}` |  |
| `\StatConditionalSlice`<br>`` \StatConditionalSlice{new_id=cond_nam, src_id=ct, dim=row, at=Nam, normalize=true} `` | Lấy một hàng hoặc một cột của bảng hai chiều, có thể đổi ra tỉ lệ | mất | trường Contingency.slice của `\StatSolveContingency{counts, given}` |  |
| `\StatConvolutionRV`<br>`` \StatConvolutionRV{new_id=rv_sum, id1=rv_x, id2=rv_x} `` | Phân bố của tổng hai biến ngẫu nhiên độc lập | mất | chuyển sang fastprob: `\ProbDefineRV{summands}` |  |
| `\StatDiscretize`<br>`` \StatDiscretize{new_id=diem_disc, src_id=diem_thi, precision=1} `` | Làm tròn số liệu rồi gộp lại; mẫu ghép nhóm thì đổi về giá trị đại diện | mất | `\StatDefineDataset{dataset, op=round, round-to}`; mẫu ghép nhóm đổi về giá trị đại diện: `\StatDefineDataset{grouped}` |  |
| `\StatExpandToRaw`<br>`` \StatExpandToRaw{new_id=raw1, src_id=fr1} `` | Trải bảng tần số thành mẫu thô | mất | `\StatDefineDataset{dataset, op=expand}` |  |
| `\StatExtractAxis`<br>`` \StatExtractAxis{new_id=reg_y, src_id=reg, axis=y} `` | Lấy riêng dãy x hoặc y của mẫu hai biến | mất | trường Bivariate.x-vals, Bivariate.y-vals |  |
| `\StatExtractSeries`<br>`` \StatExtractSeries{new_id=ms_a, src_id=ms1, series=A} `` | Lấy riêng một dãy trong nhiều dãy | mất | `\StatDefineSeries{series, op=pick, with}` |  |
| `\StatFilter`<br>`` \StatFilter{new_id=toan10_hi, src_id=toan10, where={val >= 8}} `` | Giữ các số liệu thỏa điều kiện | mất | `\StatDefineDataset{dataset, op=filter, where}` |  |
| `\StatMarginalize`<br>`` \StatMarginalize{new_id=m_row, src_id=ct, dim=row} `` | Tách tổng theo hàng hoặc theo cột thành bộ số liệu riêng | mất | trường Contingency.row-totals, Contingency.col-totals |  |
| `\StatMerge`<br>`` \StatMerge{new_id=khoi10, ids={toan10, lopB}} `` | Gộp nhiều mẫu thành một | mất | `\StatDefineDataset{dataset, op=merge, with}` |  |
| `\StatNormalizeWeights`<br>`` \StatNormalizeWeights{new_id=norm_t, src_id=toan10, target=100} `` | Đổi tần số sao cho tổng bằng một số cho trước | mất | trường Dataset.relative; đổi sang tổng 100: nhân khi in |  |
| `\StatRebin`<br>`` \StatRebin{new_id=d3, src_id=d6, spec={2, 2, 2}} `` | Gộp các nhóm liền nhau | mất | `\StatDefineGrouped{grouped, bins}` |  |
| `\StatScaleMinMax`<br>`` \StatScaleMinMax{new_id=g_mm, src_id=toan10, min=0, max=10} `` | Co giãn số liệu về một đoạn cho trước | mất | `\StatDefineDataset{dataset, op=min-max, lower, upper}` |  |
| `\StatSlice`<br>`` \StatSlice{new_id=rv_slice, src_id=rv_x, start=0, end=1, mode=value, normalize=true} `` | Lấy một đoạn của bộ số liệu | mất | `\StatDefineDataset{dataset, op=slice, where}` |  |
| `\StatSort`<br>`` \StatSort{new_id=toan10_sorted, src_id=toan10, by=val_desc} `` | Sắp xếp lại số liệu | mất | `\StatDefineDataset{dataset, op=sort, sort=descending}` |  |
| `\StatStandardize`<br>`` \StatStandardize{new_id=g_z, src_id=toan10, mode=pop} `` | Đổi số liệu ra điểm chuẩn z | mất | `\StatDefineDataset{dataset, op=standardize}` |  |
| `\StatTopK`<br>`` \StatTopK{new_id=top2, src_id=toan10, k=2, mode=most_freq} `` | Lấy k phần tử đứng đầu | mất | `\StatDefineDataset{dataset, op=top, sizes, pick=most-frequent}` |  |
| `\StatTransformLinear`<br>`` \StatTransformLinear{new_id=g_lin, src_id=toan10, a=2, b=1} `` | Biến đổi a*x + b | mất | `\StatDefineDataset{dataset, op=linear, linear}` |  |
| `\StatTransformMap`<br>`` \StatTransformMap{new_id=rv_sq, src_id=rv_x, expr={x^2}} `` | Biến đổi từng số liệu theo một biểu thức | mất | `\StatDefineDataset{dataset, op=map, expr}` |  |
| `\StatTrimOutliers`<br>`` \StatTrimOutliers{new_id=toan10_clean, src_id=toan10, method=iqr, threshold=1.5} `` | Bỏ các giá trị bất thường | mất | `\StatDefineDataset{dataset, op=trim-outliers, outlier-method, outlier-threshold}` |  |
| `\StatTrimPercent`<br>`` \StatTrimPercent{new_id=toan10_tp, src_id=toan10, alpha=0.2} `` | Bỏ một tỉ lệ số liệu ở hai đầu | mất | `\StatDefineDataset{dataset, op=trim, trim}` |  |
| `\StatZipBivariate`<br>`` \StatZipBivariate{new_id=s_biv, x_id=s1, y_id=s2} `` | Ghép hai mẫu một biến thành mẫu hai biến | mất | `\StatDefineBivariate{x-data, y-data}` |  |

### 6. Vòng đời Dataset, Siêu dữ liệu & Kiểm định

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\StatAssertCompatibleF`<br>`` \StatAssertCompatibleF{id1=toan10, id2=diem_thi, op=merge}{Hai dataset khác loại nên không gộp trực tiếp.} `` | Làm một việc khi hai bộ số liệu không ghép được với nhau | mất | tiện ích: hai bộ số liệu không ghép được thì lệnh ghép tự báo lỗi |  |
| `\StatAssertCompatibleT`<br>`` \StatAssertCompatibleT{id1=toan10, id2=lopB, op=merge}{Hai dataset tương thích phép gộp.} `` | Làm một việc khi hai bộ số liệu ghép được với nhau | mất | tiện ích: hai bộ số liệu không ghép được thì lệnh ghép tự báo lỗi |  |
| `\StatAssertCompatibleTF`<br>`` \StatAssertCompatibleTF{id1=toan10, id2=lopB, op=merge}{Có}{Không} `` | Kiểm hai bộ số liệu có ghép được với nhau không, rẽ hai nhánh | mất | tiện ích: hai bộ số liệu không ghép được thì lệnh ghép tự báo lỗi |  |
| `\StatClone`<br>`` \StatClone{new_id=d_copy, src_id=toan10} `` | Chép một bộ số liệu sang tên mới | mất | tiện ích: khai đối tượng mới bằng khóa dataset |  |
| `\StatCopyMeta`<br>`` \StatCopyMeta{target_id=lopB, src_id=toan10, keys={unit}} `` | Chép thông tin mô tả từ bộ này sang bộ khác | mất | tiện ích: tên trục, đơn vị, tiêu đề là khóa axis-labels, title của TCFigure; cách tính là khóa quantile-method |  |
| `\StatCountDatasets` | Đếm số bộ số liệu đang có | mất | đã thay: `\StatShow{}` liệt kê, `\StatShow{id=…}` in mọi trường |  |
| `\StatDebugDump`<br>`` \StatDebugDump{id=toan10, mode=log} `` | In mọi thông tin nội bộ của một bộ số liệu | mất | đã thay: `\StatShow{}` liệt kê, `\StatShow{id=…}` in mọi trường |  |
| `\StatDelete`<br>`` \StatDelete{id=toan10} `` | Xóa một bộ số liệu | lệnh chung | `\StatClear{id}` |  |
| `\StatDeleteMany`<br>`` \StatDeleteMany{ids={toan10, lopB}} `` | Xóa nhiều bộ số liệu | lệnh chung | `\StatClear{a, b}` |  |
| `\StatGetMeta`<br>`` \StatGetMeta{id=toan10, key=unit} `` | Đọc một thông tin mô tả | mất | tiện ích: tên trục, đơn vị, tiêu đề là khóa axis-labels, title của TCFigure; cách tính là khóa quantile-method |  |
| `\StatGetType`<br>`` \StatGetType{d1} `` | Cho biết loại của bộ số liệu | mất | đã thay: `\StatVal{id.type}` |  |
| `\StatHasMetaF`<br>`` \StatHasMetaF{id=toan10, key=missing_key}{Chưa có khóa \texttt{missing\_key}.} `` | Làm một việc khi không có thông tin mô tả | mất | tiện ích: không còn thông tin mô tả gắn vào dữ liệu |  |
| `\StatHasMetaT`<br>`` \StatHasMetaT{id=toan10, key=title}{Có tiêu đề \texttt{title}.} `` | Làm một việc khi có thông tin mô tả | mất | tiện ích: không còn thông tin mô tả gắn vào dữ liệu |  |
| `\StatHasMetaTF`<br>`` \StatHasMetaTF{id=toan10, key=title}{Có}{Không} `` | Kiểm một thông tin mô tả có tồn tại không, rẽ hai nhánh | mất | tiện ích: không còn thông tin mô tả gắn vào dữ liệu |  |
| `\StatIfExistF`<br>`` \StatIfExistF{missing_ds}{Dataset \texttt{missing\_ds} chưa được tạo.} `` | Làm một việc khi chưa có bộ số liệu | mất | tiện ích: chưa khai hoặc sai loại thì lệnh tự báo lỗi |  |
| `\StatIfExistT`<br>`` \StatIfExistT{toan10}{Dataset \texttt{toan10} đang tồn tại.} `` | Làm một việc khi bộ số liệu đã có | mất | tiện ích: chưa khai hoặc sai loại thì lệnh tự báo lỗi |  |
| `\StatIfExistTF`<br>`` \StatIfExistTF{toan10}{Có}{Không} `` | Kiểm bộ số liệu có tồn tại không, rẽ hai nhánh | mất | tiện ích: chưa khai hoặc sai loại thì lệnh tự báo lỗi |  |
| `\StatIfTypeF`<br>`` \StatIfTypeF{id=toan10, types={grouped}}{\texttt{toan10} không phải loại \texttt{grouped}.} `` | Làm một việc khi bộ số liệu khác loại | mất | tiện ích: chưa khai hoặc sai loại thì lệnh tự báo lỗi |  |
| `\StatIfTypeT`<br>`` \StatIfTypeT{id=diem_thi, types={grouped}}{\texttt{diem\_thi} thuộc loại \texttt{grouped}.} `` | Làm một việc khi bộ số liệu đúng loại | mất | tiện ích: chưa khai hoặc sai loại thì lệnh tự báo lỗi |  |
| `\StatIfTypeTF`<br>`` \StatIfTypeTF{id=diem_thi, types={grouped}}{Đúng}{Sai} `` | Kiểm loại của bộ số liệu, rẽ hai nhánh | mất | tiện ích: chưa khai hoặc sai loại thì lệnh tự báo lỗi |  |
| `\StatInitEmpty`<br>`` \StatInitEmpty{id=d1, type=raw} `` | Tạo một bộ số liệu rỗng | mất | tiện ích: khai thẳng với dữ liệu |  |
| `\StatIsValidF`<br>`` \StatIsValidF{missing_ds}{Dataset \texttt{missing\_ds} không hợp lệ.} `` | Làm một việc khi bộ số liệu không hợp lệ | mất | tiện ích: dữ liệu được kiểm ngay khi khai |  |
| `\StatIsValidT`<br>`` \StatIsValidT{toan10}{Dataset \texttt{toan10} hợp lệ.} `` | Làm một việc khi bộ số liệu hợp lệ | mất | tiện ích: dữ liệu được kiểm ngay khi khai |  |
| `\StatIsValidTF`<br>`` \StatIsValidTF{toan10}{Đạt}{Lỗi} `` | Kiểm bộ số liệu có hợp lệ không, rẽ hai nhánh | mất | tiện ích: dữ liệu được kiểm ngay khi khai |  |
| `\StatListDatasets` | Liệt kê các bộ số liệu đang có | mất | đã thay: `\StatShow{}` liệt kê, `\StatShow{id=…}` in mọi trường |  |
| `\StatPurgePrefix`<br>`` \StatPurgePrefix{prefix=tmp_} `` | Xóa mọi bộ số liệu có tên bắt đầu bằng chuỗi cho trước | mất | đã thay: đặt trong `\begin{StatScope}`, hết môi trường thì các đối tượng tạm được xóa |  |
| `\StatRebuildCache`<br>`` \StatRebuildCache{toan10} `` | Tính lại các đại lượng đã lưu | mất | tiện ích: trường tính khi được hỏi, không có bộ nhớ đệm cần dựng lại |  |
| `\StatRemoveMeta`<br>`` \StatRemoveMeta{id=toan10, keys={unit}} `` | Xóa thông tin mô tả | mất | tiện ích: tên trục, đơn vị, tiêu đề là khóa axis-labels, title của TCFigure; cách tính là khóa quantile-method |  |
| `\StatRename`<br>`` \StatRename{old_id=toan10, new_id=toan10_new} `` | Đổi tên bộ số liệu | mất | tiện ích: đặt đúng `id` ngay khi khai |  |
| `\StatResetAll`<br>`` \StatResetAll[mode=full] `` | Xóa mọi bộ số liệu và đưa thiết lập về mặc định | lệnh chung | `\StatClear{}` |  |
| `\StatSerialize`<br>`` \StatSerialize{toan10} `` | Ghi bộ số liệu thành chuỗi | mất | đã thay: `\StatShow{}` liệt kê, `\StatShow{id=…}` in mọi trường |  |
| `\StatSetDefaultMeta`<br>`` \StatSetDefaultMeta{round=3, quantile_method=inclusive} `` | Đặt thông tin mô tả mặc định | mất | tiện ích: tên trục, đơn vị, tiêu đề là khóa axis-labels, title của TCFigure; cách tính là khóa quantile-method |  |
| `\StatSetMeta`<br>`` \StatSetMeta{id=toan10, round=2, unit={diem}, title={Diem Toan}} `` | Đặt đơn vị, tiêu đề, tên trục, số chữ số làm tròn cho một bộ số liệu | mất | tiện ích: tên trục, đơn vị, tiêu đề là khóa axis-labels, title của TCFigure; cách tính là khóa quantile-method |  |
| `\StatValidate`<br>`` \StatValidate{id=toan10, mode=strict} `` | Kiểm tính hợp lệ của bộ số liệu | mất | tiện ích: dữ liệu được kiểm ngay khi khai |  |

### 7. Thống kê Mô tả, Xác suất & Hồi quy

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\StatBinWidthAt`<br>`` \StatBinWidthAt{id=diem_thi, index=3} `` | Độ rộng của nhóm thứ k | đủ: Grouped | trường Grouped.widths |  |
| `\StatCV`<br>`` \StatCV{toan10} `` | Hệ số biến thiên | đủ: Dataset | trường Dataset.cv |  |
| `\StatCellAt`<br>`` \StatCellAt{id=ct, row=2, col=2} `` | Số đếm ở một ô của bảng hai chiều | một phần: tự suy từ trường của Contingency | trường Contingency.cells |  |
| `\StatColTotal`<br>`` \StatColTotal{id=ct, col=1} `` | Tổng một cột của bảng hai chiều | đủ: Contingency | trường Contingency.col-totals |  |
| `\StatCumFreqAt`<br>`` \StatCumFreqAt{id=diem_thi, index=3} `` | Tần số tích lũy tới nhóm hoặc giá trị thứ k | mất | trường Dataset.cumulative, Dataset.count-at |  |
| `\StatCumFreqOf`<br>`` \StatCumFreqOf{id=diem_thi, x=7.5} `` | Tần số tích lũy tới giá trị x | mất | trường Dataset.cumulative, Dataset.count-at |  |
| `\StatDecile`<br>`` \StatDecile{id=toan10, k=5} `` | Thập phân vị thứ k | mất | trường Dataset.deciles |  |
| `\StatDensityAt`<br>`` \StatDensityAt{id=diem_thi, index=3} `` | Mật độ tần số của nhóm thứ k | mất | trường Grouped.densities |  |
| `\StatExpectedCellAt`<br>`` \StatExpectedCellAt{id=ct, row=1, col=1} `` | Số đếm kì vọng của một ô khi hai dấu hiệu độc lập | mất | trường Contingency.expected |  |
| `\StatExportSymbolicSteps`<br>`` \StatExportSymbolicSteps{id=diem_thi, key=mean, format=raw} `` | Xuất biểu thức thế số của số trung bình, trung vị, tứ phân vị, phương sai | đã bỏ | `\StatPrint{from=id.steps}`: công thức đã thế số và từng bước tính |  |
| `\StatExprMean`<br>`` \StatExprMean{toan10} `` | In biểu thức thế số của số trung bình | mất | trường Dataset.steps, Grouped.steps: công thức đã thế số và từng bước tính |  |
| `\StatExprMedian`<br>`` \StatExprMedian{id=diem_thi} `` | In biểu thức thế số của trung vị | mất | trường Dataset.steps, Grouped.steps: công thức đã thế số và từng bước tính |  |
| `\StatExprQuartile`<br>`` \StatExprQuartile{id=diem_thi, q=1} `` | In biểu thức thế số của tứ phân vị | mất | trường Dataset.steps, Grouped.steps: công thức đã thế số và từng bước tính |  |
| `\StatExprVarPop`<br>`` \StatExprVarPop{toan10} `` | In biểu thức thế số của phương sai | mất | trường Dataset.steps, Grouped.steps: công thức đã thế số và từng bước tính |  |
| `\StatFreqAt`<br>`` \StatFreqAt{id=rel, index=2} `` | Tần số của giá trị hoặc nhóm thứ k | mất | trường Dataset.freqs, Dataset.freq-at |  |
| `\StatFreqOf`<br>`` \StatFreqOf{id=diem_thi, x=7.5} `` | Tần số của giá trị x, hoặc của nhóm chứa x | mất | trường Dataset.freqs, Dataset.freq-at |  |
| `\StatGetMetrics`<br>`` \StatGetMetrics{id=toan10, keys={mean, sd_sample}, round=2} `` | Đọc nhiều đại lượng một lần | mất | mọi trường của Dataset, Grouped, Bivariate |  |
| `\StatGetRaw`<br>`` \StatGetRaw{id=toan10, key=mean} `` | Đọc giá trị chưa làm tròn | mất | `\StatVal{id.trường}`: giá trị chưa làm tròn |  |
| `\StatGroupCount`<br>`` \StatGroupCount{diem_thi} `` | Số nhóm | đủ: Grouped | trường Grouped.freqs.count |  |
| `\StatGrowthAbs`<br>`` \StatGrowthAbs{id=dt, from=1, to=2} `` | Lượng tăng giữa hai thời điểm | mất | trường Series.growth |  |
| `\StatGrowthRate`<br>`` \StatGrowthRate{id=dt, from=1, to=2} `` | Tốc độ tăng giữa hai thời điểm | mất | trường Series.growth-rate |  |
| `\StatLabelAt`<br>`` \StatLabelAt{id=z15, index=1} `` | Nhãn của phần tử thứ k | mất | trường Series.values, Series.labels |  |
| `\StatLowerAt`<br>`` \StatLowerAt{id=diem_thi, index=3} `` | Đầu mút trái của nhóm thứ k | một phần: Grouped, đọc từ bins, midpoints | trường Grouped.lowers |  |
| `\StatModalClass`<br>`` \StatModalClass{diem_thi} `` | Nhóm chứa mốt | đủ: Grouped | trường Grouped.modal-class |  |
| `\StatMode`<br>`` \StatMode{tally} `` | Mốt | đủ: Dataset | trường Dataset.modes |  |
| `\StatOutlierBounds`<br>`` \StatOutlierBounds{toan10} `` | Hai ngưỡng để coi một số liệu là bất thường | mất | trường Dataset.fences |  |
| `\StatOutlierCount`<br>`` \StatOutlierCount{toan10} `` | Số các giá trị bất thường | mất | trường Dataset.outlier-count |  |
| `\StatOutliers`<br>`` \StatOutliers{toan10} `` | Các giá trị bất thường | đủ: Dataset | trường Dataset.outliers |  |
| `\StatPercentAt`<br>`` \StatPercentAt{id=diem_thi, index=3} `` | Tần số phần trăm của giá trị hoặc nhóm thứ k | mất | trường Dataset.relative, Grouped.percents |  |
| `\StatPercentile`<br>`` \StatPercentile{id=toan10, p=90} `` | Bách phân vị | mất | trường Dataset.percentiles; một mức bất kỳ: Dataset.quantile của `\StatSolveDataset{data, at}` |  |
| `\StatPredictY`<br>`` \StatPredictY{id=reg, x=6} `` | Giá trị y dự đoán theo đường hồi quy | một phần: tự suy từ trường của Contingency | trường Bivariate.predicted của `\StatSolveBivariate{x-vals, y-vals, at}` |  |
| `\StatProbBetween`<br>`` \StatProbBetween{id=rv_auto, a=1, b=2} `` | Xác suất X nằm giữa hai số | một phần: query-prob, chỉ dạng a ≤ X ≤ b | chuyển sang fastprob: trường RV.query-prob của `\ProbSolveRV{probabilities, query}`, `query` viết 1 <= X <= 2 |  |
| `\StatProbEq`<br>`` \StatProbEq{id=rv_auto, x=2} `` | Xác suất X bằng một số | một phần: query-prob, chỉ dạng a ≤ X ≤ b | chuyển sang fastprob: trường RV.query-prob của `\ProbSolveRV{probabilities, query}`, `query` viết X = 2 |  |
| `\StatProbGe`<br>`` \StatProbGe{id=rv_auto, x=2} `` | Xác suất X lớn hơn hoặc bằng một số | một phần: query-prob, chỉ dạng a ≤ X ≤ b | chuyển sang fastprob: trường RV.query-prob của `\ProbSolveRV{probabilities, query}`, `query` viết X >= 2 |  |
| `\StatProbGt`<br>`` \StatProbGt{id=rv_auto, x=1} `` | Xác suất X lớn hơn một số | một phần: query-prob, chỉ dạng a ≤ X ≤ b | chuyển sang fastprob: trường RV.query-prob của `\ProbSolveRV{probabilities, query}`, `query` viết X > 2 |  |
| `\StatProbLe`<br>`` \StatProbLe{id=rv_auto, x=1} `` | Xác suất X nhỏ hơn hoặc bằng một số | một phần: query-prob, chỉ dạng a ≤ X ≤ b | chuyển sang fastprob: trường RV.query-prob của `\ProbSolveRV{probabilities, query}`, `query` viết X <= 2 |  |
| `\StatProbLt`<br>`` \StatProbLt{id=rv_auto, x=2} `` | Xác suất X nhỏ hơn một số | một phần: query-prob, chỉ dạng a ≤ X ≤ b | chuyển sang fastprob: trường RV.query-prob của `\ProbSolveRV{probabilities, query}`, `query` viết X < 2 |  |
| `\StatQuartile`<br>`` \StatQuartile{id=toan10, r=1} `` | Tứ phân vị thứ nhất, hai hoặc ba | một phần: mất chọn cách tính tứ phân vị (quantile-method) | trường Dataset.quartiles của `\StatSolveDataset{data, quantile-method}` |  |
| `\StatRelFreqAt`<br>`` \StatRelFreqAt{id=diem_thi, index=3} `` | Tần số tương đối của giá trị hoặc nhóm thứ k | mất | trường Dataset.relative, Grouped.percents |  |
| `\StatRowTotal`<br>`` \StatRowTotal{id=ct, row=1} `` | Tổng một hàng của bảng hai chiều | đủ: Contingency | trường Contingency.row-totals |  |
| `\StatSDX`<br>`` \StatSDX{id=reg, mode=pop} `` | Độ lệch chuẩn của x trong mẫu hai biến | đủ: Contingency | trường Bivariate.sd-x |  |
| `\StatSDY`<br>`` \StatSDY{id=reg, mode=pop} `` | Độ lệch chuẩn của y trong mẫu hai biến | đủ: Contingency | trường Bivariate.sd-y |  |
| `\StatTrimmedMean`<br>`` \StatTrimmedMean{id=toan10, alpha=0.12} `` | Số trung bình sau khi bỏ một tỉ lệ ở hai đầu | mất | trường Dataset.trimmed-mean của `\StatSolveDataset{dataset, op=trim, trim}` |  |
| `\StatUpperAt`<br>`` \StatUpperAt{id=diem_thi, index=3} `` | Đầu mút phải của nhóm thứ k | một phần: Grouped, đọc từ bins, midpoints | trường Grouped.uppers |  |
| `\StatValAt`<br>`` \StatValAt{id=z2, index=1} `` | Giá trị thứ k của mẫu | mất | trường Dataset.values |  |
| `\StatVarX`<br>`` \StatVarX{reg} `` | Phương sai của x trong mẫu hai biến | một phần: tự suy từ trường của Contingency | trường Bivariate.var-x |  |
| `\StatVarY`<br>`` \StatVarY{reg} `` | Phương sai của y trong mẫu hai biến | một phần: tự suy từ trường của Contingency | trường Bivariate.var-y |  |

### 8. Truy xuất Giá trị, Bộ lặp & Xuất IR

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\StatExportBoxSummary`<br>`` \StatExportBoxSummary{id=toan10, mode=tukey} `` | Xuất năm số của biểu đồ hộp | mất | đã thay: `\StatExport{format=csv}` hoặc `\StatExport{format=tikz}`; tọa độ lấy từ các trường |  |
| `\StatExportContingencyMatrix`<br>`` \StatExportContingencyMatrix{id=ct, include_margins=true} `` | Xuất bảng hai chiều dạng ma trận | mất | đã thay: `\StatExport{format=csv}` |  |
| `\StatExportCoords`<br>`` \StatExportCoords{id=diem_thi, y=freq, x=value} `` | Xuất tọa độ để vẽ bằng TikZ | mất | `\StatExport{format=tikz}` |  |
| `\StatExportDelimited`<br>`` \StatExportDelimited{id=rv_x, col_sep={\|}, row_sep={;}, fields={index, value, weight}} `` | Xuất số liệu dạng cột, tự chọn dấu ngăn | mất | đã thay: `\StatExport{format=csv}` |  |
| `\StatExportForPlotEngine`<br>`` \StatExportForPlotEngine{id=diem_thi, kind=histogram, round=2} `` | Xuất dữ liệu cho từng loại biểu đồ | mất | đã thay: `\StatExport{format=csv}` hoặc `\StatExport{format=tikz}`; tọa độ lấy từ các trường |  |
| `\StatExportFreqPolygon`<br>`` \StatExportFreqPolygon{id=diem_thi, y=freq} `` | Xuất tọa độ đa giác tần số | mất | đã thay: `\StatExport{format=csv}` hoặc `\StatExport{format=tikz}`; tọa độ lấy từ các trường |  |
| `\StatExportHistRects`<br>`` \StatExportHistRects{id=diem_thi, y=freq} `` | Xuất các hình chữ nhật của biểu đồ tần số | mất | đã thay: `\StatExport{format=csv}` hoặc `\StatExport{format=tikz}`; tọa độ lấy từ các trường |  |
| `\StatExportOgiveCoords`<br>`` \StatExportOgiveCoords{id=diem_thi, y=freq} `` | Xuất tọa độ đường tần số tích lũy | mất | đã thay: `\StatExport{format=csv}` hoặc `\StatExport{format=tikz}`; tọa độ lấy từ các trường |  |
| `\StatExportPieAngles`<br>`` \StatExportPieAngles{id=hoc_luc, start=0} `` | Xuất góc của từng hình quạt | mất | đã thay: `\StatExport{format=csv}` hoặc `\StatExport{format=tikz}`; tọa độ lấy từ các trường |  |
| `\StatExportRegressionSegment`<br>`` \StatExportRegressionSegment{id=reg, round=2} `` | Xuất hai đầu đoạn thẳng hồi quy | mất | đã thay: `\StatExport{format=csv}` hoặc `\StatExport{format=tikz}`; tọa độ lấy từ các trường |  |
| `\StatExportScatterCoords`<br>`` \StatExportScatterCoords{id=reg} `` | Xuất tọa độ biểu đồ phân tán | mất | đã thay: `\StatExport{format=csv}` hoặc `\StatExport{format=tikz}`; tọa độ lấy từ các trường |  |
| `\StatExportStepCDF`<br>`` \StatExportStepCDF{id=rv_x} `` | Xuất các bậc của hàm phân phối tích lũy | mất | đã thay: `\StatExport{format=csv}` hoặc `\StatExport{format=tikz}`; tọa độ lấy từ các trường |  |
| `\StatExportTickSpecs`<br>`` \StatExportTickSpecs{id=diem_thi, mode=bounds} `` | Xuất vị trí các vạch chia trục | mất | đã thay: `\StatExport{format=csv}` hoặc `\StatExport{format=tikz}`; tọa độ lấy từ các trường |  |
| `\StatGet`<br>`` \StatGet{toan10.mean}[into=\MyMean, round=2] `` | Lưu giá trị một đại lượng vào macro, có làm tròn | lệnh chung | giữ: `\StatGet{from=id.trường, into=\tên}` |  |
| `\StatMapBivariate`<br>`` \StatMapBivariate{id=reg, round=2}{(#2,#3) } `` | Lặp qua từng cặp (x, y) với mẫu chữ do người viết đặt | mất | `\StatDefineBivariate{bivariate, x-map, y-map}` |  |
| `\StatMapCells`<br>`` \StatMapCells{id=ct, round=2}{#3 & #4 & #5 & #6 \\\hline} `` | Lặp qua từng ô của bảng hai chiều | mất | trường Contingency.cells; in cả bảng bằng `\StatDrawContingency{view=table}` |  |
| `\StatMapMultiSeries`<br>`` \StatMapMultiSeries{id=ms1}{[#1:#2:#3] } `` | Lặp qua từng số của nhiều dãy | mất | trường Series.values, Series.labels |  |
| `\StatMapRows`<br>`` \StatMapRows{id=diem_thi, round=2}{#1 & #2 & #3 & #4 \\\hline} `` | Lặp qua từng hàng của bảng số liệu | mất | trường Grouped.lowers, Grouped.uppers, Grouped.freqs, Grouped.relative; in cả bảng bằng `\StatDrawGrouped{view=table}` |  |
| `\StatPrint`<br>`` \StatPrint{toan10.sd_sample}[round=2] `` | In một đại lượng, có làm tròn | lệnh chung | giữ: `\StatPrint{from=id.trường, form, decimals}` |  |
| `\StatVal`<br>`` \StatVal{toan10.mean} `` | Đọc giá trị một đại lượng, dùng được trong biểu thức | lệnh chung | giữ: `\StatVal{id.trường}` |  |
| `\StatValStrict`<br>`` \StatValStrict{toan10.mean} `` | Đọc giá trị, báo lỗi khi không có | lệnh chung | đã thay: `\StatVal`, luôn báo lỗi khi tên hoặc trường không có |  |

### 9. Vẽ Biểu đồ Thống kê (fastplots)

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\StatMapHistRects`<br>`` \StatMapHistRects{id=diem_thi, y=freq}{ \path[draw=black, fill=blue!20] (#2,0) rectangle (#3,#4); \node[above] at ({(#2+#3)/2},#4) {#4}; } `` | Lặp qua từng hình chữ nhật của biểu đồ tần số để tự vẽ | mất | `\StatDrawGrouped{view=histogram, by=frequency, show-values}` |  |
| `\StatMapPieSlices`<br>`` \StatMapPieSlices{id=hoc_luc, start=0}{ \fill[draw=white, fill=blue!30] (0,0) -- (#2:1.5) arc (#2:#3:1.5) -- cycle; \node at ({(#2+#3)/2}:1.0) {#1}; } `` | Lặp qua từng hình quạt để tự vẽ | mất | `\StatDrawDataset{view=pie, labels, show-values}` |  |
| `\StatMapStepCDF`<br>`` \StatMapStepCDF{id=rv_x}{ \draw[thick, blue] (#1,#3) -- (#2,#3); \fill (#1,#3) circle (1.5pt) node[above] {#3}; } `` | Lặp qua từng bậc của hàm phân phối tích lũy để tự vẽ | mất | `\StatDrawDataset{view=cdf}`; biến ngẫu nhiên: `\ProbDrawRV{view=cdf}` |  |
| `\StatPlotCoords`<br>`` \StatPlotCoords[stat line]{ \StatExportOgiveCoords{id=diem_thi, y=freq} } `` | Vẽ hệ trục rồi vẽ các tọa độ đã xuất | mất | `\begin{TCFigure}[axes, ticks, axis-labels]` |  |
| `\StatPlotHistogram`<br>`` \StatPlotHistogram[theme=modern_flat, y=freq, width=7cm, height=4cm, xlabel={Điểm}, ylabel={Tần số}]{diem_thi} `` | Vẽ biểu đồ tần số ghép nhóm | một phần: hình có, mọi tùy chọn vẽ đã mất | `\StatDrawGrouped{view=histogram, by=frequency, show-values}` |  |
| `\StatPlotOgive`<br>`` \StatPlotOgive[theme=modern_flat, show quartiles=true, width=7cm, height=4cm, xlabel={Điểm}, ylabel={Tần số tích lũy}]{diem_thi} `` | Vẽ đường tần số tích lũy, có thể gióng tứ phân vị | mất | `\StatDrawGrouped{view=ogive, by=cumulative, show}` |  |
| `\StatPlotPie`<br>`` \StatPlotPie[theme=cornell_pastel, donut=0.45, label mode=auto, legend=right, radius=1.8cm]{hoc_luc} `` | Vẽ biểu đồ hình quạt | mất | `\StatDrawDataset{view=pie, labels, show-values}`; hình vành khuyên: khóa `show`, giá trị `donut` |  |
| `\StatPlotScatter`<br>`` \StatPlotScatter[theme=academic_serif, regression=true, show eq=true, width=7cm, height=4cm, xlabel={\(x\)}, ylabel={\(y\)}]{reg} `` | Vẽ biểu đồ phân tán, có thể kèm đường hồi quy | một phần: hình có, mọi tùy chọn vẽ đã mất | `\StatDrawBivariate{view=regression, show}` |  |
| `\StatPlotStepCDF`<br>`` \StatPlotStepCDF[theme=academic_serif, show jumps=true, show values=true, width=7cm, height=4cm, xlabel={\(x\)}, ylabel={\(F(x)\)}]{rv_x} `` | Vẽ hàm phân phối tích lũy dạng bậc thang | mất | `\StatDrawDataset{view=cdf}`; biến ngẫu nhiên: `\ProbDrawRV{view=cdf}` |  |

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
| `bins` | `count`; hoặc viết thẳng các khoảng ở `bins` |  |
| `bounds`, `intervals` | `bins` |  |
| `close-last` | `close-last` |  |
| `data`, `weights` | `bins`, `freqs` |  |
| `id`, `new-id` | `id` |  |
| `midpoints` | `midpoints` |  |
| `n` | `n` |  |
| `q` | `count` với `bin-rule=equal-count` |  |
| `rel-weights` | `relative-freqs` |  |
| `right-closed` | `closed=right` |  |
| `rule` | `bin-rule` |  |
| `src-id` | `dataset` |  |
| `start` | `start` |  |
| `width` | `figure-width` |  |

### Họ khóa `create_discrete`

Dùng ở: `\StatCreateCategorical`, `\StatCreateCategoricalLists`, `\StatCreateCategoricalRaw`, `\StatCreateCumFreq`, `\StatCreateCumRelFreq`, `\StatCreateFreq`, `\StatCreateFreqFromTally`, `\StatCreateFreqLists`, `\StatCreateFreqTable`, `\StatCreateRaw`, `\StatCreateRawMatrix`, `\StatCreateRawRange`, `\StatCreateRawRepeat`, `\StatCreateRawUnsorted`, `\StatCreateRelFreq`, `\StatCreateRelFreqLists`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `a` | `lower` |  |
| `b` | `upper` |  |
| `data`, `items`, `values` | `data`, `freq-table` |  |
| `id` | `id` |  |
| `labels` | `labels`; với bảng tần số thì viết nhãn ngay ở `freq-table` |  |
| `n` | không giữ: tổng tần số tính từ dữ liệu; mẫu theo tần số tương đối thì trường Dataset.n lấy theo `relative-table` |  |
| `rel-weights` | `relative-table` |  |
| `sort` | `sort` |  |
| `step` | `step-size` |  |
| `weights` | `weights` |  |

### Họ khóa `map`

Dùng ở: `\StatMapBivariate`, `\StatMapCells`, `\StatMapHistRects`, `\StatMapMultiSeries`, `\StatMapPieSlices`, `\StatMapRows`, `\StatMapStepCDF`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `id` | `id` |  |
| `round` | `decimals` |  |
| `start` | không giữ: hình quạt luôn bắt đầu từ phía trên |  |
| `xmax`, `xmin` | `window` |  |
| `y` | `by` |  |

### Họ khóa `get`

Dùng ở: `\StatGet`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `into` | `\StatGet` với `into` |  |
| `round` | `decimals` |  |

### Họ khóa `transform`

Dùng ở: `\StatAppend`, `\StatCenter`, `\StatConcatSeries`, `\StatConditionalSlice`, `\StatConvolutionRV`, `\StatDiscretize`, `\StatExpandToRaw`, `\StatExtractAxis`, `\StatExtractSeries`, `\StatFilter`, `\StatMarginalize`, `\StatMerge`, `\StatNormalizeWeights`, `\StatRebin`, `\StatScaleMinMax`, `\StatSlice`, `\StatSort`, `\StatStandardize`, `\StatTopK`, `\StatTransformLinear`, `\StatTransformMap`, `\StatTrimOutliers`, `\StatTrimPercent`, `\StatZipBivariate`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `a`, `b` | `linear`: viết a*x + b |  |
| `alpha` | `trim` |  |
| `at`, `dim` | `given` |  |
| `axis` | trường Bivariate.x-vals, Bivariate.y-vals |  |
| `by` | `sort` |  |
| `decimals`, `precision` | `decimals` |  |
| `end`, `mode`, `start`, `where` | `where`; với lấy k phần tử đầu là `pick` |  |
| `expr` | `expr` |  |
| `id`, `new-id` | `id` |  |
| `id1`, `id2`, `ids`, `items` | `with` |  |
| `k` | `sizes` |  |
| `max` | `upper` |  |
| `method` | `outlier-method` |  |
| `min` | `lower` |  |
| `normalize` | trường Contingency.slice, Dataset.relative: đã là tỉ lệ |  |
| `series` | `with` của `\StatDefineSeries{series, op=pick, with}` |  |
| `spec` | `bins` |  |
| `src-id` | `dataset`, `grouped`, `bivariate`, `series` |  |
| `target` | không giữ: đổi tổng bằng cách nhân khi in trường `relative` |  |
| `threshold` | `outlier-threshold` |  |
| `x-id` | `x-data` |  |
| `y-id` | `y-data` |  |

### Họ khóa `init_empty`

Dùng ở: `\StatInitEmpty`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `id` | `id` |  |
| `type` | không giữ: loại theo đối tượng được khai |  |

### Họ khóa `remove_meta`

Dùng ở: `\StatRemoveMeta`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `id` | `id` |  |
| `keys` | không giữ: thao tác quản lí sổ, xem dòng của từng lệnh ở phần 1 |  |

### Họ khóa `copy_meta`

Dùng ở: `\StatCopyMeta`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `keys`, `src-id`, `target-id` | không giữ: thao tác quản lí sổ, xem dòng của từng lệnh ở phần 1 |  |

### Họ khóa `clone`

Dùng ở: `\StatClone`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `new-id` | `id` |  |
| `src-id` | không giữ: thao tác quản lí sổ, xem dòng của từng lệnh ở phần 1 |  |

### Họ khóa `rename`

Dùng ở: `\StatRename`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `force`, `old-id` | không giữ: thao tác quản lí sổ, xem dòng của từng lệnh ở phần 1 |  |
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
| `ids` | không giữ: thao tác quản lí sổ, xem dòng của từng lệnh ở phần 1 |  |

### Họ khóa `purge_prefix`

Dùng ở: `\StatPurgePrefix`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `prefix` | không giữ: điểm trong TCFigure mang đúng `id` đã đặt |  |

### Họ khóa `reset_all`

Dùng ở: `\StatResetAll`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `mode` | không giữ: thao tác quản lí sổ, xem dòng của từng lệnh ở phần 1 |  |

### Họ khóa `validate`

Dùng ở: `\StatValidate`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `id` | `id` |  |
| `mode` | không giữ: thao tác quản lí sổ, xem dòng của từng lệnh ở phần 1 |  |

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
| `mode` | không giữ: thao tác quản lí sổ, xem dòng của từng lệnh ở phần 1 |  |

### Họ khóa `serialize`

Dùng ở: `\StatSerialize`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `id` | `id` |  |

### Họ khóa `create_probmult`

Dùng ở: `\StatCreateBernoulli`, `\StatCreateBinomial`, `\StatCreateBivariate`, `\StatCreateBivariateLists`, `\StatCreateBivariateWeighted`, `\StatCreateContingency`, `\StatCreateDiscreteUniform`, `\StatCreateGeometricTruncated`, `\StatCreateHypergeometric`, `\StatCreateMultiSeries`, `\StatCreateRV`, `\StatCreateRVAutoLast`, `\StatCreateRVCumDist`, `\StatCreateRVLists`, `\StatCreateRVTable`, `\StatCreateSeries`, `\StatCreateSeriesLists`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `K` | `successes` của `\ProbSolveDistribution{kind=hypergeom, population, successes, draws}` |  |
| `N` | `population` của `\ProbSolveDistribution{kind=hypergeom, population, successes, draws}` |  |
| `a`, `b` | `lower`, `upper` của `\ProbSolveDistribution{kind=uniform, lower, upper}` |  |
| `cols` | `col-labels` |  |
| `data` | `probabilities`, `counts`, `x-vals`, `y-vals`, `values` tùy đối tượng |  |
| `id` | `id` |  |
| `labels` | `labels` |  |
| `max-trials` | `max-k` |  |
| `n` | `n`, `draws` tùy phân phối |  |
| `overflow-mode` | không giữ: phần còn lại luôn đọc ở trường Distribution.tail |  |
| `p` | `p` |  |
| `probs` | `probabilities` |  |
| `rows` | `row-labels` |  |
| `series` | `columns` |  |
| `step` | không giữ: phân phối đều dùng các số nguyên liên tiếp; bước khác thì biến đổi bằng `\ProbSolveRV{of, linear}` |  |
| `values` | `values` |  |
| `x` | `x-vals` |  |
| `y` | `y-vals` |  |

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
| `author`, `grade-level`, `notes`, `source`, `subtitle` | không giữ: thông tin đề bài thuộc kiểu sách |  |
| `id` | `id` |  |
| `quantile-method` | `quantile-method` |  |
| `round` | `decimals` |  |
| `title` | `title` |  |
| `tolerance` | không giữ: sai số do gói quản lí |  |
| `unit`, `x-label`, `x-unit`, `y-label`, `y-unit` | `axis-labels`: tên trục kèm đơn vị |  |
| `var-mode` | trường Dataset.variance và Dataset.sample-variance: có cả hai |  |

### Họ khóa `chart`

Dùng ở: `\StatPlotHistogram`, `\StatPlotOgive`, `\StatPlotPie`, `\StatPlotScatter`, `\StatPlotStepCDF`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `donut` | `show`: giá trị `donut` |  |
| `label-mode` | `labels`, `label-position` |  |
| `legend` | `legend` |  |
| `polygon` | `show`: giá trị `polygon` |  |
| `radius` | `figure-width` |  |
| `regression` | `view=regression` |  |
| `round` | `decimals` |  |
| `show-eq` | `show`: giá trị `equation` |  |
| `show-jumps` | `show`: giá trị `jumps` |  |
| `show-points` | `show`: giá trị `points` |  |
| `show-quartiles` | `show`: giá trị `quartiles` |  |
| `show-values` | `show-values` |  |
| `start-angle` | không giữ: hình quạt luôn bắt đầu từ phía trên |  |
| `theme` | `theme` |  |
| `y` | `by` |  |

### Họ khóa `theme_def`

Dùng ở: `\StatDefineTheme`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `axis`, `bar-style`, `grid`, `line-style`, `palette`, `shadow` | tên vai trò màu và nét trong `\TCDefineTheme` |  |
| `canvas`, `canvas-bg` | màu nền lấy từ `theme` |  |

### Họ khóa `axis`

Dùng ở: `\StatPlotHistogram`, `\StatPlotOgive`, `\StatPlotScatter`, `\StatPlotStepCDF`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `grid` | `grid` |  |
| `height` | `figure-height` |  |
| `title` | `title` |  |
| `width` | `figure-width` |  |
| `xlabel`, `ylabel` | `axis-labels` |  |
| `xmax`, `xmin`, `ymax`, `ymin` | `window` |  |
| `xticks`, `yticks` | `ticks` |  |
| `ypad` | `padding` |  |

## 3. Giá trị lựa chọn cũ

### `rule` của ghép nhóm tự động

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `fd` | `bin-rule=freedman-diaconis` |  |
| `rice` | `bin-rule=rice` |  |
| `scott` | `bin-rule=scott` |  |
| `sturges` | `bin-rule=sturges` |  |

### Đại lượng của `\StatGet`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `mean` | trường Dataset.mean |  |
| `median` | trường Dataset.median |  |
| `mode` | trường Dataset.modes |  |
| `q1`, `q2`, `q3` | trường Dataset.quartiles |  |
| `var_pop` | trường Dataset.variance |  |
| `var_sample` | trường Dataset.sample-variance |  |

### Tần số theo

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `cum` | `by=cumulative` |  |
| `cum_percent`, `cum_rel` | `by=cumulative-relative` |  |
| `density` | `by=density` |  |
| `freq` | `by=frequency` |  |
| `percent`, `rel` | `by=relative`; phần trăm hay số thập phân chọn ở `form` |  |

### `method` lọc ngoại lệ

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `iqr` | `outlier-method=iqr` |  |
| `zscore` | `outlier-method=z-score` |  |

### `mode` của `\StatTopK`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `highest` | `pick=highest` |  |
| `least_freq` | `pick=least-frequent` |  |
| `lowest` | `pick=lowest` |  |
| `most_freq` | `pick=most-frequent` |  |

### `by` của `\StatSort`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `freq_asc` | `sort=least-frequent` |  |
| `freq_desc` | `sort=most-frequent` |  |
| `label_asc` | `sort=alphabetical` |  |
| `val_asc` | `sort=ascending` |  |
| `val_desc` | `sort=descending` |  |

### `quantile-method`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `exclusive` | `quantile-method=exclusive` |  |
| `inclusive` | `quantile-method=inclusive` |  |
| `legacy` | `quantile-method=school`: cách của sách giáo khoa, vẫn là mặc định |  |

### `var-mode`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `pop` | trường Dataset.variance, Dataset.sd |  |
| `sample` | trường Dataset.sample-variance, Dataset.sample-sd |  |

### Dạng xuất cho bộ vẽ

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `bar` | `view=bars` |  |
| `boxplot` | `view=box` |  |
| `histogram` | `view=histogram` |  |
| `line` | `\StatDrawSeries{view=lines}` |  |
| `ogive` | `view=ogive` |  |
| `pie` | `view=pie` |  |
| `polygon` | `view=polygon` |  |
| `scatter` | `view=scatter` |  |
| `step_cdf` | `view=cdf` |  |

### Trục vẽ

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `arrow`, `box`, `none` | `axes`; kiểu trục lấy từ `theme` |  |

### Nhãn của `\StatPlotPie`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `auto`, `outside` | `label-position` |  |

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
| `cagr` | trường Series.average-growth-rate |  |
| `chi-square` | trường Contingency.chi-square |  |
| `cov-pop` | trường Bivariate.covariance |  |
| `cov-sample` | trường Bivariate.sample-covariance |  |
| `cramers-v` | trường Contingency.cramers-v |  |
| `cv-pop` | trường Dataset.cv, Grouped.cv |  |
| `cv-sample` | trường Dataset.sample-cv |  |
| `expected` | trường Contingency.expected |  |
| `geo-mean` | trường Dataset.geometric-mean |  |
| `harmonic-mean` | trường Dataset.harmonic-mean |  |
| `inferred-prob` | trường RV.p của `\ProbSolveRV` |  |
| `iqr` | trường Dataset.iqr, Grouped.iqr |  |
| `is-contiguous` | trường Grouped.is-contiguous |  |
| `is-uniform-width` | trường Grouped.is-equal-width |  |
| `kurtosis` | trường Dataset.kurtosis |  |
| `lower-fence`, `upper-fence` | trường Dataset.fences |  |
| `mad` | trường Dataset.mean-abs-dev |  |
| `max` | trường Dataset.max, Grouped.max |  |
| `mean` | trường Dataset.mean, Grouped.mean |  |
| `mean-x` | trường Bivariate.mean-x |  |
| `mean-y` | trường Bivariate.mean-y |  |
| `median` | trường Dataset.median, Grouped.median |  |
| `min` | trường Dataset.min, Grouped.min |  |
| `modal-class` | trường Grouped.modal-class |  |
| `mode` | trường Dataset.modes |  |
| `n` | trường Dataset.n, Grouped.n |  |
| `outlier-count` | trường Dataset.outlier-count |  |
| `outliers` | trường Dataset.outliers |  |
| `pearson-r` | trường Bivariate.corr |  |
| `q1`, `q2`, `q3` | trường Dataset.quartiles, Grouped.quartiles |  |
| `quartile-coeff` | trường Dataset.quartile-coefficient |  |
| `r-squared` | trường Bivariate.r-squared |  |
| `range` | trường Dataset.range, Grouped.range |  |
| `reg-intercept` | trường Bivariate.intercept |  |
| `reg-slope` | trường Bivariate.slope |  |
| `sd-pop` | trường Dataset.sd, Grouped.sd |  |
| `sd-sample` | trường Dataset.sample-sd, Grouped.sample-sd |  |
| `sd-x` | trường Bivariate.sample-sd-x: theo mẫu, chia cho n - 1 |  |
| `sd-x-pop` | trường Bivariate.sd-x |  |
| `sd-y` | trường Bivariate.sample-sd-y: theo mẫu, chia cho n - 1 |  |
| `sd-y-pop` | trường Bivariate.sd-y |  |
| `sem` | trường Dataset.standard-error |  |
| `skewness` | trường Dataset.skewness |  |
| `sorted` | trường Dataset.values |  |
| `sum-dev-sq` | trường Dataset.sum-dev-squares |  |
| `sum-x` | trường Dataset.sum, Bivariate.sum-x |  |
| `sum-x-sq` | trường Dataset.sum-squares, Bivariate.sum-squares-x |  |
| `var-pop` | trường Dataset.variance, Grouped.variance |  |
| `var-sample` | trường Dataset.sample-variance, Grouped.sample-variance |  |
| `var-x` | trường Bivariate.sample-var-x: theo mẫu, chia cho n - 1 |  |
| `var-x-pop` | trường Bivariate.var-x |  |
| `var-y` | trường Bivariate.sample-var-y: theo mẫu, chia cho n - 1 |  |
| `var-y-pop` | trường Bivariate.var-y |  |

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
| nhập | `x-vals` | `x-vals` của `\StatSolveBivariate{x-vals, y-vals}` |
| nhập | `y-vals` | `y-vals` của `\StatSolveBivariate{x-vals, y-vals}` |
| nhập | `counts` | giữ |
| trường | `total`, `row-totals`, `col-totals` | giữ |
| trường | `mean-x` | trường Bivariate.mean-x |
| trường | `mean-y` | trường Bivariate.mean-y |
| trường | `sd-x` | trường Bivariate.sd-x |
| trường | `sd-y` | trường Bivariate.sd-y |
| trường | `corr` | trường Bivariate.corr |
| trường | `slope` | trường Bivariate.slope |
| trường | `intercept` | trường Bivariate.intercept |

### `RV`: `\StatDefineRV`, `\StatSolveRV`, `\StatDrawRV`

chuyển sang fastprob: `\ProbSolveRV`, `\ProbSolveDistribution`; faststat không còn đối tượng này

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `kind` | `kind` của Distribution |
| nhập | `x-vals`, `y-vals` | `probabilities` của RV |
| nhập | `n` | `n` của Distribution |
| nhập | `prob` | `p` của Distribution |
| trường | `mean` | trường RV.mean, Distribution.mean |
| trường | `variance` | trường RV.variance, Distribution.variance |
| trường | `sd` | trường RV.sd, Distribution.sd |
| trường | `cdf` | trường RV.cdf, Distribution.cdf |
| trường | `query-prob` | trường RV.query-prob, Distribution.query-prob |

## 6. Lệnh của chuẩn mới

Kiểu nhập, khóa, trường của từng đối tượng: [phụ lục B](../phu-luc-b_doi-tuong.md#faststat). Ngoài ra mọi gói có `\StatSetup`, `StatScope`, `\StatVal`, `\StatGet`, `\StatPrint`, `\StatClear`, `\StatShow`, `\StatExport`.

| Lệnh | Nghĩa | Kiểu nhập | Khóa | Trường | Gói hiện nay |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `\StatDefineDataset`, `\StatSolveDataset`, `\StatDrawDataset` | Mẫu số liệu một biến, số hoặc phân loại | 8 | 27 | 40 | có, sẽ mở rộng |
| `\StatDefineGrouped`, `\StatSolveGrouped`, `\StatDrawGrouped` | Mẫu số liệu ghép nhóm | 8 | 16 | 30 | có, sẽ mở rộng |
| `\StatDefineBivariate`, `\StatSolveBivariate`, `\StatDrawBivariate` | Mẫu số liệu hai biến và hồi quy | 3 | 9 | 25 | **mới** |
| `\StatDefineContingency`, `\StatSolveContingency`, `\StatDrawContingency` | Bảng tần số hai chiều | 1 | 4 | 12 | có, sẽ mở rộng |
| `\StatDefineSeries`, `\StatSolveSeries`, `\StatDrawSeries` | Một hoặc nhiều dãy số liệu theo thời gian hay nhóm | 3 | 6 | 7 | **mới** |
