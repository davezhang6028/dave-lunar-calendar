# 家庭成员农历运势订阅日历（跨年度长期版）

本仓库托管 Dave 与 Lisa 跨年度农历运势与宜忌提醒的标准 `.ics` 订阅日历文件（RFC 5545）。

- **永久订阅地址，一次订阅长期有效**：成员各自拥有独立的固定 `.ics` 订阅链接（Dave：`lunar-fortune.ics`；Lisa：`lisa-lunar-fortune.ics`）。每年只需新增年度数据文件（如 `data/<member>/2028.json`）并重新生成推送，**已订阅的手机端会自动同步新年度日程，无需重新订阅**。
- **触发规则**：每月 **农历初一的前一天 09:00（东八区 Asia/Shanghai）** 准点提醒（外加每年正月初一前一天 `08:30` 的全年运势总览提醒）。
- **日历内容**：包含当月属性、运势概况、✅ 宜（建议活动与佩戴）、⚠️ 忌（规避事项、方位与生肖）以及全年常驻健康提示。
- **隐私保护**：所有 `*年度/` 及 `**/原始资料/` 原始录音与图片目录已通过 `.gitignore` 严格排除，公开内容已脱敏处理。

---

## 目录结构

```text
.
├── Dave/
│   ├── 2027年运势校对清单.md     # Dave 2027 年多源交叉校对清单
│   └── 原始资料/                 # 本地私人原始录音与图片（已被 .gitignore 严格排除，不上传 GitHub）
├── Lisa/
│   ├── 2027年运势校对清单.md     # Lisa 2027 年多源交叉校对清单
│   └── 原始资料/                 # 本地私人原始录音与图片（已被 .gitignore 严格排除，不上传 GitHub）
├── data/
│   ├── dave/
│   │   └── 2027.json            # Dave 2027 丁未年结构化数据（未来新增 2028.json）
│   └── lisa/
│       └── 2027.json            # Lisa 2027 丁未年结构化数据（未来新增 2028.json）
├── docs/
│   ├── lunar-fortune.ics        # Dave 永久固定地址的标准 RFC 5545 订阅日历文件
│   └── lisa-lunar-fortune.ics   # Lisa 永久固定地址的标准 RFC 5545 订阅日历文件
├── scripts/
│   ├── generate_ics.py          # 自动按成员合并 data/<member>/*.json 生成独立 .ics
│   └── validate_ics.py          # 自动化合规、UID 唯一性、脱敏与日期校验脚本
└── README.md                    # 发布、年度扩充与跨平台订阅操作指南
```

---

## 一、发布至 GitHub 并获取永久订阅链接

