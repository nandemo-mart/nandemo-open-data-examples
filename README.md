# 2027年 日本の営業日カレンダー CSV

日本の土日・祝日を基準に、発送予定日・業務締切・翌営業日の計算に使えます。営業日カレンダーCSVは2027年の365日分で、日付・曜日・営業日フラグ・祝日名を収録しています。

- [営業日カレンダーの商品ページ](https://nandemo-collector.mp-hayashi0507.workers.dev/market/samples/jp-2027-business-calendar?via=github)
- [営業日カレンダーCSVを取得](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/jp-2027-business-calendar.csv?via=github)
- [ブラウザで発送予定日を試算](https://nandemo-collector.mp-hayashi0507.workers.dev/market/examples/business-day?via=github)
- [公開中の無料商品をすべて見る](#公開中の無料商品)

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

## 公開中の無料商品

<!-- BEGIN NANDEMO PUBLIC CATALOG -->

無料商品 32件。NANDEMOで公開された商品を掲載します。

| 分野 | 商品 | CSV |
| --- | --- | --- |
| 自治体・行政 | [都道府県オープンデータの提供ホスト索引](https://nandemo-collector.mp-hayashi0507.workers.dev/market/samples/jp-prefecture-open-catalog-hosts?via=github) | [CSVを取得](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/jp-prefecture-open-catalog-hosts.csv?via=github) |
| 観光・自然 | [国立公園の指定年表](https://nandemo-collector.mp-hayashi0507.workers.dev/market/samples/national-parks-designation-dates?via=github) | [CSVを取得](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/national-parks-designation-dates.csv?via=github) |
| 気象 | [気象台名から引ける発表区域一覧](https://nandemo-collector.mp-hayashi0507.workers.dev/market/samples/jma-office-forecast-area-lookup?via=github) | [CSVを取得](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/jma-office-forecast-area-lookup.csv?via=github) |
| 気象 | [気象庁の市町村等コードと二次細分区域の対応表](https://nandemo-collector.mp-hayashi0507.workers.dev/market/samples/jma-municipal-warning-area-map?via=github) | [CSVを取得](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/jma-municipal-warning-area-map.csv?via=github) |
| 防災・地理 | [USGSの地震観測サンプル](https://nandemo-collector.mp-hayashi0507.workers.dev/market/samples/usgs-us-network-earthquake-sample?via=github) | [CSVを取得](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/usgs-us-network-earthquake-sample.csv?via=github) |
| 業務日程 | [2027年の3日以上の連休](https://nandemo-collector.mp-hayashi0507.workers.dev/market/samples/jp-2027-long-weekends?via=github) | [CSVを取得](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/jp-2027-long-weekends.csv?via=github) |
| 人口・社会統計 | [世界銀行の2025年総人口 国・地域別データ](https://nandemo-collector.mp-hayashi0507.workers.dev/market/samples/world-bank-2025-population-by-territory?via=github) | [CSVを取得](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/world-bank-2025-population-by-territory.csv?via=github) |
| 国際業務・時差 | [国・地域コードとIANAタイムゾーンの対応表](https://nandemo-collector.mp-hayashi0507.workers.dev/market/samples/iana-country-time-zone-identifiers?via=github) | [CSVを取得](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/iana-country-time-zone-identifiers.csv?via=github) |
| 為替統計 | [ECBユーロ参考為替の月別変動幅（主要4通貨）](https://nandemo-collector.mp-hayashi0507.workers.dev/market/samples/auto-product-ecb-monthly-range?via=github) | [CSVを取得](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/auto-product-ecb-monthly-range.csv?via=github) |
| 為替統計 | [ECBのユーロ参考為替レート](https://nandemo-collector.mp-hayashi0507.workers.dev/market/samples/ecb-euro-reference-rates?via=github) | [CSVを取得](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/ecb-euro-reference-rates.csv?via=github) |
| 金利統計 | [ECB預金ファシリティ金利の変更履歴](https://nandemo-collector.mp-hayashi0507.workers.dev/market/samples/ecb-deposit-facility-rate-changes?via=github) | [CSVを取得](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/ecb-deposit-facility-rate-changes.csv?via=github) |
| 為替統計 | [ECBユーロ参考為替の履歴（主要4通貨）](https://nandemo-collector.mp-hayashi0507.workers.dev/market/samples/ecb-euro-reference-rates-history?via=github) | [CSVを取得](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/ecb-euro-reference-rates-history.csv?via=github) |
| 金利統計 | [日本国債の年限別金利](https://nandemo-collector.mp-hayashi0507.workers.dev/market/samples/jp-government-bond-yield-curve?via=github) | [CSVを取得](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/jp-government-bond-yield-curve.csv?via=github) |
| 自治体・行政 | [都道府県別オープンデータ案内とカタログの記載状況](https://nandemo-collector.mp-hayashi0507.workers.dev/market/samples/jp-prefecture-catalog-listing-status?via=github) | [CSVを取得](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/jp-prefecture-catalog-listing-status.csv?via=github) |
| 観光・自然 | [地区別の国立公園掲載数](https://nandemo-collector.mp-hayashi0507.workers.dev/market/samples/national-park-ministry-region-counts?via=github) | [CSVを取得](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/national-park-ministry-region-counts.csv?via=github) |
| 観光・自然 | [国立公園の指定年代別集計](https://nandemo-collector.mp-hayashi0507.workers.dev/market/samples/jp-national-park-designations-by-decade?via=github) | [CSVを取得](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/jp-national-park-designations-by-decade.csv?via=github) |
| 気象 | [気象庁の二次細分区域から一次細分区域への対応表](https://nandemo-collector.mp-hayashi0507.workers.dev/market/samples/jma-secondary-to-primary-area-map?via=github) | [CSVを取得](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/jma-secondary-to-primary-area-map.csv?via=github) |
| 気象 | [気象庁の二次細分区域別 市町村等数](https://nandemo-collector.mp-hayashi0507.workers.dev/market/samples/jma-secondary-forecast-area-counts?via=github) | [CSVを取得](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/jma-secondary-forecast-area-counts.csv?via=github) |
| 業務日程 | [2027年の祝日休業前 最終営業日一覧](https://nandemo-collector.mp-hayashi0507.workers.dev/market/samples/jp-2027-holiday-period-cutoffs?via=github) | [CSVを取得](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/jp-2027-holiday-period-cutoffs.csv?via=github) |
| 業務日程 | [2027年の四半期別営業日数](https://nandemo-collector.mp-hayashi0507.workers.dev/market/samples/jp-2027-quarterly-business-days?via=github) | [CSVを取得](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/jp-2027-quarterly-business-days.csv?via=github) |
| 業務日程 | [2027年の週別営業日数](https://nandemo-collector.mp-hayashi0507.workers.dev/market/samples/jp-2027-weekly-business-days?via=github) | [CSVを取得](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/jp-2027-weekly-business-days.csv?via=github) |
| 業務日程 | [2027年の月別営業日数](https://nandemo-collector.mp-hayashi0507.workers.dev/market/samples/jp-2027-monthly-business-days?via=github) | [CSVを取得](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/jp-2027-monthly-business-days.csv?via=github) |
| 観光・自然 | [環境省の地区別 国立公園一覧](https://nandemo-collector.mp-hayashi0507.workers.dev/market/samples/national-parks-by-ministry-region?via=github) | [CSVを取得](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/national-parks-by-ministry-region.csv?via=github) |
| 気象 | [地方予報区ごとの発表区域集計](https://nandemo-collector.mp-hayashi0507.workers.dev/market/samples/jma-regional-forecast-coverage?via=github) | [CSVを取得](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/jma-regional-forecast-coverage.csv?via=github) |
| 自治体・行政 | [47都道府県のコード照合マスター](https://nandemo-collector.mp-hayashi0507.workers.dev/market/samples/jp-prefecture-code-master?via=github) | [CSVを取得](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/jp-prefecture-code-master.csv?via=github) |
| 業務日程 | [2027年の営業日カレンダー](https://nandemo-collector.mp-hayashi0507.workers.dev/market/samples/jp-2027-business-calendar?via=github) | [CSVを取得](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/jp-2027-business-calendar.csv?via=github) |
| 気象 | [一次細分区域と気象庁発表区域の対応表](https://nandemo-collector.mp-hayashi0507.workers.dev/market/samples/jp-primary-forecast-area-map?via=github) | [CSVを取得](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/jp-primary-forecast-area-map.csv?via=github) |
| 業務日程 | [今後半年の日本の祝日カレンダー](https://nandemo-collector.mp-hayashi0507.workers.dev/market/samples/jp-holidays-next-six-months?via=github) | [CSVを取得](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/jp-holidays-next-six-months.csv?via=github) |
| 業務日程 | [2027年の国民の祝日・休日](https://nandemo-collector.mp-hayashi0507.workers.dev/market/samples/japan-holidays-2027?via=github) | [CSVを取得](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/japan-holidays-2027.csv?via=github) |
| 観光・自然 | [全国の国立公園一覧](https://nandemo-collector.mp-hayashi0507.workers.dev/market/samples/national-parks?via=github) | [CSVを取得](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/national-parks.csv?via=github) |
| 気象 | [気象庁の予報地域コード](https://nandemo-collector.mp-hayashi0507.workers.dev/market/samples/jma-forecast-areas?via=github) | [CSVを取得](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/jma-forecast-areas.csv?via=github) |
| 自治体・行政 | [都道府県オープンデータ入口一覧（2026年6月版）](https://nandemo-collector.mp-hayashi0507.workers.dev/market/samples/prefecture-open-data?via=github) | [CSVを取得](https://nandemo-collector.mp-hayashi0507.workers.dev/api/market/samples/prefecture-open-data.csv?via=github) |

<!-- END NANDEMO PUBLIC CATALOG -->

## English

Compute the next weekday excluding Japanese public holidays in the 2027 sample. The example downloads the CSV via the live catalog and checks the SHA-256 reported with the sample. See the catalog item for source and usage terms. The table above also links to Japan Meteorological Agency forecast-area codes, prefectural open-data portals, and a national park directory.
