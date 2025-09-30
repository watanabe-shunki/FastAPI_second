from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

CONNET_DATABASE_URL = "sqlite:///C:/Users/user/FastAPI_second/booking.db"

engine = create_engine(
    CONNET_DATABASE_URL,
    connect_args={"check_same_thread": False} # SQlite特有の記述：別スレッドからも接続を共有許可（fastapiなどのマルチスレッド環境で必要）
)

# DBとバックエンド（Python）のセッション（インターフェースのようなもの）を作成
Sessionlocal = sessionmaker(autocommit=False, autoflush=False,bind=engine)

# 直訳すると"宣言的　基盤"基底クラス
# ORMマッピング用の基底クラス
# テーブルとPythonクラスを対応付ける。Base変数おw継承するとそのクラスはDBテーブルを表すクラスになる。そこにカラムなどの要素を追加していく。
Base = declarative_base()