# Rules

## Apple Music

仅匹配 5 个指定接口域名。将订阅放在 AppleCDN 和 AppleServices 之前，绑定 `AppleMusic` 手动策略组，默认选择 `美国`。换区时只需切换该组。音频 CDN 沿用客户端原有直连规则。地区识别及实际流量以播放日志为准。`play.itunes.apple.com` 可能被其他 Apple 服务共用。

- [Quantumult X](./AppleMusicAPI/AppleMusicAPI.list) 使用 `[filter_remote]`，指定 `force-policy=AppleMusic`。
- [Mihomo](./AppleMusicAPI/AppleMusicAPI.yaml) 使用 `behavior: classical` 和 `format: yaml`，规则为 `RULE-SET,AppleMusicAPI,AppleMusic`。

更新域名时请同步两种格式，并使用精确匹配，避免将音频下载域名纳入美国策略。

## 香港银行

将 [BankHK.list](./BankHK.list) 作为 Quantumult X 远程分流订阅。规则默认直连，可用 `force-policy=BankHK` 指定已有策略组。

### 香港银行规则来源

- [Accademia 的 BankHK.yaml](https://github.com/Accademia/Additional_Rule_For_Clash/blob/main/Bank/BankHK.yaml)
- [HenryChiao 的 bank-hk.list](https://github.com/HenryChiao/the_clash_ruleset/blob/main/The_Location_rule-set/Bank_rule-set/bank-hk.list)

规则域名源自以上项目；格式转换及合并由本仓库完成。具体银行 App 可能使用列表以外的域名。
