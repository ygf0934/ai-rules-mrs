# ai-rules-mrs

自动将 [VPSDance/ai-proxy-rules](https://github.com/VPSDance/ai-proxy-rules) 的 `rules/clash/global.yaml` 拆分为 Mihomo `.mrs` 二进制规则集，并通过 GitHub Actions 每天北京时间 10:00 自动同步更新。

## 规则集直链（用于 SubBoost / Mihomo）

### 1. 域名规则集（主要，包含全部 `DOMAIN` / `DOMAIN-SUFFIX`）
- **Behavior（行为）**：`domain`
- **Format（格式）**：`mrs`
- **jsDelivr CDN**：
  ```text
  https://cdn.jsdelivr.net/gh/ygf0934/ai-rules-mrs@main/rules/ai_global_domain.mrs
  ```
- **GitHub Raw（备用）**：
  ```text
  https://raw.githubusercontent.com/ygf0934/ai-rules-mrs/main/rules/ai_global_domain.mrs
  ```

### 2. IP 段规则集（包含 `IP-CIDR` / `IP-CIDR6`）
- **Behavior（行为）**：`ipcidr`
- **Format（格式）**：`mrs`
- **jsDelivr CDN**：
  ```text
  https://cdn.jsdelivr.net/gh/ygf0934/ai-rules-mrs@main/rules/ai_global_ip.mrs
  ```
- **GitHub Raw（备用）**：
  ```text
  https://raw.githubusercontent.com/ygf0934/ai-rules-mrs/main/rules/ai_global_ip.mrs
  ```

### 3. 其余无法转入 `.mrs` 的规则（可选）
上游规则中还包含少量 `DOMAIN-KEYWORD`、`DOMAIN-REGEX`、`PROCESS-NAME`、`IP-ASN` 规则，受限于 Mihomo `.mrs` 格式规范无法编译进 `.mrs`，已单独保留在：
- `rules/ai_global_extra.yaml`（`behavior: classical`, `format: yaml`）

## 手动触发更新

进入本仓库的 **Actions** 页面 → 选择 **Update MRS Rules** → 点击 **Run workflow** 即可立即同步。
