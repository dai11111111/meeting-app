import streamlit as st
import pandas as pd
import os # ファイルの存在を確認するためにosライブラリをインポート

# 保存先CSVファイル
FILE_PATH = 'minutes_data.csv'

# アプリのタイトル
st.title('経営会議 議事録アプリ')

# --- データ入力フォーム ---
st.header('新規議事録の入力')
# st.formを使うと、入力項目をグループ化し、「登録」ボタンが押されるまで処理を待機させられる
with st.form(key='new_entry_form', clear_on_submit=True):
    meeting_date = st.date_input('会議日')
    title = st.text_input('議題')
    decision = st.text_area('決定事項') # 複数行の入力
    assignee = st.text_input('担当者')
    
    # フォームの「登録」ボタン
    submit_button = st.form_submit_button(label='登録')

# 「登録」ボタンが押されたときの処理
if submit_button:
    # 新しいデータを辞書型で作成
    new_data = {
        '会議日': [meeting_date],
        '議題': [title],
        '決定事項': [decision],
        '担当者': [assignee]
    }
    df_new = pd.DataFrame(new_data)

    # CSVファイルが存在しない場合は、ヘッダー付きで新規作成
    if not os.path.exists(FILE_PATH):
        df_new.to_csv(FILE_PATH, index=False, encoding='utf-8-sig')
    # CSVファイルが存在する場合は、ヘッダーなしで追記
    else:
        df_new.to_csv(FILE_PATH, mode='a', header=False, index=False, encoding='utf-8-sig')
    
    st.success('議事録を登録しました！')


# --- 登録済みデータの一覧表示 ---
st.header('議事録一覧')
if os.path.exists(FILE_PATH):
    # CSVファイルからデータを読み込む
    df_all = pd.read_csv(FILE_PATH)
    
    # 日付が新しい順にソートして表示
    st.dataframe(df_all.sort_values('会議日', ascending=False), use_container_width=True)
else:
    st.info('まだ議事録は登録されていません。')