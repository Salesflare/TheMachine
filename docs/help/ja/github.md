---
title: GitHub
area: connections
summary: レビュー依頼、メンション、割り当て、失敗したCI実行を確認します。確認した場合にのみIssueを作成します。
covers: connector:github
code: connectors/github.py, onboarding.py
site: Sign in with GitHub, More sources, Remove
translated: d58f37a28346ee35
---
## 読み取る情報

GitHubの通知（レビュー依頼、メンション、割り当て、返信、失敗したCI実行）を読み取ります。既読にはしません。

## 実行できる操作

読み取りによってGitHub上の情報が変更されることはありません。Issueの作成など、ToDoにGitHubでの操作が含まれる場合は、その旨が表示されます。操作は**確認**をタップした場合、またはチャットでその操作を明確に依頼した場合にのみ実行されます。スクリーンショットは自分のMachineのブラウザーから送信されます。GitHubに接続していない場合は、ブラウザーを使うことが表示され、**GitHubに接続**が表示されます。

## 接続する

ホスティング版Machineの場合：

1. **接続**を開き、**コード**を選択して、GitHubを選びます。
2. **仕事**または**個人**を選び、**GitHubでログイン**を押します。
3. **GitHubを開く ↗**を押し、表示されたコードを入力して許可します。自動的に接続されます。

app.themachine.computer/setupのセットアップページでも、**その他のソース**から同じ方法でログインできます。

自分のコンピューターの場合：

1. **接続**を開き、**コード**を選択して、GitHubを選びます。
2. 会社名と**仕事**、または**個人**を選び、**接続**を押します。
3. 求められた場合は、**GitHubを開く ↗**を押してコードを入力し、許可します。自動的に接続されます。

または、`assistant connect github`を実行してGitHubへのログインを確認します。

## 接続を解除する

- **接続**を開き、GitHub、**詳細**、**接続を解除**の順に選びます。読み取りが停止します。すでに取り込まれた情報は残ります。
- ホスティング版Machineでは、セットアップページでGitHubの横にある**削除**を押して解除することもできます。

## GitHubでアンインストールする

GitHubで「Settings」、「Applications」、「Authorized OAuth Apps」を開き、GitHub CLIへの許可を取り消します。自分のコンピューターでは、`gh auth logout`を実行してもログアウトできます。
