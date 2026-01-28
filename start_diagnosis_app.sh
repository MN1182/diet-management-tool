#!/bin/bash

# 身体のクセ診断アプリ起動スクリプト

echo "🌱 身体のクセ診断アプリを起動します..."
echo ""

# 現在のディレクトリに移動
cd "$(dirname "$0")"

# Streamlitがインストールされているか確認
if ! command -v streamlit &> /dev/null
then
    echo "⚠️  Streamlitがインストールされていません。"
    echo "以下のコマンドでインストールしてください："
    echo ""
    echo "  pip install streamlit pandas"
    echo ""
    exit 1
fi

# アプリを起動
echo "✅ アプリを起動中..."
echo "ブラウザが自動的に開きます（開かない場合は http://localhost:8501 にアクセスしてください）"
echo ""
echo "終了する場合は Ctrl+C を押してください"
echo ""

streamlit run diagnosis_app.py
