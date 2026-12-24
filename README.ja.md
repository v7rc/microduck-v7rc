# Microduck × V7RC 連携

[繁體中文](README.md) | [简体中文](README.zh-CN.md) | [English](README.en.md) | [日本語](README.ja.md)

V7RC アプリから Wi-Fi UDP で Microduck シミュレーターを操作し、640×360 の頭部カメラ映像を受信します。SRT 4 チャンネルブリッジ、受信 FPS、左右スティック、接続先 IP／Port、送信フレーム数の HUD を含みます。

## ダウンロードと導入

**現在のバージョン: `0.1.0-preview.13`** · [GitHub Release](https://github.com/v7rc/microduck-v7rc/releases/tag/v0.1.0-preview.13)

| プラットフォーム | インストーラー | チェックサム |
| --- | --- | --- |
| macOS 13+ · Apple Silicon / Intel | [MicroduckV7RC-0.1.0-preview.13-macOS-universal.dmg](https://github.com/v7rc/microduck-v7rc/releases/download/v0.1.0-preview.13/MicroduckV7RC-0.1.0-preview.13-macOS-universal.dmg) | [SHA256](https://github.com/v7rc/microduck-v7rc/releases/download/v0.1.0-preview.13/MicroduckV7RC-0.1.0-preview.13-macOS-universal.dmg.sha256) |
| Windows 11 x64 · WSL2 Ubuntu | [MicroduckV7RC-0.1.0-preview.13-Windows-x64.exe](https://github.com/v7rc/microduck-v7rc/releases/download/v0.1.0-preview.13/MicroduckV7RC-0.1.0-preview.13-Windows-x64.exe) | [SHA256](https://github.com/v7rc/microduck-v7rc/releases/download/v0.1.0-preview.13/MicroduckV7RC-0.1.0-preview.13-Windows-x64.exe.sha256) |

取得したインストーラーを開き、環境を確認して導入を承認してください。完了後はデスクトップアイコンから起動できます。この Repo は公開されており、GitHub にログインせずに Release のインストーラーを取得できます。

Mac では Living Room II だけを更新した後も、5つのシーンすべてが起動することを確認しました。Windows 版は自動テストに合格しています。WSL2 へのインストールとスマートフォンでの操作は Windows 実機で未検証です。

## 標準搭載の5つのシーン

デスクトップのショートカットから操作パネルを開き、シーンを選んで「起動」を押します。初回はシーンパックを別途ダウンロードする必要はありません。

| シーン | 試せること |
| --- | --- |
| 自由練習（Free practice） | 広い場所で前進、旋回、ジョイスティックの制御カーブを試せます。 |
| S 字迷路（S maze） | 頭部カメラで曲がり角や行き止まりを確認し、箱を避けてゴールを目指します。 |
| 9 × 6 グリッド迷路（9 × 6 Grid Maze） | 白い床の左下にあるオレンジ色の START から、右上の END まで進みます。 |
| リビングルーム（Living Room） | 4 × 3 m の部屋でローテーブルを回り込み、ボール、積み木、はさみ、本を探します。 |
| リビングルーム II（Living Room II） | 家具の配置と開始位置は初代と同じです。角を丸めた家具、木目、布地の質感、照明の違いを頭部カメラで比較できます。 |

グリッド迷路の壁の中心線間隔は 300 mm、壁の厚さは 3 mm、高さは 400 mm です。外寸は支柱と台座を除いて 2703 × 1803 mm（約 4.87 m²）です。[製作寸法と壁の座標（繁体字中国語）](docs/microduck/grid-maze-build.md)

### シーンだけを更新する

旧版をお使いの場合は、先にプログラムを preview.13 以降に更新してください。シミュレーターを停止し、「更新を確認」を押します。シーンパックの更新があればインストールし、シーンを起動し直します。同じ ID のシーンは更新され、新しい ID のシーンは追加されます。ほかのシーンはそのまま残ります。

今回の任意の Schema 2 パックには、preview.13 に同梱されたものと同じ Living Room II だけが入っています。プログラムを再インストールせずにシーンの更新を試せます。

[シーンパックをダウンロード](https://github.com/v7rc/microduck-v7rc/releases/download/v0.1.0-preview.13/microduck-scenes-merge.zip) · [SHA256](https://github.com/v7rc/microduck-v7rc/releases/download/v0.1.0-preview.13/microduck-scenes-merge.zip.sha256)

### シーンのプレビュー

左は MuJoCo の画面、右は同じシーンで UDP 経由で受信した 640 × 360 の映像です。画像をクリックすると拡大できます。画面の 192.0.2.1 は表示例です。スマートフォンにはご自身のシミュレーターに表示された IP アドレスを入力してください。

| シミュレーター画面 | Microduck の頭部カメラ |
| --- | --- |
| **自由練習（Free practice）**<br>[![自由練習（Free practice） · シミュレーター画面](docs/images/scenes/free-sim.jpg)](docs/images/scenes/free-sim.jpg) | **自由練習（Free practice）**<br>[![自由練習（Free practice） · Microduck の頭部カメラ](docs/images/scenes/free-head.jpg)](docs/images/scenes/free-head.jpg) |
| **S 字迷路（S maze）**<br>[![S 字迷路（S maze） · シミュレーター画面](docs/images/scenes/maze-sim.jpg)](docs/images/scenes/maze-sim.jpg) | **S 字迷路（S maze）**<br>[![S 字迷路（S maze） · Microduck の頭部カメラ](docs/images/scenes/maze-head.jpg)](docs/images/scenes/maze-head.jpg) |
| **9 × 6 グリッド迷路（9 × 6 Grid Maze）**<br>[![9 × 6 グリッド迷路（9 × 6 Grid Maze） · シミュレーター画面](docs/images/scenes/grid-maze-sim.jpg)](docs/images/scenes/grid-maze-sim.jpg) | **9 × 6 グリッド迷路（9 × 6 Grid Maze）**<br>[![9 × 6 グリッド迷路（9 × 6 Grid Maze） · Microduck の頭部カメラ](docs/images/scenes/grid-maze-head.jpg)](docs/images/scenes/grid-maze-head.jpg) |
| **リビングルーム（Living Room）**<br>[![リビングルーム（Living Room） · シミュレーター画面](docs/images/scenes/living-room-sim.jpg)](docs/images/scenes/living-room-sim.jpg) | **リビングルーム（Living Room）**<br>[![リビングルーム（Living Room） · Microduck の頭部カメラ](docs/images/scenes/living-room-head.jpg)](docs/images/scenes/living-room-head.jpg) |
| **リビングルーム II（Living Room II）**<br>[![リビングルーム II（Living Room II） · シミュレーター画面](docs/images/scenes/living-room-v2-sim.jpg)](docs/images/scenes/living-room-v2-sim.jpg) | **リビングルーム II（Living Room II）**<br>[![リビングルーム II（Living Room II） · Microduck の頭部カメラ](docs/images/scenes/living-room-v2-head.jpg)](docs/images/scenes/living-room-v2-head.jpg) |

## 操作パネルと操作感の比較

デスクトップのショートカットから操作パネルを開き、シーンを選びます。キーボード、V7RC アプリ、自作の UDP プログラムを使えます。起動・停止・スタート地点への復帰、接続状況、シミュレーターと同期するストップウォッチ（`分:秒.ミリ秒`）を利用できます。アプリ、シーン、ONNX モデル、制御設定の更新には GitHub Releases を使用します。Schema 2 対応版では制御設定だけを更新できます。

操作パネルでは、制御カーブと歩行モデルを個別に選べます。内蔵カーブ、線形カーブ、ダウンロードした設定、対応する ONNX モデルを選び、起動またはスタート地点への復帰を押して同じシーンで比較できます。シミュレーターの左下にアプリのバージョンを表示します。Mac と Windows のインストーラーは繁体字中国語、簡体字中国語、英語、日本語に対応し、選択を記憶します。操作パネルの MuJoCo 内部ポートを分け、検証した Mac で自由練習の旋回が不安定になる問題を解消しました。

## ライセンスと商用利用

- MuJoCo エンジンは Apache-2.0 で、商用利用が可能です。現行のインストーラーはセットアップ時に MuJoCo を取得します。MuJoCo を再梱包または再配布する場合は、ライセンス全文を同梱し、該当する第三者の告知を保持してください。 [MuJoCo LICENSE](https://raw.githubusercontent.com/google-deepmind/mujoco/3.10.0/LICENSE)
- Pollen Robotics が指定する Microduck の STL メッシュは CC BY-NC-SA 4.0 です。商用利用するには別途許諾を得るか、商用利用が許可された素材に差し替えてください。 [LICENSE-MODELS.md](https://github.com/pollen-robotics/microduck_rl/blob/bae39f5900b318f7e87fc485c30a31213cfa14eb/LICENSE-MODELS.md)
- セットアップ時に取得する公式 ONNX 方策の重み microduck-policies v8 は、配布元で Apache-2.0 と表示されています。その他の重みには各配布元のライセンスが適用されます。 [microduck-policies v8](https://huggingface.co/pollen-robotics/microduck-policies/tree/v8)
- このリポジトリ独自の統合コードとシーンの正式なライセンスは未定です。第三者のライセンスは、それぞれが対象とする内容に適用されます。

## GUI インストーラーと起動アイコン

GitHub Release から現在の未署名プレビューを取得します。macOS 13 以降は universal DMG、Windows 11 x64 は .NET 同梱 EXE を使用します。Windows のシミュレーターは WSL2 Ubuntu 内で動作します。初回にネット接続と約 20 GB の空き容量が必要なオンライン導入版で、完全なオフライン配布ではありません。

## 対応環境と検証範囲

macOS Apple Silicon ではシミュレーション、スマートフォン操作と映像表示を確認済みです。Linux ネイティブの導入・起動処理を実装し、分離コンテナーの試験結果は別途記録します。実機のデスクトップ、GPU、スマートフォン通信は対象 PC での確認が必要です。Windows 11 では WSL2 Ubuntu＋WSLg を使い、PowerShell 起動スクリプトを提供します。Windows ネイティブ版 robotd ではなく、Windows 実機での受け入れ確認は未実施です。

## クイックスタート

新しい環境では先にインストールガイドを実行してください。Louis の既存 Mac 環境では scripts/link-workspace で同階層の上流 Repo とツールを再利用できます。このコマンドだけでは新規環境を導入できません。以下の相対コマンドは連携 Repo のルートで実行します。

```
scripts/microduck-sim serve
```

シミュレーターの端末を開いたまま、別の端末でブリッジを起動します。スマートフォンと PC を同じ Wi-Fi ルーターに接続し、アプリの操作とカメラの両方にシミュレーター右上の IPv4 を設定します。

```sh
scripts/v7rc-bridge
```

## アプリ設定とチャンネル

固定のサンプル IP ではなく現在の LAN IPv4 を使用します。操作は Wi-Fi UDP／SRT／6188、カメラは UDP／8800 です。1234 は PC の映像送信元 Port で、アプリに設定する宛先 Port ではありません。

CH1 は旋回、CH2 は前後、CH3 は頭部上下（反転）、CH4 は頭部左右です。範囲 1000–2000、中立 1500。起動、通信断、再接続後は全 4 チャンネルを中立に戻すまで操作を再開しません。

## ソースと上流プロジェクト

bridge/ は操作・カメラ・HUD・共通処理、scripts/ は導入と起動、windows/ は WSL フロントエンド、tests/ は試験です。upstream-revisions.json で上流 commit を固定します。上流 Repo、.venv、.tools、.runtime は Git に含めません。依存先は Repo 内の clone または既存環境への symlink です。上流 runtime の起動部分 2 行のみを変更し、物理モデルや歩行方策は変更しません。

## 既知の制限

受信側 iPhone 自身がインターネット共有を提供する構成ではカメラ購読が届かず、共通 Wi-Fi では映像表示を確認済みです。低速歩行、速度追従、直進精度には上流の制限があります。UDP 受信だけで動作精度は保証できません。CAMERA ON と TX FRAMES は購読と PC の送信を示し、アプリ表示は別途確認します。

## 資料とテスト

- [インストールガイド](docs/INSTALL.ja.md)
- [操作ガイド — HTML](docs/how-to.html#ja)
- [Validation](docs/validation/2026-11-06-cross-platform.md)

```sh
microduck_rl/.venv/bin/python -m unittest discover -s tests -v
```
