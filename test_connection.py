from binance import Client

API_KEY = "1sBDnjLe0e4pIFU6dTFdmVG3OuT6LMA416NOgoA49N4GtRVQEgbZ1ahk9bM4lgp8"
API_SECRET = "wox4TBDnV6MKVN76N5jZxstCmT9wITQM5qJIeMa6L5nbOLJdhpNZn4dvix3AyI1D"

client = Client(API_KEY, API_SECRET)
client.FUTURES_URL = "https://testnet.binancefuture.com"

print(client.futures_account())
