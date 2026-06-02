# Chrome Ask Gemini Enabler

在中国地区启用 Chrome 的 Ask Gemini（✨ Gemini 侧边栏）功能。一行命令搞定，无需代理/VPN。

## 快速使用

```bash
# 1. 完全退出 Chrome
# 2. 下载并运行脚本
curl -sL https://raw.githubusercontent.com/zhongduowang/chrome-gemini-enabler/main/enable_glic_chrome.py | python3
# 3. 重新打开 Chrome
# 4. 点击地址栏右边的 ✨ Gemini 图标
```

## 原理

Chrome 的 Gemini 侧边栏（内部代号 Project Glic）通过地区限制仅在 US 区域可用。本脚本通过修改 Chrome 本地配置文件绕过此限制：

1. **`variations_country` → `us`** — 模拟美国地区
2. **`is_glic_eligible = True`** — 标记所有 Profile 为合格用户
3. **注册实验性标志** — 在 `enabled_labs_experiments` 中注册 `glic@1` 等 flags
4. **设置英语环境** — 将语言偏好包含 `en-US`

## 支持平台

| 平台 | Chrome 配置路径 |
|------|----------------|
| **macOS** | `~/Library/Application Support/Google/Chrome/` |
| **Linux** | `~/.config/google-chrome/` |
| **Windows** | `%LOCALAPPDATA%\Google\Chrome\User Data\` |

## 注意事项

- **必须完全关闭 Chrome 后再运行脚本**（Cmd+Q 退出）
- 需要登录 Google 账号才能使用 Gemini 对话功能
- Chrome 大版本更新后可能需要重新运行
- 本脚本**仅修改本地配置**，不涉及网络代理或 VPN
- 修改后会写入备份文件 `Local State.bak`，可随时恢复

## 效果

运行后重启 Chrome，地址栏右侧会出现 ✨ 图标，点击即可使用 Ask Gemini：

- 分析当前网页内容
- 总结文章/PDF
- 基于标签页提问
- 图片内容识别（上传截图等）

## License

MIT
