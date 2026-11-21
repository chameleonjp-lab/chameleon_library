# B14 入力監査

基準にしたmain：`9f92f2a04164e15e2e5f9cf560a61f847c736db0`。固定分類は241種12属、締切は2026-11-20 JSTです。正本の正式5問をquestions.jsonへそのまま登録しました。

B11は作業開始時には未マージ提案でしたが、初稿固定前にPR29のマージを確認しました。B13等もmainにあります。B11の採用版はcommit `6f5f467c084cabac4fdcecd323a378f50d9cdf1d` と各レコードのSHA256でも固定しています。全台帳をB14へ複製していません。

## 現行入力の保存状態

以下のファイルを読み、関連する原著・史料と未解決を確認しました。各バッチの全主張をここで再査読した意味ではありません。読み始めた入力が変わっていないか、自作検査がSHA256で照合します。

| 入力 | SHA256 |
|---|---|
| docs/research/00-research-plan.md | `5dddb48a9d4392219a95d2c2aebcd13a5aa055f9a0a6c3fd0d9fa687408ed6d6` |
| docs/research/01-book-outline.md | `416341f499a26cde6f954a2d4d9e9c4d7ad7f039b4788ccb9b8d7348584d4415` |
| docs/research/02-research-batches.md | `731b573672972f10f747da7663e7c1dc1a60a6db4d8ec1d61382f95f48729623` |
| docs/research/03-evidence-templates.md | `bddeebf7798fd4639dae87f6ad3308910768ec51f4e57966ab628919c9f0d296` |
| docs/research/04-deep-research-prompts.md | `af23c19f4e11a3d4d176d5f9c74579fb53febdd26ba94a0686e176cd60dd05bb` |
| research/batches/B00/species-index.json | `f7303caa2b4cceaa6f246e8989cba6f7d34c89f346c435444c08f49b2f51a9e9` |
| research/batches/B01/02-sources.md | `f48133b62fbf8f3db191d0b84e6ac3b4d2f696e227f8750a0918d0e25b1ae441` |
| research/archives/B01-original/original/sources.json | `7d1a8946b1af08f714e4581ea0838257c48e53dc9b9a02bce47f51e1e63a973e` |
| research/batches/B02/sources.json | `e8959781d966a40d015ee9093be86d5a62bc60f3afbd5b54ca2d6475f23e0a49` |
| research/batches/B02/claims.json | `50ede508e55614e22eda52a9ac28ef37707a1dfc8262baf6206d8a0bb28317ae` |
| research/batches/B02/unresolved.json | `44b4f35fd267f2e8cfed4b90478af2c4853ebfa23bb90679e557a5acf82f36ee` |
| research/batches/B03/sources.json | `90466ceb6f26d927cec82823efedfa995ecf368b3fb0777d4ad03952f1bdda7e` |
| research/batches/B03/claims.json | `bcd64411c6c7c44ad2e83d2f171b373c21961043ae802ca7caec64d3880b1933` |
| research/batches/B03/unresolved.json | `0ae5511f8af52d8f6ae31211c19b84fb377221a1937fb2ad4800c60f901efad1` |
| research/batches/B04/sources.json | `a686e41522290fb31dd48de2e4abbe266bb412185a97314e676adb086c197a4e` |
| research/batches/B04/claims.json | `7526a00466c4f21a226f00f32cd2fb42664819eaf43d1cd76a70f5feba9486c6` |
| research/batches/B04/unresolved.json | `155ece47483bf7a594a6dec72a3048371b8d818a748bee3d279135d4d6e4ac7c` |
| research/batches/B05/sources.json | `ae6c197f46e3f2113dba77aef693f490505c27eac8fc1536077b0cdde0bd0525` |
| research/batches/B05/claims.json | `ed60eb0e515e194928aab1474145750918726ba0aabd73e2541127895155be23` |
| research/batches/B05/unresolved.json | `8b07de1c393e6a7cf3840be2a90fc4cd42289062bd1db1079f939a603e837207` |
| research/batches/B06/sources.json | `610892319e9da4858577fbe5f05ab0df98c88429247baa344380ddd5e7ef0fab` |
| research/batches/B06/claims.json | `584f174c18e07cfa8a8e2cb083a23b38c005370880dedd20826f2a8ca70e7155` |
| research/batches/B06/unresolved.json | `1125effb69c0f572b241a19f41bcbdfaa8e835b472a3b2bff2f39d9f80d3c431` |
| research/batches/B07/sources.json | `7c9c054bf69a117049941e18694bc8b0ea1236d74ed770aa37ee9f9a83778a22` |
| research/batches/B07/claims.json | `30dd5877676c23705bd2f8d5de2b1f4d49dcb6915d71b03d693d2b1c7a0bb81c` |
| research/batches/B07/unresolved.json | `849c6a07bb1d3b4be0296b635875f7ef04ea055a64af6df3f7f8de229162e1ae` |
| research/batches/B08/sources.json | `0eb3795e097fb137bfa45f81dabcb5ac069510684c7dfa51c4ec5617e83dd59b` |
| research/batches/B08/claims.json | `37c5a1f010d8080d17e6d5f853409d18aaa148bd1c0ac92064f6c9425a80a09b` |
| research/batches/B08/unresolved.json | `8e065f2f6466d18b1f6205548d776e06524ae8ae90836af5458c73fc163b233d` |
| research/batches/B11/sources.json | `a634242fb267b43ee27f90f2fc538d9d9bfb0451cf5e8b9f0d1acdc2bc0ac35e` |
| research/batches/B11/claims.json | `4f07771a6575721aaff631055efd7023d211c2c56d37996ac6c65cb5e901a8c5` |
| research/batches/B11/unresolved.json | `ef0550c046dc9bb594845bc2fbe3c407e32690b64da23e4128e1218dd7ff5ed5` |
| research/batches/B13/sources.json | `fcf26fa6f8f763b2efcfb56a62c4195139446b7dc6da5a8fc9bfbd070df3e7e0` |
| research/batches/B13/claims.json | `764a667d9d4b7796b7fdc5e1467fcbc7605b0ddbc9eb314dc3c44f36983dd5ad` |
| research/batches/B13/unresolved.json | `ca55572292966fc9a721474b5463c96fbc498f4bad2ec3963ac4952112081460` |

## 研究の重複

DOIで同じ原著を対応させた結果はdata/shared-study-map.jsonに記録しています。公開著者稿、出版社版、補足、正式訂正、広報記事、他バッチの再読を、別の独立実験には数えません。

B01の詳細台帳は保存された原台帳と現行出典文書を参照しました。B02〜B08の関連未解決を維持しています。B13からは、文化資料の表現と科学的証拠を分ける扱いを引き継ぎました。
