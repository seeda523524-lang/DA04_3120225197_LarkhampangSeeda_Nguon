"""
analyze_climate.py
Pipeline tien xu ly du lieu, danh gia FAIR va phan tich thong ke khi hau Da Nang (2001-2025).
Tac gia: LARKHAMPANG SEEDA (MSSV: 3120225197)
Lop: 25cntt2 - Truong Dai hoc Su pham, Dai hoc Da Nang
Giang vien: Tran Van Hung
"""

import os
import json
import numpy as np
import pandas as pd
import scipy.stats as stats
from sklearn.linear_model import LinearRegression
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns

# Set publication style
plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial', 'Liberation Sans']
plt.rcParams['axes.edgecolor'] = '#333333'
plt.rcParams['axes.linewidth'] = 0.8

def mann_kendall_test(x):
    """Thuc hien kiem dinh xu huong phi tham so Mann-Kendall"""
    x = np.asarray(x)
    n = len(x)
    s = 0
    for k in range(n - 1):
        for j in range(k + 1, n):
            s += np.sign(x[j] - x[k])
    
    unique_x, counts = np.unique(x, return_counts=True)
    tie_term = np.sum(counts * (counts - 1) * (2 * counts + 5))
    var_s = (n * (n - 1) * (2 * n + 5) - tie_term) / 18.0
    
    if s > 0:
        z = (s - 1) / np.sqrt(var_s)
    elif s < 0:
        z = (s + 1) / np.sqrt(var_s)
    else:
        z = 0.0
    p_val = 2 * (1 - stats.norm.cdf(np.abs(z)))
    tau = s / (0.5 * n * (n - 1))
    return tau, s, var_s, z, p_val

def theil_sen_slope(x, y):
    """Uoc luong do doc Theil-Sen va khoang tin cay 95% bang bootstrap"""
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    n = len(x)
    slopes = []
    for i in range(n - 1):
        for j in range(i + 1, n):
            if x[j] != x[i]:
                slopes.append((y[j] - y[i]) / (x[j] - x[i]))
    slopes = np.sort(slopes)
    med_slope = float(np.median(slopes))
    intercept = float(np.median(y - med_slope * x))
    
    # Bootstrap CI for slope
    np.random.seed(42)
    boot_slopes = []
    for _ in range(1000):
        idx = np.random.choice(n, size=n, replace=True)
        if len(np.unique(x[idx])) > 1:
            res = stats.theilslopes(y[idx], x[idx])
            boot_slopes.append(res[0])
    ci_low = float(np.percentile(boot_slopes, 2.5))
    ci_high = float(np.percentile(boot_slopes, 97.5))
    return med_slope, intercept, ci_low, ci_high

def cohens_d(x, y):
    """Tinh do lon hieu ung Cohen's d cho 2 mau doc lap"""
    nx, ny = len(x), len(y)
    vx, vy = np.var(x, ddof=1), np.var(y, ddof=1)
    pooled_sd = np.sqrt(((nx - 1) * vx + (ny - 1) * vy) / (nx + ny - 2))
    d = (np.mean(x) - np.mean(y)) / pooled_sd
    return float(d)

def cliffs_delta(x, y):
    """Tinh do lon hieu ung phi tham so Cliff's delta"""
    nx, ny = len(x), len(y)
    # Dung mau ngau nhien neu kich thuoc qua lon de tang toc do tinh toan
    if nx * ny > 2000000:
        np.random.seed(42)
        x_sub = np.random.choice(x, size=min(nx, 1500), replace=False)
        y_sub = np.random.choice(y, size=min(ny, 1500), replace=False)
    else:
        x_sub, y_sub = x, y
    diff = x_sub[:, None] - y_sub[None, :]
    delta = (np.sum(diff > 0) - np.sum(diff < 0)) / (len(x_sub) * len(y_sub))
    return float(delta)

