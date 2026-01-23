
import streamlit as st
import time

# ===== ページ設定 =====
st.set_page_config(
    page_title="筋肉ラボFitly",
    layout="centered",
    initial_sidebar_state="expanded"
)

# ===== CSSでデザイン調整 =====
st.markdown("""
<style>
/* 背景グラデーション＋模様 */
body {
    background: linear-gradient(to bottom right, #ffffff, #f0f4f8);
    background-image: url('https://www.transparenttextures.com/patterns/cubes.png');
}

/* タイトル */
h1 {
    text-align: center;
    color: #ff4b4b;
    font-family: 'Arial Black', sans-serif;
}

/* サブタイトル */
h2 {
    text-align: center;
    color: #4b79ff;
}

/* ボタン */
.stButton>button {
    background-color: #4b79ff;
    color: white;
    font-weight: bold;
    height: 3em;
    border-radius: 12px;
}

/* 入力欄中央揃え */
.stNumberInput>div>div>input {
    text-align: center;
}

/* 選択ボックス中央 */
.css-1mhnkuh, .css-1v0mbdj {text-align: center;}
</style>
""", unsafe_allow_html=True)

# ===== タイトル =====
st.markdown("<h1>筋肉ラボFitly</h1>", unsafe_allow_html=True)
st.markdown("---")

# ===== セッションステート初期化 =====
if "step" not in st.session_state:
    st.session_state.step = 0
if "tall" not in st.session_state:
    st.session_state.tall = 0
if "weight" not in st.session_state:
    st.session_state.weight = 0
if "age" not in st.session_state:
    st.session_state.age = 0
if "amino" not in st.session_state:
    st.session_state.amino = 5
if "difficulty" not in st.session_state:
    st.session_state.difficulty = ""
if "part" not in st.session_state:
    st.session_state.part = ""

# ===== メニュー =====
menus = {
    "腕（自重）": {
        "種目": ["プッシュアップ", "ワイドプッシュアップ", "ダイヤモンドプッシュアップ", "ジャンピングプッシュアップ"],
        "回数": ["10×3", "10×4", "10×5", "15×3", "15×4"]
    },
    "脚": {
        "種目": ["スクワット", "ブルガリアンスクワット", "ランジジャンプ", "ヒップリフト"],
        "回数": ["15×3", "15×4", "15×5", "20×3", "20×4"]
    },
    "腕（ダンベル）": {
        "種目": ["アームカール", "キックバック", "リバースプッシュアップ", "フレンチプレス"],
        "回数": ["15×2", "15×3", "15×4", "25×2", "25×3"]
    },
    "腹": {
        "種目": ["クランチ", "レッグトゥチェスト", "レッグレイズ", "ロシアンツイスト", "マウンテンクライマー"],
        "回数": ["20×1", "20×2", "20×3", "25×2", "25×3"]
    }
}

def amino_level(a):
    if a >= 18:
        return 4
    elif a >= 15:
        return 3
    elif a >= 13:
        return 2
    elif a >= 10:
        return 1
    else:
        return 0

# ===== ステップ関数 =====
def next_step():
    st.session_state.step += 1

# ===== 1. 身長 =====
if st.session_state.step == 0:
    st.write("小数点は入力しないでください")
    st.session_state.tall = st.number_input("身長を入力してください(cm):", min_value=50, max_value=250, step=1)
    if st.button("次へ"):
        next_step()

# ===== 2. 体重 =====
elif st.session_state.step == 1:
    st.session_state.weight = st.number_input("体重を入力してください(kg):", min_value=10, max_value=300, step=1)
    if st.button("次へ"):
        next_step()

# ===== 3. 年齢 =====
elif st.session_state.step == 2:
    st.session_state.age = st.number_input("あなたの年齢を入力してください:", min_value=1, max_value=120, step=1)
    if st.button("次へ"):
        next_step()

# ===== 4. BMI判定 & 年齢補正 =====
elif st.session_state.step == 3:
    tall_m = st.session_state.tall / 100
    BMI = st.session_state.weight / (tall_m ** 2)
    BMI_rounded = round(BMI, 2)
    amino = st.session_state.amino

    # BMI判定
    if BMI < 18.5:
        st.success("あなたはやせ型です")
    elif BMI < 25:
        st.success("あなたは普通体重です")
    else:
        st.warning("あなたは肥満です")
    st.info("あなたのBMI値は" + str(BMI_rounded) + "です")

    # 年齢補正
    age = st.session_state.age
    if age <= 10:
        st.write("俺らが提示する道は君の筋繊維にとってover workだぜ")
    elif age <= 20:
        amino += 9
    elif age <= 30:
        amino += 10
    elif age <= 40:
        amino += 8
    elif age <= 50:
        amino += 7
    elif age <= 60:
        amino += 6
    else:
        st.write("軽いジョギングから始めてみましょう")
    st.session_state.amino = amino

    if st.button("次へ"):
        next_step()

# ===== 5. 難易度選択 =====
elif st.session_state.step == 4:
    st.subheader("難易度を選んで")
    difficulty = st.radio("", ["簡単", "普通", "難しい"], horizontal=True)
    st.session_state.difficulty = difficulty

    if difficulty == "簡単":
        st.session_state.amino -= 1
    elif difficulty == "難しい":
        st.session_state.amino += 3
        st.write("このコースはやや難易度が高いですがよろしいですか？")
        ok = st.radio("選択してください", ["はい", "いいえ"], horizontal=True)
        if ok == "いいえ":
            st.write("他のコースを選んでください。")
            st.stop()

    if st.button("次へ"):
        next_step()

# ===== 6. 部位選択 =====
elif st.session_state.step == 5:
    st.subheader("部位を選択してください")
    part = st.selectbox("", list(menus.keys()))
    st.session_state.part = part

    if part and st.button("次へ"):
        next_step()

# ===== 7. メニュー表示 & タイマー =====
elif st.session_state.step == 6:
    part = st.session_state.part
    lv = amino_level(st.session_state.amino)
    st.success("まずはこのメニューから始めてみましょう")
    st.info("【" + part + "】")
    for ex in menus[part]["種目"]:
        st.write(ex + "：" + menus[part]["回数"][lv])

    st.subheader("インターバルタイマー（秒）")
    seconds = st.number_input("秒数を入力してください:", min_value=1, max_value=600, value=60)

    if st.button("スタートタイマー"):
        st.info("タイマー開始！")
        progress_bar = st.progress(0)
        timer_text = st.empty()
        for i in range(seconds, 0, -1):
            timer_text.markdown(f"<h2 style='text-align:center;'>{i} 秒</h2>", unsafe_allow_html=True)
            progress_bar.progress((seconds - i + 1)/seconds)
            time.sleep(1)
        timer_text.markdown("<h2 style='text-align:center;'>インターバル終了！次のセットに進んでください</h2>", unsafe_allow_html=True)





