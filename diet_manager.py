import streamlit as st
import pandas as pd
import os
from datetime import datetime
# OpenAIなどの外部ライブラリは不要です

# ---------------------------------------------------------
# ファイル名: diet_manager.py
# 概要: 食事管理ツール（API課金なし・コピペ運用版）
# ---------------------------------------------------------

# データファイルのパス
DATA_FILE = "client_data.csv"

# データ読み込み関数
def load_client_data():
    """CSVからクライアントデータを読み込む"""
    if os.path.exists(DATA_FILE):
        return pd.read_csv(DATA_FILE)
    return pd.DataFrame()

# データ保存関数
def save_client_data(name, height, weight, body_fat_per, target_weight, pal_selection, phase, loss_selection_text):
    """クライアントデータをCSVに保存"""
    df = load_client_data()
    
    new_data = {
        "name": name,
        "height": height,
        "weight": weight,
        "body_fat_per": body_fat_per,
        "target_weight": target_weight,
        "pal_selection": pal_selection,
        "phase": phase,
        "loss_selection": loss_selection_text,
        "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    # 既存データがあれば上書き、なければ追加
    if not df.empty and name in df["name"].values:
        df.loc[df["name"] == name] = list(new_data.values())
    else:
        df = pd.concat([df, pd.DataFrame([new_data])], ignore_index=True)
    
    df.to_csv(DATA_FILE, index=False)
    return True

# データ削除関数
def delete_client_data(name):
    """指定したクライアントのデータを削除"""
    df = load_client_data()
    if not df.empty and name in df["name"].values:
        df = df[df["name"] != name]
        df.to_csv(DATA_FILE, index=False)
        return True
    return False

st.set_page_config(
    page_title="Body Composition Dashboard | SEEK STUDIO",
    layout="wide",
    initial_sidebar_state="expanded"
)

# カスタムCSS - Apple Health × Stripe Dashboard スタイル
st.markdown("""
<style>
    /* 全体の背景 */
    .main {
        background-color: #fafbfc;
    }
    
    /* タイトル - ミニマルで洗練 */
    .main-title {
        text-align: left;
        color: #1a1f36;
        font-size: 2.5rem;
        font-weight: 700;
        margin-bottom: 0.3rem;
        letter-spacing: -0.5px;
    }
    
    /* サブタイトル */
    .subtitle {
        text-align: left;
        color: #6b7c93;
        font-size: 1rem;
        margin-bottom: 3rem;
        font-weight: 400;
    }
    
    /* カード型コンテナ */
    .metric-card {
        background: white;
        border-radius: 12px;
        padding: 1.5rem;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.06);
        border: 1px solid #e3e8ee;
        margin-bottom: 1rem;
    }
    
    /* メトリクス - Apple Health風の大きな数字 */
    div[data-testid="stMetricValue"] {
        font-size: 2.5rem;
        font-weight: 600;
        color: #1a1f36;
        letter-spacing: -1px;
    }
    
    div[data-testid="stMetricLabel"] {
        font-size: 0.875rem;
        font-weight: 500;
        color: #6b7c93;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-bottom: 0.5rem;
    }
    
    div[data-testid="stMetricDelta"] {
        font-size: 0.875rem;
        font-weight: 500;
    }
    
    /* ボタン - Stripe風 */
    .stButton>button {
        background: #635bff;
        color: white;
        border: none;
        border-radius: 6px;
        padding: 0.75rem 1.5rem;
        font-weight: 600;
        font-size: 0.9375rem;
        transition: all 0.15s ease;
        box-shadow: 0 1px 3px rgba(99, 91, 255, 0.2);
    }
    
    .stButton>button:hover {
        background: #5850ec;
        box-shadow: 0 4px 8px rgba(99, 91, 255, 0.3);
        transform: translateY(-1px);
    }
    
    /* サイドバー - クリーンな白 */
    section[data-testid="stSidebar"] {
        background: #ffffff;
        border-right: 1px solid #e3e8ee;
    }
    
    section[data-testid="stSidebar"] > div {
        padding-top: 2rem;
    }
    
    /* 区切り線 - ミニマル */
    hr {
        margin: 2.5rem 0;
        border: none;
        height: 1px;
        background: #e3e8ee;
    }
    
    /* エキスパンダー - カード風 */
    .streamlit-expanderHeader {
        background-color: white;
        border: 1px solid #e3e8ee;
        border-radius: 8px;
        font-weight: 500;
        color: #1a1f36;
        padding: 0.75rem 1rem;
    }
    
    .streamlit-expanderHeader:hover {
        border-color: #c4cdd5;
    }
    
    /* 警告・情報ボックス */
    .stAlert {
        border-radius: 8px;
        border: 1px solid #e3e8ee;
        padding: 1rem 1.25rem;
        background: white;
    }
    
    div[data-baseweb="notification"] {
        border-radius: 8px;
    }
    
    /* インフォボックス */
    .stInfo {
        background-color: #f6f9fc;
        border-left: 3px solid #635bff;
    }
    
    /* 警告ボックス */
    .stWarning {
        background-color: #fffbf0;
        border-left: 3px solid #f5a623;
    }
    
    /* セクションヘッダー */
    h3 {
        color: #1a1f36;
        font-weight: 600;
        font-size: 1.25rem;
        margin-top: 2rem;
        margin-bottom: 1rem;
    }
    
    /* サイドバーのヘッダー */
    section[data-testid="stSidebar"] h3,
    section[data-testid="stSidebar"] h4 {
        color: #1a1f36;
        font-size: 0.9375rem;
        font-weight: 600;
        margin-bottom: 1rem;
    }
    
    /* 入力フィールド */
    .stTextInput>div>div>input,
    .stNumberInput>div>div>input {
        border-radius: 6px;
        border: 1px solid #e3e8ee;
        padding: 0.625rem 0.875rem;
        font-size: 0.9375rem;
    }
    
    .stTextInput>div>div>input:focus,
    .stNumberInput>div>div>input:focus {
        border-color: #635bff;
        box-shadow: 0 0 0 3px rgba(99, 91, 255, 0.1);
    }
    
    /* セレクトボックス */
    .stSelectbox>div>div {
        border-radius: 6px;
        border: 1px solid #e3e8ee;
    }
    
    /* コードブロック */
    .stCodeBlock {
        border-radius: 8px;
        border: 1px solid #e3e8ee;
    }
    
    /* フッター */
    .footer {
        text-align: center;
        padding: 3rem 0 2rem 0;
        margin-top: 4rem;
        border-top: 1px solid #e3e8ee;
    }
    
    .footer-brand {
        font-weight: 600;
        color: #635bff;
        font-size: 1.125rem;
        letter-spacing: 0.5px;
        margin-bottom: 0.5rem;
    }
    
    .footer-tagline {
        font-size: 0.875rem;
        color: #6b7c93;
        font-weight: 400;
        margin-top: 0.5rem;
    }
    
    /* データテーブル */
    .dataframe {
        border: 1px solid #e3e8ee;
        border-radius: 8px;
        overflow: hidden;
    }
</style>
""", unsafe_allow_html=True)

# タイトル - ミニマル＆プロフェッショナル
st.markdown('<h1 class="main-title">Body Composition Dashboard</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Comprehensive analysis and nutrition planning for optimal body composition</p>', unsafe_allow_html=True)

# --- サイドバー：データ入力 ---
with st.sidebar:
    st.markdown("### 設定")
    
    # ツールモード切替
    is_trainer_mode = st.checkbox("トレーナーモード（AIプロンプト生成）", value=True)
    
    st.markdown("---")
    
    # データモード選択
    st.markdown("#### データ管理")
    data_mode = st.radio("モード選択", ["新規作成", "既存データ呼び出し"], horizontal=True)
    
    # 既存データの読み込み
    client_df = load_client_data()
    selected_client_data = None
    
    if data_mode == "既存データ呼び出し" and not client_df.empty:
        client_names = client_df["name"].tolist()
        selected_name = st.selectbox("クライアント選択", options=client_names)
        selected_client_data = client_df[client_df["name"] == selected_name].iloc[0]
    
    st.markdown("---")
    
    # デフォルト値の設定（既存データがあればそれを使用）
    if selected_client_data is not None:
        default_name = selected_client_data["name"]
        default_height = float(selected_client_data["height"])
        default_weight = float(selected_client_data["weight"])
        default_body_fat = float(selected_client_data["body_fat_per"])
        default_target_weight = float(selected_client_data["target_weight"])
        default_pal = selected_client_data["pal_selection"]
        default_phase = selected_client_data["phase"]
        default_loss = selected_client_data["loss_selection"] if pd.notna(selected_client_data["loss_selection"]) else ""
    else:
        default_name = "テスト太郎"
        default_height = 160.0
        default_weight = 60.0
        default_body_fat = 32.0
        default_target_weight = 50.0
        default_pal = "ふつう (PAL 1.5)"
        default_phase = "減量期"
        default_loss = "-0.50 kg/週 (月-2kg)"
    
    st.markdown("#### クライアント情報")
    name = st.text_input("クライアント名", value=default_name, help="クライアントの名前を入力")
    
    col1, col2 = st.columns(2)
    with col1:
        weight = st.number_input("現在体重 (kg)", value=default_weight, step=0.1)
    with col2:
        body_fat_per = st.number_input("体脂肪率 (%)", value=default_body_fat, step=0.1)
    
    height = st.number_input("身長 (cm)", value=default_height, step=0.1, help="BMI計算に使用")
    
    st.markdown("---")
    st.markdown("#### 目標設定")
    target_weight = st.number_input("目標体重 (kg)", value=default_target_weight, step=0.1, help="達成したい体重")
    
    pal_options = {"低い (PAL 1.3)": 1.3, "ふつう (PAL 1.5)": 1.5, "高い (PAL 1.7)": 1.7}
    pal_index = list(pal_options.keys()).index(default_pal) if default_pal in pal_options else 1
    pal_selection = st.selectbox("活動係数", options=list(pal_options.keys()), index=pal_index)
    pal = pal_options[pal_selection]
    
    phase_index = ["減量期", "維持期"].index(default_phase) if default_phase in ["減量期", "維持期"] else 0
    phase = st.radio("フェーズ", ["減量期", "維持期"], index=phase_index)
    
    target_loss_per_week = 0.0
    loss_selection_text = ""
    
    if phase == "減量期":
        loss_options = {
            "-0.25 kg/週 (月-1kg)": 0.25,
            "-0.50 kg/週 (月-2kg)": 0.50,
            "-0.75 kg/週 (月-3kg)": 0.75,
            "-1.0 kg/週 (月-4kg)": 1.0
        }
        loss_index = list(loss_options.keys()).index(default_loss) if default_loss in loss_options else 1
        loss_selection_text = st.selectbox("減量ペース", options=list(loss_options.keys()), index=loss_index)
        target_loss_per_week = loss_options[loss_selection_text]
    
    st.markdown("---")
    
    # データ保存ボタン
    if st.button("💾 データを保存", use_container_width=True):
        if save_client_data(name, height, weight, body_fat_per, target_weight, pal_selection, phase, loss_selection_text):
            st.success(f"✅ {name} さんのデータを保存しました")
    
    # データ削除ボタン（既存データ呼び出しモードの時のみ表示）
    if data_mode == "既存データ呼び出し" and not client_df.empty:
        if st.button("🗑️ データを削除", use_container_width=True):
            if delete_client_data(name):
                st.success(f"✅ {name} さんのデータを削除しました")
                st.rerun()

# --- 計算ロジック ---
fat_mass = weight * (body_fat_per / 100)
lbm = weight - fat_mass
bmi = weight / ((height/100) ** 2)
bmr = 28.5 * lbm
tdee = bmr * pal

daily_deficit_needed = 0
food_intake_kcal = 0
exercise_deficit_needed = 0
is_1200_limit = False

if phase == "減量期":
    daily_deficit_needed = (7200 * target_loss_per_week) / 7
    calculated_intake = tdee - daily_deficit_needed
    if calculated_intake < 1200:
        is_1200_limit = True
        food_intake_kcal = 1200
        food_deficit = tdee - 1200
        exercise_deficit_needed = daily_deficit_needed - food_deficit
    else:
        food_intake_kcal = calculated_intake
else:
    food_intake_kcal = tdee

if phase == "減量期":
    p_ratio, f_ratio, c_ratio = 0.25, 0.25, 0.50
else:
    p_ratio, f_ratio, c_ratio = 0.20, 0.30, 0.50

p_gram = (food_intake_kcal * p_ratio) / 4
f_gram = (food_intake_kcal * f_ratio) / 9
c_gram = (food_intake_kcal * c_ratio) / 4

weeks_to_goal = 0
months_to_goal = 0
if phase == "減量期" and target_weight < weight:
    total_loss_needed = weight - target_weight
    weeks_to_goal = total_loss_needed / target_loss_per_week
    months_to_goal = weeks_to_goal / 4.3

walking_minutes_needed = 0
if exercise_deficit_needed > 0:
    hours = exercise_deficit_needed / (3.5 * weight * 1.05)
    walking_minutes_needed = int(hours * 60)

# --- 画面表示 ---
st.markdown("### 主要指標")

# メトリクスカード
col_a, col_b, col_c = st.columns(3, gap="medium")
with col_a:
    st.metric("目標まで", f"{weight - target_weight:.1f} kg", f"目標: {target_weight} kg")
with col_b:
    st.metric("基礎代謝", f"{int(bmr)} kcal", f"TDEE: {int(tdee)} kcal")
with col_c:
    st.metric("1日の摂取目標", f"{int(food_intake_kcal)} kcal")

# 目標到達予定期間の表示（メインエリアに表示）
if phase == "減量期" and months_to_goal > 0:
    st.info(f"📅 現在のペースで **約{months_to_goal:.1f}ヶ月** で目標体重に到達予定です")

# 1200kcal制限中の警告（ウォーキング時間を含む）
if is_1200_limit:
    st.warning(f"⚠️ 1200kcal制限中。残り **{int(exercise_deficit_needed)}kcal** 分の運動追加が必要です（ウォーキング約 **{walking_minutes_needed}分/日**）")

# PFC詳細表示
with st.expander("📊 PFCバランス詳細", expanded=False):
    st.markdown("#### 1日の目標")
    col_p, col_f, col_c = st.columns(3)
    with col_p:
        st.markdown("**タンパク質**")
        st.write(f"**{int(p_gram)}g** ({int(p_ratio*100)}%)")
        st.caption(f"{int(p_gram*4)} kcal")
    with col_f:
        st.markdown("**脂質**")
        st.write(f"**{int(f_gram)}g** ({int(f_ratio*100)}%)")
        st.caption(f"{int(f_gram*9)} kcal")
    with col_c:
        st.markdown("**炭水化物**")
        st.write(f"**{int(c_gram)}g** ({int(c_ratio*100)}%)")
        st.caption(f"{int(c_gram*4)} kcal")

st.divider()

# --- プロンプト生成エリア（無料版） ---
if is_trainer_mode:
    st.markdown("### AIフィードバック生成")
    st.markdown("クライアントの報告をもとに、AIに渡すフィードバック用プロンプトを自動生成します。")

    with st.expander("📝 クライアント報告", expanded=True):
        report_text = st.text_area(
            "報告内容", 
            height=120, 
            placeholder="例：今週は飲み会が2回ありました...",
            help="クライアントから受け取った食事報告や体調報告を入力"
        )

    if st.button("プロンプトを生成", use_container_width=True):
        # 運動情報の整理
        exercise_info = f"1日{walking_minutes_needed}分のウォーキング追加" if exercise_deficit_needed > 0 else "現状維持"
        
        # ChatGPT等に貼り付けるためのプロンプト
        prompt_template = f"""
# 命令書
あなたは優秀なパーソナルトレーナーです。
以下のクライアント情報と報告に基づき、LINEで送るための丁寧でモチベーションの上がるフィードバックを作成してください。

## クライアントデータ
- 名前: {name}
- 目標: {phase} (-{target_loss_per_week}kg/週)
- 目標摂取: {int(food_intake_kcal)}kcal
- 目標PFC: P{int(p_gram)}g / F{int(f_gram)}g / C{int(c_gram)}g
- 必要な運動: {exercise_info}
- 1200kcal下限発動中: {'はい' if is_1200_limit else 'いいえ'}

## クライアントからの報告
{report_text}

## 作成要件
1. 報告内容に共感する（飲み会などがあっても責めず、前向きに）
2. 食事内容が良いか悪いか、PFCやカロリーの観点から優しく指摘する
3. もし1200kcal制限中の場合、食事を減らすのではなく「運動で稼ぐ」ことの重要性を再度伝える
4. 次のアクション（明日どうするか）を明確にする
5. 絵文字を使い、親しみやすいトーンで
"""
        st.success("✅ プロンプト生成完了！以下をコピーして、ChatGPTなどのAIに貼り付けてください。")
        st.code(prompt_template, language="text")

# --- フッター ---
st.markdown("---")
st.markdown("""
<div class="footer">
    <p class="footer-brand">@ SEEK STUDIO</p>
    <p class="footer-tagline">科学的根拠に基づいた栄養管理システム</p>
</div>
""", unsafe_allow_html=True)