from pytdx.exhq import TdxExHq_API

HOST = "61.152.107.141"
PORT = 7727

api = TdxExHq_API()

ok = False
try:
    ok = api.connect(HOST, PORT)
    print("connect result:", ok)

    if ok:
        try:
            markets = api.get_markets()
            print("get_markets result:")
            print(markets[:10] if markets else markets)
        except Exception as e:
            print("connected, but get_markets failed:", repr(e))
finally:
    try:
        api.disconnect()
    except Exception:
        pass