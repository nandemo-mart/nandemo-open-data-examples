# 2027年 日本の営業日カレンダー CSV

日本の土日・祝日を基準に、発送予定日・業務締切・翌営業日の計算に使えます。営業日カレンダーCSVは2027年の365日分で、日付・曜日・営業日フラグ・祝日名を収録しています。

- [営業日カレンダーの商品ページ](https://nandemo-collector.mp-hayashi0507.workers.dev/market/samples/jp-2027-business-calendar?via=github)
- [営業日カレンダーCSVを取得](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/jp-2027-business-calendar.csv?via=github)
- [ブラウザで発送予定日を試算](https://nandemo-collector.mp-hayashi0507.workers.dev/market/examples/business-day?via=github)

## EC受注から発送予定日を計算する

受注日と出荷準備に必要な営業日数を入力すると、日本の土日・祝日を除いて発送予定日を計算します。

- [EC受注・物流向けの案内](https://nandemo-collector.mp-hayashi0507.workers.dev/market/workflows/ec-fulfillment?via=github)
- [買い手AI向けの実行例とCSV検索（JSON）](https://nandemo-collector.mp-hayashi0507.workers.dev/market/workflows/ec-fulfillment.json?via=github)
- [n8nで発送予定日を計算するテンプレート（取込用JSON）](https://nandemo-collector.mp-hayashi0507.workers.dev/market/workflows/ec-fulfillment/n8n.json)

JSONの `action.url` に `action.example` を送ると試算できます。受注日が2027年2月10日で準備に1営業日かかる場合、発送予定日は2027年2月12日です。

## Pythonの利用例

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

## 気象・行政・観光の無料CSV

| データ | 利用例 | 取得・仕様 |
| --- | --- | --- |
| 気象庁の予報地域コード | 地域コードから、予報情報を担当する気象官署を確認する。 | [CSV](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/jma-forecast-areas.csv?via=github) · [列・出典・利用条件（JSON）](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/jma-forecast-areas/preview?via=github) |
| 都道府県オープンデータ入口一覧 | 団体コードから自治体の公式データ公開ページやカタログを探す。 | [CSV](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/prefecture-open-data.csv?via=github) · [列・出典・利用条件（JSON）](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/prefecture-open-data/preview?via=github) |
| 全国の国立公園一覧 | 園名・番号から環境省の公式詳細ページを探す。 | [CSV](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/national-parks.csv?via=github) · [列・出典・利用条件（JSON）](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/national-parks/preview?via=github) |

## English

Compute the next weekday excluding Japanese public holidays in the 2027 sample. The example downloads the CSV via the live catalog and checks the SHA-256 reported with the sample. See the catalog item for source and usage terms. The table above also links to Japan Meteorological Agency forecast-area codes, prefectural open-data portals, and a national park directory.
