# 2027 丁未年 · Dave 农历运势订阅日历

本仓库托管 2027 丁未年（无闰月，共 12 个农历月）个人农历运势与宜忌提醒的标准 `.ics` 订阅日历文件（RFC 5545）。

- **触发规则**：每月 **农历初一的前一天 09:00（东八区 Asia/Shanghai）** 准点提醒（外加 `2027-02-05 08:30` 全年运势总览与化解五鬼凶星提醒）。
- **日历内容**：包含当月属性、运势概况、✅ 宜（建议活动与佩戴）、⚠️ 忌（规避事项、方位与生肖）以及全年常驻健康提示。
- **隐私保护**：原始录音与图片文件已通过 `.gitignore` 严格排除，公开内容已脱敏处理。

---

## 目录结构

```text
.
├── docs/
│   └── lunar-fortune-2027.ics   # 标准 RFC 5545 订阅日历文件
├── scripts/
│   ├── generate_ics.py          # 日历生成脚本（Python 零依赖）
│   └── validate_ics.py          # 自动化合规与日期/内容校验脚本
├── 2027年运势校对清单.md         # 多源交叉校对后的最终文字清单
└── README.md                    # 发布与跨平台订阅操作指南
```

---

## 一、发布至 GitHub 并获取订阅链接

### 1. 创建 GitHub 公开仓库
1. 登录 [GitHub](https://github.com/)，点击右上角 **+** → **New repository**。
2. 填写仓库名称（例如 `lunar-fortune-calendar`）。
3. **可见性必须选择 `Public`（公开）** —— Apple 日历与 Google 日历通过 URL 订阅时要求无鉴权直接访问 HTTPS 文件。
4. **不要勾选** `Add a README file` / `.gitignore`（保持为空仓库），点击 **Create repository**。

### 2. 推送代码到 GitHub
> 如果由助手代为推送，只需将新建好的空仓库地址（如 `https://github.com/<你的用户名>/<仓库名>.git`）发送给助手即可。

手动推送命令：
```bash
git remote add origin https://github.com/<你的用户名>/<仓库名>.git
git push -u origin main
```

### 3. 开启 GitHub Pages（推荐，订阅地址更稳定）
1. 进入 GitHub 仓库页面 → 点击顶部 **Settings** → 左侧 **Pages**。
2. 在 **Build and deployment → Source** 选择 **Deploy from a branch**。
3. **Branch** 选择 `main`，目录选择 `/docs`，点击 **Save**。
4. 等待约 1 分钟刷新页面，即可获得稳定的 HTTPS 订阅地址：
   - **GitHub Pages 订阅链接（推荐）**：
     ```text
     https://<你的用户名>.github.io/<仓库名>/lunar-fortune-2027.ics
     ```
   - **备用 Raw 订阅链接（无需等 Pages 构建）**：
     ```text
     https://raw.githubusercontent.com/<你的用户名>/<仓库名>/main/docs/lunar-fortune-2027.ics
     ```

---

## 二、iPhone（Apple 日历）订阅指南

### 方法一：在「日历」App 内直接订阅（iOS 17 / 18+ 推荐）
1. 打开 iPhone 自带的 **日历（Calendar）** App。
2. 点击屏幕底部的 **日历** → 左下角 **添加日历** → 选择 **添加订阅日历**。
3. 在「订阅 URL」栏粘贴上述 `.ics` 的 HTTPS 订阅地址，点击 **订阅**。
4. 在设置页确认：
   - **标题**：`2027丁未年·Dave农历运势日历`（可自行修改）
   - **提醒（Alerts）**：确保 **开启**（**不要**开启「移除提醒」），这样每月初一前一天 09:00 会自动弹窗通知。
5. 点击右上角 **添加** 完成。

### 方法二：通过「系统设置」订阅（通用所有 iOS 版本）
1. 打开 **设置** → **App** → **日历**（旧版 iOS 为 **设置 → 日历**）→ **日历账户** → **添加账户** → **其他**。
2. 点击 **添加已订阅的日历**。
3. 粘贴 `.ics` 订阅 URL，点击 **下一步** → 确认未勾选「移除提醒」→ 点击 **存储**。

> **提示**：iOS 订阅日历支持自动刷新（日历内已声明 `REFRESH-INTERVAL:P1D` 每日刷新）；若今后更新了 GitHub 上的 `.ics` 文件，手机端会自动同步最新内容。

---

## 三、Android（Google 日历）订阅指南

> **重要说明**：Android 手机端的 Google 日历 App **不支持**直接输入 URL 添加订阅日历，必须先在电脑或手机浏览器中打开 **Google 日历网页版** 完成添加，之后 Android App 会自动同步。

### 步骤 1：在网页版 Google 日历添加订阅
1. 在浏览器中打开 [Google 日历网页版](https://calendar.google.com/) 并登录你的 Google 账号。
2. 在左侧栏找到 **其他日历（Other calendars）**，点击右侧的 **+** 号 → 选择 **通过网址添加（From URL）**。
3. 粘贴上述 `.ics` 的 HTTPS 订阅地址，点击 **添加日历（Add calendar）**。
4. 稍等几秒，左侧「其他日历」列表中即会出现 `2027丁未年·Dave农历运势日历`。

### 步骤 2：配置提醒通知（关键！避免漏提醒）
Google 日历出于安全机制，会忽略外部订阅 `.ics` 中的 `VALARM` 字段，因此请额外开启该日历的默认通知（本方案已将事件直接安排在**初一前一天 09:00**，只需设置 0 分钟/准点通知即可）：
1. 在 Google 日历网页版左侧，将鼠标移到 `2027丁未年·Dave农历运势日历` 上，点击右侧三点图标 **⋮** → **设置（Settings）**。
2. 向下滚动至 **活动通知（Event notifications）** → 点击 **添加通知** → 选择 **通知 · 0 分钟前**（或提前 10 分钟）。

### 步骤 3：在 Android 手机端开启同步显示
1. 打开 Android 手机上的 **Google 日历** App。
2. 点击左上角菜单 **☰** → **设置** → 找到你的 Google 账号下的 `2027丁未年·Dave农历运势日历`（如未出现可先点击「显示更多」或下拉刷新）。
3. 打开 **同步（Sync）** 开关，并确认通知已启用即可。

---

## 四、本地重新生成与校验

如需后续修改运势内容或扩充 2028 年度日历：
```bash
python3 scripts/generate_ics.py
python3 scripts/validate_ics.py
```
