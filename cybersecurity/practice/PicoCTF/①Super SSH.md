# Super SSH
### 日付： 2026-12-09
### ジャンル：General Skills
### 難易度：1/10
###Status：Solved

## 解法


問題文：Using a Secure Shell (SSH) is going to be pretty important.


問題文に記載されているユーザー名、ホスト名、ポート番号を使用してSSH接続を行った。

'ssh ctf-player@chatelaine.cylabacademy.net -p 24115　※時間制限ありインスタンス

発生したエラー

##Permission denied

###Permission denied, please try again.

正しいパスワードを入力しても認証に失敗した。


原因はユーザー名の入力ミスだった。

誤：ctfplayer

正：ctf-player

ユーザー名を修正することでログインに成功した。

## SSH接続コマンド

### 基本構文

```bash
ssh [オプション] ユーザー名@ホスト名
```

ポート番号を指定する場合

```bash
ssh ユーザー名@ホスト名 -p ポート番号
```

### コマンドの構成

| 項目 | 説明 |
|---|---|
| `ssh` | SSH接続を行うコマンド |
| ユーザー名 | 接続先で使用するアカウント名 |
| `@` | ユーザー名とホスト名の区切り |
| ホスト名 | 接続先のドメイン名またはIPアドレス |
| `-p` | 接続先のポート番号を指定 |

ポート番号を省略した場合、デフォルトでTCP/22番ポートが使用される。

### 主なオプション

| オプション | 説明 |
|---|---|
| `-p` | ポート番号を指定 |
| `-i` | 秘密鍵ファイルを指定 |
| `-l` | ユーザー名を指定 |
| `-v` | デバッグ情報を表示 |
| `-vvv` | より詳細なデバッグ情報を表示 |
| `-4` | IPv4を使用 |
| `-6` | IPv6を使用 |
| `-o` | SSHの設定項目を個別に指定 |
| `-L` | ローカルポートフォワーディング |
| `-R` | リモートポートフォワーディング |
| `-D` | 動的ポートフォワーディング |

### 使用例

通常のSSH接続

```bash
ssh user@example.com
```

IPアドレスを指定した接続

```bash
ssh user@192.168.1.10
```

ポート番号を指定した接続

```bash
ssh user@example.com -p 2222
```

秘密鍵を使用した接続

```bash
ssh -i private_key user@example.com
```

デバッグ情報を表示した接続

```bash
ssh -v user@example.com
```

### 接続時の注意点

- ユーザー名は正確に入力する。
- パスワード入力時は画面に文字が表示されない。
- 初回接続時はホスト鍵のフィンガープリントを確認する。
- ポート番号を指定する場合は小文字の `-p` を使用する。
- 接続を終了する場合は `exit` または `Ctrl + D` を使用する。

### 主なエラーメッセージ

| エラー | 意味 |
|---|---|
| `Connection refused` | 接続先から接続を拒否された |
| `Connection timed out` | 接続がタイムアウトした |
| `Permission denied` | 認証に失敗した |
| `Could not resolve hostname` | ホスト名を名前解決できなかった |
| `No route to host` | 接続先への通信経路がない、または通信できない |
| `Host key verification failed` | ホスト鍵の検証に失敗した |

### 公式マニュアルの確認方法

```bash
man ssh
```

SSHのオプションや使用方法を確認できる。

done!



### Solved
