from mootdx.quotes import Quotes
from mootdx.consts import KLINE_1MIN

# 先让 mootdx 自己找可用线路
client = Quotes.factory(
    market='ext',
    bestip=True,
    heartbeat=True,
    timeout=30,
    multithread=False
)

print("先看扩展市场列表：")
print(client.markets().head(20))

print("\n再试 1 分钟数据：")
df = client.bars(frequency=KLINE_1MIN, symbol="30#RB2605", start=0, offset=20)
print(df.head())

print("\n再试分时：")
df2 = client.minute(symbol="30#RB2605")
print(df2.head())