### 1. 创建 GitHub 公开仓库
1. 登录 [GitHub](https://github.com/)，访问 https://github.com/new 。
2. 填写仓库名称（例如 `lunar-fortune-calendar`），可见性选择 **`Public`（公开）**，Hash 算法保持默认 **`SHA-1`**，**不要**勾选任何初始化文件，点击 **Create repository**。

### 2. 推送代码到 GitHub
```bash
git remote add origin https://github.com/davezhang6028/dave-lunar-calendar.git
git push -u origin main
```

### 3. 开启 GitHub Pages（推荐，订阅地址更稳定）
1. 进入 GitHub 仓库页面 → 点击顶部 **Settings** → 左侧 **Pages**。
2. 在 **Build and deployment → Source** 选择 **Deploy from a branch**。
3. **Branch** 选择 `main`，目录选择 `/docs`，点击 **Save**。
4. 等待约 1 分钟刷新页面，即可获得各成员永久 HTTPS 订阅地址：

   **Dave 订阅链接（支持 Apple 日历 & Google 日历）**：
   - **国内直连 CDN 镜像订阅链接（免代理推荐）**：
     ```text
     https://fastly.jsdelivr.net/gh/davezhang6028/dave-lunar-calendar@main/docs/lunar-fortune.ics
     ```
   - **GitHub Pages 永久订阅链接（开启 Pages 后生效）**：
     ```text
     https://davezhang6028.github.io/dave-lunar-calendar/lunar-fortune.ics
     ```
   - **备用 Raw 永久订阅链接（推送后立即可用）**：
     ```text
     https://raw.githubusercontent.com/davezhang6028/dave-lunar-calendar/main/docs/lunar-fortune.ics
     ```

   **Lisa 订阅链接（仅需 Apple 日历）**：
   - **国内直连 CDN 镜像订阅链接（免代理推荐）**：
     ```text
     https://fastly.jsdelivr.net/gh/davezhang6028/dave-lunar-calendar@main/docs/lisa-lunar-fortune.ics
     ```
   - **GitHub Pages 永久订阅链接（开启 Pages 后生效）**：
     ```text
     https://davezhang6028.github.io/dave-lunar-calendar/lisa-lunar-fortune.ics
     ```
   - **备用 Raw 永久订阅链接（推送后立即可用）**：
     ```text
     https://raw.githubusercontent.com/davezhang6028/dave-lunar-calendar/main/docs/lisa-lunar-fortune.ics
     ```

---

## 二、iPhone（Apple 日历）订阅指南

### 方法一：在「日历」App 内直接订阅（iOS 17 / 18+ 推荐）
1. 打开 iPhone 自带的 **日历（Calendar）** App。
2. 点击屏幕底部的 **日历** → 左下角 **添加日历** → 选择 **添加订阅日历**。
3. 粘贴对应成员的 `.ics` HTTPS 订阅地址（Dave 使用 `lunar-fortune.ics`，Lisa 使用 `lisa-lunar-fortune.ics`），点击 **订阅**。
4. 在设置页确认：
   - **标题**：`Dave农历运势日历` 或 `Lisa农历运势日历`（可自行修改）
   - **提醒（Alerts）**：确保 **开启**（**不要**开启「移除提醒」），这样每月初一前一天 09:00 会自动弹窗通知。
5. 点击右上角 **添加** 完成。

> **说明**：Lisa 仅需按上述步骤在 iPhone（Apple 日历）完成订阅即可，无需配置 Google 日历。

### 方法二：通过「系统设置」订阅（通用所有 iOS 版本）
1. 打开 **设置** → **App** → **日历**（旧版 iOS 为 **设置 → 日历**）→ **日历账户** → **添加账户** → **其他**。
2. 点击 **添加已订阅的日历**。
3. 粘贴 `lunar-fortune.ics` 订阅 URL，点击 **下一步** → 确认未勾选「移除提醒」→ 点击 **存储**。

---

## 三、Android（Google 日历）订阅指南（仅 Dave 需要）

> **重要说明**：Android 手机端的 Google 日历 App **不支持**直接输入 URL 添加订阅日历，必须先在电脑或手机浏览器中打开 **Google 日历网页版** 完成添加，之后 Android App 会自动同步。

### 步骤 1：在网页版 Google 日历添加订阅
1. 在浏览器中打开 [Google 日历网页版](https://calendar.google.com/) 并登录你的 Google 账号。
2. 在左侧栏找到 **其他日历（Other calendars）**，点击右侧的 **+** 号 → 选择 **通过网址添加（From URL）**。
3. 粘贴上述 `lunar-fortune.ics` 的 HTTPS 订阅地址，点击 **添加日历（Add calendar）**。
4. 稍等几秒，左侧「其他日历」列表中即会出现 `Dave农历运势日历`。

### 步骤 2：配置提醒通知（关键！避免漏提醒）
Google 日历出于安全机制，会忽略外部订阅 `.ics` 中的 `VALARM` 字段，因此请额外开启该日历的默认通知（本方案已将事件直接安排在**初一前一天 09:00**，只需设置 0 分钟/准点通知即可）：
1. 在 Google 日历网页版左侧，将鼠标移到 `Dave农历运势日历` 上，点击右侧三点图标 **⋮** → **设置（Settings）**。
2. 向下滚动至 **活动通知（Event notifications）** → 点击 **添加通知** → 选择 **通知 · 0 分钟前**（或提前 10 分钟）。

### 步骤 3：在 Android 手机端开启同步显示
1. 打开 Android 手机上的 **Google 日历** App。
2. 点击左上角菜单 **☰** → **设置** → 找到你的 Google 账号下的 `Dave农历运势日历`（如未出现可先点击「显示更多」或下拉刷新）。
3. 打开 **同步（Sync）** 开关，并确认通知已启用即可。

---

## 四、未来年度（2028、2029…）无痛续期方法

1. 新增 `data/<member>/2028.json`（如 `data/dave/2028.json` 或 `data/lisa/2028.json`，格式参考 `2027.json`；如遇闰月，在对应月份条目中增加 `"is_leap": true` 即可自动生成独立 UID，如 `2028` 年有闰五月）。
2. 运行生成与校验脚本：
   ```bash
   python3 scripts/generate_ics.py
   python3 scripts/validate_ics.py
   ```
3. 提交并推送至 GitHub：
   ```bash
   git add data/ docs/
   git commit -m "Add 2028 lunar fortune calendar"
   git push
   ```
4. 推送完成后，已订阅的 iPhone 和 Android 设备会在下一次自动刷新（通常 24 小时内）无缝同步新年度全部提醒，**无需重新订阅**。
