# Rules

## Apple Music

仅匹配 5 个指定接口域名。将订阅放在 AppleCDN 和 AppleServices 之前，绑定 `AppleMusic` 手动策略组，默认选择 `美国`。换区时只需切换该组。音频 CDN 沿用客户端原有直连规则。地区识别及实际流量以播放日志为准。`play.itunes.apple.com` 可能被其他 Apple 服务共用。

- [Quantumult X](./AppleMusicAPI/AppleMusicAPI.list) 使用 `[filter_remote]`，指定 `force-policy=AppleMusic`。
- [Mihomo](./AppleMusicAPI/AppleMusicAPI.yaml) 使用 `behavior: classical` 和 `format: yaml`，规则为 `RULE-SET,AppleMusicAPI,AppleMusic`。

更新域名时请同步两种格式，并使用精确匹配，避免将音频下载域名纳入美国策略。

## 香港银行

两种格式覆盖相同的 46 条规则，包含银行及相关第三方服务。父域 `asia.ccb.com` 和 `za.group` 已覆盖对应的子域。

- [Quantumult X](./BankHK/BankHK.list) 默认直连，在 `[filter_remote]` 通过 `force-policy=BankHK` 绑定策略组。
- [Mihomo](./BankHK/BankHK.yaml) 使用 `behavior: classical`、`format: yaml`，在广告规则后、PayPal 之前引用 `RULE-SET,BankHK,BankHK`。

[银行图标](./BankHK/HSBCBrandcolor-144.png) 与规则文件放在同一目录。

### 覆盖范围与使用提示

- [汇丰香港 Reward+](https://www.hsbc.com.hk/credit-cards/rewards/app/) 及 `www.redhotoffers.hsbc.com.hk` 已由 `hsbc.com.hk` 覆盖。单独匹配页面引用的 `hsbc.edge.sdk.awswaf.com`，不扩展到其他 AWS 客户。
- [汇立银行](https://www.welab.bank/en/) 使用 `welab.bank` 后缀。另精确匹配[集团网站](https://www.welab.co/en/press/welab-bank-is-now-open-to-public/) `www.welab.co`，包含同主机的其他集团页面。

- 补充交通银行香港、集友、创兴、上海商业、富邦香港、大众香港、招商银行香港、民生银行香港及兴业银行香港。跨地区银行只补香港相关域名，汇丰的 `hk.hsbc.com` 同时匹配子域。
- 补充 livi、蚂蚁银行香港、大象银行及平安数字银行，兼容 `airstarbank.com` 和 `paob.com.hk`。
- 配套客户端的 BankHK 组默认直连，可手动选择地区。旧客户端可能保留上次选择，仅更新规则集不会切换出口。规则集无法保证覆盖每个 App 的全部连接。

### 香港银行规则来源

- [Accademia 的 BankHK.yaml](https://github.com/Accademia/Additional_Rule_For_Clash/blob/main/Bank/BankHK.yaml)
- [HenryChiao 的 bank-hk.list](https://github.com/HenryChiao/the_clash_ruleset/blob/main/The_Location_rule-set/Bank_rule-set/bank-hk.list)
- [香港金管局跨境支付通参与机构](https://www.hkma.gov.hk/eng/smart-consumers/payment-connect/)及[汇丰香港域名规则](https://github.com/Accademia/Additional_Rule_For_Clash/blob/main/Bank/BankHK_Domain.yaml)
- [富邦香港](https://www.fubonbank.com.hk/)、[兴业香港](https://www.cibhk.com/hk/netbank.html)、[livi](https://www.livibank.com/)、[大象银行](https://www.elebank.com/zh-hk/PR_20260423.html)、[平安数字银行](https://www.pingandb.com/en/index.html)
