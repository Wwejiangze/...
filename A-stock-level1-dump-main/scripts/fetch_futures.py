import os
os.environ["TDX_DEBUG"] = "1"

from pytdx.exhq import TdxExHq_API

HOST = "112.74.214.43"
PORT = 7727

api = TdxExHq_API(
    heartbeat=True,
    auto_retry=True,
    raise_exception=True
)

print(f"连接测试: {HOST}:{PORT}")

try:
    ok = api.connect(HOST, PORT, time_out=10)
    print("connect:", ok)

    if not ok:
        raise RuntimeError("connect 返回 False")

    print("\n=== traffic stats after connect ===")
    try:
        print(api.get_traffic_stats())
    except Exception as e:
        print("get_traffic_stats failed:", repr(e))

    print("\n=== get_markets ===")
    mk = api.get_markets()
    print(mk)

    print("\n=== get_instrument_count ===")
    cnt = api.get_instrument_count()
    print(cnt)

    print("\n=== get_instrument_info(0, 50) ===")
    info = api.get_instrument_info(0, 50)
    print(info)

    print("\n=== quote: market=30, symbol=RB2605 ===")
    q = api.get_instrument_quote(30, "RB2605")
    print(q)

except Exception as e:
    print("捕获到异常：", repr(e))

finally:
    try:
        api.disconnect()
    except Exception:
        pass