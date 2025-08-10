import streamlit as st
import random

# 全ての問題と選択肢を設定
all_questions = [
        {"question": "種子の作り方の中で、発芽して成長していく部分を？","answers": ["はい","胚"]},
        {"question": "種子の内部を乾燥から守る、部分を？","answers": ["種皮"]},
        {"question": "種子の作りの中で、発芽した後、茎になるところを？","answers": ["はいじく","胚軸"]},
        {"question": "発芽に必要な栄養分を胚乳に蓄えている植物の種類の名前は？","answers": ["有胚乳種子","有はい乳種子"]},
        {"question":"子葉の数が二枚の植物の名前を？","answers":["双子葉植物"]},
        {"question":"ヒマワリは、双子葉植物？それとも単子葉植物？","answers":["双子葉植物"]},
        {"question":"大豆、そら豆のうち発芽しても子葉が地中に残るものは？","answers":["大豆"]},
        {"question":"発芽に必要な条件は、適当な温度と、水と何でしょう？","answers":["酸素"]},
        {"question":"光合成は植物の体の中に含まれる何という部分で行われている？","answers":["葉緑体"]}

]

# セッションステートに問題リストを保存
if 'questions' not in st.session_state:
    st.session_state['questions'] = random.sample(all_questions, 3)
    random.shuffle(st.session_state['questions'])

# セッションステートにスコアと現在の問題インデックスを保存
if 'score' not in st.session_state:
    st.session_state['score'] = 0
if 'current_question' not in st.session_state:
    st.session_state['current_question'] = 0
if 'answered' not in st.session_state:
    st.session_state['answered'] = False

# タイトル
st.title('クイズアプリ')

# 現在の問題を取得
if st.session_state['current_question'] < len(st.session_state['questions']):
    current_question = st.session_state['questions'][st.session_state['current_question']]

    # 問題を表示
    st.write(current_question["question"])
    user_answer = st.text_input("答えを入力してください:", key=st.session_state['current_question'])

    # 回答ボタン
    if st.button('回答を確認') and not st.session_state['answered']:
        st.session_state['answered'] = True
        # 答えがリストの中にあるか確認（小文字に変換して比較）
        if user_answer.strip().lower() in [answer.lower() for answer in current_question["answers"]]:
            st.success('正解です！')
            st.session_state['score'] += 1  # 正解ならスコアを増やす
        else:
            st.error('残念！不正解です。')

    # 次の問題に進むボタン（最後の問題では表示しない）
    if st.session_state['answered']:
        if st.session_state['current_question'] < len(st.session_state['questions']) - 1:
            if st.button('次の問題に進む'):
                st.session_state['current_question'] += 1  # 次の問題に進む
                st.session_state['answered'] = False
        else:
            st.write(f"クイズ終了！あなたのスコア: {st.session_state['score']} 点")
            # 満点の場合にGIFを表示
            if st.session_state['score'] == len(st.session_state['questions']):
                st.balloons()  # Streamlitのバルーンアニメーション
                # GIFの表示は省略していますが、ここに正しいパスを指定してください

else:
    st.write(f"現在のスコア: {st.session_state['score']} 点")