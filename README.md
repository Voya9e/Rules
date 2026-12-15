# Rules

## 每周自动同步

| 工作流 | 北京时间 | 上游 |
| --- | --- | --- |
| [Sync BankHK](https://github.com/Voya9e/Rules/actions/workflows/sync-bankhk.yml) | 每周一 04:17 | Accademia 的两份香港银行列表及 HenryChiao 的 bank-hk.list |
| [Sync AppleMusicAPI](https://github.com/Voya9e/Rules/actions/workflows/sync-applemusic.yml) | 每周一 04:47 | [v2fly 的 apple-music](https://github.com/v2fly/domain-list-community/blob/master/data/apple-music) |

两个工作流独立运行。修改对应脚本、工作流或银行补充文件也会触发同步。在仓库的 Actions 页面可单独选择 **Run workflow**，分支选 `main`。计划时间可能因 GitHub 排队而延后。

每个脚本同时生成本组的 `.yaml` 和 `.list`，有差异才提交。上游下载失败或校验不通过时保留已发布文件。可在仓库根目录用 Python 3.10+ 运行 `python3 scripts/sync_bankhk.py` 或 `python3 scripts/sync_applemusic.py`。无需第三方依赖。

## Apple Music

仅匹配指定接口域名。将订阅放在 AppleCDN 和 AppleServices 之前，绑定 `AppleMusic` 手动策略组，默认选择 `美国`。换区时只需切换该组。音频 CDN 沿用客户端原有直连规则。地区识别及实际流量以播放日志为准。`play.itunes.apple.com` 可能被其他 Apple 服务共用。

- [Quantumult X](./AppleMusicAPI/AppleMusicAPI.list) 使用 `[filter_remote]`，指定 `force-policy=AppleMusic`。
- [Mihomo](./AppleMusicAPI/AppleMusicAPI.yaml) 使用 `behavior: classical` 和 `format: yaml`，规则为 `RULE-SET,AppleMusicAPI,AppleMusic`。

[同步脚本](scripts/sync_applemusic.py) 仅采纳上游明确标注为 `full:` 且符合接口命名范围的主机，保留 `play.itunes.apple.com`。不导入整域后缀、音频下载和通用 CDN 规则。调整筛选范围请修改脚本，避免直接编辑生成文件。

## 香港银行

两种格式覆盖相同的规则，包含银行及相关第三方服务。父域 `asia.ccb.com` 和 `za.group` 已覆盖对应的子域。

- [Quantumult X](./BankHK/BankHK.list) 默认直连，在 `[filter_remote]` 通过 `force-policy=BankHK` 绑定策略组。
- [Mihomo](./BankHK/BankHK.yaml) 使用 `behavior: classical`、`format: yaml`，在广告规则后、PayPal 之前引用 `RULE-SET,BankHK,BankHK`。

[银行图标](./BankHK/HSBCBrandcolor-144.png) 与规则文件放在同一目录。

### 覆盖范围与使用提示

- [汇丰香港 Reward+](https://www.hsbc.com.hk/credit-cards/rewards/app/) 及 `www.redhotoffers.hsbc.com.hk` 已由 `hsbc.com.hk` 覆盖。单独匹配页面引用的 `hsbc.edge.sdk.awswaf.com`，不扩展到其他 AWS 客户。
- [汇立银行](https://www.welab.bank/en/) 使用 `welab.bank` 后缀。另精确匹配[集团网站](https://www.welab.co/en/press/welab-bank-is-now-open-to-public/) `www.welab.co`，包含同主机的其他集团页面。

- 补充交通银行香港、集友、创兴、上海商业、富邦香港、大众香港、招商银行香港、民生银行香港及兴业银行香港。跨地区银行只补香港相关域名，汇丰的 `hk.hsbc.com` 同时匹配子域。
- 补充 livi、蚂蚁银行香港、大象银行及平安数字银行，兼容 `airstarbank.com` 和 `paob.com.hk`。
- 配套客户端的 BankHK 组默认直连，可手动选择地区。旧客户端可能保留上次选择，仅更新规则集不会切换出口。规则集无法保证覆盖每个 App 的全部连接。

[同步脚本](scripts/sync_bankhk.py) 合并上游及 [本地补充](BankHK/local.txt)，消除重复和父域已覆盖的规则。自定义规则写入 `local.txt`，每行一条 Mihomo 域名规则，不带策略名。已有的特殊通配模式用精确后缀及关键词规则替代。新增不支持的格式会触发校验失败。

### 香港银行规则来源

- [Accademia 的 BankHK.yaml](https://github.com/Accademia/Additional_Rule_For_Clash/blob/main/Bank/BankHK.yaml)
- [HenryChiao 的 bank-hk.list](https://github.com/HenryChiao/the_clash_ruleset/blob/main/The_Location_rule-set/Bank_rule-set/bank-hk.list)
- [香港金管局跨境支付通参与机构](https://www.hkma.gov.hk/eng/smart-consumers/payment-connect/)及[汇丰香港域名规则](https://github.com/Accademia/Additional_Rule_For_Clash/blob/main/Bank/BankHK_Domain.yaml)
- [富邦香港](https://www.fubonbank.com.hk/)、[兴业香港](https://www.cibhk.com/hk/netbank.html)、[livi](https://www.livibank.com/)、[大象银行](https://www.elebank.com/zh-hk/PR_20260423.html)、[平安数字银行](https://www.pingandb.com/en/index.html)