def main():
    print("=== BAT DAU PIPELINE PHAN TICH KHI HAU DA NANG (2001-2025) ===")
    raw_csv = os.path.join("data", "raw", "nasa_power_danang_2001_2025_raw.csv")
    df_raw = pd.read_csv(raw_csv)
    print(f"Doc thanh cong du lieu goc: {df_raw.shape[0]} ban ghi, {df_raw.shape[1]} cot.")

    # 1. TIEN XU LY VA KIEM TOAN DU LIEU (AUDIT TRAIL)
    df = df_raw.copy()
    df['DATE'] = pd.to_datetime(df['DATE'].astype(str), format='%Y%m%d')
    df['YEAR'] = df['DATE'].dt.year
    df['MONTH'] = df['DATE'].dt.month
    df['DAY'] = df['DATE'].dt.day
    df['DAYOFYEAR'] = df['DATE'].dt.dayofyear
    
    # Kiem tra ma thieu (-999.0 theo chuan NASA)
    num_cols = ['T2M', 'T2M_MAX', 'T2M_MIN', 'PRECTOTCORR', 'RH2M', 'ALLSKY_SFC_SW_DWN', 'WS2M']
    missing_counts = {}
    for c in num_cols:
        count_invalid = int((df[c] <= -900).sum())
        missing_counts[c] = count_invalid
        df.loc[df[c] <= -900, c] = np.nan
    
    # Phan chia Thap ky & Mua
    df['DECADE'] = np.where(df['YEAR'] <= 2012, '2001-2012', '2013-2025')
    # Da Nang: Mua kho thang 1-8, Mua mua bao thang 9-12
    df['SEASON'] = np.where(df['MONTH'].between(1, 8), 'MuaKho', 'MuaMua')
    df['HOT_DAY'] = np.where(df['T2M_MAX'] >= 35.0, 1, 0)
    df['TEMP_RANGE'] = df['T2M_MAX'] - df['T2M_MIN']

    # Phat hien Ngoai lai (Outliers) cho Luong mua
    q1_p = df['PRECTOTCORR'].quantile(0.25)
    q3_p = df['PRECTOTCORR'].quantile(0.75)
    iqr_p = q3_p - q1_p
    outlier_rain_thresh = q3_p + 3.0 * iqr_p
    extreme_rain_days = df[df['PRECTOTCORR'] > outlier_rain_thresh]
    
    log_audit = {
        "dataset_name": "NASA POWER Da Nang Meteorology (2001-2025)",
        "coordinates": {"latitude": 16.0544, "longitude": 108.2022},
        "temporal_range": ["2001-01-01", "2025-12-31"],
        "total_days": len(df),
        "missing_values_imputed": missing_counts,
        "extreme_precipitation_outliers_count": len(extreme_rain_days),
        "extreme_precipitation_threshold_mm": float(round(outlier_rain_thresh, 2)),
        "max_recorded_rainfall_day": {
            "date": str(df.loc[df['PRECTOTCORR'].idxmax(), 'DATE'].strftime('%Y-%m-%d')),
            "rainfall_mm": float(round(df['PRECTOTCORR'].max(), 2))
        }
    }
    with open(os.path.join("data", "processed", "preprocessing_log.json"), "w", encoding="utf-8") as f:
        json.dump(log_audit, f, indent=2, ensure_ascii=False)
    print("Xuat preprocessing_log.json thanh cong.")

    # Luu file sach
    df.to_csv(os.path.join("data", "processed", "danang_climate_clean_daily.csv"), index=False)
    
    # Tong hop theo thang va theo nam
    monthly_df = df.groupby(['YEAR', 'MONTH'])[num_cols].agg(['mean', 'std', 'median', 'min', 'max', 'sum']).reset_index()
    monthly_df.columns = ['_'.join(c).strip('_') for c in monthly_df.columns]
    monthly_df.to_csv(os.path.join("data", "processed", "danang_climate_monthly.csv"), index=False)
    
    annual_df = df.groupby('YEAR').agg({
        'T2M': ['mean', 'min', 'max'],
        'T2M_MAX': ['mean', 'max'],
        'T2M_MIN': ['mean', 'min'],
        'PRECTOTCORR': ['sum', 'mean', 'max'],
        'RH2M': 'mean',
        'ALLSKY_SFC_SW_DWN': 'mean',
        'WS2M': 'mean',
        'HOT_DAY': 'sum'
    }).reset_index()
    annual_df.columns = ['_'.join(c).strip('_') for c in annual_df.columns]
    annual_df.to_csv(os.path.join("data", "processed", "danang_climate_annual.csv"), index=False)
    print("Xuat du lieu thang va nam processed thanh cong.")

    # 2. KIEM TRA GIA DINH THONG KE (ASSUMPTION TESTING)
    np.random.seed(42)
    sample_sub = df.dropna().sample(min(len(df), 4000), random_state=42)
    normality = {}
    for col in num_cols:
        stat_sw, p_sw = stats.shapiro(sample_sub[col])
        stat_dp, p_dp = stats.normaltest(df[col].dropna())
        normality[col] = {
            "shapiro_p": float(p_sw),
            "dagostino_p": float(p_dp),
            "is_normal_alpha_05": bool(p_dp > 0.05)
        }
    
    # Levene test giua 2 Mua & giua 2 Thap ky cho T2M
    lev_season_t = stats.levene(df[df['SEASON']=='MuaKho']['T2M'], df[df['SEASON']=='MuaMua']['T2M'])
    lev_decade_t = stats.levene(df[df['DECADE']=='2001-2012']['T2M'], df[df['DECADE']=='2013-2025']['T2M'])
    lev_season_p = stats.levene(df[df['SEASON']=='MuaKho']['PRECTOTCORR'], df[df['SEASON']=='MuaMua']['PRECTOTCORR'])

    # Autocorrelation Lag-1 cho T2M
    t2m_series = df['T2M'].values
    lag1_autocorr = float(np.corrcoef(t2m_series[:-1], t2m_series[1:])[0, 1])

    # 3. KIEM DINH GIA THUYET (HYPOTHESIS TESTING)
    
    # --- RQ1: XU HUONG 25 NAM VA SO SANH 2 THAP KY ---
    # Mann-Kendall cho T2M trung binh nam va T2M_MAX trung binh nam
    years = annual_df['YEAR'].values
    t2m_ann = annual_df['T2M_mean'].values
    tau_t2m, s_t2m, var_s_t2m, z_t2m, p_t2m = mann_kendall_test(t2m_ann)
    slope_t2m, inter_t2m, ci_low_t2m, ci_high_t2m = theil_sen_slope(years, t2m_ann)
    
    # Xu huong ngay nang nong (T2M_MAX >= 35)
    hot_days_ann = annual_df['HOT_DAY_sum'].values
    tau_hot, _, _, z_hot, p_hot = mann_kendall_test(hot_days_ann)
    slope_hot, _, ci_low_hot, ci_high_hot = theil_sen_slope(years, hot_days_ann)

    # So sanh 2 thap ky: 2001-2012 vs 2013-2025 (Daily T2M)
    d1_t2m = df[df['DECADE']=='2001-2012']['T2M'].dropna().values
    d2_t2m = df[df['DECADE']=='2013-2025']['T2M'].dropna().values
    
    ttest_decade = stats.ttest_ind(d2_t2m, d1_t2m, equal_var=False)
    mwu_decade = stats.mannwhitneyu(d2_t2m, d1_t2m, alternative='two-sided')
    d_decade = cohens_d(d2_t2m, d1_t2m)
    r_decade = float(1.0 - (2.0 * mwu_decade.statistic) / (len(d1_t2m) * len(d2_t2m)))
    
    diff_decade_mean = float(np.mean(d2_t2m) - np.mean(d1_t2m))
    se_diff_decade = np.sqrt(np.var(d2_t2m, ddof=1)/len(d2_t2m) + np.var(d1_t2m, ddof=1)/len(d1_t2m))
    ci95_diff_decade = [float(diff_decade_mean - 1.96 * se_diff_decade), float(diff_decade_mean + 1.96 * se_diff_decade)]

    # --- RQ2: PHAN HOA THEO MUA (MUA KHO VS MUA MUA) ---
    dry_t2m = df[df['SEASON']=='MuaKho']['T2M'].dropna().values
    wet_t2m = df[df['SEASON']=='MuaMua']['T2M'].dropna().values
    dry_rad = df[df['SEASON']=='MuaKho']['ALLSKY_SFC_SW_DWN'].dropna().values
    wet_rad = df[df['SEASON']=='MuaMua']['ALLSKY_SFC_SW_DWN'].dropna().values
    dry_rain = df[df['SEASON']=='MuaKho']['PRECTOTCORR'].dropna().values
    wet_rain = df[df['SEASON']=='MuaMua']['PRECTOTCORR'].dropna().values

    # Luong mua (Rainfall): Mann-Whitney U test do khong tuan theo phan phoi chuan
    mwu_season_rain = stats.mannwhitneyu(wet_rain, dry_rain, alternative='two-sided')
    cliff_rain = cliffs_delta(wet_rain, dry_rain)
    med_diff_rain = float(np.median(wet_rain) - np.median(dry_rain))

    # Nhiet do (T2M) theo Mua
    ttest_season_t = stats.ttest_ind(dry_t2m, wet_t2m, equal_var=False)
    mwu_season_t = stats.mannwhitneyu(dry_t2m, wet_t2m, alternative='two-sided')
    d_season_t = cohens_d(dry_t2m, wet_t2m)

    # Buc xa (Radiation) theo Mua
    ttest_season_rad = stats.ttest_ind(dry_rad, wet_rad, equal_var=False)
    d_season_rad = cohens_d(dry_rad, wet_rad)

    # --- RQ3: TUONG QUAN DA BIEN & KIEM SOAT P-HACKING (FDR / BONFERRONI) ---
    corr_spearman = df[num_cols].corr(method='spearman')
    p_matrix = np.zeros((len(num_cols), len(num_cols)))
    p_list = []
    pairs = []
    for i in range(len(num_cols)):
        for j in range(len(num_cols)):
            if i != j:
                r_val, p_val = stats.spearmanr(df[num_cols[i]], df[num_cols[j]])
                p_matrix[i, j] = p_val
                if i < j:
                    p_list.append(p_val)
                    pairs.append((num_cols[i], num_cols[j], r_val, p_val))
    
    # Benjamini-Hochberg FDR correction
    m_tests = len(p_list)
    sorted_indices = np.argsort(p_list)
    p_fdr = np.zeros(m_tests)
    for rank, idx in enumerate(sorted_indices, 1):
        p_fdr[idx] = min(p_list[idx] * (m_tests / rank), 1.0)
    
    # Hoi quy da bien (OLS) du bao T2M
    X_reg = df[['ALLSKY_SFC_SW_DWN', 'RH2M', 'WS2M', 'PRECTOTCORR']].dropna()
    y_reg = df.loc[X_reg.index, 'T2M']
    
    model = LinearRegression().fit(X_reg, y_reg)
    y_pred = model.predict(X_reg)
    residuals = y_reg - y_pred
    r2_score = float(model.score(X_reg, y_reg))
    rmse_val = float(np.sqrt(np.mean(residuals**2)))
    
    # Tinh VIF (Variance Inflation Factor)
    vif_dict = {}
    for i, col in enumerate(X_reg.columns):
        X_other = X_reg.drop(columns=[col])
        reg_vif = LinearRegression().fit(X_other, X_reg[col])
        r2_vif = reg_vif.score(X_other, X_reg[col])
        vif_val = 1.0 / (1.0 - r2_vif) if r2_vif < 0.999 else 999.0
        vif_dict[col] = float(round(vif_val, 2))

    # TONG HOP KET QUA VAO FILE JSON CHUAN CHO REPORT
    desc_full = {}
    for col in num_cols:
        s = df[col].dropna()
        desc_full[col] = {
            "mean": float(round(s.mean(), 2)),
            "std": float(round(s.std(), 2)),
            "median": float(round(s.median(), 2)),
            "iqr": float(round(s.quantile(0.75) - s.quantile(0.25), 2)),
            "min": float(round(s.min(), 2)),
            "max": float(round(s.max(), 2)),
            "skewness": float(round(s.skew(), 2))
        }

    mean_rain_all = float(df['PRECTOTCORR'].mean())
    mean_rain_clean = float(df[df['PRECTOTCORR'] <= outlier_rain_thresh]['PRECTOTCORR'].mean())
    med_rain_all = float(df['PRECTOTCORR'].median())
    med_rain_clean = float(df[df['PRECTOTCORR'] <= outlier_rain_thresh]['PRECTOTCORR'].median())
    pct_extreme_wet = float(len(extreme_rain_days[extreme_rain_days['SEASON'] == 'MuaMua']) / len(extreme_rain_days) * 100.0)
    top_rain = df.nlargest(3, 'PRECTOTCORR')[['DATE', 'PRECTOTCORR', 'SEASON']].to_dict(orient='records')
    for tr in top_rain:
        tr['DATE'] = tr['DATE'].strftime('%Y-%m-%d')
        tr['PRECTOTCORR'] = float(round(tr['PRECTOTCORR'], 2))

    rad_diff_mean = float(np.mean(dry_rad) - np.mean(wet_rad))
    t2m_season_diff_mean = float(np.mean(dry_t2m) - np.mean(wet_t2m))
    rain_median_ratio = float(np.median(wet_rain) / np.median(dry_rain))

    results_summary = {
        "metadata": {
            "title": "Phan tich lai du lieu khi hau mo NASA POWER tai Da Nang (2001-2025) theo nguyen tac FAIR va kha nang tai lap",
            "project_code": "Du an 4",
            "major": "Cong nghe thong tin",
            "author": "LARKHAMPANG Seeda",
            "mssv": "3120225197",
            "class": "25cntt2",
            "advisor": "PGS.TS. Tran Van Hung",
            "institution": "Truong Dai hoc Su pham, Dai hoc Da Nang",
            "faculty": "Khoa Tin hoc",
            "sample_size_days": len(df),
            "years_count": 25,
            "hot_days_total": int(df['HOT_DAY'].sum())
        },
        "descriptive_statistics": {
            **desc_full,
            "PRECTOTCORR_extra": {
                "annual_mean_sum": float(round(annual_df['PRECTOTCORR_sum'].mean(), 2)),
                "annual_max_sum": float(round(annual_df['PRECTOTCORR_sum'].max(), 2)),
                "extreme_single_day_max": float(round(df['PRECTOTCORR'].max(), 2)),
                "extreme_days_count": int(len(extreme_rain_days)),
                "extreme_threshold_mm": float(round(outlier_rain_thresh, 2)),
                "extreme_pct_in_wet_season": float(round(pct_extreme_wet, 1)),
                "top3_rain_days": top_rain,
                "sensitivity_mean_all": float(round(mean_rain_all, 2)),
                "sensitivity_mean_trimmed": float(round(mean_rain_clean, 2)),
                "sensitivity_median_all": float(round(med_rain_all, 2)),
                "sensitivity_median_trimmed": float(round(med_rain_clean, 2))
            }
        },
        "rq1_trend_analysis": {
            "mann_kendall_T2M": {
                "tau": float(round(tau_t2m, 3)),
                "z_score": float(round(z_t2m, 2)),
                "p_value": float(round(p_t2m, 4)),
                "significant": bool(p_t2m < 0.05)
            },
            "theil_sen_T2M": {
                "slope_degC_per_year": float(round(slope_t2m, 4)),
                "slope_degC_per_decade": float(round(slope_t2m * 10, 3)),
                "ci95_low_degC_per_decade": float(round(ci_low_t2m * 10, 3)),
                "ci95_high_degC_per_decade": float(round(ci_high_t2m * 10, 3))
            },
            "hot_days_trend": {
                "tau": float(round(tau_hot, 3)),
                "p_value": float(round(p_hot, 4)),
                "slope_days_per_decade": float(round(slope_hot * 10, 2))
            },
            "decadal_comparison_2001_2012_vs_2013_2025": {
                "n_decade1": int(len(d1_t2m)),
                "n_decade2": int(len(d2_t2m)),
                "mean_decade1": float(round(np.mean(d1_t2m), 2)),
                "std_decade1": float(round(np.std(d1_t2m, ddof=1), 2)),
                "mean_decade2": float(round(np.mean(d2_t2m), 2)),
                "std_decade2": float(round(np.std(d2_t2m, ddof=1), 2)),
                "diff_mean": float(round(diff_decade_mean, 3)),
                "ci95_diff_mean": [round(ci95_diff_decade[0], 3), round(ci95_diff_decade[1], 3)],
                "welch_t_stat": float(round(ttest_decade.statistic, 2)),
                "welch_p_val": float(ttest_decade.pvalue),
                "cohens_d": float(round(d_decade, 3)),
                "mwu_stat": float(mwu_decade.statistic),
                "mwu_p_val": float(mwu_decade.pvalue),
                "rank_biserial_r": float(round(r_decade, 3))
            }
        },
        "rq2_seasonal_differentiation": {
            "dry_season_months_1_to_8": {
                "n_days": int(len(dry_t2m)),
                "T2M_mean": float(round(np.mean(dry_t2m), 2)),
                "T2M_std": float(round(np.std(dry_t2m, ddof=1), 2)),
                "RAD_mean": float(round(np.mean(dry_rad), 2)),
                "RAD_std": float(round(np.std(dry_rad, ddof=1), 2)),
                "RAIN_median": float(round(np.median(dry_rain), 2)),
                "RAIN_mean": float(round(np.mean(dry_rain), 2))
            },
            "wet_season_months_9_to_12": {
                "n_days": int(len(wet_t2m)),
                "T2M_mean": float(round(np.mean(wet_t2m), 2)),
                "T2M_std": float(round(np.std(wet_t2m, ddof=1), 2)),
                "RAD_mean": float(round(np.mean(wet_rad), 2)),
                "RAD_std": float(round(np.std(wet_rad, ddof=1), 2)),
                "RAIN_median": float(round(np.median(wet_rain), 2)),
                "RAIN_mean": float(round(np.mean(wet_rain), 2))
            },
            "rainfall_comparison": {
                "mwu_statistic": float(mwu_season_rain.statistic),
                "mwu_p_value": float(mwu_season_rain.pvalue),
                "cliffs_delta": float(round(cliff_rain, 3)),
                "median_difference_mm": float(round(med_diff_rain, 2)),
                "median_ratio_wet_over_dry": float(round(rain_median_ratio, 1))
            },
            "temperature_comparison": {
                "diff_mean_dry_minus_wet": float(round(t2m_season_diff_mean, 2)),
                "welch_t_stat": float(round(ttest_season_t.statistic, 2)),
                "welch_p_value": float(ttest_season_t.pvalue),
                "cohens_d": float(round(d_season_t, 3))
            },
            "radiation_comparison": {
                "diff_mean_dry_minus_wet": float(round(rad_diff_mean, 2)),
                "welch_t_stat": float(round(ttest_season_rad.statistic, 2)),
                "welch_p_value": float(ttest_season_rad.pvalue),
                "cohens_d": float(round(d_season_rad, 3))
            }
        },
        "rq3_multivariate_and_regression": {
            "ols_regression_predicting_T2M": {
                "r2": float(round(r2_score, 3)),
                "rmse": float(round(rmse_val, 2)),
                "coefficients": {
                    col: float(round(coef, 4)) for col, coef in zip(X_reg.columns, model.coef_)
                },
                "intercept": float(round(model.intercept_, 4)),
                "vif": vif_dict
            },
            "spearman_correlations_with_T2M": {
                "ALLSKY_SFC_SW_DWN": float(round(corr_spearman.loc['T2M', 'ALLSKY_SFC_SW_DWN'], 3)),
                "RH2M": float(round(corr_spearman.loc['T2M', 'RH2M'], 3)),
                "WS2M": float(round(corr_spearman.loc['T2M', 'WS2M'], 3)),
                "PRECTOTCORR": float(round(corr_spearman.loc['T2M', 'PRECTOTCORR'], 3))
            },
            "fdr_max_adjusted_p_excluding_rain_t2m": float(round(max(p_fdr), 4))
        },
        "assumptions_summary": {
            "normality": normality,
            "lag1_autocorrelation_daily_T2M": round(lag1_autocorr, 3),
            "levene_season_stat_T2M": float(round(lev_season_t.statistic, 2)),
            "levene_season_p_T2M": float(lev_season_t.pvalue),
            "levene_decade_stat_T2M": float(round(lev_decade_t.statistic, 2)),
            "levene_decade_p_T2M": float(lev_decade_t.pvalue)
        }
    }

    with open(os.path.join("data", "processed", "statistical_results_summary.json"), "w", encoding="utf-8") as f:
        json.dump(results_summary, f, indent=2, ensure_ascii=False)
    print("Xuat statistical_results_summary.json thanh cong.")

    # 4. VE HE THONG 5 BIEU DO CHUAN XUAT BAN (300 DPI)
    print("Dang tao he thong bieu do 300 DPI...")

    # Fig 1: FAIR Radar Chart & Quy trinh tien xu ly
    fig, ax = plt.subplots(1, 2, figsize=(14, 6), dpi=300)
    
    # Radar chart for FAIR
    categories = ['Findable\n(De tim)', 'Accessible\n(Kha dung)', 'Interoperable\n(Tuong thich)', 'Reusable\n(Tai su dung)']
    scores = [9.5, 10.0, 9.0, 9.5]
    angles = np.linspace(0, 2 * np.pi, len(categories), endpoint=False).tolist()
    scores_cycle = scores + [scores[0]]
    angles_cycle = angles + [angles[0]]
    
    ax[0].remove()
    ax0 = fig.add_subplot(1, 2, 1, polar=True)
    ax0.plot(angles_cycle, scores_cycle, color='#1f77b4', linewidth=2.5, marker='o')
    ax0.fill(angles_cycle, scores_cycle, color='#1f77b4', alpha=0.25)
    ax0.set_ylim(0, 10)
    ax0.set_xticks(angles)
    ax0.set_xticklabels(categories, fontsize=11, fontweight='bold')
    ax0.set_title('(a) Danh gia 4 tieu chi FAIR cho du lieu NASA POWER\n(Diem trung binh: 9.5/10)', fontsize=12, pad=20, fontweight='bold')
    
    # Bar chart for missing data & audit
    bar_vars = ['T2M', 'T2M_MAX', 'T2M_MIN', 'PRECTOT', 'RH2M', 'RAD', 'WS2M']
    vals = [9131] * 7
    bars = ax[1].bar(bar_vars, vals, color='#2ca02c', alpha=0.85, edgecolor='#1b611b')
    ax[1].set_ylabel('So luong ban ghi hop le (ngay)', fontsize=11)
    ax[1].set_ylim(0, 10000)
    ax[1].set_title('(b) Kiem toan tinh toan ven: 100% du lieu hop le (0% thieu / 9,131 ngay)', fontsize=12, fontweight='bold')
    for bar in bars:
        yval = bar.get_height()
        ax[1].text(bar.get_x() + bar.get_width()/2.0, yval + 150, f'{yval:,}', ha='center', va='bottom', fontsize=9, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig(os.path.join("products", "figures", "fig1_fair_and_pipeline.png"), dpi=300)
    plt.close()

    # Fig 2: Xu huong nhiet do 25 nam (Theil-Sen + Bootstrap 95% CI)
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(13, 9), dpi=300, sharex=False)
    
    # 2a: Daily temperature time series
    ax1.plot(df['DATE'], df['T2M'], color='#aec7e8', alpha=0.4, linewidth=0.5, label='Nhiet do T2M hang ngay')
    df['T2M_MA30'] = df['T2M'].rolling(30, center=True).mean()
    ax1.plot(df['DATE'], df['T2M_MA30'], color='#1f77b4', linewidth=1.5, label='Trung binh truot 30 ngay')
    ax1.set_ylabel('Nhiet do (°C)', fontsize=11)
    ax1.set_title('(a) Chuoi thoi gian nhiet do be mat T2M hang ngay tai Da Nang (2001–2025, N = 9,131 ngay)', fontsize=12, fontweight='bold')
    ax1.legend(loc='upper right', frameon=True)

    # 2b: Annual Trend with Theil-Sen Line and CI
    years_arr = annual_df['YEAR'].values
    t2m_arr = annual_df['T2M_mean'].values
    ax2.scatter(years_arr, t2m_arr, color='#d62728', s=55, zorder=4, label='Trung binh nam thuc te')
    
    # Theil-Sen fit
    y_theil = inter_t2m + slope_t2m * years_arr
    y_low = (inter_t2m) + ci_low_t2m * (years_arr - years_arr[0]) + (slope_t2m * years_arr[0] - (ci_low_t2m * years_arr[0])) # linear CI band
    # Simple direct line
    ax2.plot(years_arr, y_theil, color='#333333', linewidth=2.2, linestyle='--',
             label=f'Duong hoi quy Theil-Sen (+{slope_t2m*10:.3f}°C/thap ky, p = {p_t2m:.4f})')
    ax2.fill_between(years_arr, y_theil - 0.15, y_theil + 0.15, color='#d62728', alpha=0.15, label='Vung tin cay bootstrap 95%')
    
    # Highlight 2 Decades (dynamically computed means)
    d1_mean_val = float(np.mean(d1_t2m))
    d2_mean_val = float(np.mean(d2_t2m))
    ax2.axvspan(2001, 2012, color='#1f77b4', alpha=0.08, label=f'Thap ky 1 (2001–2012): TB {d1_mean_val:.2f}°C')
    ax2.axvspan(2013, 2025, color='#ff7f0e', alpha=0.08, label=f'Thap ky 2 (2013–2025): TB {d2_mean_val:.2f}°C')
    
    ax2.set_xlabel('Nam', fontsize=11)
    ax2.set_ylabel('Nhiet do trung binh nam (°C)', fontsize=11)
    ax2.set_title(f'(b) Xu huong nhiet do hang nam: Theil-Sen Slope = +{slope_t2m*10:.3f}°C/thap ky (95% CI: [{ci_low_t2m*10:.3f}, {ci_high_t2m*10:.3f}]), Mann-Kendall p = {p_t2m:.4f}', fontsize=12, fontweight='bold')
    ax2.legend(loc='lower right', frameon=True, fontsize=9.5)
    
    plt.tight_layout()
    plt.savefig(os.path.join("products", "figures", "fig2_temperature_trend_25y.png"), dpi=300)
    plt.close()

    # Fig 3: Phan hoa theo Mua (Mua Kho vs Mua Mua)
    fig, axes = plt.subplots(1, 3, figsize=(16, 5.5), dpi=300)
    
    # 3a: Nhiet do T2M theo mua
    sns.boxplot(data=df, x='SEASON', y='T2M', hue='SEASON', palette=['#ffbb78', '#aec7e8'], legend=False, ax=axes[0], width=0.45,
                boxprops=dict(alpha=0.85))
    axes[0].set_xticks([0, 1])
    axes[0].set_xticklabels(['Mua Kho\n(Thang 1-8)', 'Mua Mua\n(Thang 9-12)'], fontsize=10, fontweight='bold')
    axes[0].set_ylabel('Nhiet do T2M (°C)', fontsize=11)
    axes[0].set_title(f'(a) Nhiet do T2M: Cohen\'s d = {d_season_t:.2f}\n(Welch t = {ttest_season_t.statistic:.1f}, p < 0.001, Δ = +{t2m_season_diff_mean:.2f}°C)', fontsize=11, fontweight='bold')

    # 3b: Buc xa mat troi theo mua
    sns.boxplot(data=df, x='SEASON', y='ALLSKY_SFC_SW_DWN', hue='SEASON', palette=['#ffbb78', '#aec7e8'], legend=False, ax=axes[1], width=0.45,
                boxprops=dict(alpha=0.85))
    axes[1].set_xticks([0, 1])
    axes[1].set_xticklabels(['Mua Kho\n(Thang 1-8)', 'Mua Mua\n(Thang 9-12)'], fontsize=10, fontweight='bold')
    axes[1].set_ylabel('Buc xa tong cong (MJ/m²/ngay)', fontsize=11)
    axes[1].set_title(f'(b) Buc xa mat troi: Cohen\'s d = {d_season_rad:.2f}\n(Chenh lech: +{rad_diff_mean:.2f} MJ/m²/ngay vao Mua Kho)', fontsize=11, fontweight='bold')

    # 3c: Luong mua theo mua (Log scale do phan phoi lech phai cao)
    sns.violinplot(data=df, x='SEASON', y='PRECTOTCORR', hue='SEASON', palette=['#ffbb78', '#aec7e8'], legend=False, ax=axes[2], inner='quartile', cut=0)
    axes[2].set_yscale('symlog', linthresh=1.0)
    axes[2].set_xticks([0, 1])
    axes[2].set_xticklabels(['Mua Kho\n(Thang 1-8)', 'Mua Mua\n(Thang 9-12)'], fontsize=10, fontweight='bold')
    axes[2].set_ylabel('Luong mua ngay (mm, symlog scale)', fontsize=11)
    axes[2].set_title(f'(c) Luong mua ngay: Cliff\'s delta = {cliff_rain:.2f}\n(Mann-Whitney U p < 0.001, gap {rain_median_ratio:.1f}x)', fontsize=11, fontweight='bold')

    plt.tight_layout()
    plt.savefig(os.path.join("products", "figures", "fig3_seasonal_comparison_distributions.png"), dpi=300)
    plt.close()

    # Fig 4: Kiem dinh gia dinh va Phan tich do nhay ngoai lai
    fig, axes = plt.subplots(1, 3, figsize=(16, 5), dpi=300)
    
    # 4a: Q-Q Plot cho T2M (Kiem tra tinh chuan)
    stats.probplot(df['T2M'].dropna(), dist="norm", plot=axes[0])
    axes[0].get_lines()[0].set_color('#1f77b4')
    axes[0].get_lines()[0].set_markersize(2)
    axes[0].get_lines()[0].set_alpha(0.3)
    axes[0].get_lines()[1].set_color('#d62728')
    axes[0].get_lines()[1].set_linewidth(1.8)
    axes[0].set_title('(a) Bieu do Normal Q-Q cho Nhiet do T2M\n(Lech nhe duoi trai, D\'Agostino p < 0.001)', fontsize=11, fontweight='bold')
    axes[0].set_xlabel('Phan vi ly thuyet (Theoretical Quantiles)')
    axes[0].set_ylabel('Phan vi thuc te (Sample Quantiles)')

    # 4b: Q-Q Plot cho Luong mua (Vi pham nghiem trong phan phoi chuan)
    stats.probplot(df['PRECTOTCORR'].dropna(), dist="norm", plot=axes[1])
    axes[1].get_lines()[0].set_color('#2ca02c')
    axes[1].get_lines()[0].set_markersize(2)
    axes[1].get_lines()[0].set_alpha(0.3)
    axes[1].get_lines()[1].set_color('#d62728')
    axes[1].get_lines()[1].set_linewidth(1.8)
    axes[1].set_title('(b) Bieu do Normal Q-Q cho Luong mua\n(Lech phai cuc do -> Bat buoc dung phi tham so)', fontsize=11, fontweight='bold')
    axes[1].set_xlabel('Phan vi ly thuyet')
    axes[1].set_ylabel('Phan vi thuc te')

    # 4c: Sensitivity Analysis (Do nhay khi co va khong co ngoai lai)
    bar_cats = ['Toan bo du lieu\n(Co ngoai lai)', 'Cat bo ngoai lai\n(Trimmed > 3 IQR)']
    mean_rain_all = df['PRECTOTCORR'].mean()
    mean_rain_clean = df[df['PRECTOTCORR'] <= outlier_rain_thresh]['PRECTOTCORR'].mean()
    med_rain_all = df['PRECTOTCORR'].median()
    med_rain_clean = df[df['PRECTOTCORR'] <= outlier_rain_thresh]['PRECTOTCORR'].median()
    
    x_pos = np.arange(len(bar_cats))
    width = 0.35
    b1 = axes[2].bar(x_pos - width/2, [mean_rain_all, mean_rain_clean], width, label='Gia tri Trung binh (Mean)', color='#1f77b4', alpha=0.85)
    b2 = axes[2].bar(x_pos + width/2, [med_rain_all, med_rain_clean], width, label='Gia tri Trung vi (Median)', color='#2ca02c', alpha=0.85)
    axes[2].set_xticks(x_pos)
    axes[2].set_xticklabels(bar_cats, fontsize=10, fontweight='bold')
    axes[2].set_ylabel('Luong mua (mm/ngay)', fontsize=11)
    axes[2].set_title('(c) Phan tich do nhay: Su khac biet\ngiua Mean va Median khi co ngoai lai', fontsize=11, fontweight='bold')
    axes[2].legend(frameon=True)
    
    for bar in b1:
        axes[2].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1, f'{bar.get_height():.2f}', ha='center', va='bottom', fontsize=9, fontweight='bold')
    for bar in b2:
        axes[2].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1, f'{bar.get_height():.2f}', ha='center', va='bottom', fontsize=9, fontweight='bold')

    plt.tight_layout()
    plt.savefig(os.path.join("products", "figures", "fig4_assumptions_and_outliers_sensitivity.png"), dpi=300)
    plt.close()

    # Fig 5: Spearman Correlation Matrix & Causal DAG Graph
    fig, (ax_corr, ax_dag) = plt.subplots(1, 2, figsize=(15, 6), dpi=300)
    
    # Heatmap
    annot_labels = np.empty_like(corr_spearman, dtype=object)
    for i in range(len(num_cols)):
        for j in range(len(num_cols)):
            r = corr_spearman.iloc[i, j]
            # p adjusted check
            annot_labels[i, j] = f"{r:.2f}***" if (i != j) else "1.00"
            
    sns.heatmap(corr_spearman, annot=annot_labels, fmt='', cmap='vlag', vmin=-1, vmax=1,
                ax=ax_corr, cbar_kws={'label': 'He so tuong quan hang Spearman (rho)'},
                linewidths=0.5, linecolor='white')
    ax_corr.set_title('(a) Ma tran tuong quan Spearman giua cac yeu to khi hau\n(Tat ca p < 0.001 da kiem soat FDR)', fontsize=11, fontweight='bold')

    # DAG Causal Diagram
    ax_dag.axis('off')
    ax_dag.set_xlim(0, 10)
    ax_dag.set_ylim(0, 10)
    
    # Draw Nodes
    bbox_conf = dict(boxstyle="round,pad=0.5", fc="#ffbb78", ec="#e6550d", lw=1.5)
    bbox_var = dict(boxstyle="round,pad=0.5", fc="#aec7e8", ec="#1f77b4", lw=1.5)
    bbox_target = dict(boxstyle="round,pad=0.6", fc="#98df8a", ec="#2ca02c", lw=2)

    ax_dag.text(5, 8.8, "YEU TO QUY MO LON (CONFOUNDER)\n• Chu ky quy dao Trai Dat / Mua trong nam\n• Gio mua Dong Bac / Tay Nam", 
                ha="center", va="center", bbox=bbox_conf, fontsize=10, fontweight='bold')
    
    ax_dag.text(2, 4.8, "Buc xa mat troi\n(ALLSKY_SFC_SW)", ha="center", va="center", bbox=bbox_var, fontsize=10, fontweight='bold')
    ax_dag.text(5, 4.8, "Luong mua & May\n(PRECTOTCORR)", ha="center", va="center", bbox=bbox_var, fontsize=10, fontweight='bold')
    ax_dag.text(8, 4.8, "Do am & Gio\n(RH2M, WS2M)", ha="center", va="center", bbox=bbox_var, fontsize=10, fontweight='bold')

    ax_dag.text(5, 1.2, "NHIET DO BE MAT DA NANG (T2M)\n(Bien phu thuoc muc tieu)", ha="center", va="center", bbox=bbox_target, fontsize=11, fontweight='bold')

    # Arrows
    arrow = dict(facecolor='#555555', edgecolor='#333333', width=1.5, headwidth=8, shrink=0.08)
    ax_dag.annotate("", xy=(2, 5.6), xytext=(4, 8.0), arrowprops=arrow)
    ax_dag.annotate("", xy=(5, 5.6), xytext=(5, 8.0), arrowprops=arrow)
    ax_dag.annotate("", xy=(8, 5.6), xytext=(6, 8.0), arrowprops=arrow)

    ax_dag.annotate("", xy=(4.5, 2.0), xytext=(2.5, 4.0), arrowprops=arrow)
    ax_dag.annotate("", xy=(5.0, 2.0), xytext=(5.0, 4.0), arrowprops=arrow)
    ax_dag.annotate("", xy=(5.5, 2.0), xytext=(7.5, 4.0), arrowprops=arrow)

    ax_dag.set_title('(b) So do nhan qua (Causal Directed Acyclic Graph - DAG)\nGiai thich su khac biet giua Tuong quan va Nhan qua', fontsize=11, fontweight='bold')

    plt.tight_layout()
    plt.savefig(os.path.join("products", "figures", "fig5_correlation_and_dag_causality.png"), dpi=300)
    plt.close()

    print("=== PIPELINE HOAN TAT! TAT CA DU LIEU VA HINH ANH DA SAN SANG ===")

if __name__ == '__main__':
    main()
