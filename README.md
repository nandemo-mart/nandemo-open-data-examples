# NANDEMO Open Data Examples

日本の祝日CSVを使って、指定日の翌営業日を計算するPythonの利用例です。公開カタログからCSVを取得し、SHA-256を照合してから、土日と日本の祝日を除いた翌日を返します。サンプルの対象期間は2027年です。

## 実行

Python 3.9以降で実行できます。追加ライブラリ、アカウント、決済は不要です。

```sh
python3 nandemo-next-business-day.py 2027-02-10
# 2027-02-12
```

2月11日は建国記念の日なので、2月12日が返ります。企業独自の休業日は計算に含めていません。

## AI・業務ツールから取得する

公開カタログの `items` から `japan-holidays-2027` を選び、`url` のCSVを取得してください。出典と利用条件は同じ項目の `source` と `license` にあります。

- [NANDEMO無料カタログ](https://nandemo-collector.mp-hayashi0507.workers.dev/market/samples.json?via=github)
- [機械読み取り用の接続仕様](https://nandemo-collector.mp-hayashi0507.workers.dev/market/agent.json)
- [祝日サンプル](https://nandemo-collector.mp-hayashi0507.workers.dev/market/samples/japan-holidays-2027?via=github)

## English

Compute the next weekday excluding Japanese public holidays in the 2027 sample. The example downloads the CSV via the live catalog and checks the SHA-256 reported with the sample. See the catalog item for source and usage terms.
