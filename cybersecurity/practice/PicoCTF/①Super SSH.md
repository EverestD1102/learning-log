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


Frug：
done!



### Solved